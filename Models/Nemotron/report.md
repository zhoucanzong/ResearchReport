---
date: 2026-12-31
display_name: Nemotron
---

# NVIDIA Nemotron 系列研究脉络

> 本文梳理 2024 年至 2026 年 11 月的代表性研究。训练路线关注合成反馈、模型压缩与任务适配，推理路线比较长序列状态、稀疏专家和 [Bolt 的小模型并行草稿](papers/2611.20771-nemotron35-bolt.md)。

---

## 一、从反馈生成到长序列执行

Nemotron 的研究可以按训练和推理中反复出现的三项约束来理解。第一项是监督供给。人工能够提供高质量偏好，但难以覆盖模型生成的所有情形，Nemotron-4 340B 因而研究由模型生成并筛选训练样本。第二项是部署约束。Llama-Nemotron 尝试在既有模型中替换计算模块，再以蒸馏恢复精度。第三项是生成长序列时不断增长的历史访问成本。Nemotron-H 和 Nemotron 3 将部分历史改用递归状态表示，保留少量注意力层以支持直接检索。

这三项约束在长程工具任务中相遇。一次成功执行可以提供监督轨迹，也会产生很长的工具返回记录。处理输入、连续解码与并行验证各自占据的时间随任务改变。因此，模型在长回答任务上吞吐较高，在大批量文档预填充时仍可能落后。第 3–5 节结合具体配置分析这种差异。第 8 节把它延伸到两种任务，比较软件工程中增加尝试次数的收益与交互式对话中缩短等待的条件。

## 二、模型演进时间线

| 时间 | 模型 / 论文 | 核心定位 | 关键创新 |
|------|------------|---------|---------|
| 2024-02 | **Nemotron-4 15B** (arXiv:2402.16819) | 中型 Dense 基座模型 | 预训练数据配方与评估基准 |
| 2024-06 | Nemotron-4 340B（arXiv:2406.11704） | 合成数据生成 | 生成候选、偏好排序与监督微调 |
| 2025-03 | **Llama 3.1 Nemotron Nano 8B** | 端侧高效推理模型 | 基于 Llama 3.1 蒸馏 + 优化 |
| 2025-03 | **Llama 3.3 Nemotron Super 49B** | 中型推理模型 | 基于 Llama 3.3 改进 |
| 2025-03 | **Llama 3.1 Nemotron 70B Instruct** | 指令遵循模型 | 长上下文、工具使用 |
| 2025-04 | **Llama 3.1 Nemotron Ultra 253B** | 大型推理模型 | 企业级复杂推理 |
| 2025-04 | **Nemotron-H** (arXiv:2504.03624) | 混合架构基座模型 | Mamba + Transformer 混合、FP8 训练、MiniPuzzle 压缩 |
| 2025-05 | **Llama-Nemotron** (arXiv:2505.00949) | 异构推理模型家族 | 动态推理切换、RL 训练、开源 Post-Training Dataset |
| 2025-08 | Nemotron Nano 2（arXiv:2508.14444） | 推理模型 | Mamba-2 与注意力结合，研究长输出吞吐 |
| 2025-08 | **Nemotron Nano 9B v2** | Nano 迭代版 | 知识截止 2024-09，多语言与推理增强 |
| 2025-12 | **Nemotron 3 Nano**（专报2512.20848；家族白皮书2512.20856） | 混合Mamba/MoE基座 | 初始BF16/FP8 checkpoint；不能套用Super/Ultra组件，见§3.4 |
| 2026-03-11 | **Nemotron 3 Super**（120B/12B） | 多agent基座 | 官方确认1M；评测条件待补，见§3.4 |
| 2026-03 | **Nemotron 3 子系列** | 垂直领域扩展 | Speech、RAG、Safety、VoiceChat、Omni |
| 2026-03 | **Nemotron Coalition** | 开放联盟 | 联合 Black Forest Labs、Cursor、LangChain、Mistral 等八大实验室 |
| 2026-06-04 | Nemotron 3 Ultra（550B/55B） | 混合 Mamba/LatentMoE 基座 | 吞吐随输入和输出长度变化，见第 5 节 |
| 2026-10 | Nemotron 3.5 Super、Lightning | 长上下文和工具任务 | 专项训练、长上下文恢复与递归多词元预测 |
| 2026-11 | [Nemotron 3.5 Bolt E4B 4GB](papers/2611.20771-nemotron35-bolt.md) | 基于 Gemma-4-E4B-it 的交互式助手 | 对话后训练、目标模型量化与 DFlash 并行草稿 |

---

## 三、分代技术详解

### 3.1 第一代：Nemotron-4 系列（2024）—— 合成数据驱动的对齐范式

#### Nemotron-4 15B（2024-02）
- **论文**：*Nemotron-4 15B Technical Report* (arXiv:2402.16819)
- **定位**：中型 Dense Transformer 基座模型，探索预训练数据配方
- **规模**：15B 参数，训练数据细节公开

#### Nemotron-4 340B（2024-06）
- **论文**：*Nemotron-4 340B Technical Report* (arXiv:2406.11704)
[Nemotron-4 340B 技术报告](https://arxiv.org/html/2406.11704v1) 区分基座、指令模型和奖励模型。指令模型为给定任务生成候选，奖励模型依据偏好对候选评分，筛选后的样本可继续用于监督或偏好微调。每轮生成器改变时，可供挑选的候选分布也随之改变。若评分器偏好某种表面风格，反复筛选可能放大这一偏好，因而需要保留独立的人工评价。

论文合成数据章节报告，监督微调与偏好微调所用数据中超过 98% 经合成获得。作者还使用约两万条人工标注，其中约一万条用于监督微调，约一万条 HelpSteer2 数据用于奖励模型训练和偏好微调。少量人工数据会通过评分器影响大量合成样本的取舍，因此样本量占比无法直接衡量人工判断对训练的贡献。

---

### 3.2 第二代：Llama-Nemotron 系列（2025-03~05）—— 基于 Llama 的高效推理改进

2025 年初，NVIDIA 基于 Meta Llama 3.1/3.3 基座，通过**神经架构搜索（NAS）**、**知识蒸馏**、**持续预训练**和**大规模强化学习**，推出了一系列改进模型：

| 模型 | 发布时间 | 基座 | 规模 | 核心能力 |
|------|---------|------|------|---------|
| Llama-3.1-Nemotron-Nano-8B-v1 | 2025-03-18 | Llama 3.1 8B | 8B | 端侧高效推理 |
| Llama-3.1-Nemotron-70B-Instruct | 2025-03-18 | Llama 3.1 70B | 70B | 指令遵循、长上下文 |
| Llama-3.3-Nemotron-Super-49B-v1 | 2025-03-18 | Llama 3.3 70B | 49B | 模块替换与恢复训练 |
| Llama-3.1-Nemotron-Ultra-253B-v1 | 2025-04-07 | Llama 3.1 405B | 253B | 模块替换与恢复训练 |

#### Llama-Nemotron 的局部替换与整体恢复

[Llama-Nemotron §2.1–2.2、图 3](https://arxiv.org/html/2505.00949v1#S2.SS1) 给出 Super 和 Ultra 的压缩路径。Puzzle 框架为原模型中各个 Transformer 块准备多个备选模块。每个候选通过局部蒸馏逼近原模块的输入输出关系，同时记录时延、显存和精度等特征。搜索阶段根据部署约束决定各层使用哪种候选。这样可以在容易近似的层节省资源，给替换代价较大的层保留更多计算。

候选在原模型产生的输入上表现良好，组合后仍会面对分布变化。前一层的微小近似误差会改变后一层实际收到的隐藏状态，多个局部替换可能放大这种偏差。作者随后使用知识蒸馏与持续预训练恢复模块之间的配合。这个阶段说明了为什么只按每个模块单独测得的误差选择组合还不够。

后训练进一步混合普通指令与推理轨迹，借助数学和科学任务上的强化学习与偏好对齐调整行为。动态推理开关通过系统指令控制是否详细推理。模块替换改变的是每一步的计算，推理模式改变的则是完成答案需要生成的步数。比较请求耗时需要同时记录这两项。

---

### 3.3 第三代：Nemotron-H / Nano 2（2025-04~08）—— 混合 Mamba-Transformer 架构

#### Nemotron-H（2025-04，arXiv:2504.03624）
- **论文**：*Nemotron-H: A Family of Accurate and Efficient Hybrid Mamba-Transformer Models*
- **定位**：探索 Mamba 线性复杂度与 Transformer 精确注意力融合的混合架构
- **模型规模**：
  - **Nemotron-H-8B**：8B 参数
  - **Nemotron-H-56B-Base**：56B 参数（FP8 训练）
- **Nemotron-H-47B-Base**：从 56B 版本经 MiniPuzzle 压缩得到。
- **架构设计**：
  - 用 **Mamba 层**替换大部分自注意力层（约 8% 层保留注意力）
  - 保留少量注意力层用于精确长程依赖建模
  - 无位置编码，使用 RMSNorm，独立嵌入/输出层权重
- **核心创新**：
- **MiniPuzzle** 结合结构压缩与知识蒸馏，将 56B 模型压缩至 47B。
  - **FP8 训练**降低部分矩阵运算的数值精度，累积误差需在相同数据和训练预算下与 BF16 对照。
  - **视觉语言扩展**：Nemotron-H-8B/56B-VLM，采用 NVLM-D 架构，用于 Cosmos-Reason1 等物理 AI 推理
  - **性能**：论文在指定模型、精度、硬件与长度设置中比较同规模 Transformer（Qwen-2.5、Llama-3.1），并报告了最高 3 倍推理速度；这是该报告测试范围内的结果，不代表任意部署设置都能达到该倍数。

#### Nemotron Nano 2（2025-08，arXiv:2508.14444）
- **论文**：*NVIDIA Nemotron Nano 2: An Accurate and Efficient Hybrid Mamba-Transformer Reasoning Model*
- **定位**：Nemotron-H 的推理专用增强版，面向端侧和高效推理场景
- **基座**：Nemotron-Nano-12B-v2-Base（62 层：6 注意力 + 28 FFN + 28 Mamba-2）
- **核心改进**：
  - **20 万亿 tokens 预训练**：使用 Warmup-Stable-Decay 学习率调度，FP8 精度
- **128K 长上下文扩展**：持续预训练阶段增加序列长度。
  - **数据集升级**：Nemotron-CC-v2（新增 8 组 CommonCrawl 快照、15 语言合成 QA）、Nemotron-CC-Math-v1（133B 数学 tokens）
  - **剪枝与对齐**：从 12B Base 剪枝得到 9B 模型，再经对齐训练
[Nano 2 图 1](https://arxiv.org/html/2508.14444v1) 在单张 A10G、BF16 下比较 Qwen3-8B，作者在以长输出为主的负载中报告最高 6.3 倍吞吐。解码按词元重复访问历史，固定大小的状态在长输出中可以反复复用。若请求的大部分时间消耗在输入预填充，连续递推的收益占比就会改变，第五节的 Ultra 实验给出了负载变化的另一组证据。

---

### 3.4 Nemotron 3：Nano、Super 与 Ultra 分开取证

#### 3.4.1 初始 Nano 与家族规划

NVIDIA 2025-12-15 家族页发布 Nano，并把 Super / Ultra 列为后续计划；`2512.20856` 是**家族白皮书**，Nano 专门技术报告是 **`2512.20848`**。前者的未来配置不能当作 Nano 已采用的组件清单。[N1,N2]

Nano 专门报告写 25T tokens 预训练，后训练包括 SFT、RLVR、RLHF；公开初始 checkpoint 为 BF16 及由 BF16 经 PTQ 得到的 FP8。家族白皮书把 LatentMoE、MTP、NVFP4 训练分配给 Super / Ultra；因此，不能把“原生NVFP4训练 + LatentMoE + MTP”组合归给 Nano。后续另有 NVFP4 推理权重，不等于初代用了同样精度预训练。[N1 Abstract/§2.2–2.4；N2 §1、§4]

参数也有口径差异：模型卡的产品规格是30B总 / 3.5B激活，家族页细分为31.6B总 / 3.2B激活（含embeddings为3.6B）。引用应标明出处与是否含嵌入，不能把不同四舍五入值当作不同checkpoint。[N1官方家族页；N3 Nano Model Description]

#### 3.4.2 Super

2026-03-11 官方公告确认 Super 为 **120B 总参 / 12B 激活、1M context**，定位在多 agent 工作负载；LatentMoE、MTP 与 NVFP4 配方需以对应技术报告为界。[N4] 公开公告确认 Super 的参数与定位，但缺少完整技术报告和评测 harness 的 SWE-bench 60.47% 与无日期的 Intelligence Index 36 不作为可比较成绩；Nano 的后训练细节也不能逐项继承给 Super。

#### 3.4.3 Ultra

Ultra 的 BF16 模型卡列出总参数 550B、每词元激活 55B、上下文上限 1M。模型于 2026 年 6 月 4 日发布，专门技术报告于 6 月 12 日提交。[N5,N6]

Ultra 使用 Mamba-2、MoE 与少量 Attention 交错，并带 LatentMoE 和共享权重的 MTP。原文表1给出108层、64个Q heads、2个KV heads、每层512 experts选22、latent维2048、2个共享权重MTP层；这些是 **Ultra 的配置**，不统称整个 Nemotron 家族固定规格。[N6 §2.1–2.2、表1]

## 四、训练和量化：区分阶段与模型

| 对象 | 公开训练与量化信息 | 不应混淆的模型边界 |
|---|---|---|
| 初始 Nano | 25T预训练；后训练后BF16→FP8 PTQ；选择性保留敏感层较高精度 | 不等同于全程NVFP4预训练，也不能将Ultra的20T训练数字套给Nano [N2] |
| Super | 家族白皮书和发布公告支持原生NVFP4、LatentMoE与MTP方向 | 具体优化器和训练token数未在这些来源中披露 [N1,N4] |
| Ultra | 20T预训练，**15T + 5T**两阶段；NVFP4采用混合精度，部分网络保留高精度 | 不能与“前20T+后5T”或全系列共用同一优化器/学习率表混为一谈 [N6 §1、§2.2] |

Ultra 的NVFP4不是所有张量都四位。原文保留末段网络和若干敏感投影等高精度。§2.2 / 图3从5T、10T、16T检查点分支切BF16再训练74B tokens，比较训练loss gap；作者给出平均低于0.4%的差距。这是分支训练损失代理，**不是所有任务准确率损失<1%**。原文还明确切BF16没有解决所讨论的训练发散，不能据小loss gap声称低精度不会发散。

Nano 的FP8也有任务差异。表4的MMLU-Pro从78.30到78.10，TauBench V2 airline从48.00到44.79；总体约99%的中位数恢复不能改成逐任务无损。§4.3和图11对attention、Mamba层与KV cache做选择性量化，体现的是精度与可用batch的取舍。[N2]

## 五、效率证据：保留运行条件与失败运行点

### 5.1 Nano 的吞吐不是裸 tok/s

Nano专门报告图1的比较是**单H200、8K输入/16K输出**，每个模型在vLLM与TRT-LLM中取较好实现。Nano与Qwen3使用FP8权重/激活，GPT-OSS使用mxfp4权重、BF16激活；作者报告相对Qwen3-30B-A3B-Thinking-2507为3.3倍，相对GPT-OSS-20B为2.2倍。不同精度与引擎选择必须伴随引用，不能称为单一架构的隔离增益。[N2 图1、§1]

### 5.2 Ultra 最大吞吐与单用户延迟分开

Ultra 报告图 1 在 GB200、NVFP4、8K 输入与 64K 输出的条件下比较最大吞吐。作者报告 Ultra 相对于 GLM-5.1、Kimi-K2.6 和 Qwen3.5 分别为 5.9、4.8 和 1.6 倍。Ultra 使用 TRT-LLM，对照使用 vLLM，各自选取有无投机解码时的较优结果。引擎与草稿策略都参与了这组系统比较。

Ultra 报告 §5 图 15 在 GB200 NVL72 上关闭投机解码，另比较 8K 输入、64K 输出与 50K 输入、2K 输出两种负载。后一种负载的大部分计算发生在预填充。Ultra 相对 Qwen3.5 的激活参数更多，专家矩阵乘法成为主要开销，在这组对照中反而落后。

MTP同样不是固定30–50%延迟收益：小batch时权重读取占主导，多draft可能划算；大batch计算和验证开销增大，较短draft甚至关闭MTP可能更优。论文把draft长度当部署参数，并指出Mamba状态回滚需要额外snapshot，不等同于普通KV截断。[N6 §5 Inference Efficiency / 图15–16]

### 5.3 推理预算的质量代价

Ultra 报告 §3.5 在 AA Intelligence Index V4 的任务组合上比较不同推理预算。作者报告 medium-effort 模式减少了生成词元，也观察到约 7% 的准确性下降。若较短的推理增加了重试次数，实际完成一次任务所需的总时间还会受到失败恢复的影响。

## 六、上下文、开放资源与许可

Ultra 的 BF16 模型卡列出最长 1M 上下文 [N5]。量化可以释放部分权重占用的空间，但实际能并发服务的请求还受到每条序列的历史状态、批大小、运行引擎和并行策略限制。对同一检查点评估量化收益时，需要固定输入输出长度和延迟要求。

官方家族页与 Ultra 模型卡说明了可再分发的数据范围。模型权重、数据和训练软件分别发布，公开数据覆盖情况会影响训练过程的可重建程度。Nano 与 Ultra 的许可标识分别见 [N3]、[N5]。

## 七、在不同工作负载间比较效率

对输入很长但只生成简短摘要的任务，文档预填充往往占据大量时间。对输入较短、需要生成很长推导的任务，重复读取历史状态的次数更多。若转向多轮智能体操作，等待工具与追加上下文又会带来新的瓶颈。判断混合架构的收益，首先要识别请求在哪个阶段耗时，其次才是比较递归层的状态读写和稀疏专家的通信。

## 八、Nemotron 3.5 的训练改进与并行验证

### 8.1 Super 和 Lightning 的专项训练与测试时计算

[Super 与 Lightning 技术报告](https://research.nvidia.com/labs/nemotron/files/NVIDIA-Nemotron-3.5-Super-and-Lightning-Technical-Report.pdf)（2026-10-21）分别研究 120B 总参、12B 激活的多模态 Super 和 30B 总参、3B 激活的文本 Lightning。Super 先扩展至 1M 上下文，再以 256K 序列进行软件工程中期训练，随后用 9B 词元恢复长上下文能力。专项训练改变了模型经常接触的任务和序列长度，恢复阶段使极长输入重新进入训练分布。后训练还结合监督微调、可验证奖励、人类反馈和教师蒸馏。

报告 §2 的递归多词元预测允许草稿模块反复使用先前的预测。推理中草稿会接收自身估计出的状态，误差可能沿递归链积累。Super 通过混合隐藏状态减轻训练与实际生成条件之间的差异。评价这种设计需要同时观察每轮有多少候选可以被接受，以及为此增加的预测和验证时间。

§3 表 10 及并行执行实验提供了两种效果不同的对照。加入软件工程中期训练后，DeepSWE 的 pass@1 由 6.4% 提升至 10.4%，使用 Codex 执行框架的 SWE-bench Verified 由 48.4% 提升至 61.8%。另一组实验在测试时并行生成轨迹并自我验证，Terminal-Bench 2.1 由 62.7% 提升至 71.9%，DeepSWE 由 24.6% 提升至 34.5%。前者改变学习到的策略，后者同时增加尝试次数和筛选机会。两组实验的起点与预算不同，增幅不能直接相加。

相关材料见[项目页](https://research.nvidia.com/labs/nemotron/Nemotron-3.5-Super-and-Lightning/)与[研究目录](https://research.nvidia.com/labs/nemotron/projects/)。量化与运行配置分别见报告 §4、§5。

### 8.2 Bolt 如何平衡工具使用和对话质量

[3.5 Bolt 技术报告 §2–3](https://arxiv.org/html/2611.20771v1#S2)从已完成指令微调的 Gemma-4-E4B-it 出发，研究对话和操作交替出现的任务。这个起点已经具有语言交互能力，添加工具示范既可能教会模型正确选择操作，也会把教师的表述习惯一同带入。作者观察到，先监督微调再做强化学习，可以用更少的强化学习步骤改善多轮工具调用，但多位教师的示范也损害了原有对话质量和简洁性。最终版本在已有指令模型上直接追加强化学习。

训练时，同一批问题既要求模型在开启显式推理时作答，也用于训练关闭推理时的响应策略。后者在每批中占较高比例。对话模板还可单独要求最终回答保持简短。这三项选择分别影响求解过程、练习不同模式的频率和面向用户的表达。若只计算回答字数，可能漏掉模型在首句出现前投入的计算。若只看工具调用格式，则无法确认模型是否知道何时还需澄清信息。

这种区别也出现在原文表 4。作者在关闭显式推理的 BF16 检查点上报告，相对起点 Gemma-4-E4B-it，Bolt 的 ToolSandbox 分数提高，When2Call-MT 得分却较低。前者检验带状态的多步执行，后者检验应当追问、调用还是直接响应。两者使用的判定机制也不同。分任务结果更清楚地说明了追加训练可能改善哪些环节，以及哪些行为仍需单独检查。

### 8.3 小模型中额外一次草稿计算的代价

Super 的递归多词元预测让下一步显式接收先前估计的状态，因而需要处理预测误差逐步积累的问题。Bolt 采用 [DFlash](../../Infra/SpeculativeDecoding/papers/2602.06036-dflash.md)，由五层草稿器一次提出七枚候选，参考目标模型五个中间层的表示，历史访问限于最近 1,024 个位置。并行预测缩短了串行计算链，却需要在候选之间建立一致性。作者试用联合校正头后，平均接受长度增加约 5%，并发为 1 时两种草稿器的单用户解码速度接近。目标模型本身每步用时较短，额外校正占一轮计算的比例就会增大。

[原文 §8–9](https://arxiv.org/html/2611.20771v1#S8)还将权重读取与草稿准确性分开研究。表 9 在 DGX Spark 上以 BF16 草稿器为基线，仅量化草稿权重时，作者观察到并发为 1 的平均接受长度保持在 2.99，单用户解码速度提高到 1.13 倍。并发为 32 时相对速度只剩 1.01 倍。随着请求共同使用一次权重读取，进一步压缩权重带来的单用户收益可能缩小。

表 11 改用关闭草稿器作为对照，测量整个投机路径的贡献。表 12 又同时改变目标模型与草稿方案，只能比较两套本地部署。三组实验分别回答降低草稿成本、启用投机解码和选择完整系统的效果。若助手的输出很短，首词等待和外部工具耗时还可能支配总延迟。详见 [Bolt 精读中的接受长度推导、量化对照与评测边界](papers/2611.20771-nemotron35-bolt.md)。

## 九、主要来源与原文定位

- **N1** [Nemotron 3 家族页](https://research.nvidia.com/labs/nemotron/Nemotron-3/)，初发2025-12-15；及 [家族白皮书2512.20856v1](https://arxiv.org/abs/2512.20856v1)，2025-12-24；相关定位为 Abstract、§1、§2.2–2.4。
- **N2** [Nano技术报告2512.20848](https://arxiv.org/abs/2512.20848)：图1说明计时协议，§4.3/表4/图11说明量化对照；该报告与家族白皮书是不同文档。
- **N3** [Nano BF16模型卡](https://huggingface.co/nvidia/NVIDIA-Nemotron-3-Nano-30B-A3B-BF16)：Model Description/Design、许可与训练阶段。
- **N4** [NVIDIA Super发布公告](https://blogs.nvidia.com/blog/nemotron-3-super-agentic-ai/)，2026-03-11：参数、1M上下文与发布时间。
- **N5** [Ultra BF16模型卡](https://huggingface.co/nvidia/NVIDIA-Nemotron-3-Ultra-550B-A55B-BF16)：参数、context、Release Date、Model Design与许可标识。
- **N6** [Ultra技术报告2606.15007v1](https://arxiv.org/abs/2606.15007v1)，2026-06-12提交；相关定位包括§1/图1、§2.1–2.2/表1/图3、§3.5/图11、§5推理效率/图15–16。PDF页眉日期为2026-06-16，与arXiv提交日不同。
- **N7** [NVIDIA Coalition 新闻稿](https://investor.nvidia.com/news/press-release-details/2026/NVIDIA-Launches-Nemotron-Coalition-of-Leading-Global-AI-Labs-to-Advance-Open-Frontier-Models/default.aspx)，2026-03-16，成员、协作方式和未来模型计划。
- **N8** [NVIDIA 等，Bolt 技术报告 2611.20771v1](https://arxiv.org/html/2611.20771v1)，2026-11-16。§§2–4 的模板、训练与工具任务，§5、§7–9 的量化、多模态保留和草稿系统对照。

## 十、参考来源

| # | 论文 / 报告 | 时间 | 链接 |
|---|------------|------|------|
| 1 | Nemotron-4 15B Technical Report | 2024-02 | https://arxiv.org/abs/2402.16819 |
| 2 | Nemotron-4 340B Technical Report | 2024-06 | https://arxiv.org/abs/2406.11704 |
| 3 | Nemotron-H: Hybrid Mamba-Transformer | 2025-04 | https://arxiv.org/abs/2504.03624 |
| 4 | Llama-Nemotron: Efficient Reasoning Models | 2025-05 | https://arxiv.org/abs/2505.00949 |
| 5 | Nemotron Nano 2 | 2025-08 | https://arxiv.org/abs/2508.14444 |
| 6 | Nemotron 3 家族白皮书 | 2025-12 | https://arxiv.org/abs/2512.20856 |
| 7 | Nemotron 3 Nano 专门报告 | 2025-12 | https://arxiv.org/abs/2512.20848 |
| 8 | NVIDIA Nemotron 官方页面 | — | https://research.nvidia.com/labs/nemotron/ |
| 9 | Hugging Face Nemotron 模型集合 | — | https://huggingface.co/nvidia |
| 10 | Nemotron 3.5 Super and Lightning | 2026-10 | [技术报告](https://research.nvidia.com/labs/nemotron/files/NVIDIA-Nemotron-3.5-Super-and-Lightning-Technical-Report.pdf) |
| 11 | Nemotron 3.5 Bolt E4B 4GB | 2026-11 | [论文](https://arxiv.org/abs/2611.20771v1) · [精读](papers/2611.20771-nemotron35-bolt.md) |
