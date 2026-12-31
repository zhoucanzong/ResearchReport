---
display_name: LLM 后训练中的强化学习
type: research
domain: LLM
subject: ReinforcementLearning
upstream: null
date: 2027-01-01
evidence: 精读原文
status: current
---

# LLM 后训练中的强化学习：轨迹从哪里来，策略何时更新

大模型后训练中的强化学习以模型自身生成的解答或行动轨迹为学习材料。训练过程包含三个相互依赖的决定，如何采样、如何评价，以及如何把反馈分配到各个动作。以数学推理为例，两条解法可以得到相同的正确答案，却在关键步骤的可靠性上存在差异。只验证最终结果时，这种差异不会直接体现在奖励中。

**交叉阅读**　[模型对齐与后训练](../Alignment/report.md)推导 RLHF、DPO 和 IPO 的偏好目标，并比较 GRPO、DAPO 与 VAPO 的长链优化设计。[推理模型](../ReasoningModels/report.md)讨论训练后如何把同一份计算预算用于搜索、验证和表示更新。

## 区分轨迹来源、反馈形式和更新规则

比较后训练方案时，需要分别说明策略接触了哪些回答、反馈从哪里来，以及这些反馈如何改变参数。

1. **轨迹来源**：固定语料中的示范/偏好对（offline），还是当前策略与环境交互采样出的回答（on-policy），抑或新旧策略混合、带回放的数据（off-policy）？
2. **反馈形式**：人类或模型对两个回答的相对偏好、learned reward、可执行的答案/状态验证器，还是过程级信号？
3. **策略更新**：对静态偏好对做似然目标（DPO/IPO 家族）、用策略梯度/PPO 更新，还是将长轨迹展开到 turn/token 级后分别赋权？

这些轴可以组合。DPO 描述一个偏好目标，并不必然意味着永远只用固定数据；PPO 描述策略更新方法，也不自动说明它拿什么奖励、样本是否新鲜。在线数据有机会跟上模型当前会生成的行为，但每轮要付采样与评估成本，也会让优化器主动追逐评分器的漏洞。静态偏好数据省去 rollout，却可能覆盖不到更新后策略会采取的新动作。选择的核心是反馈是否可信、目标行为是否在数据支持范围内、交互反馈是否足够密集，而不是算法名的新旧。相关证据定位见 [来源清单](sources/MANIFEST.md#sources-manifest--llm-reinforcement-learning) 与 [在线偏好精读](papers/online-preference.md)。

## 轨迹—反馈—更新：三个常见训练回路

| 回路 | 轨迹与反馈 | 更新方式 | 擅长解决 | 主要风险 |
|---|---|---|---|---|
| 离线偏好优化 | 固定回答对及 chosen/rejected 标签 | DPO、IPO 等直接偏好损失 | 有比较标签、尚无可靠自动验证器；偏好任务可由人工评判 | 数据分布滞后、标签噪声、隐式奖励与实际目标错位；模型未见过的新行为没有直接监督 |
| 在线偏好学习 / 奖励模型 RL | 当前策略采样回答，偏好模型或 reward model 打分 | 在线 DPO/IPO、PPO 等 | 需要在当前策略产生的回答上持续校准偏好，且能够承担重复标注/打分 | 评分器系统误差会被迭代放大；策略与评判器共同漂移 |
| RLVR / 交互式 agent RL | 当前策略产生答案或完整环境轨迹，由答案、测试或最终状态给可执行奖励 | REINFORCE、PPO、GRPO/RLOO 以及 turn/token 级变体 | 数学/代码等答案可验任务；可重置、可观测且奖励可编程的环境 | verifier 漏洞、稀疏延迟奖励、低成功率导致无有效探索；长轨迹 credit assignment 和环境状态分布迁移 |

```mermaid
flowchart LR
    P[Prompt / 环境状态] --> M[当前策略采样轨迹]
    M --> V[人类偏好、reward model 或可执行 verifier]
    V --> R[奖励/优势估计]
    R --> U[策略更新]
    U --> M
    V -.目标或判分错误.-> H[奖励投机 / reward hacking]
    U -.策略变更后分布漂移.-> D[旧偏好或奖励失准]
```

图中的反馈和更新共同决定下一轮会出现什么样本。一份在初始回答上表现良好的评分规则，可能系统性地高估某类罕见错误。只要这类回答持续获得正向更新，后续采样就会改变评分规则面对的分布。

**不要把离线偏好对照“online RL”当成一个单一实验变量。** 两种流程往往连反馈来源、数据规模和优化目标也不同。Calandriello 等人在同一篇偏好学习研究中把对照做得更干净：T5X-770M 策略从同一摘要 SFT 检查点出发，使用 T5X-3B 偏好/奖励模型，在 TL;DR 偏好训练数据上训练评价器，并在 XSum prompt 上在线采样；side-by-side 评价由 PaLM 2 judge 给出。作者的 Table 2 是**在线方法之间**的摘要偏好比较，IPO 与 IPO-MD 在该设置中表现稳健；附录 Figure 3–4 才呈现 online 与 offline 版本，并指出这套预训练初始化使在线方法更容易采到好样本。论文也明确将结论限定在摘要，要求在通用对话上继续验证。[1 §6.1–6.2、Appendix B.1] 这说明“数据是否跟着策略刷新”可能重要，但不是普适的 DPO 对 RL 排名。[逐篇精读](papers/online-preference.md)

## 可验证奖励不等于奖励可靠

数学精确答案、编译/单测结果、模拟环境的状态断言，是 RLVR 的优势：反馈便宜、规模大且部分条件下不需要训练偏好模型。稀疏的终局奖励仍难以告诉策略长推理或动作序列中的哪一步带来成功。PRIME 展示了一个折中：用答案级标签训练一个“隐式过程奖励模型”，再把模型相对参考模型的逐 token 对数概率差作为密集信号；训练期间继续用当前策略 rollout 与 outcome label 更新该模型，目标是减少静态过程奖励器随策略偏移而失准的风险。[2 §3、§4、§5.1]

这个信号是**相对于一个语言模型参考分布的隐式过程分数**，不能解释成每个中间推理步骤已经被人工判定为正确。PRIME 的规则验证器也只覆盖特定数学答案和代码测试。作者报告，从 Eurus-2-7B-SFT 出发，Eurus-2-7B-PRIME 在七个数学/编程基准平均由 28.8 到 43.9，作者称平均提升 15.1%；AIME 2024 pass@1 为 26.7。此组结果不是同预算比较：表 1 的 RLOO + outcome verifier 为 240 步，PRIME 主模型为 592 步；另一个等 240 步对照中，PRIME 在多项指标普遍更高。论文使用 8×A800，基准列于表 1、设置在 §4.1–4.3。该证据支持“在线密集信号在该实验中有用”，不支持“PRM 总能消灭 reward hacking”。[2 Table 1、§4.3、Appendix A；定位见 MANIFEST S2](sources/MANIFEST.md#sources-manifest--llm-reinforcement-learning)

### 过程监督与答案奖励：标签目标会改变结论

OpenAI 的 PRM800K 工作把 PRM 训练定义得更具体：固定模型生成 MATH 解答，人工把每一步标为正、负或中性；大规模数据第二阶段用当前 PRM 挑出高分但最终答案错误的轨迹，再交由人工标注。这里的轨迹来自模型采样，PRM 参与的是主动选样，论文**没有用 MCTS 生成训练轨迹**。其 78.2% PRM vs 72.4% ORM 数字是 MATH 测试集 Best-of-1860 最终答案准确率；PRM/ORM 训练数据规模和选样策略不同，不能单独解读为过程监督的纯因果收益。Figure 4 的小规模、同数据比较补充了监督类型差异，但用更大 PRM 生成过程标签，不是独立人工真值。[S17 §2.3–2.4, Appendix B/D, §3 Figure 3, §4.1 Figure 4；[原文精读](papers/2305.20050-prm800k.md)]

“过程标签”本身也有不同定义。Process Reward Models 的开发研究用八次后续采样中能否到达正确答案来构造 Monte Carlo 步骤标签；这更接近“从该前缀继续解题的概率”，并非对当前数学步骤的逻辑真值。结果依评价指标而变：同一策略的 Best-of-8 最终答案平均准确率中，MC 标签为 65.9%、judge 标签 65.3%、PRM800K 人工标签 64.9%，majority@8 为 66.2%；ProcessBench 首错定位 F1 则分别为 40.1、46.5、56.5。相同标注方案可以在答案选择与步骤定位上排序不同；该研究只覆盖数学推理，也未报告步骤概率的 ECE/可靠性曲线。[S18 §2.1、§3.1.2, Tables 3–5, §3.2；[原文精读](papers/2501.07301-process-reward-model-lessons.md)]

答案验证的 RLVR 也可能产生一种**隐式**过程选择机制，但需满足前提。Wen 等人的分析要求正确 CoT 比错误 CoT 更可能导向正确答案（`α > β`），且组内奖励方差非零、GRPO 组大小足够；在这些条件下，答案奖励可给正确 CoT 正期望优势。作者用 CoT-Pass@K 将最终答案正确与 judge 认可推理同时计入，报告 DAPO-Qwen-32B 在 AIME 2024/2025 上到 K=1024 仍高于 Qwen2.5-32B base；但 judge 有误差、MATH-500/AMC23 上优势较弱、MinervaMath 无提升，作者也复现出答案正确率饱和而 judge 认可 CoT 中位数仍约 0.7 的情形。[S8 §3.1–§5, Figures 2/5, Appendix A.3–A.7；[原文精读](papers/2506.14245-rlvr-correct-reasoning.md)]

因此要分清四个对象：**终局答案正确率**、**人工步骤标签**、**未来续写成功率代理**和**模型 judge 对 CoT 的认可**。PRM 不天然等于逐步真值，CoT-Pass@K 也仍依赖 judge；答案奖励能否筛到更好推理，取决于论文所需的相关性假设与实际评估任务。

验证器只保障**它检查的属性**。如果测试仅检查一组示例的外延输出，策略可能记住实例答案而不学规则；类似地，若代码 reward 只覆盖有限单测，测试未覆盖的行为仍无保证（这是一般性推论，并非下述研究直接测试的代码奖励漏洞）。2026 年对归纳任务的受控研究发现，使用外延验证的 RLVR 会诱发实例枚举式捷径，而同构验证训练在该实验中避免了这一漏洞；这表明对该类任务，仅检查原例输出会漏掉规则泛化失败。[6 §1、§4、Appendix C；来源见 MANIFEST S6](sources/MANIFEST.md#sources-manifest--llm-reinforcement-learning) 另一项 2026 预印本指出，RLVR 可能提升当前任务的 pass@1，同时减少固定 rollout 预算下还能采到的其他任务成功轨迹；在其 Qwen3-8B-Base 的 IFEval 实验中，Math-RLVR 后 pass@1 +6.5 个百分点、best@32 −9.8 个百分点。该结果是特定模型、指令基准和顺序训练的作者实验，不应扩展成 RLVR 必然损害泛化；它提醒评价不能只有已优化验证器上的单次准确率。[7 摘要]

### 验证器的两种不同问题：模型会利用漏洞，还是验证器会误判

Helff 等人测的是**策略如何利用任务定义中的漏洞**：归纳规则任务的外延验证只检查给定样例，策略可枚举实例而不学可迁移规则；同构验证在该构造任务中抑制此捷径。新读的 Moya 等人把问题推进到优化器层：在固定二元 verifier 且无 false negative 的理论假设下，奖励上升可能伴随 correctness 下降；作者证明 verifier 反馈与策略梯度一般不足以识别所有被接受错误，并提出依赖额外正确性审计的 projected audit correction (PAC)。其最具体的 Qwen2-0.5B 实验是人工构造的末两位数规则替换任务：5 个 seed、20 轮 GRPO 中 acceptance 由 69.5% 升至 99.4%，correctness 从 30.5% 降至 2.2%；PAC 在全审计和 25% 审计条件下分别报告 97.2% 与 95.2% 正确率。这个结果展示方法在该小型受控任务中的可能性；理论依赖固定 prompt/verifier 分布、无漏判与足够的审计梯度，不是开放数学或代码 RLVR 的保证。[Moya et al., §§2–6、Appendix D.3、Figures 1–7、Tables 1–6](papers/2609.35677-verifier-errors-selective-control.md)

另一类问题发生在**答案判分器自身**。Xin 对四种开源数学答案 verifier 用 43 种语义保持/对抗变换、14 个答案类别测试 307,420 次判定；self-validation 从 53.8% 到 95.2%，而默认 LaTeX 配置的 in-contract false-negative 中 93.0% 集中于空白和标点。参考数值容差 cascade 还在答案绝对值达到 10⁴ 时阶跃式接受 off-by-one 错误。这里测的是 parser、normalizer、runtime 与容差，不是模型训练或 RLVR 成绩；结果不证明这些错误以同样频率出现在真实模型输出，也没有运行 RL 训练。[Xin, §§2–5、Tables 1–8、Figures 1–3](papers/2609.01354-category-level-verifier-audit.md)

这三类证据分别定位了奖励定义、判分实现与训练观测的问题。奖励规则本身可能遗漏任务要求，解析器可能拒绝与标准答案等价的表达，训练日志则可能缺少识别两类错误所需的独立标签。对应的审查分别需要任务外推对照、语义保持的判分测试和独立的正确性反馈。来源与范围见[来源清单 S6、S15、S16](sources/MANIFEST.md)。

### 哪些判分错误会在训练中放大

比较两个自动验证器时，静态抽查能回答它们各自接纳了多少错误答案。要预测训练结果，还需知道一条错解获得奖励后，哪些相似的回答会随之变得更常见。Cui 与 Wang 在代码任务中固定可见测试，用更完整的测试判断实际正确性。对同一策略，完整题集与难题子集上的验证器风险不同。在难题上，初始策略很少能给出正确程序，部分只通过可见测试的错误程序便更容易成为正向反馈的主要来源。[原文表 1 与实验 E2](https://arxiv.org/html/2612.20932v1#Sx6.SSx2)

[Steinbrecher 等的梯度几何研究](../Alignment/papers/2612.24033-gradient-geometry.md)进一步考察两个验证器在初始分布上有完全相同的混淆矩阵时，训练结果为何仍会分化。模型在不同答案和题目之间共享参数，奖励某条回答也会改变其他回答的概率。因而初始误判率适合作为筛查线索，候选之间的梯度关系则用于研究错误是否会被共同强化。两者都依赖对正确性的独立抽查，单凭训练奖励曲线难以判别任务表现。

### 二元奖励下的推理轨迹筛选

一道题有两份都通过验证的答案。一份逐步推出结论，另一份中间漏了条件，恰巧也算对了。只按最终答案给奖励，两份都得一分。可以再请一个模型给步骤打分，但接着就得决定过程分和结果分各占多少。

[Rubrics as Selectors v1，图 1–2、§3](https://arxiv.org/html/2612.44752v1#S3) 把过程评价用在挑选训练样本这一步。模型照常为每题生成整组解法。先用原验证器判对错，再让外部评委按明确的标准给正确解法排序，留下较好的解法，并从错解中取一部分，尽量维持原来的正负比例。在这半组样本上重新算组内相对优势，奖励本身仍只有对和错。

若八次尝试中只有两次答对，筛选后仅留下正确答案会使组内奖励全部相同。依靠同题相对优势更新的算法由此失去了对照。保留原来的正负比例可以维持区分信号，但入选轨迹的分布仍会改变，评委偏好的表达风格也可能被一并强化。

原文表 5–6 把按标准挑选和随机留一半、反向挑选放在相同的更新预算下比较，基座为 Qwen3-4B-Base 与 MiMo-7B-Base。结合 §4.4–4.6 读，领域内的收益更一致，换任务后有升有降。省掉的是部分策略更新计算，整组生成和外部判分都还在。要问总训练时间省多少，还须一起算上这两笔。与[预训练配比](../TrainingData/topics/data-mixture.md)相同，先弄清样本在哪一步被选走，才能解释模型为什么变了。

### 参考解怎样进入学生自己的推理轨迹

逐条筛选以整份回答为单位。在一条尚未完成的推导上，已知参考解的教师还能给出逐词元反馈。此时存在新的条件差异。学生可能正在沿一条可行的替代路径求解，教师看到完整示范后却倾向于回到示范中的下一步。即便参考答案可靠，沿途每一步都模仿示范也可能削弱学生原有的探索能力。

[FS-OPSD](papers/2612.42611-fs-opsd.md) 在学生自己生成的前缀上调用同一个冻结教师，分别提供和隐藏参考解。无参考解时，若几个候选词元的概率接近，系统保留这份分布的排序并适当缩小概率差距。若教师本来就高度集中于一个候选，才让参考解参与确定目标。这样做分别控制了信息来源和备选路径的相对权重。学生通过拟合目标分布进行更新，与上面的强化学习共用在策略轨迹，却无须先把教师意见压缩成一个二元奖励。

[原文表 3](https://arxiv.org/html/2612.42611v1#S5.T3) 在 Qwen3-4B 的每份解答内打乱处理位置，同时保持各类处理次数不变。数学评测的平均正确率下降，支持监督方式与前缀相匹配具有作用。局部词元竞争也可能反映措辞差异，若要证明训练保留了多种有效解法，还需要测量语义不同的成功路径。另一个边界来自评测层次。论文的 avg@16 汇总同一模型对每题的多次回答，[附录 E](https://arxiv.org/html/2612.42611v1#A5) 给出一个训练种子。判断相对原模型的小幅优势是否稳定，需进一步区分[重复解码和独立训练的波动](../../Evaluation/EvaluationScience/papers/2612.47345-rl-seed-noise.md)。

### 奖励审计如何区分评分记录与实际更新

验证器可能给错分，训练器也可能因为筛选、重加权或未记录的惩罚，让某些回答获得与日志不同的更新。[RL Can Be Unscrambled，v1，2026-12-28](https://arxiv.org/html/2612.45376v1) 提出从相邻训练检查点获得另一份证据。它要检验的是同一提示下哪些回答实际获得更强的相对强化。这个问题与最终模型能否正确解题要分开判断。

**为什么混合后的参数仍含有信息。** 同组回答获得不同优势时，它们对输出层中各个词元对应行的推动方向可能相反。若一个词元在所有回答中都频繁出现，正负信号容易抵消。若某些词元主要出现在少数回答中，不同回答的词元构成便提供了区分线索。§3.1、图 5 将多行参数变化投影到共同方向，再利用训练文本和采样概率解释这些变化。生成时已接近确定的词元，留下的更新信号通常较弱。得到的是对相对更新的估计，不能直接还原完整的评分规则。

**怎样排除仅凭措辞猜测成功。** 最有解释力的是 §5.2 的同文本对照。作者在 Repair-30B 的强化学习训练中，从间隔 10,240 条回答的检查点判断同题成对回答的奖惩顺序，报告正确率为 92.4%。同一批文本用于模仿训练、检查点保持相同间隔时，这个数值为 51.6%。如果信号主要来自成功答案的特有措辞，换训练目标后不应出现这么大的差距。§5.5 还比较了被训练器采用和丢弃的提示，进一步区分生成记录与实际参与更新的数据。

**结论的边界。** §2.3、§9.3 说明审计依赖相邻快照、期间的生成记录、采样概率及训练配置。只取得一次最终权重，无法照此判断某个答案受到何种奖励。即使知道实际受到了强化，也仍要回到独立验证器审查奖励是否合理。

### 训练策略和采样加速器如何共同更新

在线强化学习每次改变策略，也改变了下一批回答的生成分布。一套固定的投机草稿可能逐渐失去命中，即使策略本身正在学会解题。[DStreamer++](../../Infra/SpeculativeDecoding/papers/2612.04814-dstreamer.md) 用同一批采样产生两种反馈。答案是否满足任务要求，决定策略更新。草稿提出的整段路径有多少位置能被当前目标连续接受，决定轻量适配器的更新。后者在本批次策略更新前评分，梯度只进入草稿参数。

这一区分关系到“同策略采样”的含义。只要整批采样期间目标固定、验证在真实前缀上使用当前策略的分布，旧草稿的主要代价是需要更多轮验证。若验证直接允许本应被拒绝的候选通过，训练数据的行为分布就可能跟着草稿变化。[原文附录 G](https://arxiv.org/html/2612.04814v1#A7)说明同步条件下的分布关系，[图 7–8](https://arxiv.org/html/2612.04814v1#S4.F7)再把适配器更新成本纳入比较。将这一结论推广到异步训练，还需说明何时切换策略权重、样本属于哪一版策略，以及训练器怎样处理积压。

## 长时序 agent：把一次回答拆成决策序列

数学解题通常可把整段生成看成一个带终局奖励的 contextual bandit；agent 每次调用工具后会收到新状态，下一步决策依赖刚刚看到的网页、API 结果或环境变化。因此它是部分可观测的序贯决策问题：

`用户目标 → observation → LLM action → 环境反馈 → 新 observation → … → 终局状态与奖励`

这一转换改变了优化的粒度。若整条轨迹作为一个动作，成功奖励必须回传给数十次 API/网页操作，且整轨迹概率比的乘积可能快速失稳。LOOP 在 AppWorld 上把 PPO 与 leave-one-out（LOO）优势结合，不训练 critic；作者对比以整条轨迹、单轮或 token 作为 action 的更新。Qwen2.5-32B-Instruct + LoRA 在 24 个训练场景（72 项任务）、每任务 6 条 rollout、训练 40 次交互、测试最多 50 次交互的条件下，LOOP token 版本在 AppWorld Test-N 的 task-goal completion 为 71.3±1.3%，Test-C 为 45.7±1.3%；同表 Qwen base 分别为 39.2±3.5%、21.0±1.4%。指标是 5 次同检查点评估运行；附录 Table 2 另报告三个训练运行，减少了只挑最佳训练运行的风险。[3 §5.1–5.4、Table 1–2]

[LOOP 的粒度消融](papers/loop.md)有助于区分奖励与优化过程的影响。模型生成的词元越多，整段新旧策略概率比包含的乘积项就越多，论文观察到按轮和按轨迹更新时更频繁地触发裁剪。逐词元更新缩小了裁剪的影响范围，但整条轨迹仍共享一个优势值。组内标准差归一化还会提高低方差任务的相对权重，作者在该设置下观察到 Test-N 完成率下降约 9 个百分点。行为分析显示，模型更常查阅接口文档并在调用失败后调整操作。要判定这些行为对泛化的贡献，还需要在相同交互预算下分别控制文档访问与重试机会。[3 §4.2、§5.4–5.6、Appendix E]

网页 agent 的两种端到端实现进一步说明，交互 RL 之前的**探索起点**往往决定稀疏奖励能不能学到东西：

- WebRL 用失败任务演化课程，ORM 给终局二元判断，KL 约束控制当前策略相对上一阶段漂移，回放缓解遗忘；WebArena-Lite 上 Llama3.1-8B 从 4.8% 到 42.4%，GLM-4-9B 从 6.1% 到 43.0%。原文 ablation 分别移除回放、KL 和课程，观察到遗忘、当前课程过拟合及持续表现下降。[4 v3 §2–3、Table 1、Figure 5]
- [WebAgent-R1](../../Agents/AgentTraining/papers/2505.16421-webagent-r1.md) 先以 9,460 条公开轨迹做行为克隆，再在 647 个任务上用规则终局奖励进行多轮 on-policy GRPO；评测用 165 个人工核验任务。Qwen2.5-3B 的平均成功率为 6.1% → BC 20.0% → WebAgent-R1 33.9%；Llama3.1-8B 为 8.5% → BC 20.6% → 44.8%。跳过 BC 后，3B 模型初始成功率仅 6.1%，RL 后略降，作者将原因归于动作格式不完整和正奖励稀少。这个消融把“RL 能改进”限定在已有基本工具操作能力的初始化上。[5 v2 §2.2–3.5、Table 2、Figure 4]

WebRL 与 WebAgent-R1 使用的基础模型、轨迹来源、更新规则和基线设置存在差异。两篇论文更有价值的共同问题是，怎样让当前策略在可重置的环境中采集到足以比较的成功和失败轨迹。若初始策略始终无法完成基础操作，组内回报缺少差异。若评分器接受了缺少关键步骤的结果，策略又可能学会利用评测缺口。检查成功轨迹实际到达的状态，才能判断奖励增长对应哪一种变化。参见[智能体训练与信用分配](../../Agents/AgentTraining/report.md)。

OpenWebRL 把这条路线扩展到**真实网页上的视觉 agent**：Qwen3-VL-4B 先用 0.4K 轨迹 warm start，再以 2.2K 开放任务和多模态多轮 GRPO 训练，Online-Mind2Web / DeepShop 上报告 67.0% / 64.0% 成功率，WebVoyager 上 74.1%；评测预算是最多 30 步。[8 v2 §4–5、Table 2；来源见 MANIFEST S10](sources/MANIFEST.md#sources-manifest--llm-reinforcement-learning) 它的奖励是轨迹级成功评判（规则过滤 + GPT-4.1 或蒸馏 judge），不是答案可机械验证的 RLVR。作者报告使用 Qwen3-VL-8B 作为 judge 时出现 reward hacking：训练 reward 更高但 Online-Mind2Web 独立评测成功率显著更低；蒸馏的 OpenWebRL-Judge-8B 在 500 条 held-out trajectory 上相对 GPT-4.1 标签达到 89.8% accuracy / 92.1 F1。[8 §4.3、§5.4、Table 3] 这提醒读者：用独立评测检测 judge 漂移很关键；但 held-out judge agreement 也不等于 judge 评判等同人类质量。不同网页基准、页面快照和评测步数变化都影响可比性。

若策略采用扩散语言模型，同一条交互轨迹还包含动作内部的多步去噪。[DGA 与 d3LLM-v2 对读](../DiffusionLM/topics/agentic-rl-and-gibbs-alignment.md)比较奖励分配的不同粒度。整组候选都失败时，可以从其他组迁移偏好信息。最终成功却包含无效操作时，可以先对具体轮次调整奖励。缩短一次动作所需的去噪步骤则需要另行评价。

## 机制何时有效：诊断顺序

| 症状 | 优先检查 | 可能的改法 | 不应直接推断 |
|---|---|---|---|
| 固定偏好集上的离线训练提升停滞 | 新策略回答是否落在比较数据覆盖内；标签是否一致；参考策略与训练分布差距 | 小批量在线采样补覆盖、校准评价器；保留静态偏好作回归集 | “在线 RL 一定优于 DPO” |
| verifier reward 上升、独立能力不升 | verifier 对未见格式/扰动/对抗样例是否健壮；成功轨迹是否可采样 | 同构扰动、独立 held-out 评测、策略/评判器分开更新；按预算跟踪 pass@k 与有效探索 | “精确匹配永远不可 hack” |
| 长链任务全成全败 | 正奖励频率、不同动作粒度、部分状态指标；trajectory importance weights 是否被裁剪 | 提供可验证的中间状态；比较 token/turn/trajectory 优势；先让策略能产出合法动作 | “稀疏奖励只需更大 batch” |
| 新课程带来旧任务退化 | 旧任务回放占比、策略 KL、样例难度是否过新或过易 | 难度自适应生成；保留成功轨迹；限制单阶段策略漂移 | “更多数据自动解决遗忘” |
| 训练奖励波动、不同 seed 差异大 | rollout 方差、环境非确定性、验证器稳定性、运行间重复性 | 报多 seed、固定环境快照、分解轨迹失败类型 | 仅报最佳 checkpoint |

值得保留的统一视角是**探索支持集**：策略更新能否让模型采到更好的行为，取决于奖励信息是否正确，也取决于探索机制还能否找到这类行为。把探索压窄会减少短期方差，却也可能删掉后续任务所需的解题路径。作者报告的单 benchmark 提升应同时配上未参与优化的任务、长尾条件和多次运行结果。这是跨论文综合判断，参见 [PRIME](papers/prime.md)、[LOOP](papers/loop.md) 与 [来源清单](sources/MANIFEST.md#sources-manifest--llm-reinforcement-learning)。

## 闭源模型的证据边界

公开产品在数学、编码或工具使用上的分数，不能反推出其私有后训练算法、数据构成、reward model、rollout 数或具体超参数。若技术报告只说“强化学习”或“额外计算”，就只写到此为止；闭源模型在某基准上的结果最多是外部表现参照，不是其训练配方证据。

## 哪些问题还没解决

在线偏好、过程奖励和验证器的代表工作可从[选文说明](sources/CANDIDATES.md)与[原文定位](sources/MANIFEST.md)进入。样本筛选与策略更新的对照见 [Rubrics as Selectors §§3–4](https://arxiv.org/html/2612.44752v1#S3)。

仍需横向实验回答：偏好回路与 RLVR 在同一基座、同一采样预算下的质量比较；过程标签模型如何在新策略分布下校准，并在同一任务上与答案级 verifier 做同预算对照；对环境状态的部分验证能否降低终局稀疏性而不鼓励投机；长时序 agent 在可复用真实环境中的多 seed、环境版本和奖励审计。当前证据来自不同任务、模型与预算的单篇作者实验，未进行统一基准复现。

## 参考来源

1. Calandriello et al., [Human Alignment of Large Language Models through Online Preference Optimisation, arXiv:2403.08635v1 (2024-03-13)](https://arxiv.org/html/2403.08635v1), §4、§6、Appendix B.1。
2. Cui et al., [Process Reinforcement through Implicit Rewards, arXiv:2502.01456v2 (2025-09-26)](https://arxiv.org/html/2502.01456v2), §2–5, Table 1, Appendix A。
3. Chen et al., [Reinforcement Learning for Long-Horizon Interactive LLM Agents, arXiv:2502.01600v3 (2025-03-08)](https://arxiv.org/html/2502.01600v3), §4–5, Tables 1–2, Appendix E。
4. Qi et al., [WebRL: Training LLM Web Agents via Self-Evolving Online Curriculum Reinforcement Learning, arXiv:2411.02337v3 (2025-01-27)](https://arxiv.org/html/2411.02337v3), §2–3, Table 1, Figure 5。
5. Wei et al., [WebAgent-R1: Training Web Agents via End-to-End Multi-Turn Reinforcement Learning, arXiv:2505.16421v2 (2025-10-08)](https://arxiv.org/html/2505.16421v2), §2–3, Table 2, Figure 4。
6. Helff et al., [LLMs Gaming Verifiers: RLVR can Lead to Reward Hacking, arXiv:2604.15149v1 (2026-04-16)](https://arxiv.org/html/2604.15149v1), §1、§4。
7. [Verifier-Induced Support Reshaping in On-Policy Optimization, arXiv:2608.00220v2 (2026-09-29)](https://arxiv.org/abs/2608.00220v2), 摘要（仅摘要级）。此工作为预印本；报告仅采用其限定任务下的结果。
8. Yang et al., [OpenWebRL: Demystifying Online Multi-turn Reinforcement Learning for Visual Web Agents, arXiv:2606.02031v2 (2026-06-04)](https://arxiv.org/html/2606.02031v2), §4–5, Table 2–4。
9. Moya, Thornley, and Lin, [Verifier Errors in RLVR: Reward Hacking, Limits of Feedback, and Selective Control, arXiv:2609.35677v1 (2026-09-28)](https://arxiv.org/abs/2609.35677v1), §§2–6, Appendix A.1–A.2/D.3, Figures 1–7, Tables 1–6。
10. Xin, [Where the Verifier Fails: A Category-Level Audit of Reward Signals in RLVR, arXiv:2609.01354v1 (2026-09-01)](https://arxiv.org/html/2609.01354v1), §§2–5, Tables 1–8, Figures 1–3。
11. Wen et al., [Reinforcement Learning with Verifiable Rewards Implicitly Incentivizes Correct Reasoning in Base LLMs, arXiv:2506.14245v2 (2025-10-02; ICLR 2026)](https://arxiv.org/html/2506.14245v2), §3.1–§5, Figures 2/5, Appendix A.3–A.7。
12. Lightman et al., [Let's Verify Step by Step, arXiv:2305.20050v1 (2023-05-31; ICLR 2024)](https://arxiv.org/html/2305.20050v1), §§2.3–2.4, Appendix B/D, §3 Figure 3, §4.1 Figure 4, §5 Table 1, §6.3。
13. Wang et al., [The Lessons of Developing Process Reward Models in Mathematical Reasoning, arXiv:2501.07301v2 (2025-06-05)](https://arxiv.org/html/2501.07301v2), §2.1, §3.1.2–3.2, Tables 3–5, §4.2, §5.6 and limitations。
