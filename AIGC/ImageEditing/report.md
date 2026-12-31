---
display_name: 图像编辑与修复
date: 2026-12-31
---

# 图像编辑与修复：让目标变化与原图保留同时成立

> 图像编辑是一个受约束的生成问题：模型既要改变用户指定的内容，也要保留与指令无关的区域和属性。关键问题包括编辑任务形式、控制信号、源图保真、评测证据与开放边界；U-Net、DiT 或 MLLM 是可选的实现骨干，不代表编辑能力已统一。

跨媒介学习路线见 [AIGC 学习地图](../../docs/aigc-learning-path.md)；本篇重点解释图像编辑中“改动目标”和“输入保留”的权衡，不替代一般图像生成综述。

---

## 目录

1. [概述](#1-概述)
2. [发展时间线](#2-发展时间线)
3. [GAN 时代 (2016–2021)](#3-gan-时代-20162021)
4. [扩散模型早期编辑 (2021–2022)](#4-扩散模型早期编辑-20212022)
5. [指令驱动编辑 (2023)](#5-指令驱动编辑-2023)
6. [MLLM 增强编辑 (2024)](#6-mllm-增强编辑-2024)
7. [DiT 与统一多模态模型中的编辑 (2024–2025)](#7-dit-与统一多模态模型中的编辑20242025)
8. [方法论分类与对比](#8-方法论比较把训练方式和编辑接口分开)
9. [奖励优化与多步编辑](#9-奖励优化与多步编辑生成器评分不等于编辑目标)
10. [编辑机制综合](#10-研究主线编辑机制如何安排改动与保留)
11. [编辑评测](#11-评测编辑成功与源图保留分开报告)
12. [应用场景](#12-应用场景)
13. [挑战与开放问题](#13-挑战与开放问题)
14. [参考链接](#14-参考链接)

---

## 1. 概述

图像编辑要同时回答两个问题：**目标变化有没有发生**，以及**无关内容有没有保留**。如果背景被改成雪景，目标变化是天气/地面/光照按指令改变；若没有要求改变人物身份和服装，它们就属于需要保留的内容。只比较输出图像与源图，可能奖励“什么也没改”的失败结果；只比较编辑文本与生成图，又可能奖励“目标改对了但整张图都被重画”的结果。因此，编辑成功和源图保真必须分开观察。

| 评价轴 | 判断的问题 | 可用信号 | 常见误判 |
|---|---|---|---|
| 编辑成功 | 指令要求的对象、属性、动作或场景是否真的变化？ | 目标区域语义对齐、编辑前后差异、人工/多模态评审 | 整图 CLIP 相似度高，不代表细节编辑成功 |
| 编辑定位 | 变化是否出现在该改变的对象/区域？ | 显式 mask、物体/区域定位、region-aware judge | 文本相关度高，但改错对象或范围太大 |
| 非目标保真 | 未要求变化的区域和身份属性是否保持？ | mask 外像素/特征差异、区域/身份一致性 | 全图特征相似度可能被大面积背景主导 |
| 编辑自然度 | 边界、光照、纹理及整体结构是否协调？ | 局部/全局画质指标和人评 | 真实但不遵循指令，或符合指令但有拼接伪影 |

图像编辑的演进可以从源图在生成过程中的作用来理解。配对图像翻译让模型学习两类图像之间的转换，SDEdit 把编辑草图当作去噪起点，DiffEdit 则利用语义变化定位修改区域。Prompt-to-Prompt 与 MasaCtrl 进一步把布局和外观的保留分开处理。指令编辑模型将这些选择的一部分交给训练数据，让同一模型根据用户请求决定变化的内容和范围。

保留哪些信息还取决于编辑的物理后果。把晴天变成雪天，人物身份应当保持，衣服上的反光却可能需要变化。若把人物区域的像素全部冻结，边缘和光照就可能与周围环境不协调。因而评测需要区分应当保持的属性、必须变化的目标和允许随目标联动的区域。

```mermaid
flowchart LR
    I[源图像] --> M[编辑机制]
    T[自然语言指令] --> M
    R[可选 mask / 参考图] --> M
    M --> O[编辑后图像]
    O --> A[目标变化是否发生?]
    O --> P[非目标内容是否保留?]
    O --> N[边界与整体是否自然?]
```

图中三条评估路径对应不同的失效情形。目标语义正确而环境光照失配，主要是合成协调性问题。衣服颜色正确却改错人物，则需要回查指令所指对象的定位。

---

## 2. 发展时间线

| 时间 | 代表工作 | 主要约束 | 机制路线 | 阅读重点 |
|---|---|---|---|---|
| 2016–2021 | Neural Style Transfer、pix2pix/CycleGAN | 指定外观或输入—输出域映射 | 特征优化、配对/非配对 GAN | 专用任务效果好；编辑范围由网络任务预先限定 |
| 2021 | SDEdit | 粗略 guide 如何变成逼真图像 | 对输入加噪到 $t_0$ 后按扩散先验去噪 | $t_0$ 控制真实性与 guide 忠实度的取舍 |
| 2022 | DiffEdit、Prompt-to-Prompt | 目标区域不明确、改词会让整图重采样 | 噪声预测差异生成 mask；共享 cross-attention 保持布局 | 自动定位和重用注意力并不等于保证局部编辑 |
| 2023 | InstructPix2Pix、MagicBrush | 自然语言指令及真实编辑数据稀缺 | 合成 instruction pair、人工标注基准 | 数据噪声/benchmark 偏差影响结果和保真评估 |
| 2023 | MasaCtrl、MGIE | 复杂非刚性变化、指令含混 | 源图 attention 交互；MLLM 生成更具表达力的指导 | 需要分别看内容变化和源图结构保留 |
| 2024 | BrushNet | mask 区域细节与目标外保留 | 双分支 mask 特征注入 | mask 提供边界，但不冻结最终输出的 mask 外像素 |
| 2025 | Qwen-Image-Edit、Step1X-Edit | 复杂指令、语义与外观控制 | 多模态理解条件 + 图像 diffusion decoder | 作者结果须限定到模型版本和 benchmark |
| 2025 | BAGEL、OmniGen2 | 多模态输入、复杂真实指令、多任务复用 | 统一预训练或理解器 + 生成 decoder | 编辑能力是统一模型的任务能力，不等于 edit-specific preservation 已解决 |
| 2023–2025 | EditVal、GEdit-Bench、BPM | 单一相似度分数不能同时衡量编辑与保留 | 分任务/区域的自动指标、人评校准 | benchmark 的标注器、judge 与目标图来源也有边界 |

---

## 3. GAN 时代 (2016–2021)

### 3.1 Neural Style Transfer (2016)

Gatys 等的神经风格迁移将图像内容与风格分别表示为预训练网络中的空间特征和通道相关性。

- **内容表示**：使用预训练 VGG 网络的高层特征图（如 `conv4_2`）捕获图像语义内容。
- **风格表示**：使用 Gram Matrix 统计多层特征图的通道间相关性，捕获纹理风格。
- **优化过程**：随机初始化目标图像，通过梯度下降最小化内容损失与风格损失的加权和。

Gram 矩阵把不同位置的通道响应汇总起来，纹理统计因此可以迁移到新布局。代价是丢失了纹理原本属于哪个对象的位置信息。若只希望给画面中的一件衣服换材质，还需要额外的区域约束。

### 3.2 pix2pix / CycleGAN (2017)

Isola et al. 提出的 pix2pix 将有监督图像翻译框架化：

```
输入图像 x → [U-Net Encoder] → Bottleneck → [U-Net Decoder] → 输出图像 y
                          ↓
                    Skip Connections
                          ↓
                    保留高频细节
```

pix2pix 需要配对训练样本。逐像素的 L1 损失鼓励输出贴近对应目标，条件判别器进一步评价生成内容在给定输入下是否自然。跳跃连接允许解码器利用浅层的边界和位置细节，对轮廓与目标结构对应的任务尤其有用。

CycleGAN 面对的是另一种数据条件。若只有两组未配对的夏季和冬季照片，模型无法直接计算某张夏景转换后的逐像素误差。它学习两个方向的转换，要求图像往返变换后尽量接近输入，借此限制主体内容的丢失。不过，多种不同的映射都可能满足往返一致性，单靠这一约束仍难决定哪种变化符合某一位用户的具体要求。

### 3.3 从固定域转换到可变编辑目标

上述训练方式把转换方向写进训练集，例如从夏季转向冬季。开放式编辑还需要在推理时指定目标，让同一张源图既能被改成冬景，又能只替换其中的一件物品。预训练扩散模型提供了可复用的图像先验，研究问题由此转向如何让该先验在修改目标时仍保留输入中的特定信息。

---

## 4. 扩散模型早期编辑 (2021–2022)

### 4.1 SDEdit 的噪声强度与源图保留

[SDEdit（§§3.2–3.4）](https://arxiv.org/html/2108.01073) 从用户修改过的草图、拼贴或粗略输入出发，加噪到指定时刻 $t_0$，再借助预训练的分数模型求解反向随机微分方程。输入通过去噪的初始状态提供约束，因而即使生成器没有针对该编辑任务训练，也有机会修复草图的笔触和拼贴边缘。

噪声较小时，草图里的布局和颜色都容易保留，不自然的边界也可能残留。提高噪声强度可以给生成先验更多重构空间，但需要保留的纹理也会一并损失。若只修改猫的毛色，同时保留眼睛、轮廓与背景，全图共享一个噪声强度就难以兼顾各区域的需求。

### 4.2 DiffEdit 从语义变化估计区域

[DiffEdit（§3、图 2）](https://arxiv.org/html/2210.11427) 对同一张带噪输入分别施加源描述和目标描述，比较模型在各空间位置预测的噪声。例如，把马改成斑马时，动物躯干的纹理预期变化较大，远处草地的预测则可能接近。作者在默认设置下对 10 次加噪得到的差异进行平均，再归一化并以 0.5 为阈值获得二值掩码。多次采样用于减轻单次噪声引起的偶然偏差。

随后，模型利用 DDIM 编码得到源图轨迹。在目标描述引导的去噪过程中，掩码外沿用源图对应时刻的表示。这个方法把“在哪里改”与“改成什么”分成两步。若目标物体的轮廓明显大于源对象，过窄的掩码会阻止新结构向外扩展。边界略宽能给衔接留出空间，也增加了背景被改变的机会。

### 4.3 Prompt-to-Prompt 如何保留布局

[Prompt-to-Prompt（v1，§3、图 6–7）](https://arxiv.org/html/2208.01626v1) 从相同的随机噪声启动源提示与目标提示两条去噪路径。在指定时间步，把源路径中对应词元的交叉注意力图注入目标路径，使目标词的内容可以作用在源对象原有的位置。替换名词时，源图提供“在哪里”的权重，目标词提供“是什么”的语义。追加修饰语时，可以只保留两条提示共有部分的注意力，让新增词元使用自己的响应。重加权操作还可以调节某个属性的影响。

这种方法最适合已有生成轨迹可供复用的情形。延长注入时间通常有利于稳定布局，但当编辑目标要求改变轮廓或姿态时，原有空间分配可能妨碍变化。真实照片还需取得能重建源图的起始状态，重建误差本身就会影响之后的保真度。

### 4.4 MasaCtrl 如何在动作变化时保留外观

[MasaCtrl（ICCV 2023，§3）](https://arxiv.org/pdf/2304.08465) 将复用对象从词元的空间分配转向图像特征。目标路径中的查询与源路径的键和值计算注意力，目标位置因而能从源图不同位置读取纹理。当人物由站立改为坐姿时，衣袖的位置发生了改变，外观却应尽量延续。目标查询可以在新的布局下寻找合适的衣袖特征。

源图中相似的局部纹理也可能导致背景与前景相互混淆。作者引入掩码引导的互注意力来限制对应范围。对于真实图像，论文使用 DDIM 反演取得源路径所需的噪声表示。整个过程复用预训练模型权重，推理阶段仍需要计算源图特征与目标图之间的对应。

## 5. 指令驱动编辑 (2023)

### 5.1 InstructPix2Pix (CVPR 2023, Brooks et al.)

InstructPix2Pix 将用户输入从一对编辑前后的描述改为直接表达变化的指令。训练数据需要同时说明原图内容、请求的操作和期望结果，模型才能学到同一句指令作用在不同源图上应产生哪些变化。

#### 5.1.1 数据构建

```
GPT-3 生成编辑指令（如 "make it snowy"）
           ↓
Prompt-to-Prompt 生成编辑前后图像对 (x, x')
           ↓
过滤低质量样本 → 合成数据集 ~500K 对
```

#### 5.1.2 模型架构

基于 Stable Diffusion U-Net 微调，条件注入方式：

```
输入条件:
  - 源图像 latent z_0（通过 VAE 编码）
  - 文本指令 embedding（通过 CLIP 编码）

条件注入:
  - 图像条件: 与噪声 latent 在通道维度拼接（channel-wise concatenation）
  - 文本条件: 通过 Cross-Attention 注入 U-Net 各层

U-Net 结构:
  Input: [z_t; z_0]  (噪声 + 源图像 latent 拼接)
    ↓
  Down Blocks + Cross-Attention(文本) + Time Embedding
    ↓
  Mid Block
    ↓
  Up Blocks + Cross-Attention(文本) + Skip Connections
    ↓
  Output: 预测噪声 ε_θ(z_t, t, text, z_0)
```

#### 5.1.3 训练与推理

- **训练目标**：标准扩散噪声预测损失，条件包含源图像 latent 与文本指令；训练数据由 GPT-3 生成“输入图说明—编辑指令—目标图说明”，再由 Stable Diffusion / Prompt-to-Prompt 构造前后图像对并筛选。
[原文 v2，§3.2.1、图 4](https://arxiv.org/html/2211.09800v2) 用两项无分类器引导调节源图与指令的影响。记同一步中无条件预测为 $\epsilon_0$，只输入源图时为 $\epsilon_I$，同时输入源图与文本时为 $\epsilon_{I,T}$，引导后的预测为

$$
\tilde\epsilon=\epsilon_0+s_I(\epsilon_I-\epsilon_0)+s_T(\epsilon_{I,T}-\epsilon_I).
$$

第一项差分衡量加入源图带来的变化，第二项差分衡量在源图已知时加入指令带来的额外变化。这解释了为什么文本项需要减去仅含图像的预测。若两项都减无条件预测，源图已经贡献的方向会在联合预测中再次进入结果。作者在图 4 中观察到，增大 $s_I$ 倾向于保持源图结构，增大 $s_T$ 倾向于加强编辑。两种方向仍可能重叠，沿某个方向提高权重也可能改变另一项效果。

#### 5.1.4 局限

- **局部编辑定位**：无显式 mask 时，模型需从自然语言推断该改哪里；改变一项全局语义可能波及编辑区域外的对象或布局。
- **数据质量**：合成数据存在 domain gap，复杂指令遵循能力不足。
- **结构保持**：大幅编辑时源图结构难以保持。

### 5.2 MagicBrush (2023)

[MagicBrush（v2，§3）](https://arxiv.org/html/2306.10012v2) 从 COCO 图像开始，由标注者设计指令、指定区域并借助 DALL·E 2 生成和选择结果，共收集超过一万轮编辑。与 InstructPix2Pix 依靠合成描述配对相比，人工参与让标注者能够在上一轮结果的基础上继续提出要求。这样的数据可以观察多轮误差累积，但目标图仍受标注工具能够生成和保留哪些细节的影响。

## 6. MLLM 增强编辑 (2024)

### 6.1 MGIE (2024)

[MGIE（v2，§3）](https://arxiv.org/html/2309.17102v2) 将多模态大语言模型对源图的理解转化为两种条件。其一是简洁、具体的文字指令，将“修好这张照片”细化为与图像内容相关的操作。其二是由内部表示产生的视觉潜变量引导，供扩散编辑器使用。两者可以互补，但也会传播语义判断的偏差。若系统把刻意保留的暗调理解为曝光不足，即使图像解码器准确执行了提亮，结果也可能违背原意。

### 6.2 复杂指令理解与训练数据

[SmartEdit](https://arxiv.org/abs/2312.06739) 通过双向交互模块交换输入图像与多模态语言模型的输出信息，研究需要结合上下文判断目标的复杂编辑。UltraEdit 和 HQ-Edit 等数据工作则从编辑样本的覆盖和构造入手。二者作用在不同环节，前者改变表示如何融合，后者影响模型在训练中见到哪些变化。

[SEED-Data-Edit](https://arxiv.org/abs/2405.04007) 将自动合成的前后图像对、真实场景请求和人工标注的多轮编辑结合起来。自动合成有利于覆盖大量操作，真实请求暴露了用户省略主语、依赖上下文等表达问题，多轮样本则需要维护前几步已达成的目标。比较数据策略时，关键在于各类样本是否改善了对应的失效情形。

### 6.3 Emu Edit 的任务条件

[Emu Edit](https://arxiv.org/abs/2311.10089) 将区域编辑、自由形式编辑与视觉识别任务统一表述为生成任务，并通过可学习的任务嵌入引导模型选择操作类型。识别任务可以提供对象和边界的监督，任务嵌入帮助模型区分“标出某个对象”与“修改该对象”等具有相同指代、不同输出要求的操作。

### 6.4 BrushNet 的区域修复

[BrushNet（§4、图 3）](https://arxiv.org/html/2403.06976) 在输入端保留了显式区域约束。附加分支将当前带噪潜变量、遮挡后图像的 VAE 表示和下采样掩码按通道拼接，再把多尺度特征注入预训练去噪网络。掩码提供需要修复的位置，未遮挡图像提供边缘、材质与光照的上下文，带噪潜变量则让分支能够结合当前生成进度调整特征。

若遮挡范围只包含被移除的物体，原有投影仍会留在地面。扩大区域可以一并修复阴影，却需要模型重新推测更多背景。显式掩码把定位决策交给用户或上游工具，最终边界质量仍依赖掩码选择、特征融合与解码。

### 6.5 FLUX.1-Fill (2024)

Black Forest Labs 的 FLUX.1 Fill 支持通过掩码指定局部修复或扩展画布范围。这里将其作为应用接口示例，具体的特征注入方式以有公开方法说明的 BrushNet 为讨论对象。

---

## 7. DiT 与统一多模态模型中的编辑（2024–2025）

### 7.1 骨干变化与编辑目标是两条不同的轴

由 U-Net 转向 DiT 改变了特征交互的基本单位。前者可以通过多尺度特征图保留局部细节，后者可以让图像块与文本词元在同一序列中建立联系。实际编辑仍取决于模型能否区分源图中用于识别对象的语义和需要精确保留的外观。前者允许一定的姿态变化，后者可能要求恢复细小图案或文字笔画。下列系统将这些信息分配给不同的编码与生成路径。

### 7.2 已公开模型路线：用模型结构解释条件分工

**Step1X-Edit** 将输入图像与自然语言编辑指令交给多模态理解组件，得到编辑语义 latent，再由扩散图像 decoder 合成目标图。其研究贡献还包括数据构造/筛选 pipeline 与 GEdit-Bench：这个 benchmark 以真实用户编辑请求为主，并分别报告编辑内容、感知质量及整体分数；作者报告的基线比较只适用于该版 benchmark、有效响应子集和所用 GPT-4.1/Qwen2.5-VL judge，不是独立人评的普遍排名。[原文 §3、§4.1–4.2；Step1X-Edit arXiv v1](https://arxiv.org/html/2504.17761v1)

**BAGEL** 不是专门训练的图像编辑 DiT。论文提出 unified multimodal pretraining，采用理解与生成专家分工的 Mixture-of-Transformers，共享多模态 self-attention；文本走自回归 next-token prediction，视觉 token 的生成采用 rectified flow。图像编辑是其统一预训练后的一个能力，论文在 GEdit-Bench 上评测编辑能力并讨论跨模态数据对其表现的作用。这个例子说明“统一模型能执行编辑任务”，但不能据此说图像编辑的控制/保真机制已收敛成一种架构。[原文 §2、§3、§7.3；BAGEL arXiv v3](https://arxiv.org/html/2505.14683v3)

**OmniGen2** 将多模态 LLM 的图像理解与 diffusion transformer decoder 分开设计，并把 MLLM 的条件 hidden states交给图像生成分支。作者明确将 source/target image 的局部坐标和 sequence/modality 标识纳入位置编码，鼓励对应位置保持一致；编辑数据还利用同场景视频帧对构造局部变化样本。它是一个具体的多模态 DiT 系统，不是“Joint Attention 天生解决保真”的证据；论文 limitations 仍需结合其数据生成协议与 benchmark 读。[原文 §2、§3.2–3.3、§4–6；OmniGen2 arXiv v1](https://arxiv.org/html/2506.18871v1)

**Qwen-Image-Edit** 是 2025 年发布的 Qwen-Image 编辑版本，不应放在 2024 时间线上。官方技术报告描述了一种语义/外观双路条件：输入图像同时进入 Qwen2.5-VL 以提供语义理解，并经 VAE encoder 保留视觉外观，再与 MMDiT 图像生成路径联合训练。作者加入 image-to-image reconstruction 等任务以对齐视觉语言条件与生成 latent。这个设计把“改什么”和“保留源图细节”交给不同条件路径，但效果仍受训练数据、编辑类型和评测协议制约。[原文 §2.1–2.4、§4；Qwen-Image Technical Report arXiv (2025)](https://arxiv.org/html/2508.02324)

**FLUX.1 Kontext** 的官方说明确认它接受文本与图像上下文进行 in-context generation/editing，但公开说明并未提供足以还原完整训练架构与采样器的技术细节。报告仅把它作为 in-context 编辑系统的能力例子，不把模型内部 tokenizer、精确 attention layout、参数量或产品采样步数从展示推断出来。[官方模型说明](https://bfl.ai/models/flux-kontext)

### 7.3 Mask 与 mask-free 是控制接口的选择

显式 mask 直接告诉模型“允许哪里变化”，适合局部替换、修补和扩展；它把区域定位交给用户/上游模型，mask 边界质量就成为重要条件。mask-free instruction editing 则让模型从指令与图像判断目标对象和区域，更易用，但目标定位不确定时可能误改邻近物体或全局风格。两者不是先后替代关系：有些工作允许 mask 可选，模型也可先由 MLLM/检测器推断区域，再交给局部生成器。

BrushNet 展示的是显式 mask inpainting 路线：把 masked image feature 与 noisy latent 分成两个支路，通过层级特征注入保留已知区域信息；其 benchmark 包含不同 mask 大小及 segmentation-based inpainting。结果支持特定 mask/inpainting设置下的质量和保真改进，不意味着它解决无 mask 指令定位，也不意味着所有 mask 外像素都被严格冻结。[BrushNet §3–5；arXiv 2403.06976](https://arxiv.org/html/2403.06976)

### 7.4 这些工作之间的关系

| 系统/方法 | 编辑信号怎么表示 | 哪部分专门处理“改什么” | 非目标保真依赖什么 |
|---|---|---|---|
| Prompt-to-Prompt | 目标文本 + 源/目标 cross-attention maps | token 对齐后替换、保留或重加权 cross-attention | 共享 token 的注意力图、相同噪声初始化和注入步数；注入太久会压制新指令 |
| InstructPix2Pix | 源图 latent + 编辑指令 token | 训练好的 conditional diffusion 从合成 instruction pairs 学动作 | 图像 CFG 与文本 CFG 的平衡；合成训练分布对真实编辑的覆盖 |
| MGIE | 图像/指令经 MLLM 生成 concise expressive instruction 与 latent imagination | 将短、含混命令转成更明确语义，扩散 decoder 执行编辑 | 源图条件及具体编辑目标；MLLM 改写可能遗漏或扩展原意 |
| BrushNet | masked image features + text condition | 显式 mask 指定 edit region | 双分支注入的已知区域特征、mask 准确度和融合过程 |
| Step1X-Edit / Qwen-Image-Edit | MLLM 语义条件 + 图像外观/latent 条件 | MLLM/条件 latent 与 diffusion decoder 协作 | 数据配对和外观路径；需分别报告语义编辑、视觉质量、非目标区保持 |
| BAGEL / OmniGen2 | 多模态交错输入和 unified/in-context conditions | 统一模型从预训练/任务微调中学习编辑行为 | 由特定数据和评测设定决定；统一模型本身不保证区域保持 |

上述方法改变了源图信息进入模型的位置。Prompt-to-Prompt 在采样中修改注意力，InstructPix2Pix 和 BrushNet 训练专用条件路径，MGIE 等系统还在生成之前解释指令。另一种可以和这些设计组合的策略，是把源图信息写进生成轨迹的起点。

### 7.5 学习反演与源图细节的保留（2026）

真实照片没有可直接复用的生成种子。DDIM 反演逐步估计通往噪声的轨迹，局部近似误差会影响后续预测。少步生成器缩短了正向采样过程，逐图反演的成本随之变得突出。[FlashIn](papers/2612.48538-flashin.md) 用已知起点的合成图训练逆网络，同时预测原始噪声并恢复图像潜变量。真实照片缺少对应的噪声目标，因而另由判别器比较重建结果与真实图像的潜变量分布。多步版本让逆网络同时读取源图与上轮重建，使前一次遗漏的局部结构可以参与下一次估计。

这种设计将“纹理自然”和“保留输入”分成两个可检验的问题。对抗训练鼓励重建图呈现自然纹理，但一块新生成的岩石纹理也可能符合真实分布。作者在 [PIE-Bench 的表 2、表 3](https://arxiv.org/html/2612.48538v1#S5.SS4) 中先比较不同训练目标，再分别固定 Flux-Kontext 和 Qwen-Image-Edit，仅替换初始噪声。后一个对照中背景感知距离均下降，额外的反演过程也增加了总耗时。对于原图中的字符或细小标识，仍需在相应区域检查实际内容是否保留。

## 8. 方法论比较：把训练方式和编辑接口分开

“训练式 / test-time optimization / training-free”描述方法获得能力的途径；“instruction / mask / attention / reference image”描述编辑信号接口。它们是两个交叉轴，而非三类互斥模型。例如 Masked inpainting 既可使用训练好的专用模型，也可在采样时通过遮罩重用通用扩散先验；MGIE 的 MLLM 指令生成与 diffusion decoder 则分别承担理解和渲染。

| 轴 | 主要选项 | 代表机制 | 比较时要保留的边界 |
|---|---|---|---|
| 能力如何获得 | 专用数据训练、微调、推理期反演/优化、训练免采样操作 | InstructPix2Pix、MagicBrush fine-tuning、Imagic、Prompt-to-Prompt | 每图优化时间、训练分布与推理流程不同，不能只按模型名比质量 |
| 编辑信号 | 文本指令、source/target prompt、mask/region、参考图、结构图 | instruction diffusion、attention map reuse、masked inpainting、image prompt | 各输入对 edit success / preservation 的约束不同 |
| 修改范围 | 全局语义、软定位、硬 mask、逐像素编辑强度 | SDEdit、DiffEdit、BrushNet、Differential Diffusion | mask 或噪声强度决定允许的变化范围，但也可能限制真实结构变化 |
| 是否迭代执行 | 单次去噪、反演+编辑、多轮指令或工具链 | InstructPix2Pix、Null-text inversion、multi-turn MagicBrush | 多步编辑需测累计漂移、步骤依赖和是否保留早先目标 |

从调节变化幅度到控制修改位置，几种方法针对的是不同变量。SDEdit 改变输入保留下来的信号量，DiffEdit 选择不同区域可以偏离源图的程度，Prompt-to-Prompt 规定源布局参与目标生成的时段。即使它们使用同一生成骨干，三种控制量也无法直接换算。

## 9. 奖励优化与多步编辑：生成器评分不等于编辑目标

### 9.1 从生成偏好到编辑奖励

[ImageReward](https://arxiv.org/html/2304.05977v4) 通过专家偏好比较学习图文奖励模型。[DDPO](https://arxiv.org/html/2305.13301v4) 将扩散去噪过程表述为多步决策，探索审美、可压缩性与图文对齐等可计算奖励。迁移到编辑时，奖励还需要观察源图。假设要求把左侧人物的衣服改蓝，重画整张照片也可能同时获得很高的审美和目标文本分数。若转而只奖励源图相似度，原图本身又会成为最容易取得高分的候选。

编辑特定的奖励至少应拆开：目标内容是否被改到指定位置/区域、未编辑区域是否保留、编辑边界/全局画质是否自然、身份/文本等关键属性是否保持。每项奖励都依赖标注、mask、识别器或人评；奖励模型的定位和理解误差会继续传递到训练结果。ControlNet++ 的一致性反馈是空间条件一致性的一种训练反馈例子，但它用预训练条件提取器评估边缘/深度/分割等控制，适用范围受这些提取器和基准限制。

### 9.2 MLLM 理解、指令改写与 Agentic 流程需要区分

MGIE 的语义细化可以发生在一次编辑内部。多轮系统还要在每轮结束后确定下一轮的输入。设第一轮把左侧人物的衣服改蓝，第二轮更换背景。只比较第二轮输出与上一轮的差异，可能遗漏第一轮就改错了人物。只与原图比较，又会把已经确认的蓝色衣服误判为额外变化。

一个可解释的评测方案是保留原图与每轮确认后的版本。对第二轮分别检查新背景是否成功、第一轮蓝色衣服是否保持，以及人物身份是否仍与原图一致。如果第二轮破坏了第一轮结果，系统还可以从上一个确认版本重试。由此可以区分指令理解、单次合成、跨轮保持和失败恢复四种能力。

## 10. 研究主线：编辑机制如何安排“改动”与“保留”

| 路线 | 编辑信息从哪里来 | 如何限制无关变化 | 代表机制与未解决问题 |
|---|---|---|---|
| guide/noise based | 草图、低频图、输入图及文本 | 从输入图加噪再去噪，噪声时刻控制允许重绘幅度 | SDEdit 把真实性—忠实度显式呈为取舍；高噪声可重绘更多，也更容易偏离原图 |
| attention-based reuse | source/target prompt，源图 cross/self attention | 复用共享词语或局部区域的注意力/特征 | P2P 保持布局但可能锁住旧结构；MasaCtrl 取源图局部外观改善一致性，但目标的非刚性变化仍可能受源图特征约束 |
| learned instruction editing | 源图 + 自然语言操作 | 通过训练数据学习常见操作和变化范围 | InstructPix2Pix 方便单次指令但合成数据有 domain gap；MagicBrush 人工数据显示真实多轮编辑仍具挑战 |
| mask-aware inpainting | 源图、mask、文本 | 显式限定生成区域，并将已知图像特征送入去噪器 | BrushNet 分离 masked image features 与 noisy latent；mask 外保真还受融合、VAE、采样影响 |
| MLLM + image decoder | 图像理解、指令改写/解析、视觉 latent | MLLM 解释“要改什么”，decoder 实际渲染 | MGIE、Step1X、Qwen-Image-Edit 提升复杂指令处理，但理解正确不保证像素区间保真 |
| unified multimodal model | interleaved image/text/context | 通过统一预训练或多模态序列共同处理输入 | BAGEL、OmniGen2 展示编辑作为统一模型能力；其任务覆盖和 edit-specific 保真仍应按各自 benchmark 判断 |

这些方法回答的是不同问题。将编辑从 U-Net 迁移到 DiT，会改变 token 化、跨模态交互和计算路径；将单次编辑扩成 agent workflow，会增加指令解析、区域定位和步骤状态管理。二者都不自动提高“该变的变对了、其他部分保持不变”这一双重目标。模型参数、采样步数或“统一生成编辑”标签本身，不能证明编辑忠实度或源图保留。

## 11. 评测：编辑成功与源图保留分开报告

图像编辑的自动评测至少应回答四个问题：目标变化是否发生、变化是否定位正确、非目标内容是否保持、合成是否自然。用全图单一相似度很容易混淆这些目标：不改图可能看起来高度保真，整图重画则可能更像目标文本，却破坏未要求修改的人物、构图或背景。

| 评测轴 | 常见测量 | 主要局限 |
|---|---|---|
| 编辑语义成功 | CLIP-T、directional similarity、编辑专用 VLM judge、人类任务判断 | 全局文字相似度可能忽略改错对象、位置或编辑范围 |
| 编辑定位/范围 | 用户 mask、检测/分割得到的编辑区域、region-aware judge | 无 mask 时自动定位器本身有误差；编辑边界是软的 |
| 源图/非目标保留 | mask 外 L1/LPIPS/DINO/身份相似，或编辑相关/无关区域的分开评分 | 全图 CLIP-I/DINO 容易被大面积静态背景主导，不能证明未编辑区未变 |
| 目标区域自然度 | mask 内画质、边缘融合、局部纹理/光照与人评 | 只看目标区域可能漏掉与周围上下文不协调 |
| 人类综合判断 | 成对偏好或按维度打分 | 样本、评审者、问题措辞和任务分布会影响结论 |

**MagicBrush** 提供超过 10K 的人工标注编辑 turns，含 mask / mask-free 以及最多三轮的多轮编辑；不过源图来自 COCO，标注者借助 DALL-E 2 制作目标图，因此目标图并非每项编辑都由独立人工像素级绘制。benchmark 继承了标注工具和目标生成模型的偏好。它报告 L1/L2、CLIP-I、DINO、CLIP-T 等指标；mask 提供的设置会对 mask 内区域计算目标相似/文本指标，不能把这些数字笼统解释为全图未编辑区域保持度。[原文 §3.1–3.3、§4；MagicBrush arXiv v2](https://arxiv.org/html/2306.10012v2)

**EditVal** 对 13 类编辑做分项评估，并配合大规模人评；作者报告方法在不同编辑类型上排名不同，没有单一模型在所有任务都胜出，空间操作（如对象位置变化）尤其困难。这说明结果必须按任务类别展开。[原文摘要、§4–5；EditVal arXiv](https://arxiv.org/abs/2310.02426)

**GEdit-Bench** 用真实用户指令覆盖增删/替换对象、背景、颜色、材质、动作、文字等编辑任务。Step1X-Edit 报告的 G_SC（生成内容）、G_PQ（生成感知质量）和 G_O 等分数由 GPT-4.1/Qwen2.5-VL judge 评定，来自论文发布的数据划分和有效响应子集；它比合成短提示更贴近真实请求，但仍是自动 judge 分数，不等同于独立人类偏好或对 mask 外区域的直接像素检验。[Step1X-Edit §4.1–4.2、表 2](https://arxiv.org/html/2504.17761v1)

**BPM（Balancing Preservation and Modification）** 专门把图像拆成编辑相关区域与无关区域：Region-Aware Judge 检查目标区域位置/大小，Semantic-Aware Judge 分别测目标内容服从和非目标内容保留。作者在其基准上报告了与人类评审的较高对齐。这一方向正面回应了全图相似指标的盲区，但仍需关注编辑区域自动定位、judge 模型和人评数据覆盖带来的偏差。[BPM §3–4；ICML 2025](https://arxiv.org/html/2506.13827)

评测记录应包含：编辑类型、源图和目标/参考是否存在、mask 是否提供、是否多轮、目标区域与非目标区域各自使用的指标、自动 judge 版本或人评问题。跨 benchmark 的总分不宜拼接排名。

## 12. 应用场景

图像编辑技术的成熟催生了丰富的应用场景：

### 12.1 消费级应用

| 场景 | 描述 | 代表产品/功能 |
|:---|:---|:---|
| 智能修图 | 一键美颜、肤色调整、瑕疵修复 | 美图秀秀、Adobe Photoshop AI |
| 风格迁移 | 照片转油画、漫画、水彩 | Prisma、Lensa |
| 背景替换 | 证件照背景、产品图背景 | Remove.bg、Canva |
| 对象增删 | 移除路人、添加元素 | Adobe Generative Fill |

### 12.2 专业创作

| 场景 | 描述 | 技术要求 |
|:---|:---|:---|
| 广告设计 | 快速生成多版本广告图 | 高分辨率、品牌一致性 |
| 影视后期 | 场景扩展、特效预演 | 时序一致性、4K+ 分辨率 |
| 游戏美术 | 概念图迭代、资产变体 | 风格控制、批量生成 |
| 建筑可视化 | 方案修改、氛围调整 | 结构保持、精确控制 |

### 12.3 工业与科研

| 场景 | 描述 | 技术要求 |
|:---|:---|:---|
| 医学影像 | 病灶标注、图像增强 | 高精度、可解释性 |
| 遥感图像 | 地物变化检测、图像修复 | 大规模、地理一致性 |
| 文物保护 | 古画修复、缺损填补 | 可逆性、历史真实性 |
| 自动驾驶 | 场景编辑、数据增强 | 物理一致性、安全性 |

---

## 13. 挑战与开放问题

### 13.1 多目标如何联合建模与评价

高质量编辑需要目标区域发生足够变化，同时保持无关内容不变。训练数据中的 mask/目标图是否真实体现这个边界、奖励模型是否分别对两者负责，是架构之外的重要问题。BPM、GEdit-Bench 等工作开始把区域定位、指令内容与非目标保留拆开，但评测模型和区域提取仍会引入误差。

### 13.2 空间关系、数量和多对象编辑

“把红衣服改蓝”与“把左边的人移到右边、但保留另外两人”需要不同程度的空间推理。指令编辑器可能读懂语义，却定位错对象或意外重绘背景。未来数据与基准需包含对象级关系、数量变化、遮挡、局部/全局联动，并把成功与保留按对象和区域分别计分。

### 13.3 多轮编辑和状态保持

用户常在前次结果上继续修改。每一轮都可能累积颜色、纹理、身份或布局偏差；若模型每次重新从随机噪声生成，错误更容易叠加。需要研究来源状态如何被保留、目标修改如何继承、失败如何回滚，并在多轮 benchmark 上追踪身份和非目标区域漂移。

### 13.4 MLLM 与图像 decoder 的分工边界

MGIE 等系统让 MLLM 将短指令改写成视觉相关的明确条件；Step1X-Edit/Qwen-Image-Edit 等组合视觉理解与 diffusion decoder；BAGEL/OmniGen2 则探索统一多模态预训练。需要分别测指令解析、目标定位、图像合成和非目标保真，才能知道提升来自哪个模块。模型能解释一条编辑计划，不代表最终输出执行无误。

### 13.5 可复现性、偏差与安全

合成训练数据可能将上游生成器的偏差传给编辑器；人工编辑集也会继承标注工具和编辑者偏好。人脸、文本、品牌与敏感属性编辑还涉及身份冒用和来源标识。论文应报告数据来源、目标图生成/标注方法、编辑区域定义和 judge 设置，并将可编辑能力与可安全部署的结论分开。

## 14. 参考链接

### 14.1 关键原文与定位

| 论文 / 官方说明 | 原文定位 | 支撑的分析 |
|---|---|---|
| [SDEdit, arXiv](https://arxiv.org/html/2108.01073) | §3–5 | guide 加噪、反向去噪及真实性—忠实度取舍 |
| [DiffEdit, arXiv](https://arxiv.org/html/2210.11427) | §3–4 | 文本条件噪声预测差异如何生成编辑 mask |
| [Prompt-to-Prompt, arXiv v1](https://arxiv.org/html/2208.01626v1) | §3、图 6 | 共享 cross-attention 图保布局与新指令之间的权衡 |
| [InstructPix2Pix, arXiv v2](https://arxiv.org/html/2211.09800v2) | §3–5 | 合成 instruction pairs、双条件 CFG 与指令编辑边界 |
| [MagicBrush, arXiv v2](https://arxiv.org/html/2306.10012v2) | §3–4、表 2–3 | 手工标注多轮编辑数据与 mask / mask-free 评测设置 |
| [EditVal, arXiv](https://arxiv.org/abs/2310.02426) | 摘要、§4–5 | 13 类编辑、人评相关性及不同编辑类型的模型排序差异 |
| [MasaCtrl, ICCV 2023](https://openaccess.thecvf.com/content/ICCV2023/html/Cao_MasaCtrl_Tuning-Free_Mutual_Self-Attention_Control_for_Consistent_Image_Synthesis_ICCV_2023_paper.html) | 方法与实验 | mutual self-attention 重用源图外观、mask 引导减少前景/背景混淆 |
| [MGIE, arXiv v2](https://arxiv.org/html/2309.17102v2) | §3–4 | MLLM 生成 concise instruction 与视觉 latent guidance |
| [ImageReward / ReFL, arXiv v4](https://arxiv.org/html/2304.05977v4) | §2–4 | 通用 T2I 偏好奖励；不等同编辑区域/非目标保真奖励 |
| [DDPO, arXiv v4](https://arxiv.org/html/2305.13301v4) | §4–6 | 优化一般 T2I 下游奖励；非编辑专用 success/preservation 目标 |
| [BrushNet, arXiv](https://arxiv.org/html/2403.06976) | §4–5 | mask features 与 noisy latent 双支路的 inpainting 机制 |
| [ControlNet++, arXiv v2](https://arxiv.org/html/2404.07987v2) | §3–5 | 对输入结构条件做 cycle-consistency feedback |
| [BPM, arXiv](https://arxiv.org/html/2506.13827) | §3–4 | 分开评估编辑相关区域与非目标区域的区域/语义 judge |
| [Step1X-Edit, arXiv v1](https://arxiv.org/html/2504.17761v1) | §3–4、表 2 | MLLM 与 diffusion decoder 分工、GEdit-Bench 自动评测条件 |
| [BAGEL, arXiv v3](https://arxiv.org/html/2505.14683v3) | §2–3、§7.3 | unified multimodal pretraining 中的 MoT 结构与图像编辑结果 |
| [OmniGen2, arXiv v1](https://arxiv.org/html/2506.18871v1) | §2–5、§6 | MLLM 与 diffusion decoder 分支、图像编辑数据及限制 |
| [Qwen-Image Technical Report, arXiv](https://arxiv.org/html/2508.02324) | §2、§4 | Qwen-Image-Edit 的语义/外观条件与 I2I consistency training |
| [FLUX.1 Kontext, 官方模型说明](https://bfl.ai/models/flux-kontext) | 官方公开说明 | 可确认 text+image in-context editing 功能；未据此推断内部架构 |

### 14.2 开源项目与工具

| 项目 | 描述 | 链接 |
|:---|:---|:---|
| Stable Diffusion | 开源 Latent Diffusion Model | [GitHub](https://github.com/Stability-AI/stablediffusion) |
| InstructPix2Pix | 官方实现 | [GitHub](https://github.com/timothybrooks/instruct-pix2pix) |
| Diffusers | Hugging Face 扩散模型库 | [GitHub](https://github.com/huggingface/diffusers) |
| ComfyUI | 节点式扩散模型工作流 | [GitHub](https://github.com/comfyanonymous/ComfyUI) |
| FLUX | Black Forest Labs 官方 | [GitHub](https://github.com/black-forest-labs/flux) |
| BrushNet | 官方实现 | [GitHub](https://github.com/TencentARC/BrushNet) |
| MasaCtrl | 官方实现 | [GitHub](https://github.com/TencentARC/MasaCtrl) |

### 14.3 数据集与基准

| 资源 | 主要内容 | 阅读时注意 |
|---|---|---|
| [MagicBrush](https://arxiv.org/html/2306.10012v2) | 真实源图、编辑指令和目标图；含多轮与 mask / mask-free 设置 | 目标图由标注者借助 DALL-E 2 编辑，benchmark 会继承工具和标注流程的偏好 |
| [InstructPix2Pix 数据](https://huggingface.co/datasets/timbrooks/instructpix2pix-clip-filtered) | GPT-3/Stable Diffusion 合成的指令编辑 pair | 规模大但存在合成数据与真实请求之间的 domain gap |
| [EditVal](https://arxiv.org/html/2310.02426) | 多种细粒度编辑属性和人工评估 | 论文发现结果按编辑类型而变，不能只看跨任务平均排名 |
| [GEdit-Bench](https://arxiv.org/html/2504.17761v1) | Step1X-Edit 构建的真实用户编辑指令评测 | G_SC/G_PQ 等结果采用模型 judge，并非直接人工评分 |
| [BPM evaluation](https://arxiv.org/html/2506.13827) | 区域相关/非相关内容及编辑语义的分层评测 | 区域定位与评审模型自身也需要验证 |

---
