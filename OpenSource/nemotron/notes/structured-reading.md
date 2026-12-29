# Nemotron-Labs-Diffusion 结构化阅读笔记

> **论文**: Nemotron-Labs-Diffusion: A Tri-Mode Language Model Unifying Autoregressive, Diffusion, and Self-Speculation Decoding
> **作者**: Yonggan Fu et al. (NVIDIA + Georgia Tech + HKU + MIT)
> **日期**: 2026-05-19
> **页数**: 21
> **阅读日期**: 2026-05-27
> **结构化 JSON**: [`papers/nemotron-labs-diffusion.json`](../papers/nemotron-labs-diffusion.json)

---

## 三种模式的比较条件

[主报告](../report.md)依据[技术报告 v1](../sources/MANIFEST.md)区分了两类比较。联合训练实验考察共享参数能否兼顾自回归与块扩散预测。解码实验还需要考虑每轮提交多少位置、调用几次网络以及每次调用的实际耗时。下文保留相应实验的定位。

## 1. 研究背景与三大问题

AR LM 的串行解码在低 batch 部署下严重欠用 GPU；Diffusion LM 虽能并行解码，但精度落后且训练效率低（不利用左到右先验）。论文围绕：

- **Q1**：AR 与 Diffusion 应该竞争还是融合？
- **Q2**：Diffusion 能否提供比 MTP 更强的加速？
- **Q3**：Diffusion 解码是否值得长期研究（有多大潜力）？

## 2. 训练框架（Sec.2）

### 2.1 联合损失
$$\mathcal{L}(\theta) = \mathcal{L}_{AR}(\theta) + \alpha \cdot \mathcal{L}_{diff}(\theta), \quad \alpha = 0.3$$

- **AR loss**：标准 next-token CE（causal）。
- **Diffusion loss**：block-wise denoising，序列分为 $B$ 个 block，每个 block 内 token 按 noise level $t \in [0,1]$ 被掩码，loss 含 $1/t$ 重权。
- 表 2 在五个候选权重中比较两类任务的均值，二者都在 0.3 处最高。该结果依赖论文的初始化、数据和训练预算。

### 2.2 注意力与 Dual-Stream
- 训练时把序列复制两份：一份 **clean**（用于 AR loss）、一份 **noisy**（用于 diffusion loss）。
- **Clean→Clean** 严格 causal（与先前 [9,10] 的 block-wise 不同），避免标签泄漏；这样 AR loss 与 diffusion loss 可在同一次 forward-backward 内计算。
- **Noisy→Noisy** intra-block 双向、跨 block causal；**Noisy→Clean** 让 noisy block 看 clean prefix 实现 condition。

### 2.3 关键训练技巧
Table 1 的两个较大累计增量（25B-token CPT、diffusion mode、6项编码/数学任务均值；非独立移除实验）：
- **累计加入 AR loss：62.80→70.28，+7.48个百分点**（diffusion mode 的 avg accuracy）
- **累计加入两阶段训练：57.06→62.80，+5.74个百分点**

其它技巧：
- **Global Loss Averaging（Eq.5）**：用 batch 内全部 $NL$ token 数归一化（而非 sequence-wise）。原因：diffusion loss 的 $1/t$ 重权 + 每条 sample 不同噪声 token 数，导致 sequence-wise 平均会放大小 $t$ 样本的影响，增大梯度方差。
  - 类比 RL 中 GRPO vs DAPO 的 aggregation 选择。
- **DP-rank varying masking ratios**：不同 data parallel rank 用不同 noise level，进一步降方差。
- **Two-stage**：Stage 1 纯 AR（α=0，1T tokens）建立左到右先验 → Stage 2 联合（α=0.3，300B tokens）。

### 2.4 AR 与 Diffusion 损失互相影响
- **AR loss 提升 diffusion 精度**（+7.48%，最大收益）。
- **Diffusion loss 几乎不损 AR 精度**（base +0.14个百分点、instruct +0.43个百分点）。
- 表 3 中部分单项成绩下降，说明平均表现和任务之间的取舍需要分别讨论。
- Table3中两个下降的具体任务：instruct 模型在 IFEval -3.01个百分点、HumanEval -2.44个百分点——说明严格指令遵循略受影响。

## 3. 三模式推理（Sec.3）

### 3.1 Mode 1: AR
标准 left-to-right 解码，适合 **高并发**（compute-bound 场景）。

### 3.2 Mode 2: Block-wise Diffusion
- 按 block 解码，block 内并行 denoise，confidence > 阈值即 commit。
- **可选训练采样器**：把"top-1 是否会被最终 commit"作为分类任务训练一个轻量 head，让 commit 决策从启发式 → 学习到的。
- 在 8B 上把 Pareto frontier 整体上移：相同精度下 +1.3× TPF，或相同 TPF 下 +10.6% 精度。

### 3.3 Mode 3: Linear Self-Speculation
两次 forward：
1. **Drafting (diffusion)**：在 verified prefix 后接 $k$ 个 mask，并行 denoise 得到 $\hat{x}_{n+1}, ..., \hat{x}_{n+k}$。
2. **Verification (AR)**：用 causal AR 跑一次 forward，逐位置匹配；接受最长匹配前缀 + 第一个 reject 位置的 AR token（标准 speculative decoding）。

**LoRA-Drafter 增强**：仅在 attention 的 $o_{proj}$ 加 LoRA（rank=128, α=512，~36M 参 / 0.4% backbone），用 **LK-hybrid distribution-matching loss + token CE** 训练。

关键细节 **"accepted+1" loss mask**：loss 只在接受前缀 + 第一个 reject 位置计算，因为 inference 时验证器 KV cache 会在 reject 点重建——若在更靠后的位置计算 loss，会让 drafter 学到一个 deployment 时永远观察不到的反事实分布。

LK-hybrid loss：
$$\mathcal{L}^{LK}_j = \lambda_j \cdot KL(\tilde{p}_j \| \tilde{q}_j) + (1-\lambda_j) \cdot \frac{1}{2} \sum_v |\tilde{p}_j(v) - \tilde{q}_j(v)|$$
其中 $\lambda_j = \exp(-\eta \cdot \mathrm{sg}[\alpha_j])$ 自适应：训练早期（$\alpha_j$ 小）行为像 KL（强匹配梯度），训练后期（$\alpha_j \to 1$）行为像 TV（直接最小化接受率 gap）。

### 3.4 Variant: Quadratic Self-Speculation
单 forward 内通过结构化 attention mask 同时做 draft + verify——更高的 TPF/step（6.38 vs 6.99），但因 FlexAttention kernel 未充分优化，wall-clock 反而比 Linear SS 慢，默认使用 Linear。

## 4. Speed-of-Light 分析（Sec.4）

### 4.1 SOL 构造
两步定义 oracle：
1. **Serial denoising**：从 all-mask 开始，每步只 commit 当前最大 peak prob 位置的 argmax，跑 $B$ 步得到收敛 target $\mathbf{t}$。这定义了"diffusion 模型在没有任何并行的情况下会收敛到什么"。
2. **Recursive Dynamic Compaction**：并行 commit 时，对当前匹配 serial target 的位置按 confidence 排序，二分搜索能 "safely commit" 的最大前缀。**Safety check** 通过递归 simulate（greedy acceptance，预算 5000 forward）验证：commit 之后剩余位置仍能收敛到 $\mathbf{t}$。

### 4.2 参照答案与提交规则

在 713 条 SPEED-Bench 请求、块长 32 的分析中，作者给出的平均接受长度为 SOL 7.60、线性自投机 6.82。按前向开销调整后，图 7 的对应产出为 6.02 和 3.41。以 3.41 为基准，论文报告前者高 76.5%。这一差距同时包含连续前缀约束和起草、验证两次前向的影响。

SOL 还要先取得串行去噪的输出作为参照，再搜索与之相容的位置集合。每块有 5,000 次模拟前向的检查预算。在线采样器没有预先给定的答案，部署时也需要计入选择和验证候选的耗时。比较真实执行效率应使用同一设备和请求分布下的吞吐或时延。

## 5. 模型家族（Sec.5）

| 规模 | 训练设置 |
|------|----------|
| Base | 起点 Ministral3，Stage1 1T tokens (α=0)，Stage2 300B tokens (α=0.3)，bs=512、seq=4096，256× H100，WSD 调度，AdamW |
| Instruct | 起点 base，SFT 45B tokens、bs=256、seq=16k、α=0.3、lr 2.5e-6→2.5e-7 |
| VLM | LM 来自 NLD-8B Instruct、vision encoder 来自 Ministral3-8B-Instruct VLM，**Asymmetric Dual-Stream**（noisy 半流去掉 vision token，减少 FLOPs）|

## 6. 实验结果（Sec.6）

### 6.1 8B Instruct 结果（Tab.5）
| 模型 | Mode | Avg Acc (%) | TPF |
|------|------|--------|------|
| Qwen3-8B | AR | 62.75 | 1.00 |
| LLaDA-8B | Diff | 37.24 | 1.00 |
| Dream-7B | Diff | 40.54 | 1.00 |
| SDAR-8B | Diff | 50.57 | 1.75 |
| **NLD-8B** | AR | **63.61** | 1.00 |
| **NLD-8B** | Diff | 63.18 | 2.57 |
| **NLD-8B** | Linear SS | 62.81 | **5.99** |
| **NLD-8B** | Quad. SS | **64.04** | 6.38 |

NLD-8B 各模式精度均高于或匹敌 Qwen3-8B，且 self-speculation 把 TPF 拉到 6×。

### 6.2 规模扩展（3B/14B，Tab.7）
- NLD-3B Quad SS: 55.80% acc / 5.42× TPF（超过 Qwen3-4B 的 53.23%）。
- NLD-14B Quad SS: 68.15% acc / 6.92× TPF（超过 Qwen3-14B 的 65.17%）。
- 越大模型越能解锁并行：3B → 14B 的 Linear SS TPF 从 4.36× 涨到 5.96×。

### 6.3 Base Models（Tab.8）
- NLD-8B base AR: 71.89%（vs Qwen3-8B 71.58%、Ministral3-8B 66.75%）。
- NLD-8B Diff: 比 LLaDA-8B +17.21%、比 Dream-7B +6.83%。
- Quad SS 达 7.04× TPF。

### 6.4 VLM（Tab.9）
- NLD-VLM-8B AR: 59.5%（比 LLaDA-V-8B +1.3%）。
- Linear SS 在 > 200 token 长回答时 TPF 7.45×——**长回答场景优势最大**。

### 6.5 推理效率（Fig.9）
- GB200 上 Linear SS 比 AR 加速 **3.3×**（CUDA kernel 优化后 3.97×，1015 tok/sec）。
- 相比 Qwen3-8B-Eagle3：GB200 2.4×、RTX Pro 6000 2.3×、DGX Spark 1.8×。
- **接受长度对比**（Tab.10，draft length 31）：
  - NLD Native 5.46 / LoRA 6.82
  - Eagle3 2.75 / MTP 4.24
  - diffusion-friendly 4 类（coding/math/reasoning/multilingual）差距进一步拉大到 6.75/8.69 vs 2.81/4.73

## 7. 从联合训练到执行速度

表 1 的累积消融说明，在前序训练设置已确定时，加入自回归监督改善了扩散模式的平均表现。若改变初始化或各阶段数据量，两种监督的梯度关系也可能变化。表 2 的权重扫描适合解释当前训练配方，跨初始化的比较仍需单独设计。

同一模型承担起草和验证后，接受长度与耗时之间仍隔着计算布局。表 5 中二次自投机的每次前向产出高于线性自投机，图 1b 的设备表现却相反。二次布局扩大了同时试算的位置集合，注意力掩码及内核效率改变了单位前向的代价。若要判断并行性能否转化为吞吐收益，应在同一模型和验收规则下比较不同内核，并单列草稿、验证与状态更新的耗时。
