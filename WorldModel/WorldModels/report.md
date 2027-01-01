---
display_name: 世界模型
type: topic-research
domain: WorldModel
subject: WorldModels
date: 2027-01-01
evidence: 精读原文
status: needs-review
---

# 世界模型的预测目标、想象训练与交互环境

世界模型研究如何从经验中学习环境的变化规律，使决策系统能够在实际执行之前比较行动后果。给定同一观测，策略模型回答下一步采取何种行动，动力学模型则估计采取不同行动后可能出现的状态。两者在闭环中相互影响。预测决定策略倾向于访问哪些状态，真实执行又决定模型能获得哪些新经验。

这一方向的关键分歧在于，未来状态中哪些信息值得保留。预测像素便于观察和交互，却要同时解释大量与控制关系较弱的外观变化。预测潜在状态可以降低搜索与模拟的成本，却必须设法让表示保留尚未发生作用的环境因素。直接预测奖励和价值进一步缩小了学习目标，但一个足以解决当前任务的表示，在目标改变以后可能需要重新学习。

另一项分歧在于预测何时参与决策。在线规划器在每次行动前搜索未来，想象训练将大量预测移入策略学习阶段，交互式生成器则要持续响应外部控制。三者对误差的敏感性不同。规划依赖候选排序，策略训练会反复选择模型高估的区域，交互环境还要维持此前动作已经造成的改变。下文围绕这些约束解释各条研究路线的形成与交叉。

## 1. 从观测历史恢复决策状态

当前画面往往不足以描述环境。单帧图像可以确定物体位置，却难以区分正在接近和正在远离的两个物体。若模型忽略速度，两种历史在相同动作下就会被赋予相同的预测。将历史观测和动作压缩为状态 $s_t$，一个基本目标是让条件分布 $p(s_{t+1}\mid s_t,a_t)$ 保留对未来决策有用的信息。新的真实观测到达后，系统还应能够修正先前的状态估计。

本文聚焦可以接受动作条件、从数据中学习状态转移并供规划或训练调用的模型。规则模拟器提供环境与数据，单纯的视频表征学习提供观测编码，二者都可作为研究中的组成部分。[MuZero 的规划模型](https://arxiv.org/html/1911.08265v2#S3)直接在隐藏状态中展开动作，展示了可用于决策的预测也可以通过奖励、策略和价值表达。

```mermaid
flowchart LR
    S[当前观测 / 状态] --> W[学得的转移模型]
    A[动作或控制] --> W
    W --> F[未来状态 / 观测分布]
    F --> P[规划器、策略或评测器]
    P --> A2[选择下一动作]
    A2 --> E[真实或模拟环境]
    E --> S2[新观测]
    S2 --> W
```

这是范围判据对应的核心闭环。世界模型负责预测环境响应；策略/规划器负责选择动作；可渲染视频只是某种输出表示，并非纳入本专题的必要条件。规则模拟器可承担环境角色，但不因此成为“从数据学得”的世界模型。

图中，预测与环境观测在不同时间可用。搜索过程中，规划器尚未执行候选动作，只能依靠模型继续展开状态。动作一旦执行，新观测就为状态校正提供了依据。若某个候选从未执行，系统通常也缺少它在同一初始条件下的真实结果。这种反馈上的不对称，是世界模型评测比普通监督预测更困难的原因。

## 2. 从潜在动力学到面向决策的预测

### 2.1 视觉压缩和历史记忆

[World Models](papers/1803.10122-world-models.md) 将感知、预测与控制拆开。变分自编码器把当前画面压缩为向量，混合密度循环网络利用过去的隐藏状态与动作预测下一向量的条件分布，控制器再根据当前表示和记忆选择动作。混合分布可以保留几种不同的未来，避免用一个均值概括彼此分离的可能状态。作者进一步研究了在模型生成的轨迹上训练控制器，再返回原环境执行的效果。

训练时的编码器持续接收真实画面，模拟时下一状态却由前一步预测产生。即使每次预测都很接近已记录的后继，连续生成仍可能离开训练时见过的状态。尤其在部分可观测环境里，模型既需要记住之前发生过的事情，也需要保留尚未确定的状态。这一分工在 [PlaNet](papers/1811.04551-planet.md) 的循环状态空间模型中得到更明确的表达。

PlaNet 通过确定性记忆积累历史，再用条件随机状态表达当前的不确定性。有观测时，后验分布利用新图像更新状态。规划期间未来图像尚不可见，只能沿动力学先验展开。多步潜状态约束（latent overshooting）从更早的状态出发，在已知动作序列上连续预测若干步，使预测分布接近利用相应时刻观测得到的后验。该训练目标直接针对连续展开与逐步校正之间的差异。

### 2.2 在线搜索与想象训练的计算分配

PlaNet 的规划器在当前状态上采样多条候选动作序列，利用模型估计各自的累计奖励。交叉熵方法保留得分较高的候选，依据其统计量更新采样分布，再迭代产生新候选。真正执行的通常只有首个动作。新观测到达后重新估计状态和规划，较远处的预测主要用来判断眼前动作的长期后果。这样可以在执行中逐步修正偏差，但每次决策都要支付搜索成本。

[Dreamer](papers/1912.01603-dreamer.md) 将一部分搜索工作转移到训练阶段。模型从真实记录推断起始状态，策略在想象状态上选择动作，动力学模型生成后续状态和奖励，价值模型补充有限展开之后的预期回报。连续控制版本可以通过可微的想象轨迹传播梯度，调整产生动作的策略。训练完成后，系统可以直接从当前状态得到动作，代价是策略在训练期间反复接触模型自身产生的误差。

价值估计还缓解了预测跨度的矛盾。展开过短时，即将出现的长期收益可能被截去。展开过长时，状态误差又会沿轨迹积累。用价值预测补足末端回报，把部分动力学误差换成了价值估计误差。[DreamerV3](papers/2301.04104-dreamerv3.md) 通过平衡表示与动力学学习、调整奖励和价值的数值表示来稳定跨任务训练。数值尺度更稳定有利于共用训练配置，状态是否遗漏了关键变量仍需从行为表现判断。

### 2.3 从重构观测到预测规划量

[MuZero](papers/1911.08265-muzero.md) 从观测历史得到隐藏状态，每应用一个候选动作就预测即时奖励和下一隐藏状态。预测头给出后续动作的先验和当前价值，蒙特卡洛树搜索利用这些量分配继续探索的机会。训练目标将展开过程与实际奖励、搜索得到的动作分布以及回报联系起来。两个画面若对当前任务有相同的行动后果，模型可以在规划中共享表示。若改换奖励规则，原来被合并的差异就可能重新变得重要。

[V-JEPA](papers/2404.08471-vjepa.md) 从可见视频上下文预测遮挡区域的特征，研究哪些时空信息能在弱化像素重构压力后保留下来。这里要区分被动观测中的相关性与可控的状态变化。即使视频中人物伸手后物体经常移动，预测器仍需要获得动作条件和相应训练经验，才能比较不同动作的具体后果。V-JEPA 2-AC 等工作进一步研究这种表征如何进入机器人规划。

### 2.4 交互式视频中的动作与记忆

交互式环境需要持续向使用者返回可观察的场景。2024 年的 Genie 从视频变化中学习潜在动作，让使用者选择模型学到的变化方式。[GameNGen](papers/2408.14837-gamengen.md) 则利用游戏中的动作记录，依据历史画面与动作逐步生成下一帧。前者可以利用缺少显式控制标签的视频，潜在动作的可解释性和可重复性需要另行检验。后者拥有明确的按键语义，但动作覆盖范围取决于数据采集策略。

历史画面在这里同时承担输出与后续输入的角色。某个物体在短暂遮挡后重新出现时，模型需要保留此前的拾取、移动或破坏状态。局部纹理逼真可以掩盖这种状态错误。GameNGen 通过对训练时的历史输入加噪，使模型接触偏离真实画面的条件，减少连续生成时的误差放大。长时间离开视野后能否恢复正确状态，还取决于模型保存历史的方式。不同接口的比较见[动作条件化与动力学专题](topics/dynamics-and-action-conditioning.md)。

[PhyStory v1 图 2、§4.2](https://arxiv.org/html/2612.42818v1#S4.SS2) 展示了历史表示与检索单元之间的联系。FlowDelta 层以固定大小的状态汇总顺序信息，块稀疏注意力层从历史片段取回细节。稀疏路由按四帧划块，任意逐帧淘汰可能让时间相隔很远的画面落在同一块。流式模型因而以四帧为最小替换单元，保留连续近景并从较早历史中选择时间覆盖和共同可见性较好的片段，最后按原始时间重新排序。

这套设计可以用一个可区分的预测来检查。若过往物体离开视野的时间超过整个近期窗口，增加近期密度很难提高重现时的辨认率。[表 6](https://arxiv.org/html/2612.42818v1#S4.T6) 固定 160 个活跃槽位，在 100 个开发案例中另计上次出现距今超过 80 秒的对象。包含远时段的保留策略改善了这类召回。该结果由视觉语言模型评分，支持存储选择对记忆可见性的影响。涉及抓取时，还要观察重新出现的物体是否处于正确的三维位置。

## 3. 模型误差如何改变行为

### 3.1 候选排序与局部修正

设动作序列 $a$ 的实际回报为 $J(a)$，预测为 $J(a)+e(a)$。若 $a$ 优于 $b$，当 $e(b)-e(a)>J(a)-J(b)$ 时，预测排序将反转。由此可见，共同的加性偏差会在排序中抵消，随动作变化的误差却可能在回报差距很小时决定最终选择。对于固定动作集合，比较预测与真实排序比单独统计逐帧重建误差更贴近规划器的用途。

局部修正的要求更高。用相邻动作 $a$ 和 $a+\delta$ 的预测回报估计改进方向时，差分中的误差为 $[e(a+\delta)-e(a)]/\delta$。当步长很小时，若预测误差在局部剧烈起伏，方向估计就可能非常不稳定。[Ray-GN 的 PushT 对照](../EmbodiedPlanning/topics/when-to-replan.md)还揭示了评分函数本身的限制。推杆尚未接触物体时，小幅移动不会改变物体位置，即使动力学完全准确，局部目标也可能近似平坦。

[TwoPass](papers/2611.25553-twopass.md) 给出了一条从画面误差到决策证据的中间路径。它保持首帧、文本与采样噪声相同，替换动作序列，观察按预测视频与真实未来的距离排序，能否找回记录动作。真实动作若排在跨回合负例之前，说明预测会利用控制信息。候选来自同一初态、只在接触点附近有微小差异时，决策所需的分辨率更高。比较记录动作的排名、最接近负例的分差以及实际执行回报，能逐步判断误差是否已经小到可以支持动作选择。

### 3.2 策略优化会改变误差分布

在固定测试集中，高估与低估可能相互抵消。规划器却专门选取预测值较大的动作。若候选实际收益接近，选中项更可能来自误差为正的区域。扩大搜索预算既可能找到更优动作，也可能增加选中严重高估候选的机会。想象训练还会将这些动作纳入下一轮状态分布，使策略反复进入原数据很少覆盖的区域。World Models §4.5 的控制器利用模型缺陷案例说明了这种反馈风险。

判断究竟发生了哪种变化，可以固定初始状态与候选集合，比较模型预测最优项和真实执行最优项，再观察增加搜索预算后两者的差距。对想象训练，还需将不同训练阶段的策略带回独立环境，检验模型内回报提高是否伴随实际能力改善。[模型作为训练与评测环境](topics/world-model-as-env.md)讨论了两种用途对误差的不同要求。

### 3.3 预测残差与环境记忆的更新

模型预测与真实观测的差值还可以用来决定是否刷新记忆。相机转动、光照变化和物体移动都会引起特征偏差，但只有最后一种变化要求修改物体位置记录。若照明与物体运动在训练数据中同样难以预测，降低平均预测损失本身无法规定这两种残差的相对大小。

[Garg 等的交互对比研究](papers/2612.48619-interaction-contrast.md)从机器人主动操作前后的同视角图像估计变化区域。发生变化的局部特征要拉开距离，未变化区域和仅受光度扰动的区域则保持接近。重访时，动作条件预测器根据先前画面与相机运动估计新视角下的特征，再与当前观测比较。编码器决定哪些差异要保留，预测器负责处理视角转换。

检验记忆的困难在于末帧本身可能泄露答案。若柜门通常默认关闭，模型只要识别出当前柜门打开，就能猜中许多变化样本。作者为每张末帧匹配两段历史，一段起初关闭，另一段起初就已打开。只用末帧时，两种历史得到相同分数。在[表 2 的平衡重访实验](https://arxiv.org/html/2612.48619v1#S6.T2)中，仅做动作条件预测的模型 AUC 为 0.519，加入局部变化监督后为 0.635，用相同配对训练监督分类头、以预测残差判别时为 0.643。结果支持局部配对与动作预测的互补作用，损失的具体形式仍有多种选择。真实跨视角重访实验还用到了深度和相机位姿进行显式对齐，迁移证据应与这一条件一起理解。

## 4. 代表系统的实验比较

### 4.1 不同执行条件下的结果

[Genie 3 官方材料](https://deepmind.google/blog/genie-3-a-new-frontier-for-world-models/)列出 720p 和每秒 24 帧等工作条件，[GameNGen §5](https://arxiv.org/html/2408.14837v2) 在 DOOM 环境报告了 320×240、每秒 20 帧的执行结果。前者描述公开演示的生成能力，后者在可记录动作和真实后继的环境中研究交互质量。两组材料保留的实验变量不同。关于 Genie 4 与 Gemini 的协作，已披露的系统流程见[官方材料分析](sources/genie4-official-release.md)。

[Dreamer 4](https://arxiv.org/abs/2509.24527) 的 Minecraft 结果将关注点放在离线数据支持的策略学习上。若任务目标是判断策略能否完成长程任务，关键对照是训练数据、模型内交互与返回原环境后的任务表现。若目标是研究交互生成器的可用性，还需测量动作响应时延和持续生成中的状态保持。

### 4.2 代表系统的机制和证据

| 系统 | 公开结果 / 能力主张 | 出处 | 证据性质 |
| :-- | :-- | :-- | :-- |
| **Genie 3**（Google DeepMind） | 实时导航 **24 FPS**、分辨率 **720p**、一致性维持**数分钟** | [官方博客 2025-08-05](https://deepmind.google/blog/genie-3-a-new-frontier-for-world-models/) | `[摘要级]` |
| **Genie 4**（Google DeepMind） | 官方发布稿声称原生音频、文本实时 steering、键盘导航及 Gemini 3.8 Flash 环内引导；**未披露帧率、分辨率、时长基准或内部架构** | [官方博客 2026-10-27](https://deepmind.google/blog/genie-4-a-new-generation-of-world-simulation/)；[发布材料读法](sources/genie4-official-release.md) | 官方博客（非技术报告） |
| **GameNGen** | DOOM，320×240，单 TPU v5 四步采样约 20 FPS。给定真实历史的单帧 PSNR 为 29.43 dB，LPIPS 为 0.249。连续游玩五至十分钟后抽取三秒片段，评审识别真实游戏的比例约为 50% | [原文 §5.1](https://arxiv.org/html/2408.14837v2#S5.SS1) 与[评测协议分析](papers/2408.14837-gamengen.md) | `[精读原文]` |
| **Dreamer 4** | **单 GPU 实时交互推理**（shortcut forcing + 高效 transformer）；纯离线数据在 Minecraft **首次取得钻石** | [arXiv:2509.24527](https://arxiv.org/abs/2509.24527) 正文 | `[摘要级]` |
| **V-JEPA 2 / V-JEPA 2-AC** | 预训练 **>1M 小时**互联网视频；2-AC 用 **<62h** Droid 无标注视频 post-train；**零样本** Franka 抓放 | [arXiv:2506.09985](https://arxiv.org/abs/2506.09985) 正文 | `[摘要级]` |
| **Cosmos WFM**（NVIDIA） | 平台化：视频 curation 流水线 + **因果视频 tokenizer** + **Cosmos-Predict1 7B/12B/13B/14B** + 开放权重 | [arXiv:2501.03575](https://arxiv.org/abs/2501.03575) 正文 | `[摘要级]` |
| **Matrix-Game** | **17B 参数**；Matrix-Game-MC 数据集 **>2,700 小时** Minecraft；配套 **GameWorld Score** | [arXiv:2506.18701](https://arxiv.org/abs/2506.18701) 正文 | `[摘要级]` |
| **Hunyuan-GameCraft** | 推理**加速 20×**，达 **6.6 FPS** | [arXiv:2506.17201](https://arxiv.org/abs/2506.17201) 正文 | `[摘要级]` |
| **CausVid** | 当前实现约 **10 FPS**（作者称可经编译/量化/并行进一步优化） | [arXiv:2412.07772](https://arxiv.org/abs/2412.07772) 正文 | `[摘要级]` |
| **Self Forcing** | **17.0 FPS**、**亚秒级延迟** | [arXiv:2506.08009](https://arxiv.org/abs/2506.08009) 正文 | `[摘要级]` |
| **Genie（2024）** | **11B 参数**；无标注互联网视频无监督训练；潜动作模型（latent action model） | [arXiv:2402.15391](https://arxiv.org/abs/2402.15391) 摘要 | `[摘要级]` |
| **DIAMOND** | 图像空间扩散世界模型，可作环境 **drop-in 替代**；**3 NFE/帧**（对比 IRIS 的 16 NFE/帧） | [arXiv:2405.12399](https://arxiv.org/abs/2405.12399) 正文 | `[摘要级]` |

**跨系统比较**：帧率数字的**评测口径差异极大**——20 FPS（GameNGen，320×240，单 TPU）与 24 FPS（Genie 3，720p，官方博客）不可直接比较；Self Forcing 的 17.0 FPS 与 Hunyuan-GameCraft 的 6.6 FPS 属不同分辨率/任务设定，横向对比须同时给出分辨率与硬件。`[摘要级]`

## 5. 评测与基准

### 5.1 评估单位如何改变结论

一段视频画面平滑、符合文字要求，仍可能在动作发生后遗漏关键的状态变化。[VBench-2.0](papers/2503.21755-vbench-2.md) 把运动后果、实例保持和多视角一致性分别设为评测问题。部分物理变化题会先筛掉初始条件不符的视频，因此还应报告有多少样本进入了下一阶段。若两种模型生成合格起点的概率不同，仅比较筛选后的得分就可能改变系统排名。[Physics-IQ](papers/2501.09038-physics-iq.md) 改用实拍片段提供共同的起点与未来参照，评价对象随之转向给定初始过程后的预测。

交互任务还要区分历史的来源。[GameNGen](papers/2408.14837-gamengen.md) 在给定真实历史时测量下一帧误差，在使用自身预测作历史时测量连续生成的稳定性。即使两次实验重放相同按键，第二次也允许先前误差进入后面的预测。如果再让策略读取生成画面自行决定下一步，动作序列本身也会变化。[Dual-Sim](papers/2612.48815-dual-sim.md) 因此将动作重放、闭环策略评价与生成训练数据的效果分别检验。对部署决策最有意义的比较是固定任务与初始条件，观察仿真中更优的策略在真实执行时能否保持优势。

通用视频基准、具身专用评测 EWMBench 和面向游戏的 GameWorld Score 在视觉质量等方面有所交叉。解读各自结果时，首先应辨认实验提供的是文字、初始观测还是连续动作，随后检查比较的单位是单帧、片段、完整任务还是一组策略。

### 5.2 基准测量的构念与边界

| benchmark | 维度 / 指标 | 面向对象 | 主等级 | 来源 |
| :-- | :-- | :-- | :-- | :-- |
| **VBench** | **16 个**层级化、解耦维度（各配 prompt 与评测方法） | 通用视频生成质量 | `[摘要级]` | [arXiv:2311.17982](https://arxiv.org/abs/2311.17982) 摘要 |
| **VBench-2.0** | **5 个**维度：Human Fidelity / Controllability / Creativity / Physics / Commonsense（细分为 **18 维**，针对 intrinsic faithfulness） | 视频生成的「内在真实性」 | `[精读原文]` | [arXiv:2503.21755](https://arxiv.org/abs/2503.21755) 正文 |
| **WorldScore** | **3 个**方面：controllability / quality / dynamics；含统一 world specification + 数据集 + 多面指标；评测 **19 个**代表模型 | 世界生成（世界模型统一评测的最接近形态） | `[精读原文]` | [arXiv:2504.00983](https://arxiv.org/abs/2504.00983) 正文 |
| **Physics-IQ** | **5 类物理**：Solid Mechanics / Fluid Dynamics / Optics / Thermodynamics / Magnetism；预测后续 **5 秒**；含 Sora / Runway / Pika / Lumiere / SVD / VideoPoet 对照 | 物理理解 | `[精读原文]` | [arXiv:2501.09038](https://arxiv.org/abs/2501.09038) 正文 |
| **GameWorld Score** | 游戏世界交互质量（随 Matrix-Game 发布） | 游戏域交互式世界模型 | `[摘要级]` | [arXiv:2506.18701](https://arxiv.org/abs/2506.18701) 正文 |
| **EWMBench** | 视觉保真 / 物理一致性 / 指令-动作对齐 | 机器人操作世界模型 | `[精读原文]` | [arXiv:2508.05635](https://arxiv.org/abs/2508.05635) 正文 |
| 系统自报指标 | FPS / 一致性时长 / PSNR / LPIPS | 各交互式系统 | `[精读原文]` | 见章 4.2 |

**当前不可比缺口**：① 视频、游戏、机器人评测口径不同；② action-following 延迟与可交互时长缺少统一跨域指标；③ 长时程记忆缺少可比测量；④ sim-to-real 对齐证据不能由仿真成功率替代。

## 6. 应用域

### 6.1 本章结论

1. **世界模型在具身侧被消费为三类资源**：①想象中训练（RL in imagination）；②可交互练习环境；③评测环境（与 EmbodiedVLA 条目 §4.3 的接口定义一致）。VLA 侧关于合成数据、想象 RL 和真机迁移的论文比较见[世界模型到 VLA 迁移专题](../EmbodiedVLA/topics/world-model-to-vla-transfer.md)。`[精读原文]`
2. **数据接口呈「少量真机 + 大规模无标注视频」组合**：V-JEPA 2-AC 用 **<62h** Droid 无标注数据；Cosmos 提供 curation 流水线与 tokenizer；游戏域 Matrix-Game-MC **>2,700h**（不可直接迁移到机器人）。`[摘要级]`
3. **评测接口开始专门化**：**EWMBench**（视觉保真 / 物理一致性 / 指令-动作对齐）是机器人操作场景的专用套件；Genie Envisioner 同时提供 **GE-Sim** 作 action-conditioned 神经模拟器以支持闭环 rollout。`[精读原文]`
4. **UniSim 与 Cosmos 代表两种平台化姿态**：前者主张「学一个真实世界交互的通用模拟器，使具身 agent 纯在模拟中训练后直接部署」；后者把世界模型做成 Physical AI 的**世界数字孪生**（digital twin of the world，与政策模型并列）。`[摘要级]`
5. **归属**：本节对象的世界模型/环境侧归本专题，策略/动作侧归 `EmbodiedVLA`（见章 7 互引）。`[精读原文]`

### 6.2 具身与机器人：模型作为环境和训练信号

| 对象 | 作为环境的角色 | 关键事实 | 主等级 |
| :-- | :-- | :-- | :-- |
| **[Dreamer 4](https://arxiv.org/abs/2509.24527)** | ①想象中训练 | 在可扩展世界模型内部做 RL；纯离线数据在 Minecraft 取得钻石；作者将「离线想象训练」对齐机器人场景（真机交互不安全、缓慢） | `[摘要级]` |
| **[UniSim](https://arxiv.org/abs/2310.06114)** | ①+②通用模拟器 | 以生成式建模学习真实世界交互的通用模拟器，目标包含「机器人在模拟经验中学习后直接部署真机」 | `[精读原文]` |
| **[Genie Envisioner](https://arxiv.org/abs/2508.05635)** | ②+③平台 | GE-Base（指令条件视频扩散世界模型）+ GE-Sim（action-conditioned 神经模拟器，闭环 rollout）+ EWMBench（评测） | `[精读原文]` |
| **[Cosmos WFM](https://arxiv.org/abs/2501.03575)** | ①工业化形态 | Physical AI 的「世界数字孪生」；覆盖 curation / 预训练 / post-train / tokenizer 全链路并开放权重 | `[摘要级]` |
| **[V-JEPA 2-AC](https://arxiv.org/abs/2506.09985)** | ②规划环境 | 62h Droid 数据 post-train 后零样本规划抓放（少量真机数据范式） | `[摘要级]` |
| **Genie 4**（官方发布稿） | 提议的模拟训练环境 | 博客称其可能用于机器人与 Agent 训练场景；未展示策略训练、迁移或闭环评测，因此是用途主张，不是训练收益证据 | `[官方发布稿]` |

#### 从运动学预测到交互环境

视频模型若要充当机器人策略的运行环境，通常还需提供与画面一致的关节和夹爪状态。夹爪在空载仿真中可以完全闭合，真实操作时却可能被物体阻挡。若只对视频做外观修饰，画面中的物体与本体反馈仍可能指向不同的接触状态。

[Dual-Sim](papers/2612.48815-dual-sim.md)先让物理仿真器计算机器人自身的运动。模拟视频中的机器人区域与关节状态经过轻微加噪，背景区域从纯噪声开始生成。视频和状态两个网络逐层交换特征，同步估计从这一初值到真实轨迹的修正方向。这样，模型可以在接触前利用已有的运动学约束，在接触时根据场景改变原有的夹爪开度预测。在作者的[表 2](https://arxiv.org/html/2612.48815v1#S4.T2)中，将模拟视频用于构建生成初值，比拼接到输入或注入中间特征更好地保留了记录动作下的夹爪轨迹。

动作重放时，下一条命令已经确定。用生成结果驱动策略时，下一条命令受到刚才预测误差的影响。作者在 YAM Ultra1 上将模拟与实机的初始观测配对，比较三种策略执行五项任务的成功率。[附录表 S1](https://arxiv.org/html/2612.48815v1#A1.T1)报告，15 个任务与策略组合的相关系数为 0.9168，模拟成功率仍平均高估 9.2 个百分点。若目标是选出同一任务中的最优策略，还应考察每个任务内部的排序。若目标是生成训练数据，附录表 S2、S3 则提供了另一种对照，固定真实示范和保留的合成成功轨迹数量，再将更新后的策略交给真实机器人执行。

#### 数据与评测接口

| 接口 | 类型 | 规模/维度 | 域 | 主等级 |
| :-- | :-- | :-- | :-- | :-- |
| Droid（经 V-JEPA 2-AC 使用） | 真机数据 | <62h 无标注 | 机器人操作 | `[摘要级]` |
| Matrix-Game-MC | 交互数据 | >2,700h | 游戏（Minecraft） | `[摘要级]` |
| EWMBench | benchmark | 视觉保真/物理一致性/指令-动作对齐 | 机器人操作 | `[精读原文]` |
| GameWorld Score | benchmark | 游戏世界交互 | 游戏 | `[精读原文]` |
| VBench / VBench-2.0 / WorldScore / Physics-IQ | benchmark | 见章 5.2 | 通用视频 / 世界生成 | 见章 5.2 |

### 6.3 相邻应用域的归属

- **游戏引擎**：Genie 3 / Genie 4（官方博客）、GameNGen、Matrix-Game、Hunyuan-GameCraft —— 已在章 4 区分论文实测与官方发布主张。
- **自动驾驶**：GAIA-1、GAIA-2、Vista（参考文献 30–32）—— 作为相邻方向补充阅读（`[摘要级]`）。
- **开放世界探索**：由 38（交互式视频世界建模综述）的 domain 章节给出索引（`[摘要级]`）。


## 7. 与 AIGC / Embodied / LLM 的边界及交叉引用

### 7.1 本章结论

1. **判据落地为三条判定**：(i) 交付物是**动作策略** → Embodied；(ii) 交付物是**环境/状态演化** → WorldModels；(iii) **双交付物** → 按分支归属，同一论文可被两处引用而**互不吞并**。`[摘要级]`（对 V-JEPA 2-AC / WorldVLA 的正文与摘要判定）
2. **π0 类 action head → Embodied**：输出为动作策略，不因「内置世界模型或流匹配」改判。`[摘要级]`（arXiv:2410.24164 摘要）
3. **WorldVLA → 按交付物拆分**：其动作分支归 `EmbodiedVLA`，未来帧预测（world）分支归本专题。`[摘要级]`（arXiv:2506.21539 摘要）
4. **V-JEPA 2-AC → world 侧归本专题**：其交付物是 **action-conditioned 潜空间世界模型**（预测未来表示）；在 Franka 上的抓放部署属应用验证，不改变归属。`[摘要级]`
5. **与 EmbodiedVLA 的边界按交付物划分**：输出动作的策略归具身策略，预测环境状态演化的模型归本专题；联合系统按不同分支分别讨论。

### 7.2 判据如何作用于具体工作

| 具体工作 | (a) | (b) | (c) | 归属判定 | 主等级 |
| :-- | :-- | :-- | :-- | :-- | :-- |
| **π0**（VLA flow model） | — | ✗ 交付物是策略 | ✓（用预训练 VLM/世界知识） | **Embodied**（`EmbodiedVLA`） | `[摘要级]` |
| **OpenVLA** | — | ✗ | ✓ | **Embodied** | `[摘要级]` |
| **WorldVLA** | ✓ | ✓（未来帧）+ ✗（动作侧） | ✓ | **拆分**：world 分支→本专题；动作分支→EmbodiedVLA | `[摘要级]` |
| **V-JEPA 2-AC** | ✓ | ✓ | ✓ | **WorldModels**（本专题章 2/4）；机器人应用登记在章 6 | `[摘要级]` |
| **Dreamer 4** | ✓ | ✓ | ✓ | **WorldModels**；其 agent 训练属具身应用（章 6） | `[摘要级]` |
| **Genie 3 / GameNGen** | ✓ | ✓ | ✓ | **WorldModels** | `[摘要级]` / `[摘要级]` |
| **Sora / Veo** | ✗ | ✗ | ✓ | **AIGC** | `[摘要级]`（官方产品页，仅作类别示例） |
| **MuJoCo / Atari / Doom / Isaac / LIBERO / SIMPLER** | ✓ | ✓ | ✗ 硬编码 | **排除**；仅作评测环境/数据来源 | `[摘要级]` |

### 7.3 与 `EmbodiedVLA` 的阅读接口

> 具身策略的逐篇分析见 [`EmbodiedVLA`](../EmbodiedVLA/report.md)。

| 交叉对象 | 本专题处理 | EmbodiedVLA 条目处理 |
| :-- | :-- | :-- |
| **π0 类策略本体** | 章 1.3 / 7.2 判定 → Embodied，**不展开** | 该条目章 2、3 展开 |
| **WorldVLA** | 章 7.2 负责 **world 分支** | 该条目只登记动作分支 |
| **V-JEPA 2 / V-JEPA 2-AC** | 章 2、4 负责模型与规划机制 | 该条目 §4.3 只登记「作为训练/规划环境」的接口 |
| **Dreamer 4** | 章 4、6.2 负责想象训练机制 | 该条目 §4.3 接口①②案例 |
| **Cosmos WFM** | 章 2、4、6.2 平台化 | 该条目 §4.3 接口①工业化形态 |
| **Genie 3 / GameNGen 等交互式世界模型** | 章 2、4 | 该条目明确**不在其内出现**（无动作交付物） |
| **规则模拟器（MuJoCo / Isaac / LIBERO / SIMPLER 等）** | 章 1.2 排除出 WorldModels，仅作评测环境 | 该条目章 4.2、5 按评测环境引用——**口径一致** |
| **自动驾驶世界模型（GAIA-1/2、Vista）** | 章 6.3 作为相邻方向提及 | 该条目章 6 介绍其应用背景 |

> 两个专题的交叉阅读位置：本报告第 1、7 章与 [`EmbodiedVLA`](../EmbodiedVLA/report.md) 第 1、4、7 章。联合系统按动作策略与环境模型的具体交付物分别分析。

动作生成与动作执行之间还存在时间差。[SpecWAM 图 3](https://arxiv.org/html/2612.05210v1#S3.F3)复用视频特征，让轻量学生先生成整段动作，教师一次批处理同时准备校正结果与另一条重绘结果，根据校正幅度选择输出。它检验的是给定规划观测时学生的估计还需多大修正。[SAVE-WAM §4](https://arxiv.org/html/2611.36361v1#S4)把验证时刻移到执行过程中，使用更新的环境观测判断待执行动作段是否仍适用，失配后触发重规划。前者固定了观测，后者允许环境变化推翻计划。若要判断真实收益来自生成器更准确还是反馈更及时，可以在相同初始轨迹上分别改变观测更新时间和动作生成耗时。两类证据与离散动作的关系见[动作验证比较](../../Infra/SpeculativeDecoding/topics/multimodal-speculation.md)。

### 7.4 与 AIGC / LLM 的交叉

- **AIGC**：纯视频/图像生成归 `VideoGen` / `OpenAI-Gen`；本专题只收「可交互 + 系统可调用」的部分，章 1.2 已给出排除口径。
- **LLM**：无环境状态演化的理解与规划归 `ReasoningModels`；Agent 外层循环归 `Agent`。

## 8. 训练环境与测试环境的独立性

模型作为训练环境时，即便个别物理细节不准确，只要它提供了真实任务中有用的练习机会，策略仍可能受益。模型作为测试环境时，同样的误差却可能让两种策略的评分次序颠倒。尤其当策略在同一个模型中反复训练又接受验收时，长期适应该模型特有的偏差会使测试失去独立性。

这一区别为跨系统比较提供了尺度。一个面向控制的潜在模型应当考察相同交互预算下的策略收益，面向生成的模型需要考察有限历史下的状态保持，而面向评测的模型更需要比较其判断与独立环境中实际表现之间的关系。

## 9. 跨系统对比：目标、动作和行为派生

> **读法**：本表只做**定性对照**，不做排行榜；每行的数字都**带条件**（环境/步数/硬件），脱离条件引用即为不可比（判据见 [topics/incomparability-checklist.md](topics/incomparability-checklist.md)）。所有单元格均可回溯到 `papers/` 对应分册。

| 系统（年） | 预测目标 | 动作条件化 | 可渲染/可交互 | 行为派生 | 训练信号 | 关键数字（带条件） | 主失效条件 |
| :-- | :-- | :-- | :-- | :-- | :-- | :-- | :-- |
| World Models (2018) | 观测重构 + 潜空间转移 | ✅ 潜变量层（MDN-RNN） | ⚠️ 潜空间可 rollout、像素为近似重构 | 进化控制器（CMA-ES，867 参数） | CarRacing 真实回报；Doom 模型预测终止 | CarRacing 连续 100 次 rollout 均回报 **906 ± 21**（1 万条随机 rollout 训练） | 世界模型被**钻空子**；VAE 与任务无关；无分层规划 |
| PlaNet (2018) | 观测重构（仅作训练信号） | ✅ RSSM 确定性路径 | ⚠️ 潜空间 | CEM + MPC 在线规划 | 无策略训练 | 比 model-free 少约 **200×** 环境交互（DMC 图像） | 规划开销高；多步误差累积；过自信 |
| MuZero (2019) | **reward/policy/value**（不重构） | ✅ 进搜索树 | ❌ 不可渲染 | MCTS | 自我对弈/环境回报 | Atari **42/57** 超 R2D2；棋盘追平 AlphaZero（**不知规则**）；Reanalyze 中位 **731%**（200M frames/game） | 依赖搜索与数据预算；不训练观测解码器；不证明观测信息全丢 |
| Dreamer (2019) | 观测重构 + 潜空间 | ✅ RSSM | ⚠️ 潜空间 | 想象里 actor-critic（解析梯度） | 价值模型估计想象时域外回报 | **5×10⁶ 步 823** > D4PG 在 **10⁸ 步**的 786；20 任务 16 胜 4 平 | 想象误差 → 策略误差；表征瓶颈；短视风险 |
| DreamerV3 (2023) | 同上 + 鲁棒化 | ✅ | ⚠️ 潜空间 | 同上（固定超参） | 同上 + 回报归一化 | 固定超参跨 **150+ 任务**；首个从零 Minecraft 钻石 | 仍是想象训练；归一化阈值敏感；观测重构仍占容量 |
| UniSim (2023) | 视频帧（动作进-视频出） | ✅ 伪动作（文本/机器人指令） | ✅ 视频 | 高层 VLM 策略 + 逆动力学 | 多源编排的视频-动作对 | 真机 **Language Table 零样本**（**域内**）；HM3D **700 样本**；**4 帧 > 1 帧** | 数据集信息鸿沟；域标识符伤泛化；长程一致性未证 |
| [V-JEPA](papers/2404.08471-vjepa.md) | 被遮挡区域的视觉特征 | 无动作输入 | 输出特征 | 下游探针 | 视频自监督 | 表 6 冻结高分辨率 ViT-H/16，K400 为 81.9%，SSv2 为 72.2%。ImageNet-1K 一层探针为 77.4%，两层为 77.9% | 遮挡补全允许使用事件后续帧 |
| [GameNGen](papers/2408.14837-gamengen.md) | 历史潜变量与动作 | 去噪时输入动作 | 解码为可见画面 | 外部玩家 | 游戏轨迹与历史噪声增强 | 单 TPU v5 四步采样约 20 FPS，320×240 | 有限窗口可能遗忘暂时不可见的状态 |
| Physics-IQ (2025) | —（评测） | — | — | — | — | **8 个模型**在 5 类物理 66 场景下**物理理解严重受限且与画质无关** | 只覆盖 5 类物理；静态相机；模型覆盖不全 |
| VBench-2.0 (2025) | —（评测） | — | — | — | — | **5 维 18 子维**内在真实性框架 | 不测交互；自动评判与真拍口径不可互换 |

**三条可直接用于选型的结论**：
1. **要"可渲染可交互"** → 只有 GameNGen / UniSim 一类（像素或视频级）；
2. **要"能规划"** → 潜空间系（PlaNet/Dreamer）或搜索系（MuZero），但**MuZero 不可渲染**；
3. **要"当训练环境"** → World Models / Dreamer 系（RL 策略）与 UniSim（视觉-语言-动作策略），**用于评测时的真实环境对齐证据仍待补充，不能据本页选文断言领域空白**。

---

## 10. 从误差来源区分可迁移的结论

多源数据扩展了可见场景，但每种记录包含的信息不同。静态图文描述外观，带字幕的视频补充事件次序，机器人轨迹还包含执行命令与本体状态。[UniSim](papers/2310.06114-unisim.md) 将多种来源接入同一个生成系统，利用领域信息区分不同数据分布。领域标识可以减少观察方式不同带来的混淆，也可能使模型依靠特定背景识别任务。跨域迁移需要独立改变背景、执行主体和动作表示，检验其中哪些关系被保留。

受限的表示容量还会引入另一种偏差。若重建损失主要由面积很大的背景决定，精确恢复背景可能比追踪细小的接触区域带来更大的平均改进。若模型只学习一个固定奖励，当前无关的环境信息又容易被忽略。区分两种限制，可以在相同数据上改变预测目标，分别测量状态信息能否恢复、候选排序是否正确以及任务变化后策略是否仍可用。

[VBench-2.0](papers/2503.21755-vbench-2.md) 关注生成内容的内在真实性，[Physics-IQ](papers/2501.09038-physics-iq.md) 使用实际拍摄的物理过程检验预测。即便一段视频在短片段判别中表现良好，持续交互仍需要测试动作改变之后的后继、物体离开视野后的保持以及重新进入场景时的一致性。相关协议见[评测比较](topics/incomparability-checklist.md)。

## 11. 研究路线：不同工作改变了什么问题

| 年 | 节点 | 新增机制 | 对判据的贡献 |
| :-- | :-- | :-- | :-- |
| 2018 | World Models | VAE + MDN-RNN + 线性控制器；**梦境训练再迁移** | 首次完整演示"学到的环境里训练"（(a)(b)(c) 三判据第一次同时被满足） |
| 2018 | PlaNet | **RSSM**（确定+随机）+ latent overshooting；CEM+MPC | 把"从像素学动力学"做到可用；确立"模型内规划"范式 |
| 2019 | MuZero | **只预测 reward/policy/value**，隐状态不对应观测 | 暴露"世界模型"术语歧义：学得隐动力学可支撑规划；可渲染性须另列，不能判作动作无关 |
| 2019 | Dreamer | 想象训练 + actor-critic（解析梯度） | 把"用模型"从在线规划改为**学策略**，交互量降一个量级 |
| 2023 | DreamerV3 | symlog / free bits / KL 平衡 / 回报归一化 | 让"想象训练"跨域可用（固定超参跨 150+ 任务） |
| 2023 | UniSim | 多源数据**编排**成动作进-视频出模拟器 | 把"世界模型当训练环境"推到真机零样本（域内） |
| 2024 | V-JEPA | 纯特征预测、frozen backbone | 明确 **action-free 表征**这一支（原始 V-JEPA 不满足动作条件 a） |
| 2024 | GameNGen | 扩散去噪层动作条件 + 噪声增强 | 把"可交互像素世界模型"推到**实时**（20 FPS） |
| 2025 | Physics-IQ | 真实拍摄 + 受控物理方差的物理理解基准 | **证伪**"视觉真实感 ⇒ 物理理解" |
| 2025 | VBench-2.0 | 5 维 18 子维内在真实性评测 | 把评测从"表面真实感"推到"内在真实性"（仍不测交互） |

**读时间线的三个要点**：
1. **判据不是一直存在的**——(a)(b)(c) 是事后归纳；早期工作（World Models）同时满足，MuZero 的规划接口与 V-JEPA 的表征接口不同，不能因二者都不渲染就作同一归类；
2. **机制演进的主轴是"用模型的方式"**：进化控制器 → 在线规划 → 想象里学策略 → 当训练环境；
3. **评测落后于生成**：生成能力从 2018 走到 2025 实时可玩，而**本专题尚未建立交互性评测的跨域可比口径**。

---

## 12. 综合判断与开放问题

世界模型研究的共同目标是让预测保留将来仍会影响选择的信息。学习压缩表示可以降低反复预测的代价，但适当的压缩程度随任务变化。当前有三个问题尤其需要更有辨别力的实验。

其一，模型压缩掉的是无关外观，还是只在新目标下才有价值的状态。保持环境不变而更换奖励函数，可以考察旧表示是否足以重新规划。其二，策略收益来自更准确的模型还是更大的搜索预算。在固定模型下改变候选数，并在固定候选集合上更换预测器，可以分别估计两方面的贡献。其三，可交互生成器是否真正保存了动作造成的长期改变。对同一初始状态施加不同干预，经过相同的遮挡或视角变化后比较结果，比单独评价画面连续性更能回答这一问题。

[具身预测规划](../EmbodiedPlanning/report.md)沿着在线动作选择展开，[视觉语言动作模型](../EmbodiedVLA/report.md)进一步考察预测如何进入真实控制。

## 术语表

> 只收**本条目用到的机制术语**，每条给"是什么 + 谁在用 + 在哪一章/分册"；定义以入选分册的正文为准。

| 术语 | 是什么 | 谁在用 | 出处 |
| :-- | :-- | :-- | :-- |
| **RSSM**（Recurrent State Space Model） | 循环状态空间模型：**确定性路径**（记历史） + **随机路径**（建模不确定性）双分量 | PlaNet / Dreamer / DreamerV3 | [papers/1811.04551](papers/1811.04551-planet.md) §1.2 |
| **latent overshooting** | 多步变分目标：不只训 1 步预测，强制多步一致性 | PlaNet | 同上 §1.3 |
| **CEM**（Cross-Entropy Method） | 种群采样 + 精英筛选 + 迭代的免梯度优化，用作模型内规划器 | PlaNet | [papers/1811.04551-planet.md](papers/1811.04551-planet.md) §1.4 |
| **MPC**（Model Predictive Control） | 滚动时域：每一步重新规划，只执行第一个动作 | PlaNet | 同上 |
| **MCTS** | 蒙特卡洛树搜索；MuZero 用学到的模型在搜索树里展开 | MuZero | [搜索中的选择、展开与回传](papers/1911.08265-muzero.md) |
| **Reanalyze** | MuZero 变体：用当前模型重新分析旧轨迹 | MuZero | [旧轨迹上的新监督](papers/1911.08265-muzero.md) |
| **free bits** | 给每个潜变量维度的 KL 设下界，防退化解 | DreamerV3 | [papers/2301.04104](papers/2301.04104-dreamerv3.md) §1.2 |
| **symlog** | 对称对数压缩，处理跨域数量级差异 | DreamerV3 | 同上 |
| **twohot** | 用两个相邻桶表示连续量（用于回报预测） | DreamerV3 | 同上 |
| **KL 平衡** | 对先验/后验使用不同学习率，稳住表征 | DreamerV3 | 同上 |
| **回报归一化（5th–95th 分位 + EMA）** | 把回报压到可比范围，跨域复用超参 | DreamerV3 | 同上 |
| **frozen backbone** | 评测协议：冻住主干，只训下游探针 | V-JEPA | [探针容量与冻结评测](papers/2404.08471-vjepa.md) |
| **action-free** | 使用可见内容和遮挡位置学习表征，未提供动作输入 | V-JEPA | [表征与候选动作的区别](papers/2404.08471-vjepa.md) |
| **噪声增强（noise augmentation）** | 训练时给历史帧加噪，抑制自回归漂移 | GameNGen | [历史扰动实验](papers/2408.14837-gamengen.md) |
| **teacher forcing / 自回归推理错配** | 训练用真历史、推理用自己生成的历史，天然错配 | GameNGen | [真实历史与生成历史](papers/2408.14837-gamengen.md) |
| **逆动力学模型** | 从相邻视频帧反推动作，使视频可被机器人执行 | UniSim | [papers/2310.06114](papers/2310.06114-unisim.md) §1.2 |
| **域标识符（domain identifier）** | 标明数据来源的 token：提升域内质量、**伤跨域泛化** | UniSim | 同上 §4 |
| **伪动作（pseudo-action）** | 把文本指令/机器人动作当"动作"喂给生成式模拟器 | UniSim | 同上 §1.1 |
| **受控物理方差** | Physics-IQ 的基准设计：只靠真懂物理才能做对的真实拍摄场景 | Physics-IQ | [papers/2501.09038](papers/2501.09038-physics-iq.md) §1.1 |
| **内在真实性（intrinsic faithfulness）** | VBench-2.0 的评测目标：物理、常识、人体结构、构图完整性等 | VBench-2.0 | [五个维度的判断单位](papers/2503.21755-vbench-2.md) |
| **人类判别协议** | 比较真实与生成短片的可辨性 | GameNGen | [短片判别的条件](papers/2408.14837-gamengen.md) |

---

## 阅读入口

建议先用本页建立路线，再按问题阅读 `papers/` 中的逐篇机制与实验，最后用 `topics/` 比较跨论文设计轴。若关注多轮视频控制，读[交互式视频世界模型专题](topics/interactive-world-models.md)；它与[动作条件化专题](topics/dynamics-and-action-conditioning.md)的侧重点不同：前者聚焦视角、角色动作、相机、历史记忆和在线响应，后者横向比较动作注入层、预测目标和行为派生。官方发布稿不是论文，Genie 4 的来源和证据边界单列在[官方发布材料读法](sources/genie4-official-release.md)。

**逐篇论文阅读**

| 分册 | 系统 | 在谱系中的位置 |
| :-- | :-- | :-- |
| [1803.10122-world-models.md](papers/1803.10122-world-models.md) | World Models（2018） | 谱系源头：VAE+MDN-RNN+线性控制器，梦境训练 |
| [1811.04551-planet.md](papers/1811.04551-planet.md) | PlaNet（2019） | RSSM + latent overshooting，CEM 在线规划 |
| [1911.08265-muzero.md](papers/1911.08265-muzero.md) | MuZero（2019） | 用预测奖励、价值和动作先验展开搜索 |
| [1912.01603-dreamer.md](papers/1912.01603-dreamer.md) | Dreamer（2019） | 想象训练 + actor-critic 解析梯度 |
| [2301.04104-dreamerv3.md](papers/2301.04104-dreamerv3.md) | DreamerV3（2023） | 鲁棒损失工程，固定超参跨 150+ 任务 |
| [2310.06114-unisim.md](papers/2310.06114-unisim.md) | UniSim（2023） | 多源数据编排成通用模拟器，零样本真机 |
| [2404.08471-vjepa.md](papers/2404.08471-vjepa.md) | V-JEPA（2024） | 遮挡范围与读出方式如何影响运动识别 |
| [2408.14837-gamengen.md](papers/2408.14837-gamengen.md) | GameNGen（2024） | 在潜空间逐帧去噪，向外部玩家返回可见画面 |
| [2501.09038-physics-iq.md](papers/2501.09038-physics-iq.md) | Physics-IQ（2025） | 真实拍摄物理基准，视觉真实感≠物理理解 |
| [2503.21755-vbench-2.md](papers/2503.21755-vbench-2.md) | VBench-2.0（2025） | 内在真实性评测（5 维 18 子维），不测交互 |
| [2610.33169-world-in-context.md](papers/2610.33169-world-in-context.md) | World-in-Context（2026） | 视角、动作和相机控制作为共享上下文；含双向与因果 rollout 两种设置 |
| [动作候选与视频误差](papers/2611.25553-twopass.md) | TwoPass（2026） | 复用去噪结果作为草稿，检查预测能否区分接近的动作 |
| [交互对比与环境记忆](papers/2612.48619-interaction-contrast.md) | Interaction Contrast（2026） | 平衡重访实验如何分离当前状态识别与历史变化判别 |
| [运动学约束下的视频与状态预测](papers/2612.48815-dual-sim.md) | Dual-Sim（2026） | 比较动作重放、策略闭环评测与合成轨迹训练 |

**官方发布材料（非论文）**

- [Genie 4 官方发布材料读法](sources/genie4-official-release.md)：仅依据 Google DeepMind 2026-10-27 博客，帮助区分官方能力主张与未披露实现；不把演示或产品描述当成技术报告结果。

**跨论文专题**

| 专题 | 回答什么 |
| :-- | :-- |
| [dynamics-and-action-conditioning.md](topics/dynamics-and-action-conditioning.md) | 环境动力学与动作条件化的机制差异（四根可判定的轴） |
| [interactive-world-models.md](topics/interactive-world-models.md) | 视频生成何时成为多轮交互模型；控制接口、历史记忆与真实闭环的边界 |
| [world-model-as-env.md](topics/world-model-as-env.md) | 把世界模型当训练 / 评测环境这条线 |
| [incomparability-checklist.md](topics/incomparability-checklist.md) | 不可比性清单（评测碎片化的机制级拆解） |

---

## 参考文献

> 体例：编号 + 标题 + 一手来源链接 + 归属章节。

1. World Models (Ha & Schmidhuber, 2018) — [arXiv:1803.10122](https://arxiv.org/abs/1803.10122) — `[精读原文]` — 章1
2. Learning Latent Dynamics for Planning from Pixels (PlaNet) — [arXiv:1811.04551](https://arxiv.org/abs/1811.04551) — `[精读原文]` — 章2
3. Mastering Atari, Go, Chess and Shogi by Planning with a Learned Model (MuZero) — [arXiv:1911.08265](https://arxiv.org/abs/1911.08265) — `[精读原文]` — 章2
4. Dream to Control: Learning Behaviors by Latent Imagination (Dreamer) — [arXiv:1912.01603](https://arxiv.org/abs/1912.01603) — `[精读原文]` — 章2
5. Mastering Atari with Discrete World Models (DreamerV2) — [arXiv:2010.02193](https://arxiv.org/abs/2010.02193) — `[摘要级]` — 章2
6. Mastering Diverse Domains through World Models (DreamerV3) — [arXiv:2301.04104](https://arxiv.org/abs/2301.04104) — `[精读原文]` — 章2
7. Self-Supervised Learning from Images with a Joint-Embedding Predictive Architecture (I-JEPA) — [arXiv:2301.08243](https://arxiv.org/abs/2301.08243) — `[摘要级]` — 章2
8. Revisiting Feature Prediction for Learning Visual Representations from Video (V-JEPA) — [arXiv:2404.08471](https://arxiv.org/abs/2404.08471) — `[精读原文]` — 章2
9. V-JEPA 2: Self-Supervised Video Models Enable Understanding, Prediction and Planning — [arXiv:2506.09985](https://arxiv.org/abs/2506.09985) — `[摘要级]` — 章2/4/6
10. Training Agents Inside of Scalable World Models (Dreamer 4) — [arXiv:2509.24527](https://arxiv.org/abs/2509.24527) — `[摘要级]` — 章2/4/6
11. Transformers are Sample-Efficient World Models (IRIS) — [arXiv:2209.00588](https://arxiv.org/abs/2209.00588) — `[摘要级]` — 章2
12. Genie: Generative Interactive Environments — [arXiv:2402.15391](https://arxiv.org/abs/2402.15391) — `[摘要级]` — 章2/4
13. Diffusion Models Are Real-Time Game Engines (GameNGen) — [arXiv:2408.14837](https://arxiv.org/abs/2408.14837) — `[精读原文]` — 章2/4
14. Matrix-Game: Interactive World Foundation Model — [arXiv:2506.18701](https://arxiv.org/abs/2506.18701) — `[摘要级]` — 章4/5
15. Hunyuan-GameCraft: High-dynamic Interactive Game Video Generation — [arXiv:2506.17201](https://arxiv.org/abs/2506.17201) — `[摘要级]` — 章4
16. Cosmos World Foundation Model Platform for Physical AI — [arXiv:2501.03575](https://arxiv.org/abs/2501.03575) — `[摘要级]` — 章2/4/6
17. cosmos-predict1 官方仓库（NVIDIA） — [官方仓库](https://github.com/nvidia-cosmos/cosmos-predict1) — `[摘要级]` — 章2
18. From Slow Bidirectional to Fast Autoregressive Video Diffusion Models (CausVid) — [arXiv:2412.07772](https://arxiv.org/abs/2412.07772) — `[摘要级]` — 章3/4
19. Self Forcing: Bridging the Train-Test Gap in Autoregressive Video Diffusion — [arXiv:2506.08009](https://arxiv.org/abs/2506.08009) — `[摘要级]` — 章3/4
20. Genie 3: A new frontier for world models（官方博客，2025-08-05） — [官方博客](https://deepmind.google/blog/genie-3-a-new-frontier-for-world-models/) — `[摘要级]` — 章4
21. Genie 3 官方模型页 — [官方模型页](https://deepmind.google/models/genie/) — `[摘要级]` — 章4
22. GameNGen 官方项目页 — [官方项目页](https://gamengen.github.io/) — `[摘要级]` — 章4
23. Dreamer 4 官方项目页 — [官方项目页](https://danijar.com/dreamer4/) — `[摘要级]` — 章4
24. V-JEPA 2 官方仓库（Meta） — [官方仓库](https://github.com/facebookresearch/vjepa2) — `[摘要级]` — 章4
25. VBench: Comprehensive Benchmark Suite for Video Generative Models — [arXiv:2311.17982](https://arxiv.org/abs/2311.17982) — `[摘要级]` — 章5
26. VBench-2.0: Advancing Video Generation Benchmark Suite for Intrinsic Faithfulness — [arXiv:2503.21755](https://arxiv.org/abs/2503.21755) — `[精读原文]` — 章5
27. WorldScore: A Unified Evaluation Benchmark for World Generation — [arXiv:2504.00983](https://arxiv.org/abs/2504.00983) — `[摘要级]` — 章5
28. Do generative video models understand physical principles? (Physics-IQ) — [arXiv:2501.09038](https://arxiv.org/abs/2501.09038) — `[精读原文]` — 章5
29. Awesome-Interactive-World-Model（官方索引仓库） — [官方索引仓库](https://github.com/liujiuming123/Awesome-Interactive-World-Model) — `[摘要级]` — 章5
30. GAIA-1: A Generative World Model for Autonomous Driving — [arXiv:2309.17080](https://arxiv.org/abs/2309.17080) — `[摘要级]` — 章6
31. GAIA-2: A Controllable Multi-View Generative World Model for Autonomous Driving — [arXiv:2503.20523](https://arxiv.org/abs/2503.20523) — `[摘要级]` — 章6
32. Vista: A Generalizable Driving World Model — [arXiv:2405.17398](https://arxiv.org/abs/2405.17398) — `[摘要级]` — 章6
33. A Survey of World Models for Autonomous Driving — [arXiv:2501.11260](https://arxiv.org/abs/2501.11260) — `[摘要级]` — 章6
34. π0: A Vision-Language-Action Flow Model for General Robot Control — [arXiv:2410.24164](https://arxiv.org/abs/2410.24164) — `[摘要级]` — 章7
35. OpenVLA: An Open-Source Vision-Language-Action Model — [arXiv:2406.09246](https://arxiv.org/abs/2406.09246) — `[摘要级]` — 章7
36. WorldVLA: Towards Autoregressive Action World Model — [arXiv:2506.21539](https://arxiv.org/abs/2506.21539) — `[摘要级]` — 章7
37. World Models: A Comprehensive Survey of Architectures, Methodologies, Reasoning Paradigms, and Applications (2026-05-28) — [arXiv:2606.00133](https://arxiv.org/abs/2606.00133) — `[摘要级]` — 章1
38. Towards Interactive Video World Modeling: Frontiers, Challenges, Benchmarks, and Future Trends (2026-05-31) — [arXiv:2606.01164](https://arxiv.org/abs/2606.01164) — `[摘要级]` — 章1/3
39. Sora: A Review on Background, Technology, Limitations, and Opportunities of Large Vision Models — [arXiv:2402.17177](https://arxiv.org/abs/2402.17177) — `[二手]` — 章 7（仅作视频生成背景，不用于判断具体产品的内部架构）
40. Genie Envisioner: A Unified World Foundation Platform for Robotic Manipulation — [arXiv:2508.05635](https://arxiv.org/abs/2508.05635) — `[摘要级]` — 章5/6
41. Learning Interactive Real-World Simulators (UniSim) — [arXiv:2310.06114](https://arxiv.org/abs/2310.06114) — `[精读原文]` — 章6
42. Diffusion for World Modeling: Visual Details Matter in Atari (DIAMOND) — [arXiv:2405.12399](https://arxiv.org/abs/2405.12399) — `[摘要级]` — 章4
43. [Prediction Error Is Not Change](https://arxiv.org/html/2612.48619v1)（§§3–9，表 2、6）对应 §3.3。
44. [Dual-Sim](https://arxiv.org/html/2612.48815v1)（§§3–4，附录 A.8）对应 §6.2。

## 来源范围

本文优先引用论文正文、官方技术报告和固定版本代码。跨论文比较保留各自原始任务、模型和硬件条件；未公开的内部结构不作推断，正文列出的数字均为作者报告结果，未独立复现。
