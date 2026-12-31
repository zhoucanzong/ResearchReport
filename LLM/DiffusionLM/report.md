---
display_name: 扩散语言模型
type: topic-research
domain: LLM
subject: DiffusionLM
date: 2027-01-01
evidence: 精读原文
status: current
---

# 扩散语言模型：从随机遮盖到大规模并行生成

扩散语言模型把文本生成表述为从受扰动状态逐步恢复文本的过程。以 LLaDA 为例，训练时随机遮盖部分词元，模型根据其余内容预测被遮盖的位置。生成时从一组遮盖位置开始，每轮并行预测多个词元，再选择一部分保留到下一轮。

这种生成方式放宽了从左到右的顺序约束，同时引入位置间的协调问题。多个位置各自最可能的取值组合起来，未必构成概率最高的完整序列。提交过早可能固化不相容的选择，提交过少则会增加计算轮数。块扩散限制一次协调的范围，允许重写的方法则为已经提交的词元保留修正机会。

## 独立生成与投机草稿

扩散语言模型有两类常见的生成状态。掩码扩散从离散空位恢复词元，已经填入的词元可以作为下一轮的条件。连续扩散在嵌入空间中迭代，即使当前读出的词元保持不变，对应向量也可能继续移动。两者都能在一个块内并行更新，也都需要解决预测之间的依赖。

还需区分最终输出由谁决定。若扩散模型直接承担生成，比较对象是它自己的原始采样过程。若它只为自回归目标提供并行草稿，最终文本由后者的条件分布和验证规则决定。两种用途甚至可能共享类似的网络，却需要不同的验证方法。本文从[掩码模型](papers/2502.09992-llada.md)与[连续表示](papers/2612.47820-decodlm.md)解释两类状态，再比较[跨块投机与目标验证](topics/continuous-diffusion-and-verification.md)。

## 并行预测中的条件依赖

考虑一个只含两个待填位置的简化分布，合法的完整序列为 AB 和 BA，二者等概率出现。两个位置各自的边缘分布都在 A、B 上均匀分配。若分别按这两个分布独立抽样，会以一半的概率产生 AA 或 BB。此时每个位置的边缘预测都正确，联合采样仍然产生了训练分布中从未出现的组合。

逐轮去噪通过改变条件信息来缓解这种冲突。若第一轮只确定第一个位置，下一轮就能利用已知的 A 预测 B，或利用 B 预测 A。代价是多一次前向计算。真实文本中的依赖强度并不均匀，邻近的两个标点可能几乎独立，相距很远的变量定义和变量引用却可能高度相关。因此，固定每轮填充比例相当于对不同上下文施加同一计算预算，基于置信度的调度则尝试把更多轮次留给尚未确定的位置。

另一种思路是允许修改早先的决定。[LLaDA2.1](papers/LLaDA2.1-Token-Editing.md) 引入词元编辑，使后续上下文有机会纠正已经填入的内容。修订会使依赖旧词元的隐藏状态失效，能否高效刷新缓存成为新的执行问题。[CARD](papers/2601.22031-card.md) 等工作对应的速度与质量比较需要同时考虑更新范围、前向轮次和停止条件。每轮更新更多位置能否减少总体开销，最终取决于额外修订所占的时间。

### 协调错误与条件更新

前面的 AB、BA 例子解释了不同位置失去配合的情形。另一类错误即使在贪心解码下也会发生。设第一位置选择 A，第二位置在轮初也偏向 A，但模型一旦看到第一位置填入 A，就会把第二位置的最佳答案改成 B。并行和顺序两个过程分别得到 AA 与 AB。此处选择全都确定，改用共享随机数仍无法让第二位置看到更新后的条件。

[Li 与 Shen 的误差分解](papers/2612.06600-coordination-conditioning.md)固定每轮提交的位置与次序，以同一模型逐个填入后的联合分布为参照。先保留各位置的顺序边缘分布、去掉位置间依赖，就能测量协调差距。再将这些边缘换成轮初预测，便可单独观察条件差距。在唯一最大值的贪心设置下，前一项消失。作者在 HumanEval 上仍观察到明显的通过率下降，在 GSM8K 的部分配置中却观察到分歧频率相近而解题数量相同。哪一项条件发生变化、验证器是否会受到影响，必须分别判断。

### 三类需要验证的生成过程

对 [DFlash](../../Infra/SpeculativeDecoding/papers/2602.06036-dflash.md) 这类自回归草稿方案，验证器需要检查候选前缀是否与目标分布相容。树状验证把同一前缀下的多种候选并列展开，见 [DDTree](../../Infra/SpeculativeDecoding/papers/2604.12989-ddtree.md) 与 [PRESTO](../../Infra/SpeculativeDecoding/papers/2607.22634-presto.md)。

换成掩码扩散目标后，下一轮的条件还包括哪些位置已经填入。[SPOT](../../Infra/SpeculativeDecoding/papers/2610.22543-spot.md) 预测提交位置与词元，再核对状态转移。[Spiffy](../../Infra/SpeculativeDecoding/papers/2509.18085-spiffy.md) 研究有分布保持证明的验证，[PV-Decoding](../../Infra/SpeculativeDecoding/papers/2026.findings-emnlp.2228-pv-decoding.md) 采用经验性置信门控。若再引入外部自回归模型作为质量参照，[PoE-Bridge](../../Infra/SpeculativeDecoding/papers/2606.08048-poe-bridge.md) 等方法的近似误差会受重要性采样预算影响。

连续扩散模型中，词元读出稳定以后仍可能存在向量变化。[CD-Spec](papers/2612.49068-cd-spec.md) 将验证移到块边界。它保留每块原有的去噪步骤，利用暂定离散前缀提前执行后面的块。能够继承多少计算，取决于两个块之间实际传递的信息，详见下文的连续扩散部分。

### 掩码扩散与编辑路线的主要证据

以下分册分别讨论训练目标、分块方式和修订能力。原文位置见[来源清单](sources/MANIFEST.md)。

| 论文分册（固定来源：[MANIFEST](sources/MANIFEST.md)） | 机制位置 | 规模 / 可读证据 | 关键边界 |
|---|---|---|---|
| [LLaDA](papers/2502.09992-llada.md) | 随机比例 token mask + 双向 Transformer；多轮 mask-to-token 去噪 | 8B、2.3T 预训练 token；同量级自建 AR 与多个任务对照 | 多项任务与 AR 接近或不同方向，非普遍胜出；固定生成长度，无专用推理架构，也未证明比 KV-cache AR 更快 |
| [LLaDA 1.5 / VRPO](papers/2505.19223-llada-1.5-vrpo.md) | 用 ELBO 估计 masked diffusion 的序列概率，并用方差缩减做偏好优化 | 350K 偏好对、LLaDA-8B 单 epoch；Table 1–3 对照 SFT 与朴素 DPO | 比较支持该估计/优化方案在所测任务中的价值，不等于扩散偏好优化已普遍优于 AR 对齐 |
| [LLaDA 2.0](papers/LLaDA2.0-Scaling-to-100B.md) | 将自回归模型转换为扩散生成，并扩展到 16B/100B MoE | WSD 转换阶段与 1.5M DPO 对；给出大模型能力及 blockwise 服务结果 | 总 CPT token、训练步数和 GPU-hours 未完整披露；不能据参数规模 alone 推断训练效率或同预算能力 |
| [LLaDA 2.1](papers/LLaDA2.1-Token-Editing.md) | Mask-to-Token 之外增加 Token-to-Token 修订及跨块编辑 | 16B mini、100B flash；分别报告 Speed/Quality 模式、TPF、任务分数与 TPS | 速度、任务成绩、TPF 是不同指标；训练、RL、量化、内核与编辑策略同时变化，不能把 headline TPS 全归于 token editing |
| [LLaDA 2.2](papers/LLaDA2.2-Levenshtein-Editing.md) | 将固定位置的替换扩展到 keep / substitute / insert / delete，面向 agent draft 修订 | 官方 technical report；Figure 4 的同基座 SWE-bench Verified 微调消融为 35.8→44.4 | 没有 arXiv 版本或 PDF 许可声明；agent 汇总与吞吐对比为作者报告，评测 scaffold 存在差异 |
| [Block Diffusion](papers/2503.09573-block-diffusion.md) | 块间自回归、块内离散扩散 | 110M 控制实验揭示可变长度与 KV-cache 的结构折中 | 小模型实验不是 LLM 规模能力对照；2048 token PPL 与 AR 差距显著 |
| [SDAR](papers/2510.06303-sdar.md) | 由预训练 AR 继续训练为块扩散生成 | 30B science 模型的特定领域实验与 8B H200 吞吐分析 | 领域结果与预训练/推理 SFT 共同作用；吞吐受 batch 与块大小影响，通用推理结论混合 |
| [CARD](papers/2601.22031-card.md) | 保持严格因果注意力，对尾部窗口加噪并做置信度并行去噪 | 1B、300B FineWeb token；报 PPL、准确率及质量—吞吐曲线 | 仍落后其 AR 平均基线；更激进解码可提高吞吐但使 generation PPL 变差 |

## LLaDA：从左到右分解转向随机遮盖目标

自回归模型把序列概率写成逐 token 条件概率的乘积；LLaDA 则随机抽取遮盖率 `t∈(0,1]`，把序列 token 独立替换成 `[MASK]`，由双向 Transformer 同时预测所有被遮位置。训练损失只计遮盖位置，并以 `1/t` 加权；论文证明这一去噪目标是数据负对数似然的上界。[LLaDA §2.1–2.2、Appendix A.1](https://arxiv.org/html/2502.09992v3)

推理时模型从一段全 mask 的指定长度开始，反复预测所有未知位置，再按反向转移概率对一部分预测重新 mask。低置信度 remasking 在作者列出的设置中优于随机 remasking；这反映迭代顺序与错误修订策略很重要，不是训练目标的必然收益。用户必须预先给出回答长度，EOS 后内容再被裁掉；短答偏差与 EOS 处理因而是算法设计问题，不只是产品参数。[LLaDA §2.4、Appendix B.1、B.4、Table 9](papers/2502.09992-llada.md)

规模证据是可行性证据，不是“扩散胜过 AR”的证明。LLaDA 8B 使用 2.3T 预训练 token，论文报告与自建 LLaMA 3 8B 在 MMLU / GSM8K / HumanEval 上为 65.9 / 70.3 / 35.4 vs 65.4 / 48.7 / 34.8；但 BBH 为 49.7 vs 62.1。8B MDM 只训练一次且未调参，7B AR 基线并非完全同规模、同架构与同预算。阅读结果时应保留这个混合表，而不要抽出一项高分概括为整体能力优势。[Table 1、§3.1–3.2、Appendix B.2](papers/2502.09992-llada.md)

## 对齐：似然不可直接算，估计方差进入优化器（[LLaDA 1.5 分册](papers/2505.19223-llada-1.5-vrpo.md)）

自回归 DPO 可以直接算序列 log-probability；masked diffusion 的精确序列似然不可直接求，LLaDA 1.5 以 ELBO 的 Monte Carlo 估计替代。论文分析随机偏好分数经过 `log σ` 非线性后的估计误差，并用预算内增加 timestep 样本、policy/reference 共享样本等方法降低方差，提出 VRPO。[LLaDA 1.5 §2–4、Appendix B–D](https://arxiv.org/html/2505.19223v2)

该工作说明扩散对齐需要处理**目标估计的统计误差**，而不只是把 AR 的偏好算法名搬过来。它对 350K 内部偏好数据做单 epoch LLaDA-8B alignment；比较对象包含 SFT-only 与朴素 DPO。数字只支持该偏好集、训练预算和评测协议下的结果。它没有与强 AR 对齐模型在同一偏好数据、算力、评测脚本下完成全面对照，也没有独立复现。[Tables 1–3](papers/2505.19223-llada-1.5-vrpo.md)

### 从偏好估计到多轮决策中的奖励分配

即使把似然估计做得很稳定，奖励本身也可能缺少区分度。若一组答案全错，组内相对奖励无法说明哪一种解法更值得保留。DGA 从有偏好差异的样本学习能量排序，再把这种区分能力迁移到加权去噪。若一条轨迹最终成功，失败的中间动作又可能分到过多奖励。d3LLM-v2 在组内比较前降低无效动作的奖励，再单独蒸馏去噪轨迹来增加并行度。

[两种强化学习方案的机制与消融](topics/agentic-rl-and-gibbs-alignment.md)把这三个层次分开。候选排序影响学哪一份答案，动作门控决定哪一轮获得奖励，轨迹蒸馏决定多少位置可以一起恢复。只有最后一项直接训练减少去噪步数的能力。

## 扩展：规模、可修订状态与生成成本

LLaDA 2.0 把关注点从“能否训出 8B MDM”推进到**从 AR 基座转成 diffusion LM 时，转换训练和大规模推理怎样组织**。论文报告 16B/100B MoE 模型及 WSD 转换日程、DPO 阶段；但总继续预训练 token、优化步数和 GPU-hours 未完整披露，因此参数规模不能替代同算力预算对照。[LLaDA 2.0 §§3–7、Table 2、Figs. 1–6](papers/LLaDA2.0-Scaling-to-100B.md)

LLaDA 2.1 的 token editing 让模型不仅填 mask，也能撤回并替换已写 token；Multi-Block Editing (MBE) 允许后续上下文回看先前 block。S Mode 增加并行度，Q Mode 侧重质量：flash 平均任务分数/TPF 分别是 72.34/5.93 与 73.54/3.64；Table 3 的量化 HumanEval+ 吞吐为 891.74 TPS，但相对未量化项报告 −3.04 分。MBE 子集的平均分改善同时伴随 TPF 下降。由于训练目标、RL、量化和服务实现共同变化，这些证据不能把整体吞吐收益单因归给编辑机制。[Tables 1–4、Figs. 1–3、§6](papers/LLaDA2.1-Token-Editing.md)

LLaDA 2.2 在此基础上增加**局部长度变化**：以 draft/target 的最长公共子序列产生 keep、substitute、insert、delete 标签；插入将一个 token 扩成 `[MASK]` 与原 token，删除则移位后续 token，并在 block 内 padding 或截断恢复容量。官方技术报告在相同基座、相同 SWE trajectories 的微调比较中报告 SWE-bench Verified 从 35.8 到 44.4；这是直接支持“编辑动作对该训练设置有用”的证据，不是普遍 agent 能力提升的保证。该报告没有 arXiv 编号，官网标注 2026-07-01，而 commit-pinned PDF 元数据/上传时间为 2026-07-22；PDF 未声明许可。其 Ling 对比使用不同 SWE scaffold，吞吐缺少足够可移植的硬件与并发细节，不能将官网technical report等同经同行评审的 AR 基准排名。[PDF §§3–5、Fig. 4、Tables 1–3](papers/LLaDA2.2-Levenshtein-Editing.md)

跨论文看，扩散生成的工程问题至少有三层：固定长度与 EOS 规则决定输出长度能否自然停止；全局迭代去噪与分块生成决定前向次数和 KV 管理；已有 token 能否修订决定并行草稿错误是否可以回滚。若论文仅报告 tokens-per-forward (TPF)，还不足以知道墙钟吞吐；如果只报 TPS，则还要核对硬件、并发、prompt/output 长度、量化、内核和计时边界。完整 evidence matrix 与实验配置见各论文分册和 [MANIFEST](sources/MANIFEST.md)。

## 并行度、缓存刷新与跨位置反馈

离散扩散模型可以在同一轮提交多个词元。若一个位置已经确定，邻近位置仍可能在后续轮次改变。由于注意力允许这个位置读取邻居，它对应的隐藏表示也可能更新。继续使用旧缓存节省了计算，却引入了与完整重算之间的偏差。

[词元提交、缓存刷新与位置依赖](topics/when-to-commit-and-refresh.md)把三项优化放在一起比较。TELL 按词元校准提交阈值，主要影响去噪轮数。Coverage, Not Ranking 研究每轮重算哪些位置，指出固定排序可能让部分位置长期得不到刷新。CDLM-Solver 针对连续扩散，考察位置之间何时能有效传递预测变化。三者分别改变轮数、单轮开销和预测的一致性，需要用不同的实验衡量。

## 连续扩散中的表示、训练与跨块执行

连续扩散把每个词元映射为向量，加入高斯噪声后，让双向网络根据整段带噪序列估计原始文本。若一个位置仍有两个候选，模型可以把两者的概率加权为一个连续向量，作为下一次更新的方向。与直接揭开掩码相比，模型能够先传递一部分倾向，再根据其他位置的变化修正它。在代码中，变量声明和后续引用可能在多轮更新里逐渐偏向同一个名称。代价是每轮都要维护中间状态，而且词元分布与向量变化之间并非一一对应。

### 去噪方向与词元分类的分工

[DecoDLM](papers/2612.47820-decodlm.md) 把局部信号的恢复与上下文分类分开。低维信道表定义每个词元加噪前所在的位置，高维输出表刻画候选与上下文的相容程度。两部分打分相加形成同一份词元分布。模型把这份分布在两张表中的期望一起交给下一轮，使后续网络既能利用连续方向，也能保留较丰富的候选类别信息。额外交叉熵只更新预测器，避免它通过两个梯度入口同时改变信道几何。

对不同噪声强度分配多少训练样本也会影响结果。DecoDLM 让扩散损失和分类器梯度共用带噪观察，控制两种估计相对于均匀抽样的二阶矩，再据此分配生成时的求值节点。作者在 LM1B、长度 128 的训练中观察到两表具有不同的词汇相似性结构。该研究仍缺把双表和调度分别开关的完整消融，且部分采样设置的外部困惑度差异会在匹配词汇熵后缩小。解释性能时，表示、采样预算和输出多样性需要共同考虑。

### 任务奖励在连续模型中如何起作用

[奖励加权去噪](papers/2612.45930-reward-weighted-denoising.md)以最终答案获得的奖励作为训练依据。作者在 Sigma-3B 上重新给各回答块加入噪声，保留干净的先前块，按同一问题下不同回答的相对表现调整去噪梯度。若直接惩罚连续向量误差，两个嵌入很近的操作符之间即使出现误选，模型也可能只收到微小的修正。交叉熵则直接反映正确词元获得的概率。

作者在单元测试驱动的代码任务中发现，词元监督对代码迁移较有利，在只检查末尾数字的数学任务上差距较小。把平方误差移到词元间等距的空间，或调整每份回答的归一化方式，可以缩小代码任务的差距。这个消融把词元几何的影响从损失形式中分离出来。它也表明，验证器能否看到细节错误会影响不同训练目标的相对收益。

### 保留原生采样器的跨块投机

[CD-Spec](papers/2612.49068-cd-spec.md) 研究怎样缩短多个块之间的等待。设块 A 仍在去噪，当前读出的完整词元序列为甲。模型按甲提前启动块 B，同时继续更新 A。若 A 最终仍提交甲，且 A 对 B 的全部影响都由离散词元决定，那么在初始噪声、每步随机量和位置一致时，B 已完成的计算与串行执行相同。若 A 改为乙，原先的 B 分支就会暂停。若甲稍后恢复，保存的分支仍可继续。这种复用要求整个尚未确认的祖先前缀一致。若 A 还向 B 传递最终连续向量，单凭甲这个读出就无法决定 B 的初始条件。

[原文表 1、表 3 与 §4.4](https://arxiv.org/html/2612.49068v1#S4.SS4)同时解释了算法和设备的约束。窄块单请求时，一轮计算还容得下其他块。宽块 Sigma-8B 在静态批量 4–8 的实验中接近算力饱和，限制额外投机深度后，吞吐也只与串行基线接近。保留原有去噪轮数、减少依次发起的前向次数、缩短真实等待时间，是三项需要各自证据的结论。与改变更新方向的 CDLM-Solver 和由自回归目标把关的扩散草稿对照，见[连续扩散与投机验证综合](topics/continuous-diffusion-and-verification.md)。

## 提交长度、共享权重和迭代深度的三种安排

连续扩散使用多个位置共同推断，不要求每轮把这些位置全部固定下来。[FloMoT](papers/2612.40371-flomot.md) 让因果分支编码干净历史，另一个分支在当前块内反复求解。在最后一步确定每个位置的候选之后，它回看最近多步对**同一个候选**的预测概率。如果第三位直到最后一步才改选，前两位已经稳定，算法就先提交前两位。第三位以后的内容参与过推断，仍有机会在新前缀下修订。论文在同一双分支模型上比较整块提交与自适应提交，后者改善了所测代码与数学任务。与单分支因果模型比较时，还需考虑两条分支合计的训练参数与不同的权重平均方式。

选择是否共享主干又引出另一组取舍。[TriAD](papers/2612.29567-triad.md) 冻结已有因果权重，用低秩增量和独立的归一化参数切换模式。直接扩散生成时，因果路径编码已完成的块。切换到自投机时，浅层路径一次提出多个词元，完整因果路径重新决定能提交的前缀。浅层草稿保留更多读取历史的注意力子层，同时隔层跳过前馈计算。这一做法与 [DStreamer](../../Infra/SpeculativeDecoding/papers/2612.04814-dstreamer.md) 形成对照。后者借助部分遮盖和一致性蒸馏训练一次前向的适配器，部署时并不执行多轮去噪。两项研究都利用扩散训练，只有在明确最后由哪条路径作出选择后，才能确定应与哪种生成器比较。

[Basil 1B](papers/2612.37545-basil.md) 同时引入两重迭代。一次前向内部多次执行共享的网络核心，去噪步骤之间又传回上轮隐状态。它从开放位置中按置信度选择下一处填入的词元，因而提前计算未来状态时还要预测提交次序。逐步参考会在每次选择后刷新隐状态，而并行验证中的多个状态读取同一份旧表示。这说明精确复用需要保留真正决定下一步的全部信息。对 CD-Spec，清晰的跨块接口让离散前缀相同足以复用后续计算。对携带跨步隐状态的 Basil，仅确认离散词元仍可能留下差异。

这些方法共同揭示了扩散生成中的三项独立预算。提高块宽让更多位置共同提供条件，增加网络求值次数让候选有更多修订机会，增加单次提交量才会减少重新开始的轮数。三者在相同设备时间下相互竞争。对一个具体模型，解释速度变化需要知道额外计算放在前缀编码、块内反复去噪还是事后的因果验证。

## Google DiffusionGemma：扩散生成进入开放模型生态

DiffusionGemma 把本专题的扩散解码路线落到一个可下载的开放权重模型上。它是 Google 于 2026-06-10 发布的**实验性模型**，Apache 2.0 权重；现有主要材料是官方发布稿、开发指南和模型卡，尚不是独立同行评审论文，因此其方法说明和基准结果都应标作开发者自述。[发布稿](https://blog.google/innovation-and-ai/technology/developers-tools/diffusion-gemma-faster-text-generation/) · [开发指南](https://developers.googleblog.com/en/diffusiongemma-the-developer-guide/) · [模型卡](https://ai.google.dev/gemma/docs/diffusiongemma/model_card)

官方材料描述的采样结构是**自回归上下文编码器 + 双向扩散解码器**：encoder 先处理 prompt 并建立 KV cache；decoder 对一个含 256 个位置的 token canvas 做双向注意力和多轮去噪，低熵 token 可先定稿，其余位置继续重噪声并修订；完成的块再由 encoder 读入、追加至 KV cache，随后初始化下一个 canvas。这形成“块内并行修订、块间因果推进”的 block-autoregressive 解码，从而同时保留开放式长度生成和块内双向信息流。[开发指南 “The Architecture”](https://developers.googleblog.com/en/diffusiongemma-the-developer-guide/) · [模型卡 “Model Overview”](https://ai.google.dev/gemma/docs/diffusiongemma/model_card)

| 设计 | 公开材料所述 | 读者应如何理解 |
|---|---|---|
| 基座与激活计算 | Gemma 4 26B A4B MoE；模型卡写总量 25.2B、每 token 激活约 3.8B 参数 | “26B A4B”是型号口径，表格内部的总参数更精确；稀疏激活量不等于权重存储量 |
| 去噪对象 | 离散文本 token canvas，默认块长 256 | 不是图像扩散，也不是将完整回答从左到右逐 token 生成 |
| 上下文与块提交 | prompt 由 causal encoder 编码；定稿 canvas 进入 KV cache，再生成下一块 | 当前块可以双向互看，跨块仍按历史上下文推进；与整句全局并行去噪的 MDM 有结构区别 |
| 输入输出 | 模型卡描述 text/image/video 输入、text 输出 | 任务能力以固定模型卡和软件配置为准；不能把支持视觉/视频输入读成生成视频 |
| 推理目标 | 面向单卡、低 batch、交互式本地生成 | Google 报告的“最高 4×”针对其指定 GPU/采样配置；官方也说明高并发云端自回归模型可更充分利用硬件 |

它与本专题已有路线的关系是：LLaDA 研究全序列 mask-to-token 去噪；Block Diffusion 把自回归结构和块内扩散结合；DiffusionGemma 则提供一个基于 Gemma4 MoE、prompt causal prefill、canvas 双向去噪并分块提交的开放模型实例。它是这种路线的产品化研究载体，但不能据一个型号推断所有块扩散模型都用同样的采样器、上下文架构或长度控制。

它的主要取舍也应连同官方对照一起读。模型卡将 DiffusionGemma 与同基座 Gemma4 26B A4B 列在一起：在 MMLU-Pro 上报告 77.6 对 82.6，在 AIME 2026（no tools）上 69.1 对 88.3；官方发布稿明确说其整体输出质量低于标准 Gemma4。速度与质量不是同一维度：该模型瞄准低 batch 单加速器的交互延迟，不能从局部 TPS 主张推导高并发 serving 的吞吐优势，也不能说它普遍优于自回归 Gemma4。[模型卡 benchmark 表](https://ai.google.dev/gemma/docs/diffusiongemma/model_card) · [官方发布稿](https://blog.google/innovation-and-ai/technology/developers-tools/diffusion-gemma-faster-text-generation/)

这里的公开证据仍有边界：没有独立复现、没有同行评审技术报告；Google 的开发指南能说明架构流程，但不能替代对不同 prompt 长度、batch、canvas/去噪步数、硬件和 serving 环境的同条件比较。因而目前最稳妥的学习结论是：**扩散语言模型已从论文中的生成目标和块机制，扩展到一款公开权重的具体系统；其价值主张是特定低并发推理路径的速度—质量折中，而不是已证明的通用替代。**

## 语音交互中的块扩散自投机

[LLaDA3.0-Live](../RealtimeMultimodal/papers/2612.44721-llada-live.md) 把块扩散与自回归目标用于同一个语音助手。扩散路径并行提出候选，自回归路径按从左到右的贪心选择确定可提交的连续前缀。语音合成只能依赖已确认的内容，块后方孤立的正确词元仍需等待前面的位置得到确认。因此它的接受长度与独立扩散模型一轮能够填入的空位数量，描述的是不同的执行约束。

## 阅读路线与范围

- 掩码与编辑路线从 [LLaDA](papers/2502.09992-llada.md) 的随机遮盖出发，经过 [LLaDA 1.5](papers/2505.19223-llada-1.5-vrpo.md) 的偏好估计、[LLaDA 2.0](papers/LLaDA2.0-Scaling-to-100B.md) 的大规模转换，再对照 [2.1 的替换修订](papers/LLaDA2.1-Token-Editing.md)与 [2.2 的插入删除](papers/LLaDA2.2-Levenshtein-Editing.md)。
- 生成顺序路线关注 [Block Diffusion](papers/2503.09573-block-diffusion.md)、[SDAR](papers/2510.06303-sdar.md) 和 [CARD](papers/2601.22031-card.md) 如何限制可见信息，再以[协调和条件差距](papers/2612.06600-coordination-conditioning.md)解释并行提交的风险。
- 连续扩散路线从 [DecoDLM 的表示分工](papers/2612.47820-decodlm.md)进入[奖励加权去噪](papers/2612.45930-reward-weighted-denoising.md)，再用 [CD-Spec](papers/2612.49068-cd-spec.md) 理解跨块依赖。三篇论文比较的是不同研究问题，彼此没有预设的模型继承关系。
- 系统路线将[词元提交与缓存刷新](topics/when-to-commit-and-refresh.md)、[连续轨迹复用](topics/continuous-diffusion-and-verification.md)和[自回归目标的扩散草稿](../../Infra/SpeculativeDecoding/topics/diffusion-drafters.md)放在一起比较。

## 尚未解决的问题

- 双向去噪、块级自回归和因果扩散模型在相同 token、算力、数据质量、模型规模下，能力与训练效率如何变化？
- 训练算力之外，怎样统一计入全序列迭代前向、KV cache、量化与并发服务成本，形成可复算的质量—延迟—吞吐曲线？
- 允许 token revision 后，错误修复与错误引入各有多常见；如何避免反复改写、长程事实漂移和结构性回归？
- 扩散模型的可变长度生成、EOS 学习、长上下文和工具调用稳定性，能否在同一开放评测协议里检验？这些边界在 [LLaDA](papers/2502.09992-llada.md) 与 [LLaDA2.2 技术报告](papers/LLaDA2.2-Levenshtein-Editing.md) 中已有局部证据，但尚非同协议对照。
- 大规模 LLaDA 转换结果中，哪些增益来自扩散目标，哪些来自新增数据、RL、采样器、服务内核与评测预算？

论文版本、许可、原文定位与证据范围见[来源清单](sources/MANIFEST.md)。
