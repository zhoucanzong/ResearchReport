---
display_name: StabilityAI
---

# Stability AI / Black Forest Labs 图像生成模型系列研究报告

Stable Diffusion 系列将图像压缩到潜空间，在其中学习受文本控制的生成过程。后续 SDXL、SD3 和 Black Forest Labs 的 FLUX 各自改变了压缩、条件表示、网络交互和训练目标。本文比较这些选择怎样影响计算预算、提示遵循与文字渲染，并将 Self-Flow 的表征学习研究置于同一问题下讨论。

---

## 目录

1. [概述](#1-概述)
2. [发展时间线](#2-发展时间线)
3. [每代模型架构详解](#3-每代模型架构详解)
   - 3.1 Stable Diffusion 1.x (2022)
   - 3.2 Stable Diffusion 2.x (2022)
   - 3.3 SDXL (2023)
   - 3.4 Stable Diffusion 3 (2024)
   - 3.5 FLUX (2024, Black Forest Labs)
   - 3.6 SD3.5 / 后续迭代 (2024)
   - 3.7 Self-Flow (2026)：流匹配中的自监督表征学习
4. [架构演进对比](#4-架构演进对比)
5. [开源生态与工具链](#5-开源生态与工具链)
6. [提示遵循与文字渲染的评测](#6-提示遵循与文字渲染的评测)
7. [挑战与未来方向](#7-挑战与未来方向)
8. [参考链接](#8-参考链接)

---

## 1. 概述

高分辨率生成面对两个相互制约的目标。图像中存在大量局部冗余，可以先压缩再合成，以降低每次去噪的计算量。提示中的关键信息却可能落在很小的区域，例如门牌号码的一笔之差。模型需要在压缩表示中保留这种差别，同时将正确的文字条件分配到该区域。

Stable Diffusion 1.x 与 2.x 通过交叉注意力把文本引入 U-Net。SDXL 保留多尺度结构，同时扩大骨干、增加第二个文本编码器并显式表示尺寸与裁剪条件。SD3 的多模态扩散 Transformer（MMDiT）和 FLUX 的双流、单流组合进一步改变了文本与图像之间的信息交换方式。两者都涉及整流流训练，学习的是将噪声逐步变换成图像的速度场。采用何种训练目标和使用哪一种网络估计它，是两个可以独立比较的设计变量。

---

## 2. 发展时间线

| 时间 | 模型/事件 | 核心架构 | 参数量 | 关键特性 |
|------|-----------|----------|--------|----------|
| 2022.08 | **Stable Diffusion 1.4** | LDM (VAE + U-Net + CLIP) | ~860M (U-Net) [论文表 1] | 开源文生图里程碑，消费级 GPU 可运行 |
| 2022.10 | **Stable Diffusion 1.5** | LDM (同上) | ~860M | 社区微调基础模型 |
| 2022.11 | **Stable Diffusion 2.0** | LDM (OpenCLIP) | ~865M | 重新训练，OpenCLIP ViT-H 替代 CLIP |
| 2022.12 | **Stable Diffusion 2.1** | LDM (OpenCLIP) | ~865M | 输出分辨率 768x768 |
| 2023.07 | **SDXL 1.0** | Base + Refiner 两级 U-Net | Base U-Net 2.6B；其余组件另计 | 1024x1024 原生分辨率，双文本编码器 |
| 2023.11 | **SDXL Turbo** | SDXL + Adversarial Distillation | Base U-Net 2.6B | 单步/少步推理，实时生成 |
| 2024.06 | **Stable Diffusion 3 Medium** | MMDiT | 2B | 公开权重发布；区别于论文研究规模 |
| 2024.08 | **FLUX.1 [pro]** | 发布说明见官方公告 | — | BFL 成立，提供图文生成服务 |
| 2024.08 | **FLUX.1 [dev]** | 双流 + 单流 rectified-flow Transformer | 12B | 开放权重；模型为 Non-Commercial License，见 §3.5.4 |
| 2024.08 | **FLUX.1 [schnell]** | Flow Matching Transformer | 12B | 本地极速版，1-4 步 |
| 2024.10 | **FLUX.1.1 [pro]** | Flow Matching Transformer | 12B | 质量与速度双提升 |
| 2024.11 | **FLUX.1 Tools** | 基于 FLUX 的编辑套件 | 12B | Fill、Canny、Depth、Redux |
| 2024.10 | **SD3.5** | MMDiT / MMDiT-X | Large / Turbo 8.1B；Medium 2.5B | 官方发布见 §3.6 |
| 2025.11 / 2026.03 | **FLUX.2 表征分析 / Self-Flow** | FLUX.2 表征比较研究；基于 FLUX 架构的多模态自监督流匹配 | 论文实验模型约 625M（另有 4B 定性样例） | Self-Flow 是训练方法研究，不等于 FLUX.2 产品结构或 FLUX 视频产品披露；详见 §3.7 |

---

## 3. 每代模型架构详解

### 3.1 Stable Diffusion 1.x (2022)

#### 3.1.1 整体架构：Latent Diffusion Model (LDM)

SD 1.x 的核心架构为 **Latent Diffusion Model**，将扩散过程从像素空间迁移到潜空间（Latent Space），大幅降低计算成本。整体由三个模块组成：

```
┌─────────────────────────────────────────────────────────────┐
│                    Stable Diffusion 1.x                      │
├─────────────────────────────────────────────────────────────┤
│  Text Prompt                                                │
│      │                                                      │
│      ▼                                                      │
│  ┌──────────────┐    Text Embedding (77, 768)              │
│  │ CLIP Text    │─────────────────────┐                      │
│  │ Encoder      │                     │                      │
│  │ (ViT-L/14)   │                     │                      │
│  └──────────────┘                     │                      │
│                                       ▼                      │
│  ┌──────────────────────────────────────────────────────┐   │
│  │                    U-Net (860M)                       │   │
│  │  ┌─────────┐    ┌─────────┐    ┌─────────┐         │   │
│  │  │ Down    │───▶│ Mid     │───▶│ Up      │         │   │
│  │  │ Blocks  │    │ Blocks  │    │ Blocks  │         │   │
│  │  │(ResNet+ │    │(ResNet+ │    │(ResNet+ │         │   │
│  │  │ SelfAttn│    │ SelfAttn│    │ SelfAttn│         │   │
│  │  │+CrossAttn│   │+CrossAttn│   │+CrossAttn│        │   │
│  │  └─────────┘    └─────────┘    └─────────┘         │   │
│  │       ▲                              │               │   │
│  │       └────── Latent (64, 64, 4) ────┘               │   │
│  └──────────────────────────────────────────────────────┘   │
│       ▲                              │                       │
│       │                              ▼                       │
│  ┌──────────────┐              ┌──────────────┐              │
│  │ VAE Encoder  │              │ VAE Decoder  │              │
│  │  (KL-f8)     │              │  (KL-f8)     │              │
│  │  512x512x3   │              │  512x512x3   │              │
│  └──────────────┘              └──────────────┘              │
│       ▲                              │                       │
│  Input Image                    Output Image                 │
└─────────────────────────────────────────────────────────────┘
```

#### 3.1.2 VAE：KL-f8 潜空间编码器

- **编码器**：将 512×512×3 的 RGB 图像压缩为 64×64×4 的潜变量（下采样因子 f=8）
- **解码器**：将潜变量还原为像素空间图像
- **损失函数**：KL 散度约束 + 感知损失（LPIPS）+ 像素级 MSE
- **关键设计**：潜空间通道数仅 4，相比像素空间 3 通道 RGB，信息密度更高

#### 3.1.3 U-Net：去噪核心网络

U-Net 是 SD 1.x 的去噪骨干网络，参数量约 **860M**（SDXL 论文表 1 的 SD1.4/1.5 口径），结构特点：

**下采样路径（Encoder）**：
- 4 个下采样阶段（64×64 → 32×32 → 16×16 → 8×8）
- 每个阶段包含 2 个 ResNet block
- 自注意力（Self-Attention）仅在 16×16 和 8×8 分辨率插入
- 交叉注意力（Cross-Attention）在每个 ResNet block 后插入，Q/K 来自文本 embedding，V 来自图像特征

**中间层（Bottleneck）**：
- 2 个 ResNet block + Self-Attention + Cross-Attention
- 最低分辨率 8×8，通道数 1280

**上采样路径（Decoder）**：
- 4 个上采样阶段，与下采样路径对称
- Skip Connection 将同层编码器特征直接连接到解码器

**条件注入机制**：
- **时间步编码**：通过正弦/余弦位置编码（Sinusoidal Embedding）将离散时间步 t 编码为连续向量
- **AdaGN（Adaptive Group Normalization）**：时间步 embedding 通过 MLP 生成缩放和平移参数，注入到 GroupNorm 中
- **Cross-Attention**：文本条件通过 Transformer-style 交叉注意力注入，Q 来自图像特征，K/V 来自文本 embedding

#### 3.1.4 文本编码器：CLIP ViT-L/14

- 使用 OpenAI 的 **CLIP ViT-L/14** 文本编码器
- 最大 token 长度：77
- 输出维度：768
- 文本 embedding 通过 Cross-Attention 注入 U-Net 的每一层

#### 3.1.5 训练数据与配置

- **数据集**：LAION-5B 子集（LAION-2B-en 等），约 23 亿图文对
- **分辨率**：512×512
- **优化器**：AdamW，学习率 1e-4
- **训练硬件**：256 张 A100，约 15 万 GPU 小时
- **许可证**：CreativeML Open RAIL-M（允许商用，有限制条款）

---

### 3.2 Stable Diffusion 2.x (2022)

#### 3.2.1 主要改进

SD 2.x 并非 SD 1.x 的增量更新，而是**完全重新训练**的模型，核心变化：

| 维度 | SD 1.x | SD 2.x |
|------|--------|--------|
| 文本编码器 | CLIP ViT-L/14 | **OpenCLIP ViT-H/14** |
| 文本维度 | 768 | **1024** |
| U-Net 参数量 | ~860M | ~865M |
| 原生分辨率 | 512×512 | **512×512 / 768×768** |
| 训练数据 | LAION-2B-en | LAION-5B 过滤子集 |
| NSFW 过滤 | 较弱 | **增强过滤** |

#### 3.2.2 OpenCLIP 替代 CLIP 的影响

更换文本编码器同时改变了输入词表、词元表示和交叉注意力接收的向量维度。SD 1.x 的 768 维条件与 SD 2.x 的 1024 维条件需要不同的键值投影。依赖特定嵌入空间的文本反演向量和针对这些投影训练的低秩适配器，因而需要匹配相应版本。图像结果还受训练数据分布和分辨率影响。要识别编码器本身对复杂提示的作用，需要在相同数据和训练预算下比较替换前后的模型。

#### 3.2.3 架构本质

SD 2.x 的 U-Net 结构、VAE、扩散框架与 SD 1.x **基本一致**，无本质架构创新。主要改进在于：
- 更大的文本编码器（ViT-H vs ViT-L）
- 更严格的训练数据过滤
- 更高分辨率版本（768 模型）

---

### 3.3 SDXL (2023)

SDXL 的扩容并非增加到“6 个下采样阶段”。[论文表 1 与 §2.1](https://arxiv.org/abs/2307.01952) 给出 **U-Net 2.6B** 参数（文本编码器另计 817M），channel multiplier 为 `[1,2,4]`，Transformer blocks 分布为 `[0,2,10]`；去掉旧 U-Net 最低的一个分辨率层，把更多 Transformer 计算放到较低分辨率特征上。

[官方 Base 配置](https://huggingface.co/stabilityai/stable-diffusion-xl-base-1.0/blob/main/unet/config.json) 的 `block_out_channels=[320,640,1280]`、三个 down blocks 与该解释相符。该配置不支持“3.5B U-Net、6 阶段、最大通道 2560、QK-Norm”的说法；3.5B级整体打包规模不能改称为 U-Net 参数量。3.5B 级的整体打包口径不能被改称为 U-Net 参数量。

两个文本编码器是 CLIP ViT-L 与 OpenCLIP ViT-bigG，将倒数第二层特征沿**通道维**拼接，得到 `(77,2048)` 而非 `(77+77,2048)`。此外还输入 pooled text embedding；原图尺寸、裁剪位置、目标尺寸作为 micro-conditioning。尺寸条件是在训练/生成接口中缓解分布不匹配的设计，不是人体重复等所有瑕疵的充分解法。[论文 §2.1–2.3、表 1]

Refiner 是可选的低噪声细化阶段。论文 §2.5 描述在 Base 潜空间输出上进行 SDEdit 式加噪/去噪，并专门训练低噪声区间；实现流水线的步数切分依推理方案而定。不能把后期去噪写为“高噪声阶段”，也不能不经兼容性检查就宣称可用于任意其他模型。

**实验与边界**：论文 §2.5、图 1 的四选一用户研究中，SDXL+refiner、SDXL base、SD1.5、SD2.1 分别获得 48.44%、36.93%、7.91%、6.71% 的偏好选择份额。这不是两两对战胜率。作者同时指出 FID / CLIP score 没有反映同样的改善（附录 F），因此不能用单一指标替代人评结论。§3 列出两模型显存/速度成本、文字生成与增大的推理开销等未解决问题。

SDXL Turbo 的 ADD 蒸馏见 [原论文](https://arxiv.org/abs/2311.17042)；其具体速度需附硬件、尺寸与步数。具体速度必须带硬件、尺寸与步数条件；没有这些条件的延迟数字不能作为该论文的性能结果。

### 3.4 Stable Diffusion 3 (2024)

#### 3.4.1 MMDiT 的图文联合建模

SD3 是 Stability AI 的里程碑式更新，**彻底抛弃 U-Net**，全面转向 Transformer 架构：

```
┌─────────────────────────────────────────────────────────────┐
│                 Stable Diffusion 3 (MMDiT)                   │
├─────────────────────────────────────────────────────────────┤
│                                                              │
│  Text Prompt ──▶ CLIP-L (768d)                               │
│              ──▶ CLIP-G (1280d)                              │
│              ──▶ T5-XXL (4096d)  ──▶ 文本 Token (77, 4096) │
│                      │                                       │
│                      ▼                                       │
│  ┌──────────────────────────────────────────────────────┐    │
│  │              MMDiT (Multimodal DiT)                  │    │
│  │                                                      │    │
│  │   文本流 (Text Tokens)        图像流 (Image Patches) │    │
│  │        │                              │              │    │
│  │        ▼                              ▼              │    │
│  │   ┌─────────┐                   ┌─────────┐          │    │
│  │   │ Text    │                   │ Image   │          │    │
│  │   │ Embed   │                   │ Embed   │          │    │
│  │   │ (4096)  │                   │ (patch) │          │    │
│  │   └────┬────┘                   └────┬────┘          │    │
│  │        │                              │              │    │
│  │        ▼                              ▼              │    │
│  │   ┌─────────────────────────────────────────┐        │    │
│  │   │      MMDiT Block × N (N≈24-48)         │        │    │
│  │   │  ┌─────────┐    ┌─────────┐            │        │    │
│  │   │  │ 文本    │◀──▶│ 图像    │            │        │    │
│  │   │  │ SelfAttn│    │ SelfAttn│            │        │    │
│  │   │  │ + FFN   │    │ + FFN   │            │        │    │
│  │   │  └────┬────┘    └────┬────┘            │        │    │
│  │   │       │              │                  │        │    │
│  │   │       └──────┬───────┘                  │        │    │
│  │   │              ▼                           │        │    │
│  │   │      Joint Attention (QKV 融合)          │        │    │
│  │   │      文本 Q/K/V + 图像 Q/K/V 交互       │        │    │
│  │   │              │                           │        │    │
│  │   │              ▼                           │        │    │
│  │   │      文本输出 ◀──▶ 图像输出             │        │    │
│  │   └─────────────────────────────────────────┘        │    │
│  │                                                      │    │
│  └──────────────────────────────────────────────────────┘    │
│                                                              │
│  图像输出 ──▶ VAE Decoder ──▶ 1024×1024 Image               │
│                                                              │
└─────────────────────────────────────────────────────────────┘
```

#### 3.4.2 MMDiT：Multimodal Diffusion Transformer

MMDiT 是 SD3 的核心创新，基于 DiT (Diffusion Transformer) 扩展为多模态版本：

**核心思想**：
- 文本 token 和图像 patch 分别通过独立的 embedding 层映射
- 进入共享的 Transformer block 序列
- 通过**联合注意力（Joint Attention）**实现文本-图像交互
- 两种模态的 Q/K/V 在注意力层融合计算

**MMDiT Block 结构**：

```
输入: 文本特征 x_t (seq_t, dim) + 图像特征 x_i (seq_i, dim)

1. 模态内 Self-Attention:
   - 文本流: x_t → LayerNorm → Self-Attention → Residual
   - 图像流: x_i → LayerNorm → Self-Attention → Residual

2. Joint Cross-Modal Attention:
   - 拼接 [x_t; x_i] → LayerNorm
   - 计算联合 QKV: Q = [Q_t; Q_i], K = [K_t; K_i], V = [V_t; V_i]
   - Attention(Q, K, V) = softmax(QK^T/√d) V
   - 分离输出: 文本部分 + 图像部分
   - 分别残差连接

3. FFN (Feed-Forward Network):
   - 文本流: x_t → LayerNorm → MLP → Residual
   - 图像流: x_i → LayerNorm → MLP → Residual

4. 时间步/条件注入:
   - AdaLN-Zero: 时间步 embedding 通过 MLP 生成 γ, β, α
   - γ, β 注入 LayerNorm; α 作为残差缩放
```

**与 DiT 的区别**：
- DiT (Peebles & Xie, 2023) 仅处理图像 patch，文本条件通过 AdaLN 注入
- MMDiT 同时处理文本 token 和图像 patch，通过注意力层深度交互
- 文本不再只是"外部条件"，而是与图像平等的"内部模态"

#### 3.4.3 三文本编码器

[SD3 原论文 v1 的文本条件附录](https://arxiv.org/html/2403.03206v1)将 CLIP ViT-L 与 OpenCLIP ViT-bigG 的逐位置特征按通道拼接。二者分别有 768 和 1280 个通道，合并后的表示补零至 4096 维，与 T5-XXL 编码器的输出宽度对齐。最后沿序列维连接两组表示。在论文的固定长度设置下，两段各 77 个位置，合计 154 个条件位置。另有池化后的 CLIP 表示参与全局条件调制。

这种组合保留了不同预训练任务形成的文本表示。CLIP 系列的训练目标偏向图文对应，T5 则从语言建模中获得上下文信息。将它们置于不同序列位置，使视觉位置可以按查询选择不同来源的条件。各编码器的实际贡献需要由消融确定，原论文图 7、图 9 给出了去掉 T5 的对照，第六节进一步讨论。

#### 3.4.4 Flow Matching 框架

整流流将干净的图像潜变量 $x$ 与高斯噪声 $\epsilon$ 按时间插值。沿用[原论文 v1](https://arxiv.org/html/2403.03206v1)中时间增大对应噪声增加的约定，可写为

$$
z_t=(1-t)x+t\epsilon,\qquad \frac{d z_t}{dt}=\epsilon-x.
$$

训练时给定 $z_t$、时间 $t$ 和条件 $c$，网络回归相应的速度。生成时从噪声端沿时间减小的方向积分。不同训练样本的路径在某一区域可能指向不同方向，平方误差训练得到的是给定状态下的条件平均速度。因此，样本对之间采用直线插值，学习到的整体速度场仍可能产生弯曲的生成轨迹。

时间采样分布决定模型在哪些噪声区间获得更多监督。论文比较了包含对数几率正态分布在内的多种方案。中间噪声区间保留一部分结构，也有较多内容需要推断。增加这一区间的样本会同时改变接近纯噪声和接近干净图像两端的训练份额。最终所需的采样步数取决于速度场拟合误差、轨迹的弯曲程度和所用求解器。

#### 3.4.5 论文规模与发布规格

[Stable Diffusion 3 Medium 官方发布页](https://stability.ai/news-updates/stable-diffusion-3-medium)对应 2B 模型。原论文的规模实验控制了部分训练条件，适合研究计算量与生成质量的关系。发布版本还包含各自的训练配置与编码器组合。

#### 3.4.6 VAE 改进

SD3 使用改进的 VAE：
- 16 通道潜空间（vs SD 1.x 的 4 通道）
- 更好的细节保留和重建质量
- 与 SD 1.x/SDXL 的 VAE **不兼容**

---

### 3.5 FLUX (2024, Black Forest Labs)

#### 3.5.1 双流与单流结构的研究背景

[Black Forest Labs 成立公告](https://bfl.ai/blog/24-08-01-bfl)介绍了 FLUX.1 系列。从架构上看，它与 SD3 共同关心文本与图像应在哪一层共享信息。分别保留模态参数可以适应两类输入不同的统计分布，使用共享层则允许后续变换在同一序列中处理不同模态。

#### 3.5.2 整体架构：双流与单流混合

FLUX.1 并非全程“无模态边界的单流 Transformer”。[BFL 发布说明](https://bfl.ai/blog/24-08-01-bfl) 明确描述为 multimodal 与 parallel diffusion Transformer blocks 的混合结构；[官方实现 `Flux.forward`](https://github.com/black-forest-labs/flux/blob/802fb4713906133fcbd0d8dc5351620ca4773036/src/flux/model.py#L99) 先循环 `double_blocks` 更新图像与文本，再拼接序列送入 `single_blocks`，最终截取图像部分输出。

```text
图像 / 文本各自投影
  → DoubleStreamBlock：保留各自表示并进行联合注意力
  → 拼接文本与图像序列
  → SingleStreamBlock
  → 截取图像部分 → 输出层 → 后续潜变量解码
```

#### 3.5.3 可直接核对的配置

[固定提交的 `util.py`](https://github.com/black-forest-labs/flux/blob/802fb4713906133fcbd0d8dc5351620ca4773036/src/flux/util.py) 中 `flux-dev` / `flux-schnell` 的配置为 `depth=19`、`depth_single_blocks=38`、hidden size 3072、24 heads；因此不能把它简写为“约 50 层、全单流”。配置是当前固定代码快照的证据，未等同于训练历史审计。

FLUX.1-dev [模型卡](https://huggingface.co/black-forest-labs/FLUX.1-dev) 标示 12B rectified-flow Transformer，使用 guidance distillation；schnell 是另一个少步分支。论文/模型卡未给出可复查训练数据总量时，不估计“数十亿图文对”作为事实。文本到图像质量还受到提示词、步数、guidance 与分辨率影响，不能仅由“统一序列更简洁”推导更好性能。

#### 3.5.4 三个版本

| 版本 | 参数量 | 开源 | 许可证 | 定位 | 典型步数 |
|------|--------|------|--------|------|----------|
| FLUX.1 [pro] | — | 否 | API 商用 | API 服务 | — |
| FLUX.1 [dev] | 12B | 开放权重 | FLUX.1 [dev] Non-Commercial License | guidance-distilled；模型商用另查授权 | 依配置 |
| FLUX.1 [schnell] | 12B | **是** | Apache 2.0 | 本地极速，1-4 步 | 1-4 |

- **[pro]**：仅通过 API/BFL 平台提供
- **[dev]**：可下载权重，但模型受 [FLUX.1 [dev] Non-Commercial License](https://huggingface.co/black-forest-labs/FLUX.1-dev/blob/main/LICENSE.md) 约束；模型使用授权与生成输出的条款分开，不得用 schnell 的 Apache 2.0 推广到 dev
- **[schnell]**：蒸馏版本，1-4 步即可生成可用图像，本地运行友好

#### 3.5.5 文本渲染能力

文字渲染需要连续完成三个任务。文本编码器保留要绘制的字符串，生成网络将相应信息绑定到指定区域，图像表示和解码器再把局部结构还原为笔画。单个环节的误差都可能导致缺字、错字或次序颠倒。较长的文本输入允许提示包含更多信息，也会增加模型从场景说明中分辨待绘文字的难度。

FLUX 的双流和单流结构提供了跨模态交换信息的路径。若要从这种结构解释文字质量，需要固定训练图文对、字体与语言覆盖、输出分辨率和采样设置，再比较不同融合结构。公开配置可用于确认条件输入和网络结构，训练集中含字图像的具体比例及其独立贡献仍缺少相应的受控证据。

#### 3.5.6 FLUX.1 Tools (2024.11)

BFL 发布基于 FLUX 的图像编辑工具套件：

| 工具 | 功能 | 技术要点 |
|------|------|----------|
| **FLUX Fill** | 图像修复/外扩 | Inpainting/Outpainting，保持风格一致 |
| **FLUX Canny** | Canny 边缘控制 | 结构保持的图像生成/编辑 |
| **FLUX Depth** | 深度图控制 | 3D 结构保持的生成 |
| **FLUX Redux** | 图像变体/重绘 | 保持内容，改变风格/构图 |

这些工具展示了 FLUX 架构的**可控性**和**扩展性**。

---

### 3.6 SD3.5 / 后续迭代 (2024)

#### 3.6.1 SD3.5 的发布

[官方公告](https://stability.ai/news-updates/introducing-stable-diffusion-3-5)在 2024 年 10 月发布 Large、Large Turbo 和 Medium。Large 为 8.1B，Turbo 以蒸馏缩短采样流程，Medium 则采用 2.5B 的 MMDiT-X。前者展示固定模型规模下减少网络调用次数的路线，后者主要改变一次前向所需的存储与计算。

#### 3.6.2 训练稳定性与生成多样性

SD3.5 引入查询和键的归一化。注意力打分取决于查询和键的内积，向量尺度过大时，归一化后的权重可能过早集中在少数位置。限制尺度可以影响优化稳定性。不同随机种子造成的风格差异则涉及条件描述是否充分，比较模型时应保留多个种子，并把平均偏好与失败样本的比例同时报告。

#### 3.7 Self-Flow (2026)：流匹配中的自监督表征学习

Chefer et al., [Self-Supervised Flow Matching for Scalable Multi-Modal Synthesis, arXiv:2603.06507v1](https://arxiv.org/abs/2603.06507)，2026-03-06，提出 **Dual-Timestep Scheduling + Self-Flow**。动机是外部表征对齐（如 REPA）在模型变大时可能出现反常缩放，而且迁移到视频、音频时可能不如 vanilla flow matching。它不是新的商业 FLUX 版本，而是 BFL 团队提出、以约 625M 参数 FLUX-2 风格 Transformer 为主实验骨干的训练方法。

**机制**：对 token 序列抽取两个噪声时间步，将随机比例 token 加噪到较高时间步、其余 token 保持在较低时间步；学生需从混合噪声输入预测流场，同时匹配 EMA teacher 在较干净输入下的中间表征。联合目标是标准 flow-matching 生成损失与余弦表征匹配损失之和。作者把这种信息不对称视为迫使模型利用较干净上下文推断较噪 token 的方式，以同一生成模型的内部表征替代冻结外部编码器。[论文 §3.1–3.4、式 4–7]

**作者实验与条件**：文本到图像实验使用 Stable Diffusion VAE、2,000 万图文对；视频实验使用 Wan 2.2 VAE、600 万视频；FLUX.2 骨干的单模态实验约 625M 参数，评测集来自相应训练集的 holdout。表 2（§4.1）同为 1M 步时，Self-Flow 的文本图像 FID 为 3.61，vanilla flow 为 4.08、REPA 为 3.92；作者称这一文本图像设置相对 REPA 约 2.8 倍收敛速度。表 3（600K 步）视频 FVD 为 47.81，vanilla flow 50.95，DINOv2 对照 49.59，使用 V-JEPA2 / Depth Anything 3 的对照更差。作者另报告 ImageNet 类条件设置中，4M 步 Self-Flow FID 5.70、REPA 5.89；这组 ImageNet 数字不能与前述 FLUX.2 骨干文本图像结果混为同一实验。多模态 §4.2 还在 RT-1 的 73.5K 轨迹上微调视频-动作模型，并于 SIMPLER 仿真中报告复杂多物体顺序任务的成功率优势。[表 1–4、图 6–8]

**消融与边界**：图 11 显示移除表征损失带来最大退化（ImageNet FID 超过 4 点），移除 mask 或让第二时间步只略微更干净也显著变差；附录 H 显示 student / teacher 层位选择过浅或过深会伤害效果。代价是每步额外一次 teacher 前向，噪声时间步分布也需按任务调参。论文中的跨模态结论限于特定数据、编码器、模型规模和 holdout 评测；没有独立复现，也尚不能推出该目标在生产级 FLUX 权重上带来相同增益。论文附录给出学生/教师层配置、掩码率与推理评测条件，方便复核。[§4.4–5、附录 A.3–A.5、H]

---

## 4. 架构演进对比

### 4.1 骨干网络演进

| 模型 | 骨干网络 | 参数量 | 核心设计 | 模态交互方式 |
|------|----------|--------|----------|--------------|
| SD 1.x | U-Net | 860M（SDXL 论文表 1） | ResNet + Self-Attn + Cross-Attn | Q 为图像特征，K/V 为文本特征 |
| SD 2.x | U-Net | 865M | 同 SD 1.x，更大 | 同 SD 1.x |
| SDXL | Base U-Net + 可选 Refiner | Base U-Net 2.6B | 三个尺度层级，双文本编码器 | Cross-Attention + Micro-Conditioning |
| SD3 Medium | MMDiT | 2B | 双流 Transformer，Joint Attention | Joint Self-Attention (文本+图像 QKV 融合) |
| FLUX.1 | rectified-flow Transformer | 12B | 双流 blocks 后接单流 blocks | 先保留模态表示，再拼接序列 |

### 4.2 条件注入机制演进

早期 U-Net 由图像位置发出查询，从固定文本表示中读取键和值。MMDiT 允许两类位置共同参与注意力，文本表示也随视觉上下文更新。FLUX.1 在双流阶段保留不同的投影和前馈参数，随后将联合序列送入单流模块。三者的比较可以沿两个维度展开，即注意力是否允许双向交换，以及投影和前馈参数何时共享。

### 4.3 文本表示的长度与宽度

SDXL 将两个 CLIP 编码器的输出沿通道拼接，增加每个位置的表示宽度。SD3 将对齐宽度后的 CLIP 与 T5 表示沿序列维拼接，增加可供注意力选择的位置。FLUX.1 则同时使用 T5 的序列表示与 CLIP 的池化表示。因此，比较编码器数量时还要看哪个信号保留了逐位置的信息，哪个信号用于整体调制。

### 4.4 生成目标与求解器

潜空间描述生成发生的位置，扩散噪声预测与流匹配描述网络的监督目标，求解器决定每一步如何更新状态。把三者分开后，就可以解释为什么 SD3 在改变训练目标的同时仍需一个图像自编码器，也可以解释为什么同属整流流模型的不同蒸馏版本有各自的步数和引导设置。

### 4.5 潜变量的空间与通道容量

SD 1.x 和 SDXL 采用四通道潜变量，SD3 与 FLUX.1 使用十六通道。空间分辨率固定时，增加通道使每个位置能携带更多局部信息，同时提高中间张量的存储和读写成本。跨自编码器比较应先观察同一图像经过编码与解码后的差异，再研究生成过程是否充分利用了这些容量。

---

## 5. 开源生态与工具链

### 5.1 推理框架

| 工具 | 支持模型 | 特点 | 社区活跃度 |
|------|----------|------|------------|
| **ComfyUI** | SD 1.x/2.x, SDXL, SD3, FLUX | 节点式工作流，最灵活 | 极高 |
| **Stable Diffusion WebUI (A1111)** | SD 1.x/2.x, SDXL, SD3, FLUX | 插件丰富，易用 | 高 |
| **Forge** | SD 1.x/2.x, SDXL | A1111 分支，性能优化 | 中 |
| **Fooocus** | SDXL, FLUX | 极简界面，一键生成 | 中 |
| **InvokeAI** | SD 1.x/2.x, SDXL, SD3, FLUX | 专业创作工具 | 中 |
| **Diffusers (Hugging Face)** | 全系列 | Python 库，开发友好 | 高 |

### 5.2 微调与适配技术

| 技术 | 原理 | 适用模型 | 参数量 | 效果 |
|------|------|----------|--------|------|
| **LoRA** | 低秩适配，冻结主模型，训练低秩矩阵 | SD 1.x/2.x, SDXL, SD3, FLUX | 4-100M | 风格/角色/概念定制 |
| **DreamBooth** | 稀有 token + 类别先验保持 | SD 1.x/2.x, SDXL | 全参数或 LoRA | 新主体学习 |
| **Textual Inversion** | 优化新 token 的 embedding | SD 1.x/2.x, SDXL | ~10K | 新概念嵌入 |
| **ControlNet** | 可训练副本 + 零卷积，条件控制 | SD 1.x/2.x, SDXL, SD3, FLUX | ~400M | 姿态/深度/边缘控制 |
| **IP-Adapter** | 解耦的图像特征交叉注意力 | SD 1.x/2.x, SDXL, SD3, FLUX | ~100M | 图像风格/内容参考 |
| **T2I-Adapter** | 轻量级适配器，空间条件控制 | SD 1.x/2.x, SDXL | ~70M | 草图/语义分割控制 |
| **InstantID** | 基于 IP-Adapter 的人脸保持 | SDXL | ~100M | 单图人脸身份保持 |

### 5.3 适配器之间的兼容条件

低秩适配器依赖被修改层的矩阵形状和基座表示，空间条件分支还依赖特征图的分辨率与注入位置。由 U-Net 迁移到 Transformer 后，原有的多尺度特征层不再一一对应。即使接口允许加载形状相近的参数，也要检查同一控制信号是否仍作用于预期区域。评估适配能力时，同时观察目标结构的保留和非目标区域的变化，比单独比较基础模型的审美分更有解释力。

## 6. 提示遵循与文字渲染的评测

### 6.1 从编码器消融识别作用范围

[SD3 论文 v1，图 7 与图 9](https://arxiv.org/html/2403.03206v1)比较了完整模型与推理时移除 T5 的变体。作者报告，在相应的人类成对偏好评价中，去掉 T5 的版本在审美质量、提示遵循与文字生成上的胜率分别为 50%、46% 和 38%。同一项修改对文字任务的影响比对整体审美更明显。较长的拼写内容和细节密集的描述尤其依赖条件信息。

这一对照固定了其余已训练组件，说明该模型在推理时如何依赖 T5。若从头训练一个双编码器模型，剩余模块可能重新分配表示能力。要回答训练阶段是否需要第三个编码器，需将训练成本和推理内存同时纳入比较。FLUX 与 SD3 的数据、训练目标细节和网络结构也有差异，SD3 的消融只提供研究 FLUX 的假设。

### 6.2 将文字错误定位到生成阶段

以一张有两块店招的街景为例。若招牌文字都正确却交换了位置，主要疑点是对象与文字之间的绑定。若文字位置正确但相邻笔画粘连，可以用相同尺寸的真实文字图进行编解码重建，判断细节是否在潜空间压缩时已经丢失。若错误主要集中于某类语言或字体，训练样本覆盖与转写标注质量也值得检查。这个例子说明位置、转写和重建各自需要怎样的对照。

跨系统比较宜固定提示、语言、字符长度、分辨率和候选数量，分别记录准确转写比例、字符错误率、位置符合度和视觉偏好。自动 OCR 还可能误读艺术字体，需要用人工抽查区分评价器误差和生成错误。对于内部架构披露有限的系统，观察到的结果可以描述完整产品对同一提示的响应，结构层面的解释则需要额外资料。

## 7. 挑战与未来方向

长文本和密集布局使条件表示与空间分配相互制约。一个值得研究的问题是，当待绘制文字增加时，性能退化主要来自文本位置被截断、图文交互中的对象混淆，还是局部像素不足。保持字符数和输出面积相同，改变文本在提示中的位置、目标区域数量及字号，可以分别观察这些因素的影响。

另一个问题是少步蒸馏对局部细节的影响。蒸馏模型可能在少量更新中较早确定全局构图，留给字符细节修正的机会随之改变。研究需要同时测量相同推理预算下的质量与不同步数下的错误类型，并将基础模型和蒸馏模型的差异与普通求解器减少步数的影响分开。

## 8. 参考链接

证据主要来自 SDXL 原文、固定版本 FLUX.1 源码、SD3/SD3.5 官方材料与 Self-Flow 论文；报告中架构结论以对应版本的原文和源码为界。性能图均按作者报告结果引用，未独立运行权重推理或复现实验。

官方材料包括[BFL 成立公告](https://bfl.ai/blog/24-08-01-bfl)、[FLUX.1-dev 许可证](https://huggingface.co/black-forest-labs/FLUX.1-dev/blob/main/LICENSE.md)、[SD3 Medium 发布](https://stability.ai/news-updates/stable-diffusion-3-medium)、[SD3.5 发布](https://stability.ai/news-updates/introducing-stable-diffusion-3-5)、[SD3.5 代码发布记录](https://github.com/Stability-AI/sd3.5)、[FLUX Tools 公告](https://bfl.ai/blog/24-11-21-tools)、[BFL Self-Flow 研究页](https://bfl.ai/research/self-flow)。


### 8.1 论文与技术报告

| 模型 | 论文/报告 | 链接 |
|------|-----------|------|
| LDM (SD 基础) | *High-Resolution Image Synthesis with Latent Diffusion Models* (CVPR 2022) | https://arxiv.org/abs/2112.10752 |
| SD 2.x | Stability AI Blog | https://stability.ai/blog/stable-diffusion-v2-release |
| SDXL | *SDXL: Improving Latent Diffusion Models for High-Resolution Image Synthesis* | https://arxiv.org/abs/2307.01952 |
| SDXL Turbo | *Adversarial Diffusion Distillation* | https://arxiv.org/abs/2311.17042 |
| DiT | *Scalable Diffusion Models with Transformers* (ICCV 2023) | https://arxiv.org/abs/2212.09748 |
| SD3 | *Scaling Rectified Flow Transformers for High-Resolution Image Synthesis* | https://arxiv.org/abs/2403.03206 |
| Flow Matching | *Flow Matching for Generative Modeling* (ICLR 2023) | https://arxiv.org/abs/2210.02747 |
| Rectified Flow | *Flow Straight and Fast: Learning to Generate and Transfer Data with Rectified Flow* | https://arxiv.org/abs/2209.03003 |
| FLUX | Black Forest Labs Blog | https://blackforestlabs.ai/ |
| FLUX.1 [dev] | Hugging Face Model Card | https://huggingface.co/black-forest-labs/FLUX.1-dev |
| FLUX.1 [schnell] | Hugging Face Model Card | https://huggingface.co/black-forest-labs/FLUX.1-schnell |
| FLUX.1 Tools | BFL Tools Announcement | https://blackforestlabs.ai/flux-1-tools/ |
| Self-Flow | *Self-Supervised Flow Matching for Scalable Multi-Modal Synthesis*, arXiv:2603.06507v1 (2026-03-06) | https://arxiv.org/abs/2603.06507 |
| T5 | *Exploring the Limits of Transfer Learning with a Unified Text-to-Text Transformer* | https://arxiv.org/abs/1910.10683 |
| CLIP | *Learning Transferable Visual Models From Natural Language Supervision* | https://arxiv.org/abs/2103.00020 |
| LoRA | *LoRA: Low-Rank Adaptation of Large Language Models* (ICLR 2022) | https://arxiv.org/abs/2106.09685 |
| ControlNet | *Adding Conditional Control to Text-to-Image Diffusion Models* (ICCV 2023) | https://arxiv.org/abs/2302.05543 |
| IP-Adapter | *IP-Adapter: Text Compatible Image Prompt Adapter for Text-to-Image Diffusion Models* | https://arxiv.org/abs/2308.06721 |

### 8.2 官方资源

| 资源 | 链接 |
|------|------|
| Stability AI 官网 | https://stability.ai/ |
| Stability AI GitHub | https://github.com/Stability-AI |
| Black Forest Labs 官网 | https://blackforestlabs.ai/ |
| BFL GitHub | https://github.com/black-forest-labs |
| Hugging Face - Stability AI | https://huggingface.co/stabilityai |
| Hugging Face - BFL | https://huggingface.co/black-forest-labs |
| ComfyUI | https://github.com/comfyanonymous/ComfyUI |
| Stable Diffusion WebUI | https://github.com/AUTOMATIC1111/stable-diffusion-webui |
| Diffusers | https://github.com/huggingface/diffusers |
| Civitai (社区模型) | https://civitai.com/ |

### 8.3 技术博客与解读

| 文章 | 链接 |
|------|------|
| Lilian Weng - Diffusion Models | https://lilianweng.github.io/posts/2021-07-11-diffusion-models/ |
| Papers with Code - Diffusion | https://paperswithcode.com/task/image-generation |
| AssemblyAI - Stable Diffusion 3 | https://www.assemblyai.com/blog/stable-diffusion-3/ |
| Replicate - FLUX Guide | https://replicate.com/blog/flux-state-of-the-art-image-generation |
| Reddit r/StableDiffusion | https://www.reddit.com/r/StableDiffusion/ |

---

## 附录：术语表

| 术语 | 英文 | 解释 |
|------|------|------|
| LDM | Latent Diffusion Model | 潜空间扩散模型，将扩散过程在压缩潜空间执行 |
| VAE | Variational Autoencoder | 变分自编码器，用于图像压缩和重建 |
| U-Net | U-Shaped Network | 编码器-解码器结构，带跳跃连接，用于去噪 |
| DiT | Diffusion Transformer | 基于 Transformer 的扩散模型骨干 |
| MMDiT | Multimodal Diffusion Transformer | 多模态扩散 Transformer，SD3 核心架构 |
| Flow Matching | Flow Matching | 通过回归向量场学习概率流的生成框架 |
| AdaGN | Adaptive Group Normalization | 自适应组归一化，条件注入机制 |
| AdaLN | Adaptive Layer Normalization | 自适应层归一化，Transformer 中的条件注入 |
| Cross-Attention | Cross-Attention | 交叉注意力，Q 来自一个模态，K/V 来自另一个模态 |
| Self-Attention | Self-Attention | 自注意力，Q/K/V 来自同一序列 |
| CFG | Classifier-Free Guidance | 无分类器引导，通过条件/无条件预测差值控制生成 |
| LoRA | Low-Rank Adaptation | 低秩适配，高效微调大模型的方法 |
| ControlNet | ControlNet | 通过可训练副本实现条件控制的插件架构 |
| IP-Adapter | Image Prompt Adapter | 图像提示适配器，通过解耦注意力实现图像条件 |
| ODE | Ordinary Differential Equation | 常微分方程，Flow Matching 中的采样过程 |
| NSFW | Not Safe For Work | 不适宜工作场所的内容，通常指成人内容 |
