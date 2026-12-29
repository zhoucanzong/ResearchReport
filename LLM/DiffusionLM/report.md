---
display_name: 扩散语言模型
type: topic-research
domain: LLM
subject: DiffusionLM
date: 2026-12-30
evidence: 精读原文
status: current
---

# 扩散语言模型：从随机遮盖到大规模并行生成

扩散语言模型把文本生成表述为从受扰动状态逐步恢复文本的过程。以 LLaDA 为例，训练时随机遮盖部分词元，模型根据其余内容预测被遮盖的位置。生成时从一组遮盖位置开始，每轮并行预测多个词元，再选择一部分保留到下一轮。

这种生成方式放宽了从左到右的顺序约束，同时引入位置间的协调问题。多个位置各自最可能的取值组合起来，未必构成概率最高的完整序列。提交过早可能固化不相容的选择，提交过少则会增加计算轮数。块扩散限制一次协调的范围，允许重写的方法则为已经提交的词元保留修正机会。

## 独立生成与投机草稿

当扩散模型直接生成最终文本时，研究重点是去噪轨迹、序列质量和计算轮数。当扩散模型仅提供草稿时，最终输出还受自回归目标模型的验证规则约束。两种用途的速度基线和正确性条件分别见[投机解码](../../Infra/SpeculativeDecoding/report.md)与[扩散草稿和目标验证](../../Infra/SpeculativeDecoding/topics/diffusion-drafters.md)。版本与原文位置见[来源清单](sources/MANIFEST.md)。

## 并行预测中的条件依赖

考虑一个只含两个待填位置的简化分布，合法的完整序列为 AB 和 BA，二者等概率出现。两个位置各自的边缘分布都在 A、B 上均匀分配。若分别按这两个分布独立抽样，会以一半的概率产生 AA 或 BB。此时每个位置的边缘预测都正确，联合采样仍然产生了训练分布中从未出现的组合。

逐轮去噪通过改变条件信息来缓解这种冲突。若第一轮只确定第一个位置，下一轮就能利用已知的 A 预测 B，或利用 B 预测 A。代价是多一次前向计算。真实文本中的依赖强度并不均匀，邻近的两个标点可能几乎独立，相距很远的变量定义和变量引用却可能高度相关。因此，固定每轮填充比例相当于对不同上下文施加同一计算预算，基于置信度的调度则尝试把更多轮次留给尚未确定的位置。

另一种思路是允许修改早先的决定。[LLaDA2.1](papers/LLaDA2.1-Token-Editing.md) 引入词元编辑，使后续上下文有机会纠正已经填入的内容。修订会使依赖旧词元的隐藏状态失效，能否高效刷新缓存成为新的执行问题。[CARD](papers/2601.22031-card.md) 等工作对应的速度与质量比较需要同时考虑更新范围、前向轮次和停止条件。每轮更新更多位置能否减少总体开销，最终取决于额外修订所占的时间。

### 两种投机验证对象

扩散草稿为自回归模型提出候选时，验证器处理的是已确认前缀上的下一词元分布。扩散模型预测自身未来的去噪状态时，验证器则需要考虑尚未提交的位置、遮盖模式和时间步。即使两种方法都能跳过若干次前向，所要恢复的随机过程也不同。PoE-Bridge 又引入自回归质量参照，以有限次数的重要性采样构造近似，误差随可用样本预算而变化。

建议先读[跨专题综合分析](../../Infra/SpeculativeDecoding/topics/diffusion-drafters.md)，再按问题进入代表论文：块扩散怎样作为 AR 草稿见 [DFlash](../../Infra/SpeculativeDecoding/papers/2602.06036-dflash.md)；如何把每个位置的候选用进验证树见 [DDTree](../../Infra/SpeculativeDecoding/papers/2604.12989-ddtree.md) 与 [PRESTO](../../Infra/SpeculativeDecoding/papers/2607.22634-presto.md)；怎样加速 dLLM 自身，可对照有分布保持证明的 [Spiffy](../../Infra/SpeculativeDecoding/papers/2509.18085-spiffy.md) 和以经验性置信门控换取较少解码轮数的 [PV-Decoding](../../Infra/SpeculativeDecoding/papers/2026.findings-emnlp.2228-pv-decoding.md)；怎样以有限预算逼近 AR 质量见 [PoE-Bridge](../../Infra/SpeculativeDecoding/papers/2606.08048-poe-bridge.md)。

表内证据按固定论文逐篇定位；缓存、许可和各自未核实边界见 [MANIFEST](sources/MANIFEST.md)。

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

[LLaDA3.0-Live](../RealtimeMultimodal/papers/2612.44721-llada-live.md) 把块扩散和自回归目标放进同一个语音助手。扩散路径可以同时起草几个字，最终能说到哪里，由自回归路径从左到右的贪心选择决定。这就解释了为什么它叫 LLaDA，却不能直接拿它每次前向生成的字数，和独立扩散模型一次填好的空位数比较。前者要保住一个连续前缀，后者还可以先填句尾。

## 阅读路线与范围

建议按问题阅读：先读 [LLaDA](papers/2502.09992-llada.md)理解随机 mask objective 和固定长度反向采样；接着读 [LLaDA 1.5](papers/2505.19223-llada-1.5-vrpo.md)看扩散概率估计怎样影响 DPO；再读 [LLaDA 2.0](papers/LLaDA2.0-Scaling-to-100B.md)看模型转换与大规模训练；最后依次读 [LLaDA 2.1](papers/LLaDA2.1-Token-Editing.md)与 [LLaDA 2.2](papers/LLaDA2.2-Levenshtein-Editing.md)，比较替换修订与插入/删除编辑。Block Diffusion、SDAR 与 CARD 用来比较不同条件化和生成顺序，而不是扩充模型名录。

纳入边界：视觉生成 diffusion 不属于本专题；以 diffusion drafter 为 AR target 加速、对 dLLM 自身做 self-speculation、或用 DLM 候选逼近 AR 质量的工作，统一见[投机解码的扩散交叉专题](../../Infra/SpeculativeDecoding/topics/diffusion-drafters.md)。本报告继续聚焦扩散模型本身的训练目标、去噪/块机制、长度控制和编辑能力。若论文只在 related work 提及 LLaDA，或只给速度数字却未交代任务与计时条件，不作为主线证据。

其中 [SPOT 精读](../../Infra/SpeculativeDecoding/papers/2610.22543-spot.md) 是值得沿主线补读的交叉工作：它不把 dLLM 当作 AR 草稿，而是预测 dLLM 自身下一步提交哪个 mask 位置，并用状态相等验证保持 draft-free 轨迹。它连接了本专题的生成顺序问题与投机解码的候选树/验证问题。

## 尚未解决的问题

- 双向去噪、块级自回归和因果扩散模型在相同 token、算力、数据质量、模型规模下，能力与训练效率如何变化？
- 训练算力之外，怎样统一计入全序列迭代前向、KV cache、量化与并发服务成本，形成可复算的质量—延迟—吞吐曲线？
- 允许 token revision 后，错误修复与错误引入各有多常见；如何避免反复改写、长程事实漂移和结构性回归？
- 扩散模型的可变长度生成、EOS 学习、长上下文和工具调用稳定性，能否在同一开放评测协议里检验？这些边界在 [LLaDA](papers/2502.09992-llada.md) 与 [LLaDA2.2 技术报告](papers/LLaDA2.2-Levenshtein-Editing.md) 中已有局部证据，但尚非同协议对照。
- 大规模 LLaDA 转换结果中，哪些增益来自扩散目标，哪些来自新增数据、RL、采样器、服务内核与评测预算？

论文版本、许可、原文定位与证据范围见[来源清单](sources/MANIFEST.md)。
