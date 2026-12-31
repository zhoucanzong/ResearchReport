---
display_name: Gemini
date: 2027-01-01
---

# Google Gemini系列模型深度调研报告

> 覆盖范围：以 PaLM、Gemini 1.0/1.5 技术报告为研究证据主线，延伸到 Gemini 4 Argon 的公开模型卡；Gemma 开放权重系列单列为相关生态，不能据此推断 Gemini 闭源模型的内部架构。产品与模型卡部分依据 2026 年 10 月的公开材料，Gemma 4 的推理机制另据 11 月的 G-MTP 论文。
> 阅读重点：理解多模态训练、长上下文、稀疏计算和推理/Agent 能力分别解决什么问题，以及现有公开证据能支持到哪里；不把不同代产品拼成单一排行榜。

---

## 1. 概述与发展时间线

### 1.1 系列定位

Google 的公开模型研究可以沿几条互相交叉、但不适用于每个型号的路线来理解：PaLM 研究大规模稠密语言建模与分布式训练；Gemini 1.0 报告多模态联合训练；Gemini 1.5 披露稀疏 MoE 与长上下文实验；后续模型卡更多描述推理、工具使用和多模态输入输出。它们是公开材料呈现的研究线索，不足以证明所有 Gemini 型号共享同一架构或训练配方。

1. **原生多模态**：Gemini 1.0 论文确认文本、图像、音频和视频联合训练，同时保留视觉编码与 USM 音频特征处理；“原生”不等于没有模态编码器，也不证明不存在对齐问题（[固定 v1，§2、§4](https://arxiv.org/html/2312.11805v1#S2)）。
2. **稀疏计算**：Gemini 1.5 技术报告描述了稀疏 MoE；不能据此把后续所有 Gemini 型号都归为 MoE，也不能推断未披露的专家数和路由设计。
3. **长上下文**：Gemini 1.5 报告了百万级上下文及更长序列实验。针对此类合成检索任务的结果，不能等同任意长文档上的可靠推理。
4. **训练与硬件**：Google 的论文和模型卡提到 Pathways、TPU、JAX 等基础设施；具体型号的硬件协同细节并未全部公开。
5. **推理与工具使用**：后续报告和模型卡呈现更强的推理预算、工具接口与多步任务评测；产品能力说明不自动揭示内部推理机制。

### 1.2 完整发展时间线（2022–2026）

```
2022年 ── PaLM时代：Dense Transformer极致Scaling
├── 04月  PaLM 540B              稠密模型的跨 TPU Pod 训练（arXiv:2204.02311）
└── 12月  Flan-PaLM              指令微调版本，显著提升zero-shot性能

2023年 ── PaLM 2与Gemini诞生
├── 05月  PaLM 2                 Gecko/Otter/Bison/Unicorn四档，compute-optimal训练
├── 12月  Gemini 1.0             Ultra/Pro/Nano三档；MMLU比较须区分5-shot与CoT@32（见§2.3）
└── 12月  Gemini Nano            1.8B/3.25B端侧部署模型（Pixel 8 Pro）

2024年 ── 超长上下文与高效推理
├── 02月  Gemini 1.5 Pro         Sparse MoE + 1M token原生上下文（arXiv:2403.05530）
├── 05月  Gemini 1.5 Flash       在线蒸馏自 1.5 Pro，注意力与前馈分支并行计算
├── 06月  Gemma 2                2B/9B/27B开源，交替Local/Global注意力
├── 12月  Gemini 2.0 Flash       原生多模态输出（图像+音频）+ 原生工具调用
└── 12月  Gemini 2.0 Flash Thinking   实验性推理模型，显示思考过程

2025年 ── 推理预算与多模态输入
├── 03月  Gemma 3                1B 文本模型与 4B/12B/27B 多模态模型
├── 03月  Gemini 2.5 Pro         长上下文与可调思考预算
├── 06月  Gemini 2.5 Flash       高效Thinking模型，平衡速度与成本
├── 06月  Gemini 2.5 Flash-Lite  最低延迟与成本的2.5系列变体
├── 11月  Gemini 3 Pro           多模态理解及工具任务
├── 11月  Gemini 3 Deep Think    扩展推理模式
└── 12月  Gemini 3 Flash         交互延迟与多模态输入

2026年 ── 任务执行与多模态输出
├── 02月  Gemini 3.1 Pro         抽象推理与多步任务
├── 05月  Gemini 3.5 Flash       编码与工具工作流
└── 05月  Gemini Omni Flash      视频输出

2026年下半年 ── Gemini 3.6–4更新
├── 07–09月 Gemini 3.6 / 3.7 / 3.8 Flash  多轮迭代；3.8 Flash 模型卡将其描述为基于 3.7 Flash，支持多模态输入、最高 1M 上下文及可调 effort
├── 09月  Gemini 3.8 Audio      Live、Live Extended Thinking、Flash TTS 与 Flash-Lite TTS 型号组
└── 09–10月 Gemini 4 Argon      新一代前沿型号；官方模型卡披露多领域评测，但不披露权重规模或完整架构
```

### 1.3 技术代际划分

| 阶段 | 时间跨度 | 代表模型 | 核心技术标志 | 战略定位 |
|------|----------|----------|--------------|----------|
| **稠密模型与训练系统** | 2022–2023 | PaLM / PaLM 2 | 大规模稠密 Transformer、Pathways 与规模化训练 | 读 PaLM 论文中的并行策略、数据与 scaling 实验 |
| **多模态联合训练** | 2023–2024 | Gemini 1.0 | 论文描述文本、图像、音频、视频等混合训练；同时使用模态处理组件 | “原生多模态”指训练路线，不等于没有编码器或模态边界 |
| **长上下文与稀疏计算** | 2024 | Gemini 1.5 | 稀疏 MoE、百万级上下文与长序列检索实验 | 区分可用上下文长度、合成检索表现和真实任务推理 |
| **推理与多步任务** | 2024–2026 | Gemini 2.x–4 | 思考预算、工具接口和多步任务评测逐步出现在公开材料中 | 公开产品能力与未披露的内部实现分开阅读 |
| **开放权重支线** | 2024–2026 | Gemma 系列 | 面向不同资源、模态和任务的开放权重模型 | 作为独立模型家族比较，不将其架构外推到 Gemini |

---

## 2. 基座模型演进

### 2.1 PaLM（2022年4月）

**论文**：*PaLM: Scaling Language Modeling with Pathways*（arXiv:2204.02311）

PaLM 研究如何在 TPU Pod 之间切分稠密模型训练，使 540B 参数模型能够利用多组设备完成一次全局更新。其关键约束是计算、模型状态存储和设备间通信能否同时扩展。

**架构细节**：
- **模型类型**：Decoder-only Transformer
- **参数规模**：8B / 62B / 540B三个尺度
- **训练数据**：780B tokens（多语言语料，涵盖网页、书籍、代码、对话等）
- **训练基础设施**：6144 TPU v4芯片，使用Pathways系统实现跨Pod分布式训练

**关键架构创新**：

| 组件 | 设计选择 | 说明 |
|------|----------|------|
| 注意力 | Multi-Query Attention (MQA) | 所有头共享同一组K/V投影，显著降低推理延迟 |
| 位置编码 | RoPE | 旋转位置编码 |
| FFN激活 | SwiGLU | Swish(xW) · xV，相比ReLU/GeLU显著提升质量 |
| 层结构 | **Parallel Attention + FFN** | 注意力层与FFN并行计算而非串行，训练吞吐提升15% |
| 归一化 | Pre-RMSNorm | 每层前进行RMSNorm |
| Bias | **无bias** | 全部Dense层和LayerNorm均不使用bias |
| 词表 | 256K SentencePiece | 支持多语言 |
| 上下文长度 | 2048 tokens | 早期模型上下文较短 |

**PaLM 540B关键配置**：
- 118层，d_model = 18432，n_heads = 48
- FFN隐层维度 = 4 × 18432（SwiGLU使实际参数量翻倍）
- 训练使用2-way Pod级数据并行 + 模型并行

**Pathways系统**：Google自研的分布式ML训练框架，核心特点是：
- 单个Python客户端控制所有6144芯片
- 支持异步分布式数据流
- 跨数据中心TPU Pod级别的高效通信
- 为后续Gemini训练奠定基础设施基础

### 2.2 PaLM 2（2023年5月）

**论文**：*PaLM 2 Technical Report*（arXiv:2305.10403）

PaLM 2的核心理念转变为**compute-optimal training**（遵循Chinchilla scaling law），不再单纯追求参数量最大化。

**关键改进**：
- **Compute-Optimal**：相比PaLM使用更多训练数据、相对更小的模型尺寸，实现更好的性能/成本平衡
- **多语言增强**：训练数据中多语言比例大幅提升，覆盖100+语言
- **推理增强**：数据混合中增加科学论文和数学推导内容
- **代码增强**：代码语料占比显著提升

**尺寸分档**

| 代号 | 定位 | 典型应用 |
|------|------|----------|
| Gecko | 最小，端侧 | 移动设备 |
| Otter | 中小 | 轻量级应用 |
| Bison | 中等 | API标准层 |
| Unicorn | 最大 | 旗舰能力 |

**架构延续**：保持PaLM的Decoder-only Transformer基本设计（MQA、SwiGLU、RoPE、Parallel层），但具体参数配置未公开。

**与PaLM的关键差异**：
- 训练数据量大幅增加（具体未公布，估计数倍于780B tokens）
- 数据混合比例优化（更多多语言、推理、代码数据）
- 遵循Chinchilla optimal而非单纯scale参数

### 2.3 Gemini 1.0（2023年12月）

**固定来源**：*Gemini: A Family of Highly Capable Multimodal Models*，[arXiv:2312.11805v1](https://arxiv.org/abs/2312.11805v1)，提交于 **2023-12-19**（UTC）。[官方发布文章](https://blog.google/innovation-and-ai/technology/ai/google-gemini-ai/)日期为 **2023-12-06**；发布日与 arXiv 提交日分别记录。这里采用历史 v1，不以未注明版本的链接混入后续修订或后代模型规格。

**模型分档**（v1 §2、表1）：

| 变体 | 定位 | 参数规模 | 上下文口径 |
|------|------|----------|------------|
| Ultra | 高复杂度任务 | 本篇未公布；不保留“>1T”估计 | 家族训练长度32,768，逐产品API限额未由本表给出 |
| Pro | 成本、延迟与能力平衡 | 本篇未公布 | 同上，不视为服务的输入/输出配额 |
| Nano-1 | 低内存端侧 | 1.8B | 论文未单列其部署上下文，因此不应将其概括为“较短” |
| Nano-2 | 较高内存端侧 | 3.25B | 同上 |

**架构能确认到哪一层**（[v1 §2](https://arxiv.org/html/2312.11805v1#S2)、[§4](https://arxiv.org/html/2312.11805v1#S4)）：

- **骨干**：基于 Transformer decoder，采用高效注意力，原文举例 MQA；没有按变体列出完整层结构，不能据此把 Ultra/Pro/Nano 的注意力配置写死。
- **分词**：确认 SentencePiece，并以大样本训练语料训练分词器；**论文未给词表大小**，也没有说明文本、代码和图像共用 256K 词表。
- **视觉与音频输入**：支持图文、音频、视频帧交错；视觉编码参考 Flamingo、CoCa、PaLI，输入分辨率可变，音频使用16kHz的USM特征。**离散图像token是原文对图像输出的说明**，不能反推所有视觉输入也经离散量化或SentencePiece编码。
- **上下文**：[§5.1.5](https://arxiv.org/html/2312.11805v1#S5.SS1.SSS5)给出训练序列长度 **32,768 tokens**。这是训练/论文评测口径，不是当前API规格，也不单独证明所有长文档推理可靠。
- **未披露项**：RoPE、RMSNorm、GeGLU、各变体Dense/MoE细分、type embedding与模态输出head布局，**Gemini 1.0 原文未披露**，不能从PaLM或后代模型补推。

**联合训练的边界**：原文确认多模态联合训练与交错输入，未提供“原生训练消除了模态对齐gap”的受控证据。它也描述分阶段调整训练数据混合，不能把“从一开始是多模态模型”扩写为全部组件都从随机初始化、每一步各模态比例固定。[v1 §2、§4]

**训练基础设施**：Gemini 1.0 论文没有披露多个4096-chip TPU v4 Pod、跨数据中心或由Pathways驱动等具体配置；下述实验结果不能确认这些说法。

**MMLU：90.0%与86.4%不属于同一推理设置**。v1表2与[附录§9.1](https://arxiv.org/html/2312.11805v1#S9.SS1)分别列出：

| 设置 | Gemini Ultra | GPT-4 | 条件与来源 |
|------|-------------:|------:|------------|
| 表2的高分配置 | 90.04% | 87.29% | Ultra为带不确定性路由的CoT@32；GPT-4为作者经API采集的CoT@32值（2023-11），不是86.4%的来源 |
| 表2的5-shot | 83.7% | 86.4% | GPT-4值是转引的reported结果；不能把两行拼成同设置比较 |
| 附录普通CoT、32样本 | 85.0% | 87.3% | 未加不确定性路由；不可与上一行5-shot混用 |
| 附录带不确定性路由、32样本 | 90.0% | 87.3% | 置信共识不足则回退greedy；阈值分别在各模型validation split选择 |

官方发布文章的90.0%是发布口径的圆整数；这里保留论文表格与附录各自精度。这些是作者自测或转引，未独立复跑；**不能把90.0−86.4解释为同预算下裸模型普遍领先3.6个百分点**，也不能从MMLU一项推出所有任务超越GPT-4。

同表的其他历史结果也需连设置引用：GSM8K **94.4%（Maj1@32）**、HumanEval **74.4%（0-shot、instruction-tuned）**；“30/32个基准达当时SOTA”是作者对所选基准的报告，不代表所有任务或现行产品表现。

### 2.4 Gemini 1.5 Pro（2024年2月）

**论文**：*Gemini 1.5: Unlocking multimodal understanding across millions of tokens of context*（arXiv:2403.05530）

Gemini 1.5 是公开研究材料中一个清楚的转折点：技术报告介绍了 **Sparse MoE**，并报告百万级上下文与更长序列实验。这里的“转折”只描述可见证据，不意味着 Gemini 2 之后的每个型号都沿用同一实现；报告也未披露可据以确认总参数量、激活参数量和专家路由细节的数据。

**核心架构**：
- **模型类型**：Sparse Mixture-of-Experts (MoE) Transformer
- **路由机制**：Learned routing function，将输入引导至参数子集处理
- **Conditional Computation**：总参数量巨大但每次前向传播仅激活一小部分
- **上下文窗口**：原生支持1M tokens，实验性支持10M tokens
- **多模态**：继承Gemini 1.0的原生多模态能力

**它回答了什么问题**：在维持大容量模型的同时，让每个 token 只经由部分专家计算，以缓解稠密模型的计算成本。Google 报告称 Gemini 1.5 Pro 相比 Gemini 1.0 Ultra 使用更少训练计算量并在其所选基准上取得相近或更好结果；这是作者对该代训练和评测设置的报告，不足以单独证明同等能力下普遍更高效，也不能把效果归因给 MoE 一个因素。相关背景可读 GShard、Switch Transformer、GLaM 与 ST-MoE；这些是技术谱系，不是 Gemini 1.5 未公开实现细节的证据。

**长上下文能力（详见第5章）**：技术报告用合成检索任务测试文本、视频和音频中的定位能力，并报告在长序列训练上的损失趋势。这些实验说明模型可在特定设置中利用远距离上下文；不等同于对自然长文档、长视频或多步推理达到“近乎完美”。数值与实验协议见第 4、5 章及固定版本技术报告。

**性能对比**：
- vs Gemini 1.0 Pro: 29/33个benchmark胜出（87.9% win rate）
- vs Gemini 1.0 Ultra: 19/33个benchmark胜出（57.6% win rate），尽管使用的训练计算量显著更少

### 2.5 Gemini 1.5 Flash（2024年5月）

[Gemini 1.5 技术报告 §3.2–3.3](https://arxiv.org/html/2403.05530v5#S3.SS2) 说明，Flash 在训练时从较大的 Pro 模型在线蒸馏，并行计算注意力和前馈分支。蒸馏改变学生获得的学习信号，并行计算缩短单层内相互依赖的执行路径。两者作用于不同阶段，后者的实际收益还取决于设备利用率。

表 3 固定一万字符输入，在四种语言上比较各接口每输出一个字符所需的时间。Flash 在这组测量中用时较短。按字符计时可以减少分词方案不同造成的直接干扰，仍会受到语言、部署环境和输出长度影响。百万词元长文档的首次响应还取决于预填充成本，需要另行观察。

### 2.6 Gemini 2.0 Flash 与工具反馈

当模型能调用搜索和代码执行工具后，中间步骤可以引入当前上下文之外的信息。代码执行返回具体计算结果，检索返回需要辨别来源的文本。前一种反馈有助于发现计算错误，后一种反馈可能纠正知识缺口，也可能带入相互冲突的证据。工具条件不同的任务即使沿用同一个评分标准，模型能够利用的信息也已经改变。

### 2.7 Gemini 2.5 Pro / Flash（2025年3月/6月）

**论文**：*Gemini 2.5: Pushing the Frontier with Advanced Reasoning, Multimodality, Long Context, and Next Generation Agentic Capabilities*（arXiv:2507.06261）

[Gemini 2.5 技术报告图 4](https://arxiv.org/html/2507.06261v1) 在 AIME 2025、LiveCodeBench 和 GPQA Diamond 上改变思考预算。作者观察到，允许模型使用更多内部计算词元后，所测任务的准确率随之提高。预算是可用上限，模型仍可提前结束思考。这一设计让研究者能够在同一模型内比较推理计算的边际收益，详见第 5 节。

### 2.8 Gemini 3 系列中的理解、生成与推理

同一系列包含面向不同输出的模型。图像理解要从像素中提取回答所需的证据，图像生成则要把文本和参考图中的约束落实为新的像素结构。两者共享多模态条件，评价时分别关注内容识别和生成结果是否满足约束。
- **图像侧衍生产品 Nano Banana Pro**（= Gemini 3 Pro Image，2025-11-20 官方博客口径；arXiv:2604.20329 正文本身只写 "Nano Banana Pro"）被 Google 拿去做 instruction-tuning 得到 Vision Banana，"生成即理解"的精读见 [Google-Gen 分册](../Google-Gen/papers/2604.20329-vision-banana.md)。

Gemini 3 Pro、3.1 Pro 和 Deep Think 材料中的抽象推理任务，还需区分模型能否执行代码。若运行程序可以逐个检验候选规则，那么解题成功可能来自生成了更好的假设，也可能来自有机会排除错误假设。比较这两项作用需要统一验证工具、运行次数和时间限制。

### 2.9 Gemini 3.5 Flash 与 Omni Flash

编码任务和视频生成体现了两种不同的交互延迟。多轮代码修复需要反复等待模型输出、工具执行及结果返回。即使单次生成很快，频繁的无效调用也会拉长总时间。视频生成需要在连续画面中维持主体和运动的一致性，首段出现的时间与后续能否持续播放同样重要。两类任务的吞吐指标应分别结合成功率和输出质量解释。

### 2.10 思考设置和上下文上限：按具体型号阅读

模型卡/API 文档中的 thinking level、effort 或上下文上限是**具体型号和接口的设置**，并非整个 Gemini 家族共享的架构属性。某个型号支持更高 effort，只能说明接口允许分配不同推理预算；公开接口不揭示模型内部如何产生或筛选思考过程。上下文窗口也是输入、思考和输出预算的组合，具体限制要回到对应版本的模型卡/API 文档，不能概括为“Gemini 3 起全系列统一 1M”。

### 2.11 跨代材料实际披露了什么

| 研究对象 | 公开材料能支持的机制判断 | 关键未知项 / 阅读边界 |
|---|---|---|
| PaLM | 技术论文描述稠密 Transformer、并行注意力与 FFN 的实现选择，以及大规模 TPU 训练 | 单一训练配置的效率结果不能直接外推到后续 Gemini 系列 |
| Gemini 1.0 | v1 技术报告描述多模态联合训练、Transformer decoder 骨干和模态输入处理 | 不能从模型家族总称推出每个产品型号的完全相同实现 |
| Gemini 1.5 | 技术报告明确描述 Sparse MoE、长上下文训练和多模态检索实验 | 参数总量、激活规模和完整长上下文推理实现未披露 |
| Gemini 2.x–4 | 以产品文档、模型卡和部分技术报告为主，可查各型号输入/输出、上下文与公开评测 | 多数型号缺少足够的结构细节；不应填入推测的 RoPE、FFN、路由或硬件参数 |
| Gemma | 独立技术报告和模型卡给出具体开放权重型号的架构与任务信息 | Gemma 规格不代表闭源 Gemini 实现 |

本表刻意不把分散的产品规格拼成“跨代内部架构表”。每项技术结论应以对应技术报告、模型卡版本及具体型号为准。

---

## 3. 多模态架构设计

### 3.1 设计理念：联合训练与模态编码分别看待

Gemini 1.0的原生多模态指多模态联合训练与交错输入/输出能力；它仍有视觉编码和音频特征处理。不能仅凭“原生/后接”标签断言某类方案效果更好、没有模态对齐问题，或还原GPT-4V、Qwen-VL等竞品未在本篇披露的训练流程。[固定v1 §2、§4](https://arxiv.org/html/2312.11805v1#S2)

### 3.2 Gemini 1.0多模态架构的披露边界

| 环节 | v1直接支持 | 不据本篇补推的部分 |
|------|------------|------------------|
| 文本 | SentencePiece分词器 | 256K词表，以及图像也由同一分词器处理 |
| 图像输入 | 视觉编码；分辨率可变；与文本/音频交错 | 视觉输入一定离散量化、视觉码本大小 |
| 视频输入 | 编码为帧序列置入上下文 | 固定1 FPS、所有型号支持多小时的上限 |
| 音频输入 | 使用16kHz的USM特征 | 统一离散audio token词表或具体量化流程 |
| 模型骨干与输出 | Transformer decoder；可输出交错图文；图像输出使用离散image tokens | 所有模态共用一个embedding矩阵、type embedding实现、不同模态head的数量与连接方式 |

因此可以说“decoder骨干支持多模态交错序列”，不能把这句话补画成已公开的逐模块实现图。[v1 §2、图2](https://arxiv.org/html/2312.11805v1#S2)的研究性图像输出也不等于2023年所有产品端点已开放生图或音频生成。

**后代型号边界**：Gemini 2.0+ 的原生音频/图像输出、TTS控制及视频时长，应依据各自版本的模型卡或 API 文档；Gemini 1.0 论文不披露这些型号的输出 head 或推理实现。

### 3.3 Gemini在不同模态上的表现

**视觉理解**：
- 自然图像、文档、图表、公式OCR
- 空间推理与物体关系理解
- 视频时序理解（精确到秒级时间戳）

**音频理解**：
- 语音识别（ASR）
- 音频事件检测
- 音乐理解

**跨模态推理**：
- 从手绘草图定位长文档中的场景（如Les Misérables中的场景定位）
- 从视频中回答需要推理的问题
- 图文交错理解与生成

---

## 4. 长上下文技术

### 4.1 长上下文发展路径

```
PaLM:       2K tokens
PaLM 2:     8K → 32K tokens
Gemini 1.0: 32K tokens
Gemini 1.5: 1M tokens (10M实验性)
Gemini 2.0+: 1M tokens (标准)
```

### 4.2 Gemini 1.5 的长上下文机制与公开边界

Gemini 1.5 报告把长上下文能力与稀疏 MoE、多模态长序列训练和大规模 TPU 训练联系起来，但并未给出足够细节来重建完整注意力结构或推理缓存实现。尤其不能把其他论文中的层级注意力、Gist token 或摘要压缩机制移植为 Gemini 1.5 的已确认设计。

阅读时应把三个成本分开：MoE 控制每个 token 使用多少前馈参数；长上下文本身仍增加注意力、存储与通信负担；跨模态长输入还受分辨率、帧率和音频切片策略影响。论文在受控的 needle retrieval / perplexity 设置下展示模型利用长输入的能力，并讨论训练与推理配置；这类证据支持“模型能在特定条件下检索远处线索”，不支持“MoE 自动解决长序列成本”或“真实资料里普遍完美召回”。

原文阅读入口：Gemini 1.5 技术报告 [§2（架构）](https://arxiv.org/html/2403.05530v1#S2)、[§3（训练）](https://arxiv.org/html/2403.05530v1#S3)、[§5（评测）](https://arxiv.org/html/2403.05530v1#S5)。

### 4.3 长上下文评估结果

定点检索（Needle-in-a-Haystack）把指定信息插入较长的无关材料中，再要求模型找回。Gemini 1.5 的实验覆盖文本、视频和音频。不同模态的干扰方式有所区别。文本可以保留完整字符串，视频中短暂出现的文字则可能恰好落在抽帧间隔内，失败原因既可能是检索，也可能是线索从未进入模型。

[Gemini 1.5 评测章节](https://arxiv.org/html/2403.05530v1#S5) 还研究了文档和代码的负对数似然随可用上下文长度的变化。上下文变长时平均预测损失下降，说明远处信息在统计上仍有助于预测。代码库中反复出现的标识符就可能贡献这种改善。若任务要求找出某一处定义如何改变另一文件的行为，模型还需跨段组合证据。应分别用单点检索、平均预测损失和多证据推理任务测量这几种能力。

### 4.4 vs 竞品对比

| 模型 | 最大上下文 | 1M tokens召回 |
|------|-----------|--------------|
| Gemini 1.5 Pro | 10M | 99.7% |
| Claude 2.1 | 200K | 98%（at 200K） |
| GPT-4 Turbo | 128K | 支持 |
| Gemini 2.5 Pro | 1M (2M rolling) | — |
| Gemini 3/3.1/3.5 系列 | **1M统一** | — |
| Gemini Omni Flash | **1M + 视频输出** | — |

---

## 5. 推理能力演进

### 5.1 推理能力发展路径

Gemini 2.0 Flash Thinking 将额外推理计算作为实验性能力提供。到 Gemini 2.5，这一变化已能通过同一模型上的思考预算实验来分析。后续型号继续通过不同级别或模式调整推理投入。可观察的共同变量包括实际消耗的词元、等待时间、外部工具调用次数和任务完成率。

### 5.2 思考预算与答案选择

在固定题目上，额外预算至少有两种用法。模型可以延长一次推导，检查中间步骤或探索替代解法。系统也可以生成多份相对独立的答案，再用多数表决或验证器选出一份。前者能直接利用已有推导，代价是早期错误可能继续影响后续步骤。后者增加了解法多样性，同时把一部分困难转移到候选选择上。

Gemini 1.0 的 MMLU 实验使用多样本策略，Gemini 2.5 的预算实验则直接改变允许思考的词元数量。两者都增加了测试时计算，资源分配方式却不同。若要比较两种方法，需要固定基座、题目、总生成量与外部验证机会。

### 5.3 Gemini 2.5 的预算实验

[技术报告图 4](https://arxiv.org/html/2507.06261v1) 选择了数学竞赛、代码与科学问答三类任务。数学题通常可以检查推导是否满足题设，代码题可以推演边界输入，科学问答还可能缺少关键领域知识。因此同样的预算增量可能用于不同的中间操作。图中准确率曲线支持预算影响这些任务表现的判断，具体改进究竟来自纠错、扩大候选范围还是重新组织已有信息，需要结合轨迹分析和对照实验。

### 5.4 Deep Think 与外部验证

扩展推理模式允许在提交答案前投入更多计算，若同时启用代码执行，生成的候选还可以获得外部反馈。对于能由少量样例解释的抽象规则，多个程序可能在已知输入上一致、在新输入上却给出不同结果。反复通过已知样例只能排除部分错误规则。保留未参与筛选的新样例，才能评价推断出的规律是否具有迁移能力。

对公开模型卡所列任务，可通过比较禁用工具、限制工具次数和放宽预算三种设置，观察额外计算主要用于生成还是验证。内部是否采用某种专门的树搜索或符号验证算法，仍需独立的方法材料说明。

---

## 6. Gemma开源系列

### 6.1 系列概览

Gemma是Google基于Gemini研究和技术开发的开源小模型系列，目标是将Gemini的核心架构创新以开源形式带给社区。

| 版本 | 发布时间 | 参数规模 | 多模态 | 上下文 | 关键特性 |
|------|----------|----------|--------|--------|----------|
| Gemma 1 | 2024.02 | 2B, 7B | 否 | 8K | 基础开源LLM |
| CodeGemma | 2024.06 | 2B, 7B | 否 | 8K | 代码专用 |
| Gemma 2 | 2024.06 | 2B, 9B, 27B | 否 | 8K | 架构创新 |
| Gemma 3 | 2025.03 | 1B, 4B, 12B, 27B | **是** | **128K** | 多模态+长上下文 |

### 6.2 Gemma 1（2024年2月）

**论文**：*Gemma: Open Models Based on Gemini Research and Technology*（arXiv:2403.08295）

**架构**：
- Decoder-only Transformer
- 继承Gemini Pro/Ultra的核心架构motif
- Multi-Head Attention
- RoPE位置编码
- GeGLU激活函数
- RMSNorm

**训练**：
- 从Gemini训练流程中衍生
- 使用高质量预训练数据
- SFT + RLHF后训练

**性能**：
- Gemma 7B在MMLU达到64.3%
- HumanEval pass@1: 32.3%
- 同规模开源模型中最佳

### 6.3 Gemma 2（2024年6月）

**论文**：*Gemma 2: Improving Open Language Models at a Practical Size*（arXiv:2408.00118）

**核心架构创新**：

**1. 交替Local/Global注意力（Alternating Local-Global Attention）**：
- **Local Attention层**：滑动窗口大小4096 tokens
- **Global Attention层**：全注意力范围8192 tokens
- 两种层交替排列，兼顾效率与全局信息
- 减少了全序列注意力的计算开销

**2. Logit Soft-Capping**：
- 在attention logits上应用soft-capping（tanh压缩）
- 防止attention分数过大导致的数值不稳定
- 提升训练稳定性

**3. 知识蒸馏（Knowledge Distillation）**：
- 从更大的Gemini模型蒸馏知识
- 蒸馏作为核心训练信号（而非可选增强）
- 实现了小模型超越同规模独立训练模型的性能

**配置详情**

| 模型 | 层数 | d_model | n_heads | KV_heads | FFN | 参数量 |
|------|------|---------|---------|----------|-----|--------|
| Gemma 2 2B | 26 | 2304 | 8 | 4 | 9216 | 2.6B |
| Gemma 2 9B | 42 | 3584 | 16 | 8 | 14336 | 9.2B |
| Gemma 2 27B | 46 | 4608 | 32 | 16 | 36864 | 27.2B |

### 6.4 Gemma 3（2025年3月）

**论文**：*Gemma 3 Technical Report*（arXiv:2503.19786）

[Gemma 3 技术报告](https://arxiv.org/abs/2503.19786) 区分了 1B 文本版本与支持图像输入的 4B、12B、27B 版本。后者采用 SigLIP 视觉编码器，并通过 Pan & Scan 处理需要保留局部细节的图像。将长文档页面整体缩放到固定尺寸容易丢失小字，附加裁剪区域可以保留局部细节，但也会增加视觉词元和推理开销。

通用文本能力与视觉输入质量需要分别考察。对同一张含有小字的图表，可以先提供完整转录，观察模型能否根据数字推理，再从图像输入时的结果判断识别阶段带来的变化。若更多裁剪只改善读数、未改善数值关系判断，继续增加像素预算的收益就会受到语言推理环节限制。

### 6.5 2025–2026：Gemma 开放权重分出生成、扩散与表示学习路线

Google 近期新增的开放模型不是一串同构的“Gemma 新版本”。其中既有通用生成基座，也有任务专门化微调、文本扩散模型和非生成式 embedding 模型。比较它们时先看**输出对象**和**系统中承担的环节**，不要把基准分数或参数规模拼成单一排行榜。

截至 2026-10-29，Google DeepMind [官方模型卡目录](https://deepmind.google/models/model-cards/)在 Gemma 的开放模型栏目列出 EmbeddingGemma 2（10 月 6 日更新）、DiffusionGemma（6 月 10 日）和 Gemma 4（4 月 2 日）为最近的系列发布。下表按学习主线挑选代表性分支，并非 Google 所有开源项目的全量清单；例如模型卡目录按专门用途分组的机器人模型不自动等同于开放权重。

| 型号 / 发布节点 | 模型类型与主要用途 | 公开机制或规格 | 证据性质 |
|---|---|---|---|
| **Gemma 4**（2026-04-02） | 开放权重通用模型家族 | E2B、E4B、26B A4B MoE、31B Dense；小型型号强调端侧多模态，较大型号面向推理和微调；官方称 Apache 2.0 | 发布博客和模型卡自述；不等于训练数据和所有模型组件均开源。[发布说明](https://blog.google/innovation-and-ai/technology/developers-tools/gemma-4/) |
| **Gemma 4 12B**（2026-06-03） | Gemma 4 的中型多模态变体 | 官方发布稿称视觉和音频输入直接接入 LLM 主干，不使用传统独立多模态编码器；这是发布稿层级的结构描述 | Google 发布博客；Apache 2.0。[发布说明](https://blog.google/innovation-and-ai/technology/developers-tools/introducing-gemma-4-12b/) |
| **Gemma 4 QAT checkpoints**（2026-06） | 既有型号的量化感知训练变体 | 训练时模拟量化，以降低端侧压缩后的质量损失 | 检查点与部署变体，不是新的模型架构代际。[QAT 发布说明](https://blog.google/innovation-and-ai/technology/developers-tools/quantization-aware-training-gemma-4/) |
| **FunctionGemma**（2025-12-18） | 270M 级函数调用专门模型 | 基于 Gemma 3 270M 微调，把自然语言映射为结构化 API / OS 动作；官方示例强调还需针对应用微调 | Google 发布博客和模型卡；属于边缘 Agent 的专用分支，不代表通用 Gemma 指令模型天然具备相同工具可靠性。[官方说明](https://blog.google/innovation-and-ai/technology/developers-tools/functiongemma/) |
| **TranslateGemma**（2026-01-15） | 翻译专门模型系列 | 4B / 12B / 27B，基于 Gemma 并经翻译任务定向训练 | Google 发布说明与官方权重；报告结果是厂商指定评测上的作者数据。[官方说明](https://blog.google/innovation-and-ai/technology/developers-tools/translategemma/) |
| **MedGemma 1.5**（2026-01-15） | 医学文本 / 影像专门模型 | 4B；官方发布范围包括 CT/MRI 体数据、病理切片、纵向 X 光分析与报告抽取 | 属 HAI-DEF 开放模型生态，使用条款不同于通用 Gemma Apache 2.0；属于下游开发起点，不是临床诊断系统。[官方说明](https://blog.google/intl/en-in/company-news/from-seed-to-scale-partnering-with-indias-startups-to-build-the-ai-future/) |
| **DiffusionGemma 26B A4B**（2026-06-10） | 实验性文本扩散生成模型 | 26B 总参数 / 3.8B 激活；自回归 encoder 处理 prompt 并缓存 KV，双向 denoiser 迭代修订 256-token canvas，定稿块再作为下一块上下文 | Google 官方博客、开发指南与模型卡；Apache 2.0。模型卡称整体输出质量低于标准 Gemma 4；“最高 4×”是低批量、指定 GPU 配置下的作者报告，不能泛化到高并发服务。[DiffusionGemma 模型卡](https://ai.google.dev/gemma/docs/diffusiongemma/model_card) · [扩散语言模型专题](../../LLM/DiffusionLM/report.md) |
| **EmbeddingGemma 2**（2026-10-06 发布；arXiv v1 于 10-27 提交） | 多模态 embedding 模型，输出向量而非生成文本 | 文本、代码、图像、视频、音频映射到共享空间；论文报告约 744M 参数，官方模型卡四舍五入为 740M；支持模块化编码器和 Matryoshka 向量截断 | 官方模型卡称 Apache 2.0；技术报告已做[逐篇精读](papers/2610.37364-embeddinggemma2.md)。它属于检索 / 表征线，不能当成 Gemma 生成模型能力的证据。[官方发布说明](https://blog.google/innovation-and-ai/technology/developers-tools/embeddinggemma-2/) |

#### Gemma 4 的自回归草稿如何节省第二次预填充

[Gemma 4 的多词元预测研究](../../Infra/SpeculativeDecoding/papers/2611.25813-g-mtp.md) 使用一个反复调用的四层草稿头。主模型已读完整个提示，草稿头直接向其最后可用的局部和全局键值发出查询。它接收刚由主模型选出的词和相应前缀表示，随后每步把自己刚预测的词与隐藏表示送回输入。历史缓存可以保持固定，查询内容随草稿轨迹演进。E2B 和 E4B 再将庞大词表划为等大小的簇，先判断哪些簇值得读取，再细分其中的词。这个设计减少了重复编码和词表投影，但每一步依然依赖前一步选出的词。

[原文 §5、表 4](https://arxiv.org/html/2611.25813v1#S5.T4)在 Gemma 4 E4B 上比较两项领域适配。只更新主干后，目标在专业数据上的下一词预测更准确，旧草稿的块效率却下降。联合训练或重新蒸馏草稿能够恢复相当部分效率。模型的预测能力和两条计算路径之间的契合程度因而应分别观察。与并行更新画布的 DiffusionGemma 相比，这条路线保留自回归目标并减少昂贵的目标调用次数。

这些分支至少分成三类：**生成模型**回答或生成内容；**DiffusionGemma**研究并行去噪、块提交与自修订；**EmbeddingGemma 2**学习跨模态检索表示。它们共享 Gemma 家族背景，但任务目标、训练损失、输出接口和评测集都不同。Function/Translate/Med 等专用模型则主要体现对数据和目标任务的定向适配。许可证也应按各模型卡逐一确认，不能用“Gemma”这个家族名推断所有模型条款一致。

---

## 7. 跨代技术演进：公开证据呈现的几条路线

### 7.1 从规模化训练到多模态训练

PaLM 的研究问题是如何把稠密语言模型扩展到大规模 TPU 系统；Gemini 1.0 报告将重点转向多模态混合训练。两者并非简单的“旧架构被新架构替代”：训练数据、模型接口、并行系统与评测目标都发生变化。Gemini 1.0 论文可支持联合多模态训练的判断，但没有证明这种训练消除了模态间的对齐问题，也没有公开所有产品变体的具体结构。

### 7.2 Gemini 1.5：长上下文不只是扩大窗口

Gemini 1.5 的研究将稀疏计算、多模态长序列训练和检索评测放在一起。读这一代时要拆开看：MoE 影响每 token 激活哪些前馈参数；长序列增加注意力与缓存成本；needle retrieval 只测特定位置线索能否被找回。窗口上限、每 token 计算量和任务质量属于不同问题，不能把一个实验的高召回率解释成“长上下文已经解决”。

### 7.3 后续 Gemini：从推理接口看系统，而非猜内部算法

Gemini 2.5 及之后的报告与模型卡越来越强调 thinking / effort 设置、工具调用、多步任务和多模态生成。对学习者而言，值得比较的是模型得到多少推理预算、能否调用哪些工具、任务如何判定成功，以及结果来自模型卡自测还是独立评测。产品接口中可见的“思考级别”不是内部推理算法的完整描述；“Agent”也需拆成规划、状态观察、工具执行和错误恢复等可测环节。

### 7.4 Gemma：开放权重带来的另一种研究可见性

Gemma 支线提供可下载权重及各型号自己的模型卡、技术报告，因而读者可直接学习小模型、专用模型、扩散解码与多模态 embedding 的设计。它与 Gemini 同属 Google 研究生态，但可见的开源权重不能补足 Gemini 闭源型号未披露的架构细节。近期分支见 §6.5。

### 7.5 读技术与硬件协同的证据

PaLM/Gemini 论文和 Google 的基础设施材料说明 TPU、JAX、Pathways 在大规模训练中的作用；但“某型号在某代 TPU 上训练”不足以证明模型结构已经针对某硬件做了特定联合优化。除非论文披露并比较并行策略、通信瓶颈或硬件消融，报告应把训练平台和架构协同分开写。

---

## 8. 关键创新点总结

### 8.1 这条研究线目前能支持的综合判断

1. **多模态首先是训练与接口问题，不是一个标签。** Gemini 1.0 技术报告描述联合多模态训练，但也公开视觉与音频的输入处理组件；后代产品支持更多输入/输出，公开材料并未因此揭示同一套内部实现。
2. **长上下文能力必须连同任务协议阅读。** Gemini 1.5 的合成检索结果展示远距离线索可被利用，但上下文窗口上限、needle recall 与真实长文档推理是不同问题；不能把定点检索分数概括成普遍“近乎完美”。
3. **稀疏计算与长上下文是两条相交的成本轴。** MoE 主要改变每 token 激活的参数子集，序列长度仍影响注意力、缓存与通信；公开材料没有证明一个机制消除了另一类成本。
4. **推理与 Agent 能力应按可观察的任务和预算分析。** 模型卡提供的 effort、工具配置和 benchmark 条件可用于理解系统行为；它们不等同于已披露的内部思维算法或通用自主规划机制。
5. **Gemma 是相邻的开放权重研究线。** Gemma 技术报告和模型卡能讨论具体模型的训练、结构与适用边界；不能将其规格泛化到闭源 Gemini。

### 8.2 跨厂商比较的读法

| 比较问题 | 建议比较的证据 | 不宜直接得出的结论 |
|---|---|---|
| 多模态路线 | 具体技术报告对训练目标、输入编码和生成接口的描述 | 不能仅凭“原生”一词判定不存在编码器或对齐阶段 |
| 上下文能力 | 同一任务协议、输入长度、检索位置和推理预算下的结果 | 不能把产品上下文窗口当成真实长文档推理质量 |
| 推理与 Agent | 明确工具、预算、成功判据和独立评测条件的任务结果 | 不能把 thinking 档位或厂商演示直接解释成通用自主规划算法 |
| 开放程度 | 权重、数据、代码和许可分别检查 | 不能用“开源 / 闭源”一个标签概括整个模型生态 |

跨厂商比较的单位应是具体模型、版本、任务与协议，而不是公司路线概述。Gemini、GPT 与 Llama 的开放方式、模态接口和推理系统都随型号变化；表格只给出比较维度，不把异质结果强行排位。

---

## 9. Gemini 4 Argon（2026-09/10）：稀疏 MoE、长解码与评测边界

> 模型以 stable ID `gemini-4-argon` 提供；本节依据 Google 官方模型卡、Gemini API 模型说明和官方发布公告。官方来源没有公开权重 revision 或完整参数规模，本节不推断这些数值。

### 9.1 发布和研究对象

Google DeepMind 于 2026-09-30 宣布 Gemini 4 Argon 向 Fairwind 网络安全合作方有限开放；2026-10-13 的公告再称向开发者、企业和订阅用户全球开放。两日表示分阶段发布，不是日期冲突。API 模型页标注模型 ID `gemini-4-argon`，stable，页面最近更新于 2026-10-14。

### 9.2 可确认的技术特征

- **架构**：Google 模型卡称 Argon 是基于 Transformer 的稀疏 MoE，支持文本、视觉和音频输入；参数总量、专家数和路由细节未披露。模型卡提及用强化学习训练多步推理、问题求解和定理证明数据，但未给这些环节的完整消融，因此不能把能力提升归因给某一训练步骤。
- **输入与上下文**：Gemini API 模型页列出文本、图像、视频、音频和 PDF 输入，文本输出；统一上下文预算为 1,048,576 tokens。同步请求的最大输出为 65,536 tokens；长解码模式可继续到 1M 上限减去输入占用。thinking level 提供 low、medium、high。
- **训练实现**：模型卡披露训练使用 TPU、JAX 与 ML Pathways；没有披露参数规模、集群规模或训练算力，不能据此比较训练效率。

这组披露显示研究重点放在稀疏模型、多步推理与长生成，但目前公开材料没有给出专家路由、训练阶段消融或同算力对照；这是一项证据缺口，不能用 MoE 的一般理论替代该模型的实验证据。

### 9.3 评测结果应如何读

Google 模型卡给出若干结果。下表只保留能帮助理解任务范围的代表性数据；它们都是厂商公布的评测结果，本报告没有独立复跑。

| 能力 | 结果 | 条件与边界 |
|---|---:|---|
| 长上下文 GraphWalks | 84.2 F1 | 200 道 256K–1M tokens 的 BFS 题；Google 自行运行。分数不等于对任意百万 token 文档都能可靠检索。 |
| DeepSWE v1.1 | 77.9% | Gemini 结果使用 mini-swe agent harness；竞品结果来自各自公开榜单或系统卡，不能当作完全相同的运行环境。 |
| Terminal-Bench 4.0 | 57.4% | Gemini 结果由 Google 自行运行；其他模型按公开榜单报告。 |
| Vals Index | 68.9% | 取自 Vals AI；属于该套知识工作任务的结果，不代表通用能力总分。 |

Google 的评测方法说明：除特别注明外，Argon 结果为 pass@1，并使用最高 thinking setting；小规模基准会对多次试验取平均。其他模型结果除特别注明外多数来自厂商自报。因而这些数字适合了解 Argon 在指定任务和设置下的表现，不能直接读成同条件排行榜。GraphWalks 的百万级长上下文结果覆盖 200 道题，仍需与真实长文档和跨文档任务分开判断。

### 9.4 尚不能确认的结论

- 官方材料没有披露总参数、激活参数、专家数量、路由机制或训练算力；不写“超大规模”具体数字。
- 官网支持视频等输入模态，但没有披露各模态的内部编码器、训练混合比例或逐模态消融；产品输入能力不能还原模型结构。
- Vals Index 等厂商页面及模型卡给出的分数没有在本研究中独立复现。Google 内部工程任务结果也不等于外部仓库的可复现实验。
- 1M 是统一输入/思考/输出预算，长解码也会消耗同一预算；它是接口上限，不代表模型在满长度时保持相同准确率或延迟。

本节依据的固定页面和读取范围见[官方 Gemini 4 Argon API 模型页](https://ai.google.dev/gemini-api/docs/models/gemini-4-argon)、[Google DeepMind 模型卡](https://deepmind.google/models/model-cards/gemini-4-argon/)、[模型评测方法](https://deepmind.google/models/evals-methodology/gemini-4-argon)、[9 月 30 日有限开放公告](https://blog.google/innovation-and-ai/models-and-research/gemini-models/gemini-4-argon/)及[10 月 13 日全球开放公告](https://blog.google/innovation-and-ai/models-and-research/gemini-models/introducing-gemini-4-argon/)。

---

### 9.5 2026-07–10 更新：Flash 迭代与 Gemini 4 Argon 的披露边界

截至 2026-10-23，Google DeepMind 的模型卡目录新增 Gemini 3.6、3.7、3.8 Flash 与 Gemini 3.8 Audio。Gemini 3.8 Flash 模型卡将其明确描述为基于 Gemini 3.7 Flash，支持文本、图像、音频和视频输入、最高 1M token 上下文与 64K 输出；卡片说明可调 effort 用于控制质量、成本与延迟。该卡提供若干 agentic coding、knowledge work、computer-use、长上下文等基准结果，但指出部分安全自动评估已更新、不可直接与旧卡分数比较。此证据支持产品级能力与评测口径，不能推出 3.8 的全新底层架构或训练配方。

Gemini 4 Argon 的官方模型卡（2026-10-13）公布 2026 年 10 月多项软件工程、知识工作、科学、长上下文、计算机使用和多模态评测，并链接到单独的方法说明。其结果在同一张表中列出对手，但比较仍受各基准的工具、预算、版本和评分条件约束；不能简化为单一“总排名”。官方卡没有公开 Argon 参数规模、权重、专家数或完整训练流程。本节 §9.1–§9.4 的发布信息与架构限制仍适用。

本条目所称“Gemini 系列”也包括 §6 的 Gemma 开放模型支线。官方模型卡目录将 Gemma 列为开放模型，并列出 Gemma 4（2026-04）、DiffusionGemma（2026-06）与 EmbeddingGemma 2（2026-10）；它们与 Gemini 4 Argon 属不同发布线，不能用 Gemma 模型卡推断闭源 Gemini 的架构。

一手材料：[Gemini 3.8 Flash 模型卡](https://deepmind.google/models/model-cards/gemini-3-8-flash/)、[Gemini 4 Argon 模型卡](https://deepmind.google/models/model-cards/gemini-4-argon/)、[Google DeepMind 模型卡目录](https://deepmind.google/models/model-cards/)。

## 10. 参考文献

1. Chowdhery, A., et al. (2022). **PaLM: Scaling Language Modeling with Pathways.** arXiv:2204.02311. JMLR 2023.

2. Anil, R., et al. (2023). **PaLM 2 Technical Report.** arXiv:2305.10403.

3. Gemini Team (2023). **Gemini: A Family of Highly Capable Multimodal Models.** [arXiv:2312.11805v1](https://arxiv.org/abs/2312.11805v1)，2023-12-19；相关方法与评测定位见 §2、§4、§5.1.1、§5.1.5 和附录 §9.1。

4. Gemini Team (2024). **Gemini 1.5: Unlocking multimodal understanding across millions of tokens of context.** arXiv:2403.05530.

5. Gemini Team (2025). **Gemini 2.5: Pushing the Frontier with Advanced Reasoning, Multimodality, Long Context, and Next Generation Agentic Capabilities.** arXiv:2507.06261.

6. Gemma Team (2024). **Gemma: Open Models Based on Gemini Research and Technology.** arXiv:2403.08295.

7. Gemma Team (2024). **Gemma 2: Improving Open Language Models at a Practical Size.** arXiv:2408.00118.

8. Gemma Team (2025). **Gemma 3 Technical Report.** arXiv:2503.19786.

9. CodeGemma Team (2024). **CodeGemma: Open Code Models Based on Gemma.** arXiv:2406.11409.

10. Shazeer, N., et al. (2017). **Outrageously Large Neural Networks: The Sparsely-Gated Mixture-of-Experts Layer.** ICLR 2017.

11. Lepikhin, D., et al. (2020). **GShard: Scaling Giant Models with Conditional Computation and Automatic Sharding.** arXiv:2006.16668.

12. Fedus, W., et al. (2021). **Switch Transformers: Scaling to Trillion Parameter Models with Simple and Efficient Sparsity.** arXiv:2101.03961.

13. Du, N., et al. (2022). **GLaM: Efficient Scaling of Language Models with Mixture-of-Experts.** ICML 2022.

14. Zoph, B., et al. (2022). **ST-MoE: Designing Stable and Transferable Sparse Expert Models.** arXiv:2202.08906.

15. Barham, P., et al. (2022). **Pathways: Asynchronous Distributed Dataflow for ML.** MLSys 2022.

16. Google Blog (2024). *Introducing Gemini 2.0: our new AI model for the agentic era.* blog.google, December 2024.

17. Google Blog (2025). *Gemini 2.5: Our most intelligent AI model.* blog.google, March 2025.

18. Google Blog (2025). *A new era of intelligence with Gemini 3.* blog.google, November 2025.

19. Google DeepMind (2026). *Gemini 4 Argon Model Card* and *Model evaluation: Approach, methodology & results*, checked 2026-10-22.

20. Google AI for Developers (2026). *Gemini 4 Argon model documentation*, model ID `gemini-4-argon`, page last updated 2026-10-14.

21. Google Blog (2026). *Gemini 4 Argon* (limited rollout, 2026-09-30; global availability, 2026-10-13).
22. Google DeepMind (2026). *Gemini 3.8 Flash Model Card*, published 2026-09-02; *Gemini 4 Argon Model Card*, published 2026-10-13; model card catalogue checked 2026-10-23.

19. Google Cloud Blog (2024). *Trillium TPU is GA.* cloud.google.com/blog, 2024.

20. Google DeepMind (2026). **Gemini 3.1 Pro / Deep Think Model Card.** deepmind.google/models.

21. Google Blog (2026). *Gemini 3.5 Flash: Our fastest model for coding and agents.* blog.google, May 2026.

22. Google Blog (2026). *Gemini Omni Flash: Native video generation comes to YouTube Shorts.* blog.google, May 2026.

23. Hassabis, D. (2025). *Our vision for building a universal AI assistant.* blog.google/technology/google-deepmind.

---

*本报告基于公开论文、技术报告、博客文章及API文档撰写。由于Google对Gemini部分架构细节（如精确参数量、专家数量等）未完全公开，相关推断均已标注。*
