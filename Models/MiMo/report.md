---
date: 2026-12-29
display_name: MiMo
---

# 小米 MiMo 系列模型深度调研报告

MiMo 系列的两次研究转向都与推理预算有关。7B 稠密模型关注训练阶段如何获得有效的解题轨迹，V2 系列进一步研究如何用稀疏专家和混合注意力支持长序列、多模态输入及工具反馈。前者影响模型有多大机会产生成功样本，后者影响同一训练或服务预算能够处理多少样本。两者在长程智能体的强化学习中相遇。

第 2–6 节比较 MiMo-7B 的预训练与后训练，第 7 节讨论视觉、音频和具身模型，第 8–10 节分析稀疏架构与规模化强化学习。V2.6 的训练方法另见[技术报告精读](papers/2610.11959-mimo-v2-6.md)。

---

## 一、概述与背景

### 1.1 公开研究路线概览

从公开材料看，MiMo 的研究对象从稠密基座扩展到推理、多模态和大规模 MoE。这里按研究问题归纳，而非将发布节奏等同于技术进步：

1. **基座训练与推理能力**：MiMo-7B 研究预训练数据课程、MTP 与强化学习后训练，见第 2–3 节。
2. **多模态与具身任务**：MiMo-VL、MiMo-Audio 和 MiMo-Embodied 分别研究视觉语言、语音及动作相关任务，见第 7 节。
3. **稀疏模型与长上下文**：V2 系列转向 MoE；V2.6 把多模态与混合 RL 纳入同一模型线，V3 的 HySparse2 论文则研究稀疏注意力与 KV 共享，见第 8–10 节。

不同模型之间是否共享训练数据、底座或基础设施，按各自论文和模型配置说明；公开发布序列本身不足以推出统一的公司级战略或组织结构。

---

## 二、基座模型设计与训练：MiMo-7B-Base

### 2.1 设计哲学：为「推理」而生

不同于通用预训练目标，MiMo 团队在 [arXiv:2505.07608](https://arxiv.org/abs/2505.07608) 中明确提出一个核心论点：

> 「RL 训练得到的推理模型的有效性高度依赖于 base model 自身的推理潜力（inherent reasoning potential）。要真正解锁语言模型的推理能力，不能只在 post-training 上做文章，预训练阶段就必须为推理量身定制。」

这一判断让 MiMo-7B 成为业内首批**「为推理而预训练」**的开源 7B 模型，刻意提高预训练语料中推理 pattern 的密度。

### 2.2 模型架构

MiMo-7B 采用 decoder-only Transformer，核心结构与 Llama / Qwen 同构（无激进改动），关键参数（确认）：

| 项目 | 取值 |
|---|---|
| 层数 (layers) | 36 |
| 隐藏维度 (hidden) | 4,096 |
| FFN 中间维度 | 11,008 |
| 注意力头数 | 32 |
| KV 组数 (GQA groups) | 8 |
| 归一化 | pre-RMSNorm |
| 激活函数 | SwiGLU |
| 位置编码 | RoPE（Stage 1/2 base=10,000；Stage 3 base=640,000） |
| 序列长度 | Stage 1/2: 8,192；Stage 3: 32,768 |
| 训练 token 总量 | ~25T |

**关键架构创新：Multi-Token Prediction (MTP) 模块**。受 DeepSeek-V3 启发，MiMo-7B 引入 MTP 作为辅助训练目标：

- 预训练阶段使用 **单层 MTP**（多层无额外收益），损失权重前 10.3T tokens 为 0.3，之后降为 0.1。
- 推理阶段，将训练好的单层 MTP 复制为多份并冻结主干微调，得到多个并行 MTP 层用于 **speculative decoding**：
  - 第 1 层 MTP 接受率 ≈ **90%**（AIME24 实测）
  - 第 3 层仍能保持 >75%
- 该机制对长链式推理（reasoning models 通常输出极长）尤为友好。MTP 在 SGLang 与官方 fork 的 vLLM 中均原生支持。

> 注意：MiMo-7B-Base **不是 MoE**。社区曾误以为 7B 模型采用稀疏架构，实际上 MoE 直到 MiMo-V2-Flash（2025.12）才首次出现。

### 2.3 预训练数据策略：三阶段课程学习

MiMo-7B 的核心创新更多体现在数据侧，而非架构。其预训练数据流水线包含四个关键环节：

#### 2.3.1 推理友好的数据抽取

- **HTML 抽取器自研**：通用工具（如 Trafilatura）会丢失数学公式与代码块，团队为数学博客、代码教程、论坛页面专门优化抽取器，并增强 PDF 解析以保留 STEM 与代码内容。
- **快速全局去重**：URL + MinHash 双重去重，团队声称通过「极致工程优化」可在 **1 天内** 完成全语料全局去重。

#### 2.3.2 多维度数据过滤

放弃传统启发式规则（这类规则会误伤含数学/代码的高质量页面），转而**微调小型 LLM 作为质量打分器**，进行领域分类与多维度质量评分。

#### 2.3.3 合成推理数据

- 选取标注「高推理深度」的 STEM 内容，让推理模型生成深度分析；
- 收集数学/代码题目，让推理模型解题；
- 加入创意写作等通用领域查询。
- 作者在所测重复次数内观察到合成推理样本仍有训练价值。继续增加重复次数的效果还受样本多样性、重复题目占比和评测集重叠影响。

#### 2.3.4 三阶段数据混合（Three-Stage Data Mixture）

| 阶段 | 数据策略 | 序列长度 | tokens 量级 | 学习率行为 |
|---|---|---|---|---|
| Stage 1 | 全量数据（除 reasoning 合成响应），下采样广告/新闻/低密度文本，上采样高质量专业领域 | 8,192 | ~10.2T 常数段 + warmup 84B | 线性 warmup→1.07e-4 → cosine 衰减到 3e-5 |
| Stage 2 | 在 Stage 1 之上将数学/代码占比拉升至 ~70% | 8,192 | ~4T | 维持 3e-5 |
| Stage 3 | 加入 ~10% 数学/代码/创意写作的合成 reasoning 响应；扩展长度到 32K，RoPE base 拉到 640K | 32,768 | 1.5T 维持 3e-5 + 500B cosine 衰减到 1e-5 | — |

Batch size 在 168B tokens 内线性 warmup 到 2,560，Stage 1/2 维持，Stage 3 降为 640；优化器 AdamW(β1=0.9, β2=0.95, wd=0.1)，梯度裁剪 1.0。

### 2.4 基座模型的「推理潜力」实证

MiMo 团队在评测时刻意采用 **pass@k** 而非单次 pass@1，观察「能力上限」而非「单次表现」。结论：

> MiMo-7B-Base 在所有 benchmark、所有 k 值下均显著超过同规模 Llama-3.1-8B / Gemma-2-9B / Qwen2.5-7B，**乃至 32B 基线模型**。差距随 k 增大而扩大，尤其在 LiveCodeBench 上极其显著。

| Benchmark | Llama-3.1-8B | Gemma-2-9B | Qwen2.5-7B | **MiMo-7B-Base** |
|---|---|---|---|---|
| BBH (3-shot) | 64.2 | 69.4 | 70.4 | **75.2** |
| AIME 2024 (Pass@1) | 0.3 | 0.0 | 10.1 | **32.9** |
| AIME 2025 (Pass@1) | 0.0 | 0.0 | 4.3 | **24.3** |
| LiveCodeBench v5 | 0.4 | 0.0 | 5.0 | **32.9** |
| SuperGPQA | 19.9 | 22.6 | 24.6 | **25.1** |
| AGIEval | 38.2 | 21.6 | 44.4 | **48.3** |

中文与通用知识层面 MiMo-7B-Base 弱于 Qwen2.5-7B（C-Eval 68.7 vs 81.8、CMMLU 70.9 vs 82.7），属于刻意权衡——为推理倾斜数据配比的代价。

### 2.5 长上下文能力

MiMo-7B-Base 在 RULER 32K 上达到「近完美」NIAH 检索表现，并在长上下文推理类任务（CWE、FWE、VT）上多数场景超过 Qwen2.5-7B。

---

## 三、强化学习推理模型：MiMo-7B-RL 系列

MiMo 团队将 post-training 拆为两条路径：
- **MiMo-7B-RL-Zero**：直接从 Base 启动 RL（类似 DeepSeek-R1-Zero）
- **MiMo-7B-RL**：先做 SFT 冷启动，再 RL（最终主力模型）

### 3.1 SFT 冷启动

- 数据：开源 + 自建 distill 数据，去除 16-gram 与 evaluation 重叠的 query；剔除中英混杂或不完整响应；每条 query 至多 8 个响应。最终 ~500K samples（首版）。
- 超参：学习率常数 3e-5，batch 128，sequence packing 至 32,768。

[MiMo-7B-RL-0530](https://huggingface.co/XiaomiMiMo/MiMo-7B-RL-0530) 同时将监督微调样本从约 50 万扩展至 600 万，并将强化学习上下文从 32K 延长至 48K。模型卡报告 AIME 2024 成绩为 80.1%，与初版的 68.2% 相比，两项调整的贡献需要分开考察。

### 3.2 RL 数据：130K 可验证问题

| 类别 | 来源 | 数量 | 质量控制 |
|---|---|---|---|
| 数学 | 开源 + 自建竞赛题 | **100K** | LLM 过滤证明题/选择题；保留原题以防 reward hacking；全局 n-gram 去重；SFT 模型 16 次 rollout，过滤 pass rate >90% 的题目（删除 ~50% 简单题） |
| 代码 | 开源 + 自建 | **30K** | 删除无 test case 题目；删除 golden 解都过不了的题；删除 16 次 rollout 全 0 的题 |

**奖励**仅使用 rule-based accuracy reward（不引入格式奖励、长度惩罚）：
- 数学：使用 [Math-Verify](https://github.com/huggingface/math-verify) 库进行符号判等。
- 代码：自研在线 judge 环境，支持大规模并行单元测试执行。

### 3.3 RL 算法：改进版 GRPO

MiMo 采用 **改进版 Group Relative Policy Optimization (GRPO)**（确认），并结合社区最新成果：

$$\mathcal{J}_{\text{GRPO}}(\theta) = \mathbb{E}_{q,\{o_i\}}\left[\frac{1}{\sum_i |o_i|}\sum_{i,j} \min\left(\rho_{i,j} A_{i,j},\ \text{clip}(\rho_{i,j}, 1-\varepsilon_{\text{low}}, 1+\varepsilon_{\text{high}}) A_{i,j}\right)\right]$$

其中 $\rho_{i,j} = \pi_\theta(o_i|q)/\pi_{\theta_{old}}(o_i|q)$，advantage 由组内 reward 标准化得到：$A_{i,j} = (r_i - \text{mean})/\text{std}$。

**与 vanilla GRPO 的差异**（融合 DAPO/Open-Reasoner-Zero 等社区经验）：
1. **去除 KL Loss**：完全移除 KL 正则项以充分释放策略空间，实测训练稳定性不受影响。
2. **Dynamic Sampling**：rollout 阶段过采样并丢弃 pass rate ∈ {0, 1} 的 prompt，保证每个 batch 都有有效梯度。
3. **Clip-Higher**：增大 $\varepsilon_{\text{high}}$ 而保持 $\varepsilon_{\text{low}}$ 固定，缓解策略熵塌缩，鼓励探索新解。

### 3.4 创新点 1：Test Difficulty Driven Reward（IOI 风格）

针对**代码 RL 中的稀疏奖励问题**——困难题往往全部 rollout 都拿不到任何奖励——MiMo 借鉴 **IOI（国际信息学奥林匹克）** 评分规则，提出测试难度驱动的密集奖励：

1. **测试用例难度分级**：用多个模型对每道题做大量 rollout，统计每个 test case 的 pass rate，按 pass rate 聚类为多档难度。
2. **两种奖励方案**：
   - **Strict Reward**：必须通过当前难度组及所有更低难度组才得相应分数。
   - **Soft Reward**：每组分数等权分配到组内 test case，最终奖励为通过 test 的累积。

这一设计让 7B 模型在原本毫无信号的难题上也能获得部分 reward，是 MiMo-7B-RL 在 LiveCodeBench v5/v6 上**显著超越 OpenAI o1-mini** 的关键机制之一。

### 3.5 创新点 2：Easy Data Filter & Re-Sampling

随着策略提升，越来越多题目 pass rate=1，被 dynamic sampling 过滤后导致 batch 构造效率骤降。直接删除「全过题」会引发策略震荡。MiMo 的方案：

- 维护一个 **easy data pool**（pass rate=1 的题）；
- 每次 rollout 以概率 α=10% 从 pool 中采样；
- 保持策略稳定的同时显著提升采样效率，尤其是 RL 后期。

### 3.6 RL 训练超参

- 训练 batch 512，actor mini-batch 32，每次迭代 16 次梯度更新；
- 学习率 1e-6，最大序列长度 32,768；
- rollout 温度=top-p=1.0（多样性优先）。

### 3.7 RL 基础设施：Seamless Rollout Engine

为提升 256×H20 GPU 集群的 RL 训练吞吐，MiMo 自研 **Seamless Rollout Engine**：

- **Continuous Rollout**：流式接续 rollout 任务，避免等待整批完成；
- **Asynchronous Reward Computation**：基于 Ray 的异步奖励计算，代码题目独立 server 池避免阻塞；
- **Early Termination**：提前终止已被判负的样本。

| 方法 | 整体加速 | Rollout 加速 | GPU 空闲比 |
|---|---|---|---|
| Naive Dynamic Sampling | 1.00× | 1.00× | 69.3% |
| + Continuous Rollout | 1.99× | 2.20× | 38.8% |
| + Async. Reward | 2.09× | 2.34× | 34.0% |
| + Early Termination | **2.29×** | **2.61×** | **27.7%** |

验证阶段亦获得 1.96× 加速。MiMo 团队还把 MTP 适配进 vLLM、增强 vLLM external launch 模式的鲁棒性（清理 prefix cache 一致性、关闭 async output processing 等），并贡献回 SGLang 主线。

### 3.8 Discussion：作者观察到的若干工程教训

技术报告 §3.6 列出了若干珍贵的「负面经验」：

- **微调起点**。论文图 7 观察到，仅加入少量格式示范的版本早期成绩提高，随后被直接强化学习的版本反超。第六节讨论这一现象与探索分布的关系。
- **数学与代码的 domain interference**：从 base 直接 RL 在 step 2000–2500 间出现「代码涨、数学跌」；分析显示 base 强探索能力倾向于「hack」数学的奖励（凑答案），而代码因 test case 验证使作弊困难。**这是为什么最终选择 SFT→RL 路径**。
- **语言混杂惩罚**难以设计：英文回答中夹中文易判，反之困难（公式/代码本身就是英文），强行加 penalty 可能引入新的 reward hacking。
- **On-Policy + 持续扩展生成预算**：vanilla GRPO 容易过早饱和；改用 on-policy 变体（与 MiMo-VL 一致）后，配合从 32K → 38K → 48K 的渐进式生成预算扩展，可持续提升 AIME 表现，最终在 0530 版上追平 R1。

---

### 用同一基座分辨后训练的作用

MiMo-7B-Base 也能当作外部研究的对照起点。[Rubrics as Selectors 的实验](../../LLM/ReinforcementLearning/report.md)在它和 Qwen3-4B-Base 上追问，验证器都判对的解法，哪些值得反复学习？先读本节了解 MiMo 系列公开的训练路线，再对照外部论文的样本筛选实验。两边共用基座，后者的训练改动属于研究者自己的实验。

## 四、性能对比分析

### 4.1 MiMo-7B 系列纵向演进

| Benchmark | Base | RL-Zero | SFT | RL | RL-0530 |
|---|---|---|---|---|---|
| MATH500 | 37.4 | 93.6 | 93.0 | 95.8 | **97.2** |
| AIME 2024 | 32.9 | 56.4 | 58.7 | 68.2 | **80.1** |
| AIME 2025 | 24.3 | 46.3 | 44.3 | 55.4 | **70.2** |
| LiveCodeBench v5 | 32.9 | 49.1 | 52.3 | 57.8 | **60.9** |
| LiveCodeBench v6 | 29.1 | 42.9 | 45.5 | 49.3 | **52.2** |
| GPQA-Diamond | — | — | 50.7 | 54.4 | **60.6** |

[MiMo-7B 论文表 5、图 7](https://arxiv.org/html/2505.07608v1) 比较了从同一基座直接强化学习和先监督微调再强化学习两条路径。AIME 2024 上，前者从 32.9% 提升到 56.4%，后者从监督微调后的 58.7% 达到 68.2%。直接强化学习的起点较低，增幅较大，但作者在这组预算下观察到的最终成绩仍以经过监督微调的版本较高。表中 RL-0530 属后续更新，不能用来分离原论文实验中的单项改动。

### 4.2 与同规模/更大规模推理模型横向对比

下表摘自 [MiMo-7B 论文表 4](https://arxiv.org/html/2505.07608v1)。数学与代码题使用 pass@1，指令遵循采用严格提示评价。MiMo 列对应初版 RL 检查点。

| Benchmark | GPT-4o | Claude-3.5 | o1-mini | QwQ-32B-Preview | R1-Distill-14B | R1-Distill-7B | **MiMo-7B-RL** |
|---|---|---|---|---|---|---|---|
| MATH500 | 74.6 | 78.3 | 90.0 | 90.6 | 93.9 | 92.8 | **95.8** |
| AIME 2024 | 9.3 | 16.0 | 63.6 | 50.0 | **69.7** | 55.5 | 68.2 |
| AIME 2025 | 11.6 | 7.4 | 50.7 | 32.4 | 48.2 | 38.8 | **55.4** |
| LiveCodeBench v5 | 32.9 | 38.9 | 53.8 | 41.9 | 53.1 | 37.6 | **57.8** |
| LiveCodeBench v6 | 30.9 | 37.2 | 46.8 | 39.1 | 31.9 | 23.9 | **49.3** |
| GPQA Diamond | 49.9 | **65.0** | 60.0 | 54.5 | 59.1 | 49.1 | 54.4 |
| MMLU-Pro | 72.6 | 78.0 | **80.3** | 52.0 | 68.8 | 53.5 | 58.6 |
| IF-Eval | 84.3 | **86.5** | 84.8 | 40.4 | 78.3 | 60.5 | 61.0 |

MiMo-7B-RL 在表内数学与代码任务上高于 o1-mini，在 GPQA Diamond、MMLU-Pro 和 IF-Eval 上则低于同一对照。规则验证较容易覆盖确定的数值答案和代码测试，开放知识与复合指令约束还需要不同类型的训练反馈。跨模型结果提示应拆开考察这几类能力，单凭此表无法估计只改变强化学习任务配比会产生多大影响。

### 4.3 蒸馏与强化学习可以出现在同一条训练路径上

[MiMo 论文的 SFT Data 段](https://arxiv.org/html/2505.07608v1) 明确说明，监督微调使用公开数据和内部蒸馏数据，清洗后约 50 万条。MiMo-7B-RL 从这个检查点继续强化学习，RL-Zero 才是直接从基座出发。与 R1-Distill-Qwen-7B 比较时，两者的预训练基座、教师样本和后续策略优化都发生了变化，无法把差距归结为蒸馏和强化学习二选一。

两类监督在训练中承担不同作用。教师轨迹给出可模仿的解题路径，改变学生开始探索时的候选分布。强化学习依据学生自己采样得到的结果分配奖励。如果基座几乎从不答对，同组候选可能全部失败，组内相对优势便难以区分策略。高质量示范能让部分成功轨迹提前进入采样分布，形成后续优化可以利用的差异。

---

## 五、技术创新点小结

前述训练路径涉及四类相互依赖的设计。

1. **预训练**
   - 推理优先的 HTML / PDF 抽取工具链
   - 小 LLM 作为多维质量打分器（替代规则过滤）
   - 三阶段课程：通用 → 数学/代码 70% → 合成 reasoning + 长上下文
   - 25T tokens / 7B 模型规模
- **多词元预测（MTP）**提供额外训练目标，并可用于生成投机解码候选。

2. **后训练 RL**
   - 改进版 **GRPO**：去 KL Loss + Dynamic Sampling + Clip-Higher
   - **Test Difficulty Driven Reward**（IOI 风格的密集代码奖励）
   - Easy Data Re-sampling（10% 概率回采老样本）
   - 仅使用 rule-based 准确率奖励，不引入格式奖励
   - On-policy 变体 + 渐进式生成预算扩展（32K→48K）

3. **基础设施**
   - **Seamless Rollout Engine**（continuous rollout / async reward / early termination → 2.29× / 1.96× 加速）
   - vLLM / SGLang 中的 **MTP 推理支持**
   - 自研代码 online judge 用于 RL 奖励计算

4. **数据策略**
- 研究合成推理样本的重复使用，并在后续版本中扩大监督微调样本规模。
   - 比较不同微调起点下的数学与代码强化学习曲线，区分初期格式适应与后期任务表现。

---

## 六、冷启动如何改变后续探索

[论文图 7 与训练观察](https://arxiv.org/html/2505.07608v1) 提供了一个比跨模型排名更有解释力的对照。直接从基座训练时，模型起初需要适应数学答案抽取格式。作者为此加入少量监督样本，预期提前完成格式适应。轻量微调的模型起初优于 RL-Zero，但约 500 步后被其反超，最终也低于使用较多监督示例的版本。提前学会输出可解析答案，只解释了部分早期收益。

另一个观察来自两类任务的训练曲线。直接从基座开始强化学习时，在第 2,000 至 2,500 步附近，代码任务仍在提高，数学表现却波动下滑。完整监督微调后的模型在同一研究中呈现更协调的变化。这可能与初始解法覆盖及不同任务的奖励密度有关。要进一步区分这两种解释，需要固定训练题目和生成预算，同时跟踪各任务中全错、全对和部分答对的采样组比例。

---

## 七、MiMo 系列的多模态扩展

### 7.1 MiMo-VL-7B（2025.06.04，[arXiv:2506.03569](https://arxiv.org/abs/2506.03569)）

**架构**：Qwen2.5-ViT（保留原生分辨率）+ 随机初始化 MLP projector + **MiMo-7B-Base**（继承 LLM-Core 推理潜力）。

**训练 = 4 阶段预训练（共 2.4T tokens）+ MORL**：

| Stage | 用途 | 训练范围 | tokens | 序列长度 | 学习率 |
|---|---|---|---|---|---|
| 1 | Projector Warmup | 仅 Projector | 300B | 8K | 1e-3 |
| 2 | Vision-Language Alignment | ViT + Projector | 167B | 8K | 1e-4→1e-5 |
| 3 | Multimodal Pre-training（OCR / Grounding / Video / GUI / Reasoning） | 全参 | 1.4T | 8K | 1e-5 |
| 4 | Long-context SFT（含长 reasoning） | 全参 | 550B | 32K | 2.5e-5 |

**MORL（Mixed On-policy RL）**：在 verl 框架上将 RLVR 与 RLHF 统一调度，结合：
- **Visual Reasoning / Text Reasoning**（math-verify 规则奖励，复用 MiMo-7B 的数学题）
- **Image Grounding**（GIoU 奖励 / point-in-box）
- **Visual Counting**（计数准确率）
- **Temporal Video Grounding**（IoU 奖励）
- **RLHF**（双 reward model：text-only 来自 MiMo-7B；多模态来自 MiMo-VL-7B 自身，Bradley-Terry 训练）

算法采用 **fully on-policy GRPO 变体**——单步策略更新无 clipped surrogate；继承 MiMo-7B 的去 KL、动态采样、Clip-Higher、easy data filter；引入 **Reward-as-a-Service (RaaS)** 统一接入多种奖励。

论文在 MMMU、OlympiadBench、OSWorld-G 等任务上报告了 MiMo-VL-7B 与所列对照模型的结果。读这些分数时应回到论文对应表格的模型版本、提示和评测设置；它们不是统一评测协议下对“开源 VLM”或专用系统的普遍排名。[MiMo-VL 技术报告](https://arxiv.org/abs/2506.03569)

### 7.2 MiMo-Audio-7B（2025.09.19，[arXiv:2512.23808](https://arxiv.org/abs/2512.23808)）

**架构**：1.2B RVQ Audio Tokenizer + 7B LLM。Tokenizer 采用 **8 层 RVQ 堆叠**，25Hz 帧率，每秒生成约 200 tokens；patch encoder 将连续 4 个时间步聚合为 1 个 patch，下采样至 6.25Hz 表示，从而压缩长音频序列长度。

MiMo-Audio 把音频 tokenizer 与语言模型组合为统一的语音输入/输出系统。论文在 MMSU、MMAU、MMAR、MMAU-Pro 和 Big Bench Audio 等任务上报告了与其对照模型的结果；这些是各基准设定下的论文结果，不足以支持“首个”或跨任务 SOTA 的概括。[MiMo-Audio 技术报告](https://arxiv.org/abs/2512.23808)

### 7.3 MiMo-Embodied-7B（2025.11.21，[arXiv:2511.16518](https://arxiv.org/abs/2511.16518)）

该论文研究一个同时面向具身任务和自动驾驶任务的开源视觉语言模型，并从 MiMo-VL 继续训练。这里的“统一”描述论文覆盖的任务与模型设置，不意味着它已经证明跨机器人和车辆场景的通用动作策略。

**架构 = ViT + Projector + LLM**（沿用 MiMo-VL）。

**四阶段训练课程**（核心创新）：
1. **具身监督微调**：可供性推断 / 任务规划 / 空间理解
2. **自动驾驶监督微调**：多视角相机 / 驾驶视频 / 驾驶 QA / 关键目标坐标
3. **链式思维 (CoT) 训练**：让模型显式输出「观察→分析→候选→理由→结论」的推理链
4. **强化学习微调**：多选题奖励 + bbox IoU 奖励 + 格式模板约束

论文在所列具身与自动驾驶基准上报告了与若干对照模型的结果。不同基准测量的能力并不相同；这些离线结果不能替代真机闭环或道路安全证据。[MiMo-Embodied 技术报告](https://arxiv.org/abs/2511.16518)

---

## 八、向 MoE / Agent 的跃迁：MiMo-V2 系列

### 8.1 MiMo-V2-Flash（2025.12.16 开源）

**关键参数**（确认）：
- **309B 总参 / 15B 激活**（MoE 稀疏比 ~5%）
- **混合滑动窗口注意力（Hybrid SWA + Sink Bias）**，采用 **1:5 Global Attention : SWA** 比例
- **3 层 MTP** 推理加速
采用稀疏路由后，每个词元只经过部分专家，设备仍需容纳所有可能被调用的权重。滑动窗口注意力则限制多数层每一步读取的历史长度，少数全局层保留跨窗口访问。前者控制前馈计算，后者控制历史读取。长程工具任务不断向上下文追加观察，两类开销在同一请求中都会出现。

### 8.2 MiMo-V2-Pro / Omni / TTS（2026.03.18 发布）

| 模型 | 总参 / 激活 | 上下文 | 主打 |
|---|---|---|---|
| MiMo-V2-Pro | 约 1T / 42B（MoE） | 1M | 文本与多步工具调用 |
| MiMo-V2-Omni | 未披露 | 256K | 音视频与文本联合理解 |
| **MiMo-V2-TTS**（端到端语音合成） | 自研 Audio Tokenizer + 多码本联合建模 | — | 1 亿小时数据训练，句中情感切换、精准歌唱音高、四川/河南/粤/台湾方言 |

文本任务通常以词元序列为主要输入。加入视频和音频后，同一段时间可能产生多种采样频率的特征。编码器的压缩率影响可容纳的时长，时间对齐则决定模型能否把语音和相应画面联系起来。语音合成还需反向生成声学码字，因而应与感知任务分开评价。

### 8.3 MiMo-V2.5 系列

V2.5 分别提供文本推理、多模态感知、语音合成与识别模型。

| 模型 | 总参 / 激活 | 上下文 | 核心能力 |
|---|---|---|---|
| MiMo-V2.5-Pro | 1T / 42B（MoE） | 1M | 文本推理与工具执行 |
| MiMo-V2.5 | 总参数未披露 | 1M | 图像、视频、音频、文本输入 |
| **MiMo-V2.5-TTS** | 自研 Audio Tokenizer | — | 高质量语音合成，**风格控制 / 音色克隆** |
| **MiMo-V2.5-ASR**（2026.06.02） | 自研 Audio Tokenizer | — | **双语 + 方言**识别，**歌词转录**，复杂音频场景 |

### 8.4 各分支的共同约束

```mermaid
flowchart LR
    R["训练信号"] --> A["7B 系列：示范与规则奖励"]
    R --> B["V2.6：多类环境反馈"]
    C["历史读取"] --> D["V2 系列：窗口与全局层组合"]
    C --> E["HySparse2：跨层共享与稀疏读取"]
    F["输入表示"] --> G["视觉与语音编码"]
    G --> B
    D --> B
```

图中按研究问题分组。多模态环境中，一次操作可能产生截图、文本日志和执行结果。编码器决定哪些观察能够进入上下文，注意力机制决定后续步骤可以访问哪些观察，奖励机制则决定哪些行为得到保留。这三项约束共同影响长任务的完成率。

## 九、MiMo-V2.6 系列：全模态与规模化 RL（2026-09-22 发布并开源）

### 9.1 同一骨架上的训练变化

[MiMo-V2.6 技术报告](https://arxiv.org/abs/2610.11959) 将长上下文中期训练、多模态输入和混合强化学习放在同一框架中。比较 V2.5 与 V2.6 时，Pro 型号前后若干主要骨架参数保持一致，但增加了视觉与音频编码器。新模态和训练样本同时发生变化，因此区分二者作用更适合依靠报告中的受控训练实验。逐节分析见[精读分册](papers/2610.11959-mimo-v2-6.md)。

### 9.2 Pro 与 Flash 的公开配置

| 维度 | V2.6（系列） | V2.6-Pro | V2.6-Flash | 条件 / 口径 |
|---|---|---|---|---|
| 定位 | 系列名（无独立型号） | 旗舰、原生全模态、万亿参数级 | 全模态、高智能、低成本 | 官方更新时间线（2026-09-22） |
| 总参 / 激活 | — | **1.02T / 42B** | **310B / 15B** | 技术报告引言 + 表 1；safetensors 汇总 1,024,216,603,392 / 310,756,322,688 |
| 层数（总 / SWA / GA） | — | 70 / 60 / 10 | 48 / 39 / 9 | 技术报告表 1；两版 `config.json` 的 `hybrid_layer_pattern` |
| 隐藏维度 | — | 6,144 | 4,096 | `config.json` |
| 路由专家（总 / 激活） | 无共享专家 | 384 / 8 | 256 / 8 | 技术报告 §2.1 + `config.json` |
| 注意力头 Q/KV（SWA；GA） | — | 128/8；128/8 | 64/8；64/4 | 技术报告表 1 |
| 头维度（QK / V） | — | 192 / 128 | 192 / 128 | 技术报告表 1 |
| 上下文 | **1M** | 1M | 1M | `max_position_embeddings` 1,048,576 |
| 输入模态 | 全模态 | 文本、图像、视频、音频 | 文本、图像、视频、音频 | 模型卡 |
| 投机解码 | MTP | 5 层 SWA drafter，窗口 1,024 | 同左 | 技术报告表 1 + 模型卡 |
| 预训练 token | — | 30T（27T 文本 + 3T 全模态） | 48T（26T 文本 + 22T 全模态） | 技术报告 §3.1 |
| 代表评测（DeepSWE v1.1） | — | 71.9 | 67.9 | **厂商自报**，单次（§9.5） |
| 可得性 | — | HF `MiMo-V2.6-Pro-RL` / `-MOPD`；ModelScope；API | HF `MiMo-V2.6-Flash-RL` / `-MOPD`；ModelScope；API | MIT 许可；官方发布页 |

两种模型每个词元均选取八个路由专家，激活参数却相差显著。专家宽度、隐藏维度与网络深度共同决定实际计算规模。窗口层和全局层的比例还会影响长序列下的缓存增长。

### 9.3 规模与 MoE 配置

| 项目 | MiMo-V2.6-Pro | MiMo-V2.6-Flash |
|---|---|---|
| 总参 / 激活 | **1.02T / 42B** | **310B / 15B** |
| 层数（总 / SWA / GA） | 70 / 60 / 10（首层为 dense FFN + 全局注意力） | 48 / 39 / 9（同左） |
| 隐藏维度 | 6,144 | 4,096 |
| 路由专家（总 / 激活） | 384 / 8（**无共享专家**） | 256 / 8（**无共享专家**） |
| 注意力 Q/KV 头（SWA；GA） | 128/8；128/8 | 64/8；64/4 |
| 头维度（QK / V） | 192 / 128 | 192 / 128 |
| SWA 窗口 | 128 | 128 |
| 上下文 | **1M** | **1M** |
| 投机解码 | MTP 5 层 SWA drafter，窗口 1,024 | 同左 |
| 视觉编码器 | MiMo-ViT 681M（28 层：24 SWA + 4 GA，patch 2×16×16） | 同左 |
| 音频编码器 | AudioTokenizer 308M（24 层，20 层 RVQ）+ patch encoder 127M（25 Hz→6.25 Hz） | 同左 |
| 预训练 token | 30T（27T 文本 + 3T 全模态） | 48T（26T 文本 + 22T 全模态） |

> **参数口径差异**：Flash 总参在技术报告引言与表 1 均为 **310B**，而 HF 模型卡写 **309B**；两仓库 safetensors 汇总分别为 310.76B（Flash）与 1.024T（Pro）。正文取 **310B**，并保留模型卡原值 309B 备查——这是官方材料内部的口径不一致。

### 9.4 上下文与训练配方

- **预训练两阶段**：先在文本上训练语言主干，再接入自研 ViT 与音频编码器联合训练全模态；上下文从 **32K** 起步，中途扩到 **256K**（报告 §3.1）。Flash 48T tokens（26T + 22T），Pro 30T（27T + 3T）。
- **mid-training**：以 agent 为中心的数据混合（真实 agent 轨迹 + 仓库级代码 + 图像/视频/音频），先在 **256K** 上下文训练、最后阶段扩到 **1M**；优化器从 AdamW 换成 **Muown**（Muon 变体），理由是大 batch 下矩阵式更新比逐元素自适应更省数据（报告 §3.2）。
- **RL 规模（单次混合 RL）**：6 天直播、Pro / Flash 各 30 步、合计约 75 万条轨迹；Pro **\$2.62M**、Flash **\$0.85M**（技术报告 §4.1 与发布页一致）。每步 **1,568 prompts × 16 rollouts = 25K 条序列**，约 **2.7–3.7B tokens/步**（每条 110K–150K tokens）。Pro 的算力分解：rollout **43.8%**、training **43.5%**、grader **12.7%**。
- **优化与稳定性**：GRPO + 异步 partial rollout（staleness 4）、prompt-mean 聚合、Muown（lr 3e-6、无 weight decay/warmup、梯度裁剪 1.0）；RL 期间**冻结 MoE router**（§9.5、§9.7 给出实验与分析）。
- **MOPD2（RL 后）**：Multi-Prefix Multi-Teacher On-Policy Distillation，在标准 MOPD 之外增加 prefix-conditioned 单轮 rollout（Teacher-Prefix / SFT-Prefix），把难以设计奖励的领域（长程游戏开发、科研、具身）纳入蒸馏（报告 §5.6）。
- **训练过程指标**：out-of-sample DeepSWE v1.1 由 **58.4 → 72.6**（Pro）与 **48.8 → 65.7**（Flash）；技术报告 §5.3 写 Flash 起点 48.7，发布页写 48.8，差 0.1、未说明口径（§9.10）。

### 9.5 评测（带设置与对照）

| Benchmark | 任务 / 口径 | V2.6-Pro | V2.6-Flash | V2.5-Pro | 外部对照（Opus 5 / GPT-5.6 Sol） |
|---|---|---|---|---|---|
| DeepSWE v1.1 | 代码 Agent，长程软件工程（pass@1） | 71.9 | 67.9 | 19.0 | 74.0 / 73.0 |
| ProgramBench | 由二进制 + 文档重建程序 | 26.5 | 26.0 | 12.5 | 37.0 / 25.0 |
| MiMo Code Bench | 内部代码 Agent 评测 | 63.2 | 61.2 | 40.4 | 68.6 / 59.3 |
| AutomationBench v1.0.6 | 跨应用 SaaS 工作流编排 | 53.1 | 52.3 | 16.0 | 50.3 / 45.8 |
| Toolathlon-Verified | 长程多应用 / MCP 工具 | 76.9 | 73.6 | 49.1 | 80.6 / 74.9 |
| GDPval-AA 2.1 | 专业交付物质量（Elo） | 1673 | — | 1107 | 1708 / 1588 |
| Agents' Last Exam | 长程专业任务 | 31.6 | 27.6 | 13.2 | 31.6 / 30.8 |
| Terminal Bench 4.0 | 终端复杂任务 | 34.9 | 28.8 | 1.5 | 49.0 / 39.9 |
| Terminal Bench 2.1 | 终端任务（旧版） | 89.9 | 87.6 | 65.2 | 89.1 / 88.8 |
| OSWorld-Verified | 计算机操作 | 82.0 | 80.8 | — | 83.4 / 83.0 |
| JobBench | 职场工作流 | 62.0 | 61.2 | 25.0 | 65.7 / 45.4 |
| CyberGym | 真实软件漏洞复现 | 94.0 | 95.1 | 40.0 | — / — |
| MiMo Cyber Bench | 内部网络安全评测 | 80.2 | 77.2 | 0.0 | — / — |
| ExploitGym | 漏洞利用开发 | 17.8 | 6.0 | 0.2 | 22.1 / 30.3 |
| ExploitBench | 多阶段利用 | 47.9 | 25.3 | 16.6 | 70.0 / 78.5 |
| SEC Bench Pro | 由 bug 报告复现复杂漏洞 | 66.3 | 47.5 | 17.7 | — / 79.1 |
| MiMo Visual Coding | 内部视觉编码（WebDev / Image2Code） | 72.3 | 71.5 | — | 70.0 / 73.4 |

> **设置**：全部为**厂商自报**单次结果，取自技术报告表 3 与 Pro 模型卡；评测覆盖 code / cyber / general / visual 四个 agent 类别，含三个内部基准（MiMo Code Bench、MiMo Cyber Bench、MiMo Visual Coding）；外部对照（Claude Opus 5 / GPT-5.6 Sol）按技术报告 §5.2 在**最高 reasoning effort** 下评测；「—」表示原表未给。技术报告**未逐项披露** harness 名称、pass 次数与采样温度。**本表只做逐项对照，不做跨厂商排行榜**。

- **训练动态**：报告图 9/10 给出 DeepSWE、AutomationBench、MiMo Visual Coding 随 RL 步数的变化；多 harness 训练下，三个未见 harness（codex、claude code、mini-swe-agent）的 DeepSWE 均值从约 50% 升到 66%，训练/未见 harness 的差距收窄（报告 §5.3）。
- **稳定性消融**：可训练 router 时第 9 层专家负载 CV 0.78→2.0、峰值 6×→16×、冷专家 0.5%→22%；冻结后 CV≈0.7、峰值≈5.5×、冷专家≈1%，benchmark 正常上升（报告 §5.4）。

### 9.6 不同工具环境间的策略迁移

训练中的工具接口决定模型能观察什么、能执行哪些动作。若策略主要记住某种命令格式，切换运行环境后，成功率可能迅速下降。技术报告 §5.3 在未参加训练的执行框架中观察到 DeepSWE 成绩上升，这与部分策略可迁移的解释相符。框架之间仍可能共享常用工具和任务，因此还需把陌生接口与陌生任务分开评价。

### 9.7 路由冻结的代价

报告 §5.4 中路由器持续更新时，少数专家承担越来越多的词元，其他专家获得的训练机会减少。不同设备承担的工作量随之分化，系统需要等待负载较高的设备完成计算。冻结路由器限制了专家分工继续调整的空间，也使策略优化期间的数据分配更稳定。若后续任务分布与训练初期相差很大，固定分配是否仍合适，取决于既有专家对新输入的覆盖。

### 9.8 可获得的权重和训练资源

- **权重**：`XiaomiMiMo/MiMo-V2.6-Pro-RL`、`MiMo-V2.6-Flash-RL`（主检查点），另有 `-MOPD` 变体与 `MiMo-V2.6-Distill-Qwen-9B`；`license: mit`；ModelScope 同步。
- **开源 RL 资源**（技术报告 §7）：约 7k 任务的 RL 环境（Code 3k / Cyber 1k / General 1k / Visual 2k，另约 1k 音乐生成任务）、端到端 RL 框架（verl + uni-agent + mini-swe-agent）、可组合 mini-harness；分数见分册 §8。

### 9.9 与 V2.5 的可判定差异

| 维度 | V2.5（2026-04） | V2.6（2026-09） | 判据 |
|---|---|---|---|
| Pro 输入模态 | **纯文本**（`MiMo-V2.5-Pro/config.json` 无 `vision_config` / `audio_config`） | **原生全模态**（文本 / 图像 / 视频 / 音频；config 含 MiMo-ViT 与音频编码器） | 两版 `config.json` 对照 |
| Pro 骨架 | 70 层 / 384 专家 / hidden 6144 / 10 层 full attention / 1M | **完全一致**（`hybrid_layer_pattern`、专家数、层数逐项相同） | 两版 `config.json` + 报告表 1 |
| Flash 骨架与模态 | V2.5：48 层 / 256 专家 / 9 层 full attention / 1M / 全模态 | **完全一致**（架构与模态未变） | 两版 `config.json` |
| 上下文 | 1M | 1M | 两版 `config.json` |
| 训练变化 | — | 256K 至 1M 中期训练、混合强化学习与 MOPD2 | 报告 §3、§5 |

- **能力侧的新增（均为厂商自报、无独立复现）**：3D 空间推理（开放世界游戏 / Blender 建模）、具身仿真（Franka Panda 抓取 / 配色 / 摆放）、Computer Use、材料设计 co-scientist、Lean 4 形式化（Li–Yorke「周期三蕴含混沌」，6000+ 行、Lean kernel 验证且无未证明占位）。这些是**案例陈述**，不构成可复现的 benchmark 结论。

### 9.10 训练与评测的限制

DeepSWE 训练曲线随检查点波动（报告图 9）。技术报告与发布页对 Flash 起点分别记为 48.7 和 48.8。结束时的单次成绩能描述这次训练中的变化趋势，稳定性还需更多随机种子和更完整的执行框架说明。§9.5 的工具任务也没有直接覆盖 1M 端到端检索，长上下文的有效利用仍需专门评价。

报告 §5.5 记录了硬件错误、评分器网络不可达、部分轨迹长度偏差以及专家负载尖峰引发的内存不足。若过长轨迹更频繁失败，能够进入策略更新的样本就会偏向短任务。评分器可用性和恢复策略因此既影响系统进度，也可能改变训练分布。报告 §4.2.6 还讨论了环境清理与奖励审计，用于减少模型利用评分规则漏洞的机会。

另一个与部署有关的不确定性来自多词元预测。报告和模型卡描述了五层滑动窗口草稿模型，Flash 配置中还出现了取值为 3 的 `num_nextn_predict_layers`。两者可能描述不同组件，公开信息尚未说明它们的对应关系，因此无法据此推断单轮实际提交的词元数。

> **进一步阅读**：技术报告的逐节精读（架构 / RL 三维 / GRS-GAR / 基础设施 / 开源资源 / 失效模式）见 [MiMo-V2.6 技术报告精读](<papers/2610.11959-mimo-v2-6.md>)。

---

## 十、MiMo-V3 与 HySparse2：架构公开 / 模型未发布（2026-09-22）

> **状态（截至 2026-10-17）：架构已公开，模型未发布。** 本章只写论文公开的架构与作者声称的收益，**不构成任何发布信息**；请勿把本章数字读作 MiMo-V3 的实测结果。

[HySparse2 论文（arXiv:2609.26368v1）](https://arxiv.org/abs/2609.26368v1) 提出两级 KV 共享，并在 80B-A3B 验证模型上研究其影响。将这一机制与 MiMo-V3 联系起来的材料来自媒体报道，本节以论文中的验证模型为分析对象。

### 10.1 机制：两级 KV 共享

HySparse2 是 HySparse（Gao et al., 2026）的迭代，针对 Agent 推理「短动作 + 长观测」负载：每轮工具返回的长文本都要重新 prefill，上下文持续累加，于是预填充成本、KV cache 容量与长上下文检索精度同时成为瓶颈。它做两级共享：

1. **外层 KV Bridging（YOCO 式 self-decoder / cross-decoder）**
   - 主干拆成 self-decoder（full attention + SWA）与 cross-decoder（full attention + sparse attention）；
   - **只桥接 full-attention 层**：cross-decoder 的每个 full 层用自己的 K/V 投影，从 self-decoder 对应 full 层的 hidden state 构建 KV；Q 仍来自 cross 层自身；
   - 因此 cross-decoder 的全部 KV 都可由 self-decoder 的 hidden state 构造 → **prefill 在 self-decoder 之后即可退出**，跳过全部 cross 层。
2. **内层 KV Reuse（沿用 HySparse）**：每个 hybrid block 内，sparse 层直接复用该 block full 层的 KV cache 与 token 选择索引。

相对 HySparse 的两处改动：

- **token 级稀疏选择**取代 block 级（block = 64）：把稀疏预算分配到单个 token，长上下文检索更精细；
- **去掉独立 SWA 分支**，改为把最近 128 个 token **强制**选入稀疏集合（forced SWA）；局部与全局 token 共享同一份 full-attn KV cache，并消除独立 SWA 分支的投影参数与随深度线性增长的依赖，使 prefill 早退成立。

**实现细节（论文口径）**：full-attention 层同时充当 indexer（用精确注意力分数给出 token 选择），**不需要单独的 indexer 或蒸馏目标**；80B-A3B 验证配置中 Hybrid SWA 用 9 个 full 层、HySparse / HySparse2 只用 5 个 full 层；HySparse2 用 MQA（Q/KV 64/1，head dim 256/256）。

### 10.2 声称的收益（论文自报，80B-A3B 验证模型）

| 指标 | HySparse2 | HySparse | Hybrid SWA | 口径 |
|---|---|---|---|---|
| 1M 预填充 FLOPs | 基准 | **2.92×**（HySparse2 更低） | **5.02×**（HySparse2 更低） | 80B-A3B，FP8 KV，1k–1M |
| 1M KV cache | **2.69 GB** | 6.72 GB | 12.09 GB | 同上（12.09÷2.69 = 4.49×） |
| RULER（预训练） | **90.77** | 84.89 | 88.71 | 80B-A3B，~500B tokens，32k 训练 |
| NoLiMa（预训练） | **49.76** | 40.27 | 30.13 | 同上 |
| RULER-v2 @256k（后训练） | **58.45** | 32.61 | 35.74 | +100B tokens 后训练，256k |
| MRCR-v2 均值（后训练） | 基准 | HySparse2 高 **+11.30** | HySparse2 高 **+6.44** | 后训练，各上下文长度等权平均 |
| RULER-v2 均值（后训练） | 基准 | HySparse2 高 **+19.81** | HySparse2 高 **+18.65** | 同上 |

- **消融 1（token 级 vs block 级）**：RULER-v2 49.56→56.13、MRCR-v2（2-needle）12.94→21.08、GraphWalks 29.38→34.92；代价是 NoLiMa 40.27→38.43、BBH 61.93→60.70。
- **消融 2（forced SWA vs gated SWA）**：GSM8K 64.52→59.44、MRCR-v2 27.66→22.67、LongPPL +1.50%；换来 RULER 88.19→89.84、RULER-v2 53.66→55.98、GraphWalks 35.39→37.13。
- **消融 3（KV Bridging）**：在 **290B-A8B**、约 1.8T tokens、32k 上下文上，**关→开** KV Bridging 的 MMLU 72.68→72.80、TriviaQA 73.32→74.10、RULER 96.32→96.01、DROP 71.37→68.17、LongPPL 3.6053→3.4202（质量基本持平，个别任务有小幅波动）。

### 10.3 边界与失效条件

- **不是 V3 的实测**：全部数字在 **80B-A3B 验证模型**（49 层、hidden 2048、~500B 预训练 + ~100B 后训练）上取得；论文没有给出 V3 的参数、层数、专家数、上下文或发布日期。
- **5.02× 的基线是 Hybrid SWA**（V2 系列骨架），2.92× 的基线是 HySparse；两者都不是「相对 V2.6 的端到端加速」。
- **质量并非全面占优**：forced SWA 在 GSM8K（−5.08）与 MRCR-v2（−4.99）上有可见回退；token 级选择让 NoLiMa 与 BBH 略降。作者把这些视为可接受 trade-off，但**没有给出旗舰规模的下游任务验证**。
- **收益为作者自报**，未见独立复现；KV Bridging 的 290B-A8B 消融只覆盖预训练（32k），未覆盖 1M 推理。
- **V3 未发布**：截至 2026-10-17 无权重、无 API、无模型卡；任何「V3 已具备某能力」的说法都超出公开证据。

### 10.4 如何解释长序列的节省

预填充浮点运算量和 KV 缓存大小对应不同资源。论文在 80B-A3B 验证模型的百万词元设置下，以 Hybrid SWA 为对照，分别给出约 5.02 倍和 4.5 倍的比值。前者影响处理输入时需要执行的计算，后者影响可以同时驻留的请求和每步解码可能需要读取的数据量。端到端时间还受算子实现、索引访问与设备利用率影响。

---

## 十一、相关研究专题

若要理解 MiMo 论文中的机制，可沿以下路线继续阅读：

- 预训练数据课程与推理后训练：[训练数据策展](../../LLM/TrainingData/report.md)、[强化学习后训练](../../LLM/ReinforcementLearning/report.md) 和[推理模型](../../LLM/ReasoningModels/report.md)。
- MTP 与推理期验证：[投机解码](../../Infra/SpeculativeDecoding/report.md)，关注接受率、目标分布和端到端系统条件。
- MoE 与长上下文：[混合专家模型](../../LLM/MoE/report.md)、[MoE 执行](../../Infra/MoEExecution/report.md) 和 [KV Cache](../../Infra/KVCachePD/report.md)，区分稀疏激活、专家通信与缓存成本。
- 视觉语言与具身任务：[视觉语言模型](../../LLM/VLM/report.md) 和[具身 VLA](../../WorldModel/EmbodiedVLA/report.md)，比较离线理解结果与闭环动作证据。

---

## 十二、结论

MiMo 公开研究可以沿三条问题线理解：

1. **预训练能否提高后续推理上限**：MiMo-7B 论文比较推理导向数据课程、MTP 与后训练结果。它是研究 base-model reasoning potential 的案例；关于蒸馏、pass@k 和 RL 的结论应限定在论文选择的模型、预算和基准中。
2. **奖励与 rollout 如何影响策略学习**：MiMo 的论文分别研究规则奖励、组相对优化和 rollout 系统。它们组成可读的训练案例，但不同论文间机制复用或结果变化不等于对每个组件都完成了独立因果消融。
3. **模型扩展带来哪些系统取舍**：从 7B 稠密模型到 V2 的 MoE，再到 V2.6 的多模态训练和 V3 的 HySparse2，问题从训练信号扩展到激活参数、注意力与缓存。V3 的效率结论来自论文中的 80B-A3B 验证模型，不能算作已发布 V3 权重或其他模型的实测收益。

从 7B 的冷启动对照到 V2.6 的工具环境迁移，贯穿其中的问题是模型能否在训练中采样到可区分的行为，并把获得的反馈用于新情境。HySparse2 进一步改变长序列的读取方式。若压缩后丢失了决定后续操作的早期反馈，即便单步处理更快，完成任务也可能需要更多轮交互。评估这种取舍需要将历史证据检索、动作正确率与整条轨迹的资源消耗联系起来。

---

## 参考文献

### 一手 arXiv 技术报告
1. Xiaomi LLM-Core. [**MiMo: Unlocking the Reasoning Potential of Language Model — From Pretraining to Posttraining**](https://arxiv.org/abs/2505.07608). arXiv:2505.07608, 2025-05-12 (v2: 2025-06-05).
2. Xiaomi LLM-Core Team. [**MiMo-VL Technical Report**](https://arxiv.org/abs/2506.03569). arXiv:2506.03569, 2025-06-04.
3. Xiaomi MiMo-Core-Team. [**MiMo-Audio: Audio Language Models are Few-Shot Learners**](https://arxiv.org/abs/2512.23808). arXiv:2512.23808, 2025-09 / 2026-初.
4. Hao X. et al. (小米具身/智驾团队). **MiMo-Embodied: Cross-Domain Embodied Foundation Model**. arXiv:2511.16518, 2025-11.
5. Xiaomi LLM-Core Team. **Xiaomi MiMo-VL-Miloco Technical Report**. arXiv:2512.17436, 2025-12.

### 官方仓库与模型卡
6. GitHub: [`XiaomiMiMo/MiMo`](https://github.com/XiaomiMiMo/MiMo)
7. GitHub: [`XiaomiMiMo/MiMo-VL`](https://github.com/XiaomiMiMo/MiMo-VL)
8. GitHub: [`XiaomiMiMo/MiMo-Audio`](https://github.com/XiaomiMiMo/MiMo-Audio) / [`MiMo-Audio-Tokenizer`](https://github.com/XiaomiMiMo/MiMo-Audio-Tokenizer)
9. Hugging Face: [`XiaomiMiMo/MiMo-7B-RL`](https://huggingface.co/XiaomiMiMo/MiMo-7B-RL) / `MiMo-7B-RL-0530` / `MiMo-VL-7B-RL` / `MiMo-Audio-7B-Instruct` / `MiMo-V2-Flash`
10. ModelScope: [`XiaomiMiMo` 组织页](https://www.modelscope.cn/organization/XiaomiMiMo)
11. 官方平台：[mimo.xiaomi.com](https://mimo.xiaomi.com/) ；[platform.xiaomimimo.com](https://platform.xiaomimimo.com)

### 媒体与产业分析
12. 财新（2026-03-20）：[小米发布三款自研大模型 雷军称 2026 年 AI 投入将超 160 亿](https://m.caixin.com/m/2026-03-20/102425462.html)
13. 中国日报中文网（2026-03-20）：[小米 AI 大模型三连发！雷军：未来三年将在 AI 领域投入超 600 亿元](http://cn.chinadaily.com.cn/a/202603/20/WS69bcf34ea310942cc49a4239.html)
14. 雷峰网（2025-11-22）：[小米陈龙团队首作：统一具身与自动驾驶的开源模型 MiMo-Embodied](https://m.leiphone.com/category/ai/oPPkcJzOSXkgMttm.html)
15. 量子位（2026-03）：[小米神操作！认领榜一神秘模型 Hunter Alpha](https://www.qbitai.com/2026/03/389038.html)
16. 见路非道（2026-03-19）：[小米 MiMo-V2 系列完全指南：Pro/Omni/TTS 三大模型全面解读](https://www.cnblogs.com/sing1ee/p/19737250)
17. 华尔街见闻（2025-04-30）：[小米推出首个推理开源大模型 MiMo](https://wallstreetcn.com/articles/3746279)
18. 财联社（2025-04-30）：[小米首个推理大模型开源](https://www.cls.cn/detail/2020226)
19. 知乎专栏：[小米开源 MiMo-7B：从预训练到强化学习](https://zhuanlan.zhihu.com/p/1905558313715872209) / [MiMo-V2-Flash 技术细节全拆解](https://zhuanlan.zhihu.com/p/1987220975503310994)
20. AIGC 行业报告：《小米 AI 布局》（2024-12，东方财富研报）

### 2026-10 增量来源（MiMo-V2.6 / HySparse2）

**一手（官方 / 原文）**

21. Xiaomi MiMo 官方发布页：[MiMo-V2.6: Scaling Up Reinforcement Learning for Self-Improvement](https://mimo.mi.com/docs/en-US/news/latest/v2-6)（2026-09-22）
22. Xiaomi MiMo 官方更新时间线：[Model Release](https://mimo.mi.com/docs/en-US/updates/model) —— 2026-09-22「MiMo-V2.6 Series Release」（pro / flash / pro-ultraspeed）与 2026-10-21 退役说明
23. Xiaomi MiMo 官方定价页：[Pay-As-You-Go](https://mimo.mi.com/docs/en-US/price/pay-as-you-go)（2026-10-08 更新）
24. Xiaomi LLM-Core Team. [MiMo-V2.6: Scaling Reinforcement Learning Towards Self-Improvement](https://arxiv.org/abs/2610.11959). arXiv:2610.11959（v1 2026-10-08）｜技术报告 PDF：[MiMo_V2_6_technical_report.pdf](https://huggingface.co/XiaomiMiMo/MiMo-V2.6-Pro-RL/blob/main/MiMo_V2_6_technical_report.pdf)
25. HF 模型卡：[MiMo-V2.6-Pro-RL](https://huggingface.co/XiaomiMiMo/MiMo-V2.6-Pro-RL)（MIT；createdAt 2026-09-21T15:39Z）｜[MiMo-V2.6-Flash-RL](https://huggingface.co/XiaomiMiMo/MiMo-V2.6-Flash-RL)（MIT）
26. 两仓库 `config.json`（层数 / 专家 / heads / 上下文 / 模态的一手出处）：`MiMo-V2.6-Pro-RL/raw/main/config.json`、`MiMo-V2.6-Flash-RL/raw/main/config.json`；对照用 V2.5 配置：`MiMo-V2.5-Pro/raw/main/config.json`、`MiMo-V2.5/raw/main/config.json`
27. HF 合集：[MiMo-V2.6](https://huggingface.co/collections/XiaomiMiMo/mimo-v26)
28. Jianyu Wei, Yizhao Gao, … Fuli Luo. [HySparse2: Hybrid Sparse Attention with Two-Level KV Sharing](https://arxiv.org/abs/2609.26368). arXiv:2609.26368（v1 2026-09-22）｜[PDF](https://arxiv.org/pdf/2609.26368)
29. **V3 尚未公开发布的证据**：[HF 组织页](https://huggingface.co/XiaomiMiMo)（2026-10-17 最新为 V2.6 系列）、官方时间线（第 22 条）、[官方文档 sitemap](https://mimo.mi.com/sitemap.xml)（180 条 URL，无 V3 / HySparse 页面）

**二手 / 第三方**

30. Artificial Analysis 模型页（第三方独立评测）：[MiMo-V2.6-Pro](https://artificialanalysis.ai/models/mimo-v2-6-pro) ｜ [MiMo-V2.6-Flash](https://artificialanalysis.ai/models/mimo-v2-6-flash)
31. 环球网（2026-09-24，经新浪财经转载）：[V3 全新架构核心技术 HySparse2 正式发布 百万 Token 下预填充算力降低 5 倍](https://finance.sina.com.cn/jjxw/2026-09-24/doc-iniswvxm0582826.shtml) —— 「罗福莉宣布下一代 MiMo-V3 将搭载 HySparse2」一句的出处；数字口径以论文为准

### 新鲜度补核：MiMo-V2.6 工具调用重复与 MOPD 修复（2026-09-27）

小米团队随后披露 MiMo-V2.6 的 agent harness 中存在重复/洪泛工具调用：在内部回放集上，MiMo-V2.6-Flash-RL 训练过程中单轮超过 10 次调用的样本占比由 RL step 0 的 11.1% 上升至 step 20 的 24.6%，MiMo Code 子集升至 41.7%。团队指出原有“单轮超过 32 次才罚零分”的阈值使 8–32 次的过量调用未受惩罚；简单将阈值降至 8 在小型隔离数据有效，但在内部测试集上的重复率由 13.45% 降至 3.83% 仍未消除，且泛化有限。最终方案是训练重复调用专用 RL teacher，再用 teacher-prefix OPD 并入主模型；官方称该方案后跨 harness 的重复率显著下降，且一般基准保持稳定，并公开带 `MOPD` 后缀的检查点。

方法边界：发布页将重复率定义为同一轮中工具名和 JSON 规范化参数完全相同的调用比例，明确这是可回放的下界，不覆盖跨轮重复、语义近似调用或隐藏在 exec 脚本内的工具调用。报告披露的是厂商内部日志与回放集，结果不等于独立复现。

来源与锚点：Xiaomi MiMo Team，[Diagnosing and Mitigating Tool-Call Repetition in MiMo-V2.6](https://mimo.xiaomi.com/blog/mimo-v2-6-tool-call-repetition)，2026-09-27，“Tracing the Source”§§3–4、“A More Efficient and Generalizable Solution”及 MOPD 段，尤其指标定义、实验表格、图示和训练步骤说明；配套技术报告 §5.6。发布页列出方法和指标，但没有独立权重结果可确认 HF MOPD checkpoint 的存在或表现。
