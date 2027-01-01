---
date: 2027-01-01
display_name: 机器人视觉语言动作模型（VLA）
---

# 视觉语言动作模型的动作表征、训练与闭环控制

视觉语言动作模型（Vision-Language-Action Model，VLA）以视觉观测和自然语言指令为条件，直接预测机器人可以执行的动作。视觉语言预训练为策略提供了识别对象、理解任务与联系场景的基础，动作学习则需要把这些信息转换到具体机器人的坐标系和控制频率中。相同的物体移动指令，在不同机械臂上对应不同的关节变化，即使机械臂相同，初始位置与接触状态的改变也会使原来的轨迹失效。

这一问题推动了三条并行路线。离散动作表示把控制变量编码为词元，便于沿用语言模型的序列预测方法。连续动作模型通过去噪或流匹配直接生成一段轨迹，能联合处理不同时间点的运动关系。跨本体学习则试图让不同机器人共享目标和技能的表示，同时保留各自的执行接口。前两条路线研究动作如何生成，后一条研究动作经验如何迁移。

## 控制频率对动作表示的约束

若机械臂每秒执行 20 次控制，每次输出七个独立标量，逐维编码且每个标量占用一个词元时，一秒动作需要 140 个位置。相邻时刻的运动通常连续，独立编码会反复描述相似的变化。[FAST](papers/2501.09747-fast.md) 先将一段轨迹变换到频域，再编码保留下来的系数。论文 §VI-B 与表 I 报告，在所测 20 Hz 和 50 Hz 任务中，一秒动作的表示长度分别从 140 和 700 个词元降至 28 和 53 个。压缩利用了时间冗余，对接触瞬间的快速变化则需要关注重建误差。

[π₀](papers/2410.24164-pi0.md) 采用连续流匹配，在论文 §IV 的配置中联合生成 50 个时间步的动作，用十步欧拉积分完成采样。此时计算成本主要由每次速度场估计与积分步数决定。两种方案都将多个时刻作为一个动作块来处理，但执行器可以只执行其中一部分便重新观察。较长的连续执行有利于减少等待，较短的执行间隔能够更快响应物体位移。动作表示的价值最终要联系推理时间与重新观测的频率来判断。

## 跨本体迁移与真实环境检验

Open X-Embodiment 将不同机器人产生的记录组织成可共同学习的形式，DROID 则突出同类操作在不同建筑、场景和交互位置中的变化。前一种多样性有助于研究哪些技能可以跨机器人共享，后一种更适合检验策略是否依赖固定的场景线索。即使数据规模相近，模型获得的迁移机会也会随这两个维度变化。

仿真实验可以重复相同初始条件，便于分析动作表示和重规划策略。SIMPLER 研究的是给定任务与本体下仿真排序和实机排序之间的关系。迁移到新场景时，接触动力学、传感器误差和任务分布都可能改变排序。因而，动作块之间的在线重规划、单次任务中的控制程序修正和跨任务的参数学习，应分别在对应时间尺度上评价。

## 1. 视觉语义如何进入动作回路

视觉语言模型可以识别操作对象并解释指令，任务规划器可以将目标分解成技能，世界模型可以预测执行某个动作后的环境变化。VLA 研究的关键接口是从观测和指令到动作信号的映射。本文将以视觉和语言为条件、直接给出机器人动作的策略纳入讨论。动作生成器的设计也可以独立研究，因此下文将没有语言输入要求的 Diffusion Policy 作为相关机制的来源，与完整 VLA 系统区分。

设当前图像为 $o_t$，语言指令为 $g$，本体状态为 $s_t$，策略可以一次产生长度为 $H$ 的动作块 $a_{t:t+H-1}$。这个动作块既可能是末端位姿增量，也可能是关节目标。控制器将预测值还原为相应物理量，再依据执行频率发送给机器人。若相机视角、关节顺序或位置单位改变，即使视觉语义完全相同，动作数值也需要重新解释。

```mermaid
flowchart LR
    O[相机/视觉观测] --> V[视觉-语言表征]
    L[语言指令] --> V
    V --> H[策略主干]
    H --> A[动作头<br/>token / 连续 flow / diffusion]
    A --> C[动作解码与控制器]
    C --> R[机器人 / 环境]
    R --> O2[新观测与任务反馈]
    O2 --> V
```

图中的回路通过新观测重新估计任务状态。一次执行可以在模型参数完全固定的情况下多次改变计划。跨任务训练则利用已结束的执行记录修改参数，两者对应不同时间尺度的反馈。

## 2. 架构谱系：动作表征三条路线

同一条示范轨迹可以作为词元序列学习，也可以作为一组相关的连续控制量学习。关键差异是模型在训练时拟合哪些条件分布，推理时如何维持各动作维度和相邻时刻的一致性。具体实现与超参数见[动作表征专题](topics/action-representation.md)。

### 2.1 路线总览

| 路线 | 动作空间 | 训练目标 | 推理形态 | 代表系统（证据） |
| :-- | :-- | :-- | :-- | :-- |
| **token（离散 / 自回归）** | 离散 token 序列 | 与语言模型同源的 next-token 交叉熵 | 自回归解码，token 数 = 动作维 × 步数（或 FAST 压缩后更少） | RT-2、OpenVLA、π0-FAST |
| **flow matching（连续）** | 连续 action chunk | 向量场 / 速度回归（噪声与目标线性插值） | 少数步（π0 官方默认 10 步）数值积分 | π0、GR00T N1 的 System 1 |
| **diffusion head（连续）** | 连续 action chunk | 去噪目标（DDPM 式） | 多步迭代去噪（可用 DPM-Solver 等加速） | Diffusion Policy、RDT-1B |

### 2.2 动作的离散化与连续生成

[RT-2](papers/2307.15818-rt2.md) 将机器人动作写成词元，与视觉语言任务共同微调。这样可以沿用语言模型的交叉熵目标，较早生成的动作维度也成为后续维度的条件。[OpenVLA](papers/2406.09246-openvla.md) 将各维控制量在归一化区间内离散为 256 档，执行时从预测档位的中心还原控制值。由此产生两个不同的误差来源。正确预测档位时仍有有限分辨率带来的量化误差，预测相邻档和预测远处档位在物理上的代价也相差很大，普通分类损失却主要根据正确类别的概率计算。

FAST 将动作块中各维随时间变化的序列作离散余弦变换，使平滑运动的大部分信息集中在少数低频系数中。系数量化后，常见的连续符号再通过字节对编码合并。与逐时刻分箱相比，压缩后的一个词元可能影响还原轨迹中的多个时间点。因而同样的词元错误率可以产生截然不同的位置偏差。对夹爪闭合和触碰等短时事件，合适的比较还要检查还原后的事件时刻和控制幅度。

连续生成的研究动机之一，是示范中存在多种彼此分离的合理动作。若两条绕行轨迹分别从障碍物两侧通过，对坐标直接做均方误差回归可能预测出一条穿过障碍物的平均路径。[Diffusion Policy](papers/2303.04137-diffusion-policy.md) 在训练时向完整动作序列加入不同强度的噪声，让网络结合视觉条件估计去噪方向。推理从随机状态逐步得到一段相关的动作，重复采样能够保留不同路径的可能性。执行时只采用一部分前缀，再结合新观测重新采样，以限制误差积累。

[π₀](papers/2410.24164-pi0.md) 则通过流匹配学习连续动作块的速度场。为便于说明，取从噪声 $z$ 到示范动作 $a$ 的时间方向，令 $a_u=(1-u)z+ua$。单条插值路径的速度为 $a-z$，模型根据当前混合状态、时间和视觉语言条件预测这一速度。许多训练路径可经过相近区域，网络需要学习条件平均速度。推理沿拟合的速度场积分，从不同噪声起点生成动作。这里的积分步对应计算过程，机器人执行频率对应物理时间，两种步数可以独立变化。

### 2.3 固定版本源码中的动作头实现

> **口径**：下列为**代码事实**（对固定 commit 的源码读数），**不等于论文方法**；与论文表述冲突时以论文为准并另行标注。**研究推断**单独标 `[推断]`。完整表见 [动作表征专题](topics/action-representation.md) §7。

| 事实 | 证据（`仓库@commit:文件:行`） |
| :-- | :-- |
| OpenVLA 动作离散化：目标 -1:1 均匀分箱 + 取 bin 中心反离散化 + q01/q99 反归一化 | `openvla/openvla@c8f03f48af692657d3060c19588038c7220e9af9:prismatic/extern/hf/modeling_prismatic.py:499-500`（`self.bins = np.linspace(-1, 1, config.n_action_bins)`、`self.bin_centers`）、`:506-536`（`predict_action` 解码与反归一化）、`:492`（`class OpenVLAForActionPrediction`） |
| π0 的 flow matching 训练目标为线性插值 + 速度回归 | `Physical-Intelligence/openpi@215abfb217dbac7d5f1273282331b9b1866c0479:src/openpi/models/pi0.py:192-201`（`noise`、`time ~ Beta(1.5,1)`、`x_t = t·noise + (1-t)·actions`、`u_t = noise - actions`） |
| π0 采样为固定步长积分，默认 **10 步** | 同上 `:217-220`（`sample_actions(..., num_steps: int = 10)`）、`:273-284`（`jax.lax.while_loop` 到 `time >= -dt/2`） |
| π0-FAST 用交叉熵自回归预测动作 token（next-token shift） | 同上 `:src/openpi/models/pi0_fast.py:198-212`（`compute_loss` → one-hot targets，input tokens 左移 1） |
| FAST tokenizer 默认从 HF Hub 取 `physical-intelligence/fast`，并跳过 PaliGemma 词表末尾 128 个 special token | 同上 `:src/openpi/models/tokenizer.py:51-62` |
| GR00T N1.7 动作头是 **DiT + flow matching 扩散过程**（torch 侧，非 JAX） | `NVIDIA/Isaac-GR00T@dac54b313160c201c450f97df0fd74ebd379c892:gr00t/model/gr00t_n1d7/gr00t_n1d7.py:38-40`（`class Gr00tN1d7ActionHead` docstring "flow matching diffusion policy"）、`:50-61`（`AlternateVLDiT` / `DiT`）、`:326-360`（`get_action_with_features`：先 `torch.randn` 初始化动作再积分）；`gr00t/model/modules/dit.py:222`（`class DiT`）、`:61-71`（`TimestepEncoder`） |
| RDT-1B 用 DDPM 训练 + DPM-Solver 多步采样 | `thu-ml/RoboticsDiffusionTransformer@cd79363a1387e8f81c7724d070ef7e45fd23150f:models/rdt_runner.py:59-73`（`DDPMScheduler` / `DPMSolverMultistepScheduler` / `num_inference_timesteps`）、`:119-163`（`conditional_sample` 迭代） |
| LeRobot 的 DiffusionPolicy 用 1D UNet + DDPM/DDIM 调度器 | `huggingface/lerobot@297774fca4e3ad0aa34e7425fbf937111637e77b:src/lerobot/policies/diffusion/modeling_diffusion.py:56-63`、`:201-244`（`DiffusionModel`、`self.unet = DiffusionConditionalUnet1d(...)`、`_make_noise_scheduler`） |

**研究推断** `[推断]`：token 路线的推理延迟会受到待预测 token 数影响，因此 **FAST 压缩在论文所测高频自回归 VLA 配方中能减少逐步解码负担**；flow matching 与 diffusion head 在积分/采样步数及策略稳定性上存在取舍，但不同论文的默认步数不是同条件横评。此处是跨论文解释，需连同 [FAST](papers/2501.09747-fast.md)、[π0](papers/2410.24164-pi0.md) 与 [Diffusion Policy](papers/2303.04137-diffusion-policy.md) 的实验协议阅读。

### 2.4 动作分段与重新规划的时间约束

若控制频率为 $f$，每次实际执行 $m$ 步后重新规划，则两次交接的名义间隔是 $m/f$。以 20 Hz 控制、每段执行 8 步为例，动作队列可覆盖 0.4 秒。若新一轮观察与推理耗时 0.15 秒，为避免停顿，异步系统在上一段结束前就要启动下一轮计算。新动作开始执行时，规划所依赖的图像已经有一定时延。若接触恰好发生在这段空窗内，新规划可能沿用接触前的假设。

延长动作段能够减少交接次数，但也扩大了环境发生变化后按旧预测继续运动的区间。因此控制表现既取决于轨迹生成质量，也取决于重新观察的时机。下文比较动作表征时，分别考察训练目标与实际交接条件。

#### 缩短生成时间时保留哪一种动作

动作压缩减少了串行预测的次数，也改变了局部误差的含义。FAST 的一个词元可能涉及多个时刻的运动系数，词嵌入相近的替换仍可能显著改变整段轨迹。[VSpark](../../Infra/SpeculativeDecoding/papers/2611.22666-vspark.md) 将连续运动的相似性用于训练和构造候选。一次树验证拒绝某个动作词元后，模型已经计算了该分支下的后续预测。新一轮可以提高这些后续词元的候选排名，但仍须在修正后的前缀上逐位验证。这样，在固定观测和确定的贪心规则下，提交序列与原目标模型一致。

另一种选择是把草稿与目标都还原到控制器坐标系，允许小幅运动偏差。[TrailBlazer-R §III-D](https://arxiv.org/html/2611.36064v1#S3.SS4)为平移和旋转设置容差，夹爪状态要求一致。局部误差可能在连续执行中积累，尤其在物体接触前后，同样的位姿偏差会引发不同后果。比较这两条路线应同时记录动作生成时间、动作块中实际执行的步数和下一次观测到达时的轨迹误差。[多模态投机综合分析](../../Infra/SpeculativeDecoding/topics/multimodal-speculation.md)将这种控制器空间的判断与执行期间基于新观测的反馈区分开来。

### 2.5 远程推理中的观测质量与时效

将推理移到服务器后，视觉输入和动作输出各有一处压缩选择。FAST 减少动作序列的解码位置，摄像机视频编码则减少上传的数据量。在给定带宽下，提高视觉更新频率意味着每帧可用的位数更少。夹爪接近目标时，即使新画面按时抵达，压缩也可能使细小边缘难以辨认。此时定位误差在采集与编码阶段就已经形成，缩短动作段只能增加策略读到新观测的机会。

[CR-VLA](papers/2612.48262-cr-vla.md)从主相机和腕部相机的压缩图像中估计退化特征。一条路径利用这些特征修正视觉表示，另一条让动作专家独立检索退化线索。前者在训练中依靠干净与受损图像配对来学习表示对齐，后者使动作预测在读到物体语义的同时还能利用观测质量信息。在 CALVIN 的五步任务中，仅用码率与量化参数代替图像条件先验的版本表现下降，说明平均压缩强度不足以概括该设置下的输入差异。

作者的[真机链路实验，表 4](https://arxiv.org/html/2612.48262v1#Sx4.T4)采用相同带宽变化轨迹。与同样接受退化增强的基线相比，CR-VLA 在波动条件下四项任务的成功率均提高，从采集到动作的第 95 百分位时延却略有增加。视觉鲁棒性与响应速度在此发生了可测量的取舍。高速运动场景还需考虑新增时延对应的目标位移，才能判断这一取舍是否有利。

## 3. 代表系统中的结构选择

动作接口的收益还依赖主干预训练、示范来源与控制器。下表将这些条件放在同一视野中，便于区分可在同一系统内比较的改动与跨论文的设计差异。

### 3.1 核心四案

| 系统 | 判据落位 | 动作表征 | 关键结论（带条件） | 分册 |
| :-- | :-- | :-- | :-- | :-- |
| **RT-2**（Google DeepMind，2023-07-28） | 强 VLA（网络规模 VLM 联合微调） | **文本 token**（动作写成离散 bin 序号整数） | 把动作表达为文本 token 与网页数据**联合微调**；约 **6,000 条**评测轨迹；消融显示 **co-fine-tuning 优于纯机器人数据微调**（55B unseen 总平均 63 vs 52），涌现语义能力可定量度量；**闭源** | [分册 2](papers/2307.15818-rt2.md) |
| **OpenVLA**（Stanford 等，2024-06-13 / v3 2024-09-05） | 强 VLA，**开源** | **离散 token（每维 256 bin）** | 7B 开源 VLA，**970k 真机示范**（OpenX）；64×A100×14 天 ≈ **21,500 A100-hours**、27 epochs；开箱即用跨本体 + 参数高效微调（LoRA r=32）+ 量化推理均有对照 | [分册 4](papers/2406.09246-openvla.md) |
| **π0**（Physical Intelligence，2024-10-31 / v4 2026-01-08） | 强 VLA | **flow matching** 连续 action chunk | 预训练 VLM 主干 + **300M action expert**；`H = 50`、**固定 10 步** Euler 积分、时间采样 **shifted Beta(1.5,1) 且 s=0.999**；on-board 推理 **73 ms**（RTX 4090）；20 Hz 本体每 0.8 s 推理（执行 16 步）、50 Hz 本体每 0.5 s（执行 25 步） | [分册 5](papers/2410.24164-pi0.md) |
| **FAST**（Physical Intelligence 等，2025-01-16） | token 路线的**使能技术** | **频率域 + BPE 动作 tokenizer** | 解决逐维逐时刻分箱在高频灵巧数据上失效；token 数降到每臂约 30；DROID 零样本评测 涵盖 16 项任务，每种策略共 44 次试验，另有三所校园的定性展示；训练步数与 GPU 小时收益**逐任务不同** | [分册 6](papers/2501.09747-fast.md) |

### 3.2 数据与评测三案

| 对象 | 交付物 | 关键结论（带条件） | 分册 |
| :-- | :-- | :-- | :-- |
| **Open X-Embodiment**（2023-10-13 / v9 2025-05-14） | 数据集 + RT-X 模型（社区聚合） | **1M+ 轨迹 / 22 本体 / 60 数据集 / 34 实验室 / 527 技能**；训练侧只用 **9 本体**、真机评测 **6 机器人 / 3600 trials**；Table II 消融给出**收益门槛**（5B 有 2 帧历史 44.4% vs 无历史 14.5%；55B 75.8%；**from scratch 0%**）；**跨本体正迁移依赖互联网预训练** | [分册 3](papers/2310.08864-open-x-embodiment.md) |
| **DROID**（2024-03-19 / v2 2025-04-22） | 数据集 + 采集协议 + 权重 | **76k 轨迹 / 350 小时 / 564 场景 / 52 建筑 / 86 任务 / 50 采集员 / 13 机构 / 12 个月**；统一 **Franka Panda + 15 Hz** 硬件栈、复刻 **18 套**；6 任务 4 地点、平均 **+20%**；**CC-BY 4.0 全开源**；**单本体是硬边界** | [分册 7](papers/2403.12945-droid.md) |
| **SIMPLER**（2024-05-09） | 仿真评测环境 + 方法论 | 真机策略放进仿真做**成对评测**；2 本体 / 9 个策略 checkpoint / 约 **∼1500 配对 episodes**；主张**相对排序强相关**，原文自承"仿真永远是不完美代理"；**相关性系数不可外推为绝对成功率** | [分册 8](papers/2405.05941-simpler.md) |

### 3.3 同族、相邻与闭环系统

| 系统 | 一句话定位 | 证据 |
| :-- | :-- | :-- |
| RT-1 (2022) | VLA 前置形态：无网络规模 VLM 初始化的语言条件化机器人 Transformer | `[摘要级]`（arXiv:2212.06817 v2 2022-12-13） |
| Octo (2024) | 开源通用机器人策略（非网络规模 VLM 主干） | `[摘要级]`（arXiv:2405.12213 v2 2024-05-20） |
| π0.5 (2025-04-22) | 异构任务**协同训练**支持开放世界泛化（多机器人 + 高层语义 + 网页数据） | `[摘要级]`（arXiv:2504.16054 v1 2025-04-22 摘要 + 官方博客） |
| π*0.6 / RECAP (2025-11-19 v2) | 从真机 rollouts、回报与纠正中跨 episode 改进 VLA | `[精读原文]`（分册 9；arXiv:2511.14759v2） |
| VLCP (2026-08-17 v1) | 冻结 VLM 在同一仿真 episode 内重写 Python 控制函数；当前无实机证据 | `[精读原文]`（分册 10；arXiv:2608.16978v1） |
| LingBot-VA (2026-03-22 v2) | 自回归视频/动作世界模型；异步 chunk 执行时用真实 observation 接地 | `[精读原文]`（分册 11；arXiv:2601.21998v2） |
| VersualRL (2026-07-19 v3) | 真实移动机器人按视觉 critic 跨 episode 修改任务级 Behavior Tree；不直接输出低层动作 | `[摘要级]`（arXiv:2603.22169v3；仅作边界参照） |
| π0.7 (2026-04-16) | 官方博客称"可引导（steerable）模型 + 涌现能力"的机器人基础模型；当前引用来源未提供对应 arXiv 条目 | `[摘要级]`（官方博客 "A Steerable Model with Emergent Capabilities"）；**待跟踪** |
| RDT-1B (2024-10-10) | 双臂操作的 **diffusion** 基础模型（1B 级，非网络规模 VLM） | `[摘要级]`（arXiv:2410.07864 v2 2024-10-10 + 官方仓库） |
| GR00T N1 (2025-03-18) | 人形双系统基础模型：System 2 VLM + System 1 DiT 动作专家 | `[摘要级]`（arXiv:2503.14734 v2 2025-03-27 + 官方仓库） |
| TinyVLA (2024-09-19) | 快速、数据高效的轻量 VLA | `[摘要级]`（arXiv:2409.12514 v5 2024-09-19） |
| ALOHA Unleashed (2024-10-17) | 双臂灵巧操作的工程配方（数据侧） | `[摘要级]`（arXiv:2410.13126 v1 2024-10-17） |
| Mobile ALOHA (2024-01-04) | 低成本全身遥操作 + 双臂移动操作（数据侧，非 VLA 本体） | `[摘要级]`（arXiv:2401.02117 v1 2024-01-04） |
| LIBERO / RoboCasa | 仿真基准 / 仿真环境（R6，仅作评测环境） | `[摘要级]`（arXiv:2306.03310 v2 2023-06-05 / arXiv:2406.02523 v1 2024-06-04） |
| OpenVLA-OFT (2025-02-27) | VLA 微调的速度—成功率优化 | `[摘要级]`（arXiv:2502.19645 v2 2025-02-27 + 官方页） |
| Gemini Robotics (2025-03-25) | 物理世界多模态 agent 方向的大厂报告 | `[摘要级]`（arXiv:2503.20020 v1 2025-03-25）；**归属待定（R1/R3 边界）** |
| Humanoid-Gym (2024-04-08) | 人形 sim-to-real 的 RL 工程工作（**无语言条件化，R2 排除**） | `[摘要级]`（arXiv:2404.05695 v2 2024-04-08） |

> `[摘要级]` 条目仅用于定位路线；实验主张应回到分册所列原文。VersualRL 说明的是任务级 Behavior Tree 更新，不是低层 VLA 动作策略的成功率。

### 3.4 现有比较的边界

- GR00T N1、RDT-1B 与 π0.5 在结构、动作空间和训练语料上分别代表相邻路线；若要比较，需先限定它们共同回答的问题，不能因为都属于机器人基础模型就合成一组。
- π0.5 / π*0.6 / π0.7 是否为同一系统的迭代，**不得据博客标题推断**；
- 各系统自报成功率、延迟、数据规模的**具体数值**已按分册收入的入表，但**跨系统横比仍不可做**（第 5 章）。

---

## 4. 数据：真机与仿真

跨本体合并首先需要将视觉、语言与动作记录组织成可共同采样的格式。格式统一以后，同一数值可能仍对应不同姿态、控制方向和运动范围。若机器人 A 的动作表示关节角，机器人 B 的动作表示末端增量，共同的语言目标可以支持语义迁移，低层动作却需要保留本体条件或转换到有物理意义的共同坐标。

Open X-Embodiment 研究跨机器人数据能否提供补充技能，DROID 通过统一硬件降低了本体差异，却刻意扩大背景、视角和交互区域的变化。两者分别检验策略是否能跨执行接口、跨场景复用经验。模型容量有限时，扩大数据范围还会改变不同数据源竞争训练更新的方式，分域误差有助于辨别哪些技能实际受益。

### 4.1 真机数据（一线来源）

| 数据集 / 平台 | 规模与要点 | 证据 |
| :-- | :-- | :-- |
| **Open X-Embodiment** | 面向"跨机器人（X-robot）通用策略"的**标准化数据格式 + 数据集 + RT-X 模型**；1M+ 轨迹 / 22 本体 / 60 数据集 / 34 实验室 | `[精读原文]`（[分册 3](papers/2310.08864-open-x-embodiment.md)） |
| **DROID** | in-the-wild 大规模真机操作数据集：76k 轨迹 / 350 小时 / 564 场景 / 52 建筑 / 86 任务；统一 Franka Panda + 15 Hz 硬件栈 | `[精读原文]`（[分册 7](papers/2403.12945-droid.md)） |
| **OpenVLA 训练数据** | 970k 真机示范（OpenX 子集，含 DROID 保守权重，末段移除 DROID） | `[精读原文]`（[分册 4](papers/2406.09246-openvla.md) §3） |
| **π0 预训练混合** | 自有数据 + 开源数据（开源约占 9.1%，含 OXE 子集 / Bridge v2 / DROID） | `[精读原文]`（[分册 5](papers/2410.24164-pi0.md) §3） |
| **FAST 用的 DROID 切片** | 仅取成功 episode 并滤 idle 步（轻量清洗） | `[精读原文]`（[分册 6](papers/2501.09747-fast.md) §3 + Appendix D） |
| BridgeData V2 / RH20T / Mobile ALOHA | 多环境操作数据 / 多样化技能数据 / 低成本遥操作采集 | `[摘要级]`（官方页 / arXiv 摘要） |

> **口径纪律**：不同数据集的"规模"口径不同（轨迹 / episodes / 小时 / 帧数），**跨表比较无效**。已发现一处**未裁决的口径冲突**：DROID 原文报 **350 小时**，而 GR00T N1 论文的数据表把 "DROID (OXE)" 记为 **23.1M 帧 / 428.3 小时**——两者不一致，引用以 DROID 原文为准。详见 [分册 7 待核清单](papers/2403.12945-droid.md) 与 [评测专题 §7](topics/evaluation-and-datasets.md)。

### 4.2 仿真平台（评测 / 合成数据）

| 平台 | 定位 | 证据 |
| :-- | :-- | :-- |
| **MuJoCo / robosuite** | 规则物理引擎（本专题不视为世界模型，见第 7 章 R6） | `[摘要级]`（官方页） |
| **Isaac Sim** | NVIDIA 机器人仿真与合成数据生成平台 | `[摘要级]`（官方页 developer.nvidia.com/isaac/sim） |
| **ManiSkill** | 操作技能仿真 / 基准平台 | `[摘要级]`（官方页 maniskill.ai） |
| **LIBERO** | 面向**终身机器人学习**的操作基准（任务间迁移维度） | `[摘要级]`（arXiv:2306.03310 v2 2023-06-05 + 官方项目页） |
| **RoboCasa** | 日常场景（厨房为主）大规模仿真 | `[摘要级]`（arXiv:2406.02523 v1 2024-06-04 + 官方页 robocasa.ai） |
| **SIMPLER** | 用"控制 + 视觉差异缓解"构建真机对应仿真环境，做 sim-real **成对评测** | `[精读原文]`（[分册 8](papers/2405.05941-simpler.md)） |
| **Humanoid-Gym** | 人形 RL + 零样本 sim2real（无语言条件化） | `[摘要级]`（arXiv:2404.05695 v2 2024-04-08） |

### 4.3 世界模型作为训练环境（与 `WorldModels` 的接口）

- **接口定义**：世界模型在本专题中**不作为 VLA 本体**，而作为三类资源：①**合成训练数据**（生成轨迹 / 观测）；②**可交互练习环境**（策略在学得的环境里做 RL / 规划）；③**评测环境**（在与真机对齐的想象环境中打分）。
- **代表性接口对象**（只说明与策略训练的接口）：
  - V-JEPA 2 官方摘要称其视频模型可支持 **understanding / prediction / planning**。`[摘要级]`（arXiv:2506.09985）
  - Dreamer 4 官方摘要题为 "Training Agents Inside of Scalable World Models"。`[摘要级]`（[arXiv:2509.24527](https://arxiv.org/abs/2509.24527)；本库另见[WorldModels 章 4](../WorldModels/report.md#4-代表系统的实验比较)）
  - Cosmos World Foundation Model Platform 定位为 Physical AI 的**世界基础模型平台**。`[摘要级]`（arXiv:2501.03575）
  - **WorldVLA** 为"自回归动作世界模型"，同时涉及动作与未来帧。`[摘要级]`（arXiv:2506.21539 v1 2025-06-26）
- **归属规则**：上述四条**全部归属 `WorldModels`**，本专题在此只讨论 VLA 如何消费这些模型，**不重复展开其架构与评测**（见第 7 章）。

**比较边界**：已有工作分别研究合成数据、imagined RL 与真实观测接地（见[迁移专题](topics/world-model-to-vla-transfer.md)），但任务、模型角色和真机预算不同，不能据此判断哪条路线总体更优。LingBot-VA 的部署时预测/动作闭环也不等于“用世界模型合成数据训练”的效果。

---

[HWM-0 §2.4、图 2](https://arxiv.org/html/2612.24933v1#S2.SS4) 具体说明了共享动作空间还需要时间对齐。人手和不同机械臂各有原生控制方式，作者在任务空间统一双侧末端的位置、旋转和开合，再将视频与动作特征对齐。视频使用空间与时间的三维旋转位置编码，动作按离散控制步编号。若控制频率为 $r_a$，视频中相距 $t_v$ 秒的两个事件在动作序列中相隔 $r_a t_v$ 步。跨分支注意力用这一换算重新编码视频键的时间，视频内部依旧保留空间位置。可共享的是一次物理交互中末端运动的时空关系。如何从这段运动生成符合具体关节限位与接触约束的指令，仍取决于执行端。

## 5. 仿真排序与真实任务泛化

比较两种动作策略时，实机试验可以直接反映接触、遮挡和控制误差的综合影响，但每次复位后的初始位置、光线和物体状态都可能略有差异。仿真器可以反复恢复同一初始条件，便于隔离模型变动的影响。其适用性取决于模拟误差是同时影响所有策略，还是特别偏向某类策略。

[SIMPLER](papers/2405.05941-simpler.md) 将问题转化为给定机器人和任务下的相对排序。作者通过控制器匹配减小相同动作在两个环境中的运动差异，再通过视觉匹配或多种场景变体聚合处理观测偏差。论文表 I 比较了不同协议下仿真结果与真实结果的对应关系。分册 §9 记录了其中 Drawer 任务在表 I 和图 6 的统计口径差异，本文据此保留协议层面的分析。

若仿真对所有策略的成功率都高估相同幅度，排序仍可维持。若只对依赖特定材质或背景的策略高估，排序就可能改变。π₀.₅ 关注进入新环境后的实际泛化，LIBERO 关注任务间的迁移。前者需要观察未见场景中的成功与失败，后者还需检查学习新任务后原有能力的保留。这些证据共同说明，一项仿真协议可以适合筛选部分候选，而最终选择仍需在目标本体和场景上检验。[数据与评测专题](topics/evaluation-and-datasets.md)进一步列出了各项协议。

## 6. 应用域

| 应用域 | 判据落位要点 | 当前证据 |
| :-- | :-- | :-- |
| **固定工位机械臂 / 抓取装配** | 语言条件化 + 高精度动作；数据以真机示范为主 | `[精读原文]`（分册 2/4 的评测形态）；`[摘要级]`（RT-1） |
| **双臂 / 灵巧操作** | 动作频率高、维数高，**token 路线压力最大**（FAST 的直接动机） | `[精读原文]`（分册 6 §1；分册 5 的 50 Hz 任务） |
| **移动操作 / 家务开放世界** | 需要跨场景泛化与长时程任务分解，依赖异构数据协同训练 | `[精读原文]`（分册 7 的家庭评测；分册 5 的多阶段任务）；`[摘要级]`（π0.5） |
| **人形机器人** | 全身动作，双系统分工（慢思考 + 快动作） | `[摘要级]`（GR00T N1 摘要 + 官方仓库） |
| **自动驾驶** | 语言指令条件化弱、评测在仿真世界模型中闭环 | `[摘要级]`（本专题**不展开**：GAIA-1/2、Vista 属 `WorldModels` 章 6） |
| **实验室 / 办公室自动化** | 场景可控、任务可枚举；DROID 与 SIMPLER 的评测场景 | `[精读原文]`（分册 7/8） |

**范围边界**：本节只给出有代表性的任务类别；自动驾驶是否归入 VLA 应按具体模型的输入和输出判断，不能由应用领域名称决定。

---

## 7. 与 WorldModels / VLM / Agent 的边界与交叉引用

模型可同时包含动作生成、环境预测和高层规划模块。分析时应追踪每个模块的输出最终由谁消费。若预测视频被用于筛除不可行动作，评价对象包括预测器的选择能力。若视频只在训练时作为辅助目标，则还要考察其对策略表示的影响。

### 7.1 边界表（可判定）

| 领域 | 交付物 | 判据要点 | 归属 |
| :-- | :-- | :-- | :-- |
| **本专题 EmbodiedVLA** | **动作信号 / 可部署策略** | 视觉 + 语言条件化 + 动作输出（R1–R3） | 本报告 |
| **WorldModels** | **状态演化 / 可交互环境** | action 条件化 + 系统可调用 + 动力学自数据学得 | `WorldModel/WorldModels/report.md` 章 1 |
| **VLM** | **文本 / 具身问答 / 空间指代** | 无动作输出 | `LLM/VLM/report.md` |
| **Agent** | **外层决策循环 / 工具调用** | 编排与记忆，动作由下层策略执行 | `Agents/AgentSystems/report.md` |
| **规则模拟器 / 数据集 / 基准** | 环境或数据（硬编码动力学 / 采集数据 / 评测协议） | 不满足 WorldModels 的 (c) 也不满足本专题的 (c)（R6） | 本专题仅作评测环境 / 数据引用 |

### 7.2 环境预测与动作选择的接口

| 交叉对象 | 在本专题的处理 | 在 WorldModels 条目的处理 |
| :-- | :-- | :-- |
| **π0 类策略本体（action head）** | 本专题第 2、3 章展开 | 该条目章 1.3 已判定："**Embodied**，不因「用了世界模型」改判"——**互引确认，不重复展开** |
| **WorldVLA** | 只登记动作分支（本报告参考文献 6） | 该条目负责 world 分支 |
| **V-JEPA 2 / V-JEPA 2-AC** | 本专题第 4.3 节只登记"作为训练/规划环境"的接口 | 该条目负责模型与规划机制 |
| **Dreamer 4** | 接口②③的案例 | 该条目负责模型与评测 |
| **Cosmos WFM** | 接口①的工业化形态 | 该条目负责平台与机制 |
| **Genie / GameNGen 等交互式世界模型** | **不在本专题出现**（无动作策略交付物） | 该条目展开 |
| **仿真平台（Isaac Sim / ManiSkill / RoboCasa / LIBERO / SIMPLER）** | 本专题第 4.2、5 章按"评测环境"引用；**SIMPLER 有独立精读分册** | 该条目已将规则模拟器排除出 WorldModels，仅作评测环境/数据来源——**口径一致** |
| **自动驾驶世界模型（GAIA-1/2、Vista）** | 本专题仅在第 6 章登记"不展开" | 该条目展开 |

> **互引落点（精确到章）**：本报告章 1.3 / 4.3 / 7.1 ↔ `WorldModels` 章 1.3 / 1.2 / 7。两侧口径若冲突，**以"交付物判定"为准**。

### 7.3 与 VLM / Agent 的交叉

- **VLM → VLA**：VLA 的"视觉-语言塔"直接复用 VLM（RT-2 联合微调、OpenVLA 开源主干、π0 建于预训练 VLM 之上）——VLM 条目的架构与时序能力是其上游，本专题只处理**动作头与训练目标**的差异。`[精读原文]`（分册 2/4/5）
- **VLA vs Agent**：VLA 是**策略**（观测→动作），Agent 是**外层循环**（规划、工具、记忆）。含高层语义子任务预测的 π0.5 处于两者交叠，需定判定细则。`[摘要级]`（π0.5 摘要含 "semantic subtask prediction"）
- **具身问答 / 指代**（如 Magma 一类多模态 agent 基础模型）按 R1 判为**不入 VLA**。`[摘要级]`（arXiv:2502.13130 v1 2025-02-18）

---

## 8. 从离线模仿到执行反馈

离线模仿的训练轨迹来自示范者能够到达的状态。部署时，一次微小偏差就可能让夹爪进入示范中罕见的姿态。此后即使重新观测，策略也未必掌握从这一姿态恢复的动作。解决这一分布偏移可以从三个时间尺度入手。

[LingBot-VA](papers/2601.21998-lingbot-va.md) 在动作段之间使用最新真实观测校正异步预测，使下一段动作重新依赖实际环境。它改善的是当前任务中的状态估计。[VLCP](papers/2608.16978-vlcp.md) 则以执行轨迹为依据修改控制程序。当失败源于反复使用同一个不合适的控制逻辑时，修改程序能够改变同一回合中后续动作的生成规则。

[RECAP](papers/2511.14759-pi-star-0.6-recap.md) 将反馈延伸到跨回合学习。真实执行中的成功、失败与遥操作纠正共同用于估计进展，策略依据优势标记学习不同质量的动作。失败记录可以提供示范轨迹中较少出现的状态，纠正动作则补充从中恢复的路径。由此获得的能力是否能够迁移，需要观察取消在线纠正以后，更新后的策略能否在独立重置的环境中处理相似偏差。

另一类研究在任务层面利用反馈。[VersualRL](https://arxiv.org/html/2603.22169v3) 修改行为树中组织技能的方式。若同一低层动作策略仅因调用顺序改善而提高成功率，收益应归入任务规划。上述比较也说明，评价闭环改进需要注明发生变化的是状态估计、控制程序、策略参数还是高层计划。

### 8.1 预测、验证与动作生效的先后次序

[SparseSpec](papers/2612.32213-sparsespec.md) 在夹爪将要开合的位置替换过时的推理字段，发现移动指令与理由会彼此补偿。压缩模型因此保留当前移动及必要的空间前提，再从近期历史提议重复文字，依据新图像逐词验证。消融能解释哪些信息对动作有用，同一策略换解码器的对照才能估计复用带来的加速。在 LIBERO-90 中，解码方式变化前后的总体成功率接近，部分相同初态却产生了不同结果。

[AsyncRUA](papers/2612.35234-asyncrua.md) 把下一步计算提前到当前运动期间。控制器可以先按预测开始运动，待新观测下完整字段产生后再决定制动和切换。验证完成得越迟，可纠正的剩余位移就越少。[RA-RT §3.1](https://arxiv.org/html/2611.40946v1#S3.SS1) 则将已知参数的技能预先排队，在本地核对前驱结果后启动。两种调度都能减少模型等待，实际承担的风险分别来自预执行偏差与技能启动条件能否充分描述状态。进一步的比较见[闭环执行与失效边界](topics/deployment-boundaries.md)。

这三类方法对“预测错误”的处理时机不同。上一步的文本草稿被拒绝时，可以丢弃尚未采用的词元。已经移动的末端只能从当前位置重新规划，已经被碰动的物体还可能改变后续任务。比较系统时，需要区分生成候选所需的时间、实际运动开始的时刻，以及从下一帧观测到纠正动作生效的时延。[CR-VLA](papers/2612.48262-cr-vla.md) 又把问题向前推进到观测采集和传输。即使验证指令时模型使用了最新收到的画面，也要考虑画面在传输中已经过了多久，以及关键接触是否在压缩过程中消失。

## 9. 动作接口、训练条件与评测证据对照

> **本表不是排行榜**：每列数值都来自各自的条件（本体 / 频率 / 任务数 / trial 数 / 协议），**列之间不可比**。用途是"一张表看清各系统的口径差异"。

| 维度 | RT-2 | OpenVLA | π0 | FAST | Diffusion Policy | OXE（数据） | DROID（数据） | SIMPLER（评测） |
| :-- | :-- | :-- | :-- | :-- | :-- | :-- | :-- | :-- |
| 类型 | 强 VLA（闭源） | 强 VLA（开源） | 强 VLA | 动作 tokenizer | 动作头（非 VLA） | 数据集 + RT-X | 数据集 + 协议 | 评测方法论 |
| 动作表征 | 文本 token | 256-bin 离散 token | **flow matching** | 频率域 + BPE tokenizer | **diffusion head** | 256 bins × 8 维 | —（语言标注 + 动作） | — |
| 主干 | PaLI-X 5B/55B、PaLM-E 12B | Prismatic-7B（Llama 2） | PaliGemma 3B + 300M expert | —（插到自回归 VLA 上） | 1D UNet / ViT | RT-1-X 35M / RT-2-X 55B | — | — |
| 数据规模（口径） | RT-1 协议 + 网页数据 | **970k 示范** | 自有 + 开源 9.1% | 与 π0 同混合 | 仿真 + 真机任务集 | **1M+ 轨迹 / 22 本体** | **76k / 350 h / 564 场景** | 训练集 ≥80k demos |
| 评测本体 | Google Robot 等 | Google Robot / WidowX / Franka ×2 | 7 类配置（含移动） | 7 套件（6 真机 + 1 仿真） | 仿真 15 任务 + 真机 7 任务 | 6 机器人 / 3600 trials | 6 任务 / 4 地点 | 2 本体 / 9 checkpoint |
| 开源 | ✗ | ✓（权重+代码+数据） | ✓（代码/权重） | ✓ | ✓ | ✓（数据+工具+checkpoint） | ✓（数据+权重+指南） | ✓（环境） |
| license | arXiv 默认 | CC BY 4.0 | arXiv 默认 | CC BY 4.0 | arXiv 默认 | CC BY 4.0 | **CC BY 4.0** | CC BY 4.0 |
| 主要失效边界 | 闭源不可复现；无新物理技能；1–3 Hz | DROID 域学不会；离散化误差 | 步数—成功率曲线未给 | 压缩率逐数据集不同 | 多步采样延迟 | 小容量 + 大数据域欠拟合 | **单本体**；成功轨迹过滤 | 只支撑排序，不支撑绝对值 |

> 逐条数字与条件见对应分册；本表**刻意不填跨系统可比的"统一分数"**——因为没有共基准。

---

## 10. 失效边界综述（按类归纳）

> **机制级展开见 [`topics/deployment-boundaries.md`](topics/deployment-boundaries.md)**。此处给出结论级的六类。

1. **数据分布缺口**：目标场景 / 本体 / 任务不在训练分布内 → 语义理解对、动作不对。OXE 的分域结论与 DROID 的单本体边界都属此类。
2. **仿真—真机错位**：用仿真分数替代真机结论。SIMPLER 自承"不完美代理"；π0.5 反证绝对泛化仍有落差。
3. **延迟 / 频率不匹配**：控制频率高于推理吞吐 → 策略"看到的是过去"。π0 的推理间隔按频率分档（0.8 s/16 步 vs 0.5 s/25 步）正是这一约束的显式体现。
4. **动作离散化误差**：高频灵巧 + 逐维分箱 → 抖动与不连贯。FAST 的核心动机；OpenVLA 训练中 DROID 域 action token accuracy 持续偏低的案例是**可观测证据**。
5. **表征 / 容量瓶颈**：异构度超过容量 → 某数据域"学不会"（可观测为分域 accuracy 不收敛）。OXE 的 35M 欠拟合与 OpenVLA 移除 DROID 都属此类。
6. **评测 / 安全缺位**：现有工作分别提出局部恢复、越界处理或人在环路方案，但尚未形成可跨任务通用的协议（见[闭环控制专题](topics/closed-loop-control.md)）；这限制跨系统结论的可比性。

**跨类共同点**：没有一篇给出可跨任务通用的失败恢复 / 人工接管协议。闭环控制新文献已有各自方案，但分别落在 episode 内代码修订、跨 episode 参数学习、世界模型 chunk 接地与任务级 BT 更新；细节见[闭环控制专题](topics/closed-loop-control.md)。第 3 类（延迟）与第 4 类（离散化）在**高频 + 高动作维**场景会同时命中。

---

## 11. 综合判断与开放问题

离散化和连续生成是对动作分布的两类近似。前者借助有限词表重用语言建模能力，后者保留连续轨迹并承担多次前向计算。FAST 对时间冗余的利用与流匹配对积分成本的处理说明，实际差距还受动作块长度、执行节奏和控制器影响。目前最有辨别力的比较，是在同一视觉语言主干、相同示范数据和相同控制频率下改变动作表示，再分别测量轨迹重建误差、执行时延和任务成功率。

跨本体训练和世界模型提供了增加经验的两种来源。异构真机示范需要解决接口和任务分布差异，合成经验则面临动力学偏差。若同一预测器既生成训练轨迹又参与测试，策略有机会适应其特定误差。区分真实迁移和模型内适应，需要固定真实交互预算，并在没有参与训练的场景中观察扰动后的恢复能力。相关证据见[世界模型迁移](topics/world-model-to-vla-transfer.md)与[闭环控制](topics/closed-loop-control.md)。

现有材料还保留几处版本限制。DROID 原论文和 GR00T N1 所列时长可能使用不同数据切片。GR00T N1 后续实现所展示的动作头只能直接说明对应版本。π₀.₇ 与 π*₀.₆ 的训练关系同样需要可对照的技术材料。具体版本与来源见下方导航。

## 深度阅读导航

### 论文精读

| # | 分册 | 一句话定位 | 动作表征路线 |
| --: | :-- | :-- | :-- |
| 1 | [Diffusion Policy（2303.04137）](papers/2303.04137-diffusion-policy.md) | diffusion head 路线的定义性工作：把策略建模为条件去噪扩散过程 | **diffusion head** |
| 2 | [RT-2（2307.15818）](papers/2307.15818-rt2.md) | 把动作写成文本 token 与网络规模 VLM 联合微调——VLA 范式确立点 | **token** |
| 3 | [Open X-Embodiment（2310.08864）](papers/2310.08864-open-x-embodiment.md) | 跨 22 本体的数据格式标准化 + 跨机器人正迁移证据 | —（数据） |
| 4 | [OpenVLA（2406.09246）](papers/2406.09246-openvla.md) | 7B 开源主干 + 每维 256-bin 离散 token，token 路线的可复现基线 | **token** |
| 5 | [π0（2410.24164）](papers/2410.24164-pi0.md) | 预训练 VLM + action expert，flow matching 出高频灵巧动作 chunk | **flow matching** |
| 6 | [FAST（2501.09747）](papers/2501.09747-fast.md) | 频率域动作 tokenizer，回答"token 路线能否用于高频灵巧任务" | **token（压缩）** |
| 7 | [DROID（2403.12945）](papers/2403.12945-droid.md) | 统一硬件栈 + 分布式采集的大规模 in-the-wild 真机数据集 | —（数据） |
| 8 | [SIMPLER（2405.05941）](papers/2405.05941-simpler.md) | 用仿真评测真机策略，主张"相对排序强相关" | —（评测） |
| 9 | [π*0.6 / RECAP（2511.14759）](papers/2511.14759-pi-star-0.6-recap.md) | 从真机 rollouts、回报与人工纠正中跨 episode 改进 VLA | **advantage-conditioned policy** |
| 10 | [VLCP（2608.16978）](papers/2608.16978-vlcp.md) | 同一 episode 按观测改写失败的代码策略；证据目前限仿真 | **代码控制器重规划** |
| 11 | [LingBot-VA（2601.21998）](papers/2601.21998-lingbot-va.md) | 预测视觉未来并输出动作，以异步执行和真实观测回灌滚动 | **world-model rollout** |
| 12 | [SimVLA（2610.11248）](papers/2610.11248-simvla.md) | SimAction / SimVQA / SimDeploy 三种仿真监督，部署到移动操作真机 | **flow matching + tokenized action** |
| 13 | [Grounded-Dreamer（2610.13164）](papers/2610.13164-grounded-dreamer.md) | 从真实初始图像重建场景，视频模型合成后用物理仿真 replay 筛轨迹 | **video WM + IDM** |
| 14 | [VLAW（2602.12063）](papers/2602.12063-vlaw.md) | 真机 rollouts 校准世界模型，生成成功轨迹与真实成功样本混合微调 | **flow matching policy** |
| 15 | [World-VLA-Loop（2602.06508）](papers/2602.06508-world-vla-loop.md) | 近成功数据 + 内生奖励，在学得的模拟器里做 VLA 强化学习并共同迭代 | **world-model RL** |
| 16 | [WoVR（2602.13977）](papers/2602.13977-wovr.md) | KIR 缩短想象误差深度，PACE 跟踪策略引起的模型分布漂移 | **world-model RL** |
| 17 | [CR-VLA（2612.48262）](papers/2612.48262-cr-vla.md) | 双视角视频压缩误差如何改变视觉特征和动作，比较仿真与实际链路限速 | 远程闭环控制 |
| 18 | [SparseSpec（2612.32213）](papers/2612.32213-sparsespec.md) | 在夹爪开合前后干预推理字段，检验压缩文本、复用草稿与控制可编辑性 | 具身推理与动作词元 |
| 19 | [AsyncRUA（2612.35234）](papers/2612.35234-asyncrua.md) | 当前动作执行时预估下一条末端指令，借新观测逐字段修正并平滑衔接运动 | 末端位姿与异步控制 |

### 横切专题（`topics/`，5 篇）

| 专题 | 回答什么 | 何时读 |
| :-- | :-- | :-- |
| [评测与数据集](topics/evaluation-and-datasets.md) | 真机 vs 仿真能力边界、评测协议与指标、数据规模来源与许可、跨系统可比性 | **引用任何成功率之前必读** |
| [动作表征三路线](topics/action-representation.md) | token / flow matching / diffusion head 的训练目标、超参、推理代价与边界 | 要判断某系统属哪条路线时 |
| [失效边界与部署条件](topics/deployment-boundaries.md) | 六类可命名的失效机制 + 上线前自检清单 | 讨论"能不能部署"时 |
| [机器人闭环控制与 VLA](topics/closed-loop-control.md) | chunk feedback、episode 内恢复、跨 episode 学习、世界模型 rollout 的机制与证据边界 | 讨论"闭环到底闭在哪里"时 |
| [世界模型到 VLA 迁移](topics/world-model-to-vla-transfer.md) | 合成示范、想象 RL 与物理校验各自怎样带来真机增益，以及真机数据预算 | 要判断"模型预测是否真的改善机器人动作"时 |

### 选文与来源（`sources/`）

| 文件 | 内容 |
| :-- | :-- |
| [MANIFEST.md](sources/MANIFEST.md) | 论文版本和官方来源 |

---

[局部规划与异步控制](../EmbodiedPlanning/topics/when-to-replan.md)进一步比较两种时延。ACA 调整动作执行长度与下一轮观测时刻，S²Ctrl 则在执行时重新评估早先产生的语义建议。前者减少动作交接处的等待，后者降低过期建议干扰当前动作的风险。

## 参考文献

> 体例：编号 + 标题 + 一手来源链接 + **单一主等级**（括号内为来源类型）+ 归属章节。
> 引用等级只说明本报告实际阅读到的来源深度；分册链接给出论文实验与版本细节。

**判据与定义（章 1）**

1. RT-2: Vision-Language-Action Models Transfer Web Knowledge to Robotic Control — [arXiv:2307.15818](https://arxiv.org/abs/2307.15818) — **`[精读原文]`**（[分册](papers/2307.15818-rt2.md)，v1 2023-07-28） — 章 1/2/3
2. RT-1: Robotics Transformer for Real-World Control at Scale — [arXiv:2212.06817](https://arxiv.org/abs/2212.06817)（v2 2022-12-13） — `[摘要级]`（arXiv 摘要 + 官方项目页 https://robotics-transformer1.github.io/） — 章 1/3
3. CLIPort: What and Where Pathways for Robotic Manipulation — [arXiv:2109.12098](https://arxiv.org/abs/2109.12098)（官方项目页 [cliport.github.io](https://cliport.github.io/)） — `[摘要级]`（arXiv 摘要 + 官方项目页） — 章 1.3
4. Diffusion Policy: Visuomotor Policy Learning via Action Diffusion — [arXiv:2303.04137](https://arxiv.org/abs/2303.04137) — **`[精读原文]`**（[分册](papers/2303.04137-diffusion-policy.md)，v5 2024-03-14） — 章 1.3/2/3
5. OpenVLA: An Open-Source Vision-Language-Action Model — [arXiv:2406.09246](https://arxiv.org/abs/2406.09246) — **`[精读原文]`**（[分册](papers/2406.09246-openvla.md)，v3 2024-09-05） — 章 1.3/2/3
6. WorldVLA: Towards Autoregressive Action World Model — [arXiv:2506.21539](https://arxiv.org/abs/2506.21539)（v1 2025-06-26） — `[摘要级]`（arXiv 摘要） — 章 1.3/4.3/7
7. Magma: A Foundation Model for Multimodal AI Agents — [arXiv:2502.13130](https://arxiv.org/abs/2502.13130)（v1 2025-02-18） — `[摘要级]`（arXiv 摘要） — 章 7.3
8. RT-H: Action Hierarchies Using Language — [arXiv:2403.01823](https://arxiv.org/abs/2403.01823)（v2 2024-03-04） — `[摘要级]`（arXiv 摘要） — 章 7.3（待精读）

**动作表征与训练目标（章 2）**

9. π0: A Vision-Language-Action Flow Model for General Robot Control — [arXiv:2410.24164](https://arxiv.org/abs/2410.24164) — **`[精读原文]`**（[分册](papers/2410.24164-pi0.md)，v4 2026-01-08） — 章 2/3
10. FAST: Efficient Action Tokenization for Vision-Language-Action Models — [arXiv:2501.09747](https://arxiv.org/abs/2501.09747) — **`[精读原文]`**（[分册](papers/2501.09747-fast.md)，v1 2025-01-16） — 章 2/3/6
11. RDT-1B: a Diffusion Foundation Model for Bimanual Manipulation — [arXiv:2410.07864](https://arxiv.org/abs/2410.07864)（v2 2024-10-10） — `[摘要级]`（arXiv 摘要 + 官方仓库） — 章 2/3
12. openpi 官方仓库（Physical Intelligence） — [https://github.com/Physical-Intelligence/openpi](https://github.com/Physical-Intelligence/openpi)（固定 commit `215abfb2…`） — **`[精读原文]`**（代码事实，见章 2.3） — 章 2.3
13. openvla 官方仓库 — [https://github.com/openvla/openvla](https://github.com/openvla/openvla)（固定 commit `c8f03f48…`） — **`[精读原文]`**（代码事实） — 章 2.3
14. Isaac-GR00T 官方仓库（NVIDIA） — [https://github.com/NVIDIA/Isaac-GR00T](https://github.com/NVIDIA/Isaac-GR00T)（固定 commit `dac54b31…`） — **`[精读原文]`**（代码事实） — 章 2.3/3
15. LeRobot 官方仓库（Hugging Face） — [https://github.com/huggingface/lerobot](https://github.com/huggingface/lerobot)（固定 commit `297774fc…`） — **`[精读原文]`**（代码事实） — 章 2.3
16. RoboticsDiffusionTransformer 官方仓库（RDT-1B） — [https://github.com/thu-ml/RoboticsDiffusionTransformer](https://github.com/thu-ml/RoboticsDiffusionTransformer)（固定 commit `cd79363a…`） — **`[精读原文]`**（代码事实） — 章 2.3
17. PaliGemma: A versatile 3B VLM for transfer — [arXiv:2407.07726](https://arxiv.org/abs/2407.07726)（v2 2024-07-10） — `[摘要级]`（arXiv 摘要） — 章 2.3（π0 主干）
18. Fine-Tuning Vision-Language-Action Models: Optimizing Speed and Success（OpenVLA-OFT） — [arXiv:2502.19645](https://arxiv.org/abs/2502.19645)（v2 2025-02-27） — `[摘要级]`（arXiv 摘要 + 官方页 https://openvla-oft.github.io/） — 章 2/5（待精读）

**代表系统（章 3）**

19. GR00T N1: An Open Foundation Model for Generalist Humanoid Robots — [arXiv:2503.14734](https://arxiv.org/abs/2503.14734)（v2 2025-03-27） — `[摘要级]`（arXiv 摘要 + 官方仓库） — 章 3.3
20. π0.5: a Vision-Language-Action Model with Open-World Generalization — [arXiv:2504.16054](https://arxiv.org/abs/2504.16054)（v1 2025-04-22） — `[摘要级]`（arXiv 摘要 + 官方博客） — 章 3.3/5
21. π*0.6: a VLA That Learns From Experience（RECAP） — [arXiv:2511.14759](https://arxiv.org/abs/2511.14759) — **`[精读原文]`**（[分册](papers/2511.14759-pi-star-0.6-recap.md)，v2 2025-11-19） — 章 3.3/8/闭环专题
22. A Steerable Model with Emergent Capabilities（π0.7 官方博客，2026-04-16） — [https://www.physicalintelligence.company/blog/pi07](https://www.physicalintelligence.company/blog/pi07) — `[摘要级]`（官方博客） — 章 3.3（**待跟踪：未找到对应 arXiv 条目**）
23. Octo: An Open-Source Generalist Robot Policy — [arXiv:2405.12213](https://arxiv.org/abs/2405.12213)（v2 2024-05-20） — `[摘要级]`（arXiv 摘要） — 章 3.3
24. TinyVLA: Towards Fast, Data-Efficient Vision-Language-Action Models for Robotic Manipulation — [arXiv:2409.12514](https://arxiv.org/abs/2409.12514)（v5 2024-09-19） — `[摘要级]`（arXiv 摘要） — 章 3.3
25. ALOHA Unleashed: A Simple Recipe for Robot Dexterity — [arXiv:2410.13126](https://arxiv.org/abs/2410.13126)（v1 2024-10-17） — `[摘要级]`（arXiv 摘要） — 章 3.3（待精读）
26. Gemini Robotics: Bringing AI into the Physical World — [arXiv:2503.20020](https://arxiv.org/abs/2503.20020)（v1 2025-03-25） — `[摘要级]`（arXiv 摘要） — 章 3.3（归属待定）
27. OpenVLA 官方项目页 — [https://openvla.github.io/](https://openvla.github.io/) — `[摘要级]`（官方项目页） — 章 3
28. RT-2 官方项目页 — [https://robotics-transformer2.github.io/](https://robotics-transformer2.github.io/) — `[摘要级]`（官方项目页） — 章 3

**数据（章 4）**
29. Open X-Embodiment: Robotic Learning Datasets and RT-X Models — [arXiv:2310.08864](https://arxiv.org/abs/2310.08864) — **`[精读原文]`**（[分册](papers/2310.08864-open-x-embodiment.md)，v9 2025-05-14） — 章 4.1
30. DROID: A Large-Scale In-The-Wild Robot Manipulation Dataset — [arXiv:2403.12945](https://arxiv.org/abs/2403.12945) — **`[精读原文]`**（[分册](papers/2403.12945-droid.md)，v2 2025-04-22） — 章 4.1
31. Open X-Embodiment 官方项目页 — [https://robotics-transformer-x.github.io/](https://robotics-transformer-x.github.io/) — `[摘要级]`（官方项目页） — 章 4.1
32. DROID 官方项目页 — [https://droid-dataset.github.io/](https://droid-dataset.github.io/) — `[摘要级]`（官方项目页） — 章 4.1
33. BridgeData V2 官方项目页 — [https://rail-berkeley.github.io/bridgedata/](https://rail-berkeley.github.io/bridgedata/) — `[摘要级]`（官方项目页） — 章 4.1
34. RH20T 官方项目页 — [https://rh20t.github.io/](https://rh20t.github.io/) — `[摘要级]`（官方项目页） — 章 4.1
35. Mobile ALOHA: Learning Bimanual Mobile Manipulation with Low-Cost Whole-Body Teleoperation — [arXiv:2401.02117](https://arxiv.org/abs/2401.02117)（v1 2024-01-04） — `[摘要级]`（arXiv 摘要） — 章 3.3/4.1
36. RoboCasa: Large-Scale Simulation of Everyday Tasks for Generalist Robots — [arXiv:2406.02523](https://arxiv.org/abs/2406.02523)（v1 2024-06-04） — `[摘要级]`（arXiv 摘要） — 章 4.2
37. LIBERO: Benchmarking Knowledge Transfer for Lifelong Robot Learning — [arXiv:2306.03310](https://arxiv.org/abs/2306.03310)（v2 2023-06-05） — `[摘要级]`（arXiv 摘要） — 章 4.2/5
38. Isaac Sim 官方页（NVIDIA） — [https://developer.nvidia.com/isaac/sim](https://developer.nvidia.com/isaac/sim) — `[摘要级]`（官方页面） — 章 4.2
39. ManiSkill 官方页 — [https://maniskill.ai/](https://maniskill.ai/) — `[摘要级]`（官方页面） — 章 4.2
40. LIBERO 官方项目页 — [https://libero-project.github.io/main.html](https://libero-project.github.io/main.html) — `[摘要级]`（官方项目页） — 章 4.2
41. RoboCasa 官方项目页 — [https://robocasa.ai/](https://robocasa.ai/) — `[摘要级]`（官方项目页） — 章 4.2
42. robosuite 官方页 — [https://robosuite.ai/](https://robosuite.ai/) — `[摘要级]`（官方页面） — 章 4.2
43. Humanoid-Gym: Reinforcement Learning for Humanoid Robot with Zero-Shot Sim2Real Transfer — [arXiv:2404.05695](https://arxiv.org/abs/2404.05695)（v2 2024-04-08） — `[摘要级]`（arXiv 摘要；按 R2 排除出 VLA 本体） — 章 4.2

**评测（章 5）**

44. Evaluating Real-World Robot Manipulation Policies in Simulation（SIMPLER） — [arXiv:2405.05941](https://arxiv.org/abs/2405.05941) — **`[精读原文]`**（[分册](papers/2405.05941-simpler.md)，v1 2024-05-09） — 章 5
45. SIMPLER 官方项目页 — [https://simpler-env.github.io/](https://simpler-env.github.io/) — `[摘要级]`（官方项目页） — 章 5

**世界模型作为训练环境 / 交叉引用（章 4.3、7）**

46. V-JEPA 2: Self-Supervised Video Models Enable Understanding, Prediction and Planning — [arXiv:2506.09985](https://arxiv.org/abs/2506.09985) — `[摘要级]`（arXiv 摘要） — 章 4.3/7
47. Training Agents Inside of Scalable World Models（Dreamer 4） — [arXiv:2509.24527](https://arxiv.org/abs/2509.24527) — `[摘要级]`（arXiv 摘要） — 章 4.3/7
48. Cosmos World Foundation Model Platform for Physical AI — [arXiv:2501.03575](https://arxiv.org/abs/2501.03575) — `[摘要级]`（arXiv 摘要） — 章 4.3/7

**综述与背景（章 1、8；`[受限核验]`）**

49. Vision-Language-Action (VLA) Models: Concepts, Progress, Applications and Challenges — [arXiv:2505.04769](https://arxiv.org/abs/2505.04769)（v2 2025-05-07） — `[受限核验]`（arXiv 条目已核验题名/版本/日期，**正文未读**；综述类，**不作为事实来源**） — 章 1/8
50. What Matters in Building Vision-Language-Action Models for Generalist Robots — [arXiv:2412.14058](https://arxiv.org/abs/2412.14058)（v4 2024-12-18） — `[受限核验]`（arXiv 条目已核验，**正文未读**；其结论属对他人系统的二次比较，**不作事实来源**） — 章 2/8
51. VLCP: Vision Language Control Policy Closed-Loop Code Replanning for Robot Manipulation — [arXiv:2608.16978](https://arxiv.org/abs/2608.16978) — **`[精读原文]`**（[分册](papers/2608.16978-vlcp.md)，v1 2026-08-17） — 章 3.3/闭环专题
52. Causal World Modeling for Robot Control（LingBot-VA） — [arXiv:2601.21998](https://arxiv.org/abs/2601.21998) — **`[精读原文]`**（[分册](papers/2601.21998-lingbot-va.md)，v2 2026-03-22） — 章 3.3/4/闭环专题
53. VersualRL: Closed-Loop Verbal Reinforcement Learning with Visual Execution Feedback for Task-Level Robot Planning — [arXiv:2603.22169](https://arxiv.org/abs/2603.22169) — `[摘要级]`（v3 2026-07-19；只作任务级策略更新的边界参照） — 闭环专题
54. SimVLA: Zero-Shot Sim-to-Real VLA Learning for Mobile Manipulation — [arXiv:2610.11248](https://arxiv.org/abs/2610.11248) — **`[精读原文]`**（[分册](papers/2610.11248-simvla.md)，v1 2026-10-08） — 世界模型迁移专题
55. Grounded-Dreamer: Robot Learning from World Model Synthetic Data with Physical Grounding — [arXiv:2610.13164](https://arxiv.org/abs/2610.13164) — **`[精读原文]`**（[分册](papers/2610.13164-grounded-dreamer.md)，v1 2026-10-09） — 世界模型迁移专题
56. VLAW: Iterative Co-Improvement of Vision-Language-Action Policy and World Model — [arXiv:2602.12063](https://arxiv.org/abs/2602.12063) — **`[精读原文]`**（[分册](papers/2602.12063-vlaw.md)，v2 2026-02-15） — 世界模型迁移专题
57. World-VLA-Loop: Closed-Loop Learning of Video World Model and VLA Policy — [arXiv:2602.06508](https://arxiv.org/abs/2602.06508) — **`[精读原文]`**（[分册](papers/2602.06508-world-vla-loop.md)，v2 2026-05-25） — 世界模型迁移专题
58. WoVR: World Models as Reliable Simulators for Post-Training VLA Policies with RL — [arXiv:2602.13977](https://arxiv.org/abs/2602.13977) — **`[精读原文]`**（[分册](papers/2602.13977-wovr.md)，v2 2026-06-27） — 世界模型迁移专题

> 标为 `[受限核验]` 的综述仅作检索线索和术语背景；本报告的机制与实验判断应回到对应的一手论文分册。

---
