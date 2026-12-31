---
display_name: 投机解码
type: topic-research
domain: Infra
subject: SpeculativeDecoding
date: 2027-01-01
evidence: 精读原文
status: needs-review
---

# 投机解码：草稿生成、目标验证与系统加速

自回归生成的主要约束是前缀依赖。生成下一个词元时，模型必须先知道之前选中了哪些词元。给定一段完整的候选序列后，情况就不同了。目标模型可以通过因果注意力在一次前向计算中，分别求得每个候选位置在其前缀条件下的预测分布。

投机解码利用这种差异，将顺序生成的一部分工作交给代价较低的草稿器，再由目标模型并行验证。性能取决于**每轮实际提交的词元数与整轮耗时之比**。更长的草稿、更宽的候选树可以提高覆盖率，也会消耗计算、显存和调度资源。只有减少的目标模型调用成本超过这些额外开销，端到端延迟才会下降。

以贪心解码为例，候选序列为 `a b c d`，目标模型在前两个位置也选择 `a b`，第三个位置选择 `x`。这一轮提交 `a b x`。第四个位置的分数基于 `a b c` 计算，不能直接用于 `a b x`。随机采样还需满足目标分布约束，具体验收与修正过程见[验证原理](topics/verification-acceptance.md)。

这一领域的研究沿两项约束展开。统计上，目标模型需要在给定前缀下保持约定的输出规则。系统上，草稿增加的计算必须能够利用原解码过程中的空闲资源。早期独立小模型主要减少大模型的串行调用次数，特征复用与并行草稿进一步压缩提议成本，树验证、稀疏检索和自适应调度则研究有限算力应当投入哪些位置。对于长前缀和混合架构，维护可供下一轮读取的正确状态也成为主要开销。

## 研究路线图：草稿、验证、执行

```mermaid
flowchart LR
    A[草稿生成<br/>候选来源与训练目标] --> B[目标验证<br/>前缀选择与分布校正]
    B --> C[执行与调度<br/>并行验证、缓存管理与状态恢复]
    C -->|测得的验证成本、失败位置| A
    C -->|实际接受/回退轨迹| B
```

**草稿生成。** [DFlash](papers/2602.06036-dflash.md)并行提出多个候选词元，减少草稿侧的串行计算。[DSpark](papers/2607.05147-dspark.md) 与 [DSpine](papers/2609.36173-dspine.md)进一步处理块内依赖，主要区别在于后续位置何时、通过何种表示取得前驱信息。更多方法见[草稿机制与训练](topics/draft-side-and-training.md)。

**目标验证。** 多条候选序列可以共享前缀，形成一棵候选树。[UBTree](papers/2609.39972-ubtree.md)研究如何组织候选，[验证专题](topics/verification-acceptance.md)讨论验证时如何处理候选选择带来的概率偏差。增加分支可以覆盖更多续写，同时也增加了需要打分的位置。

**执行成本。** 并行验证可以摊薄读取目标模型权重的开销。当并发量已经足以充分利用设备时，新增候选也会竞争计算资源。对照[吞吐与延迟](topics/systems-throughput-latency.md)中的不同负载，才能解释相同的接受长度为何对应不同的服务收益。

### 长上下文中的历史信息访问

独立草稿模型通常需要处理与目标模型相同的输入。即使草稿器的参数很少，它也要为长前缀执行预填充，维护自己的键值缓存，并在后续解码中反复读取。只保留局部窗口可以限制存储量和读取量，却会丢失决定续写的远程信息。在代码补全中，局部语法可以确定下一项应当是函数名，具体标识符却可能只在文件开头出现过一次。此时目标模型既有的历史状态构成了潜在的信息来源。

复用这些状态有两个条件。首先，草稿层必须能解释目标模型保存的表示，尤其要让查询与既有键处在相容的表示空间和位置坐标中。其次，检索所得信息必须能改善靠前位置的预测。若检索只纠正了第八个候选，而前三个位置已经发生拒绝，这次检索便很难增加连续接受长度。近期工作分别从历史定位、表示对齐和递推状态访问入手。

[DSparse（Fan 等）](papers/2612.45354-dsparse.md) 利用长文档中成段重复的现象。离线校准选择四个注意力头，选择标准是它们关注的位置之后是否经常出现正确的续写。推理时，刚输出的锚点尚未经过下一次前向计算，因而检索使用上一位置已有的查询。每个头定位一处峰值，取至多八个连续位置，并将旋转位置编码对齐到当前草稿块。每层最终额外读取的历史位置至多为 32 个，寻找这些位置仍要扫描前缀。论文表 11 的短提示、单并发实验中，平均接受长度略有增加，吞吐量却略有下降，体现了检索本身的成本。

[DSparse（Shen 等）](papers/2612.19852-dsparse-block-shared.md) 处理并行位置反复搜索同一批历史的开销。同一层、同一键值组的各行共用一份历史块索引，读入后仍由各自的查询决定权重。它以历史块在各行稠密注意力中占有的加权质量训练检索器，给决定早期拒绝的位置更大权重。论文在相同块预算下分别计时逐位置检索与共享检索，再单独改变位置重排，区分访存复用和长距离外推的影响。

同名的 [DSparse（Feng 等）](papers/2612.46644-draft-sparse-attention.md) 直接选择离散的历史位置。高效注意力通常不会保留完整的注意力矩阵，但可利用查询、历史键和每一行的对数归一化常数，按需恢复最后一行的注意力权重。对单个头而言，原始点积与归一化后的名次相同。若要合并多个头的证据，各头权重是否在同一尺度上就会影响选择。连续片段适合复制一串参数，离散选择则允许把同一预算分给相距较远的几个约束。

[HiDraft](papers/2612.14420-hidraft.md) 和 [Bifocal](papers/2612.47059-bifocal.md) 把比较推进到缓存的归属。前者在主机内存保留草稿器的旧键值，利用目标验证尚未结束的时间搬回选定的页。后者只在近处维护自己的环形缓存，远端直接读取目标键值。若局部特征和远端键不在相容的表示空间，正确的历史片段即使已经取回，也可能在注意力归一化后几乎没有权重。Bifocal 在 GQA 模型中以目标表示为共同基础，再给近端增加专用残差。它用额外的训练与对齐，换取免去远端私有缓存及跨设备传输的机会。

[LEND](papers/2612.45079-lend.md) 进一步复用目标模型读取历史的方式。作者用已知答案位置的长程检索任务选出一组共享键值的注意力头，再将这组读取参数置于多个草稿层。每层依据自己的隐状态形成查询。浅层待填位置主要携带遮盖信息，经过局部交互后，深层查询才逐渐具有区分不同目标的能力。图 2b 中注意力向答案句集中的逐层变化与这一解释相符。表 6 将所选头组换成排名末位的组，接受长度随之下降。该对照支持选择合适检索头的作用，对分散在多处、需要联合推断的证据，仍需单独考察。

[DSpine2](papers/2612.42290-dspine2.md) 面向同时包含注意力层和递推层的目标模型。前者保留可按位置取回的历史键值，后者将先前输入压缩为递推状态。草稿器从已确认前缀的末端状态出发，只对短候选块试算后续变化，用下三角关系表达各位置可见的前驱更新。块内还通过前驱词元预测向后传递信息。作者在三种混合架构上分别移除递推路径、前驱提示和末端融合，并设置参数量相当的纯注意力对照。图 3 的干预与表 4 的消融共同支持两类历史信息的互补性。表 5 以静态图计时和相应任务集的接受长度估算解码加速，排队与预填充另需考察。[腾讯插件的源码分析](implementation/dspine2.md)进一步说明了验证只接受一部分候选时，目标状态和下一轮草稿怎样回到同一前缀。

[DASH](papers/2612.38234-dash.md) 还把上轮未被接受的候选表示临时交给草稿器。参数名出错后，原有括号结构仍可能帮助下一轮预测，但递推状态必须从正确前缀恢复。[DStream](papers/2612.46599-dstream.md) 则在本轮验证期间预测接受边界及补出的词元，利用目标模型逐层产生的特征提前准备下一轮草稿。前者利用了已经完成的计算，后者需要额外设备和足够的预测命中率来隐藏起草时间。

这些方法的适用条件可由信息损失的位置区分。历史中已有重复片段时，定位片段后可以连续利用多个词元。答案位置随问题变化时，需要从当前上下文构造查询。若部分前缀信息已压缩进递推状态，按位置检索的办法只能覆盖其中一部分。相关检索成本、架构依赖与实验设置见[长上下文草稿对照](topics/long-context-drafting.md)。

更换目标模型后，分词边界、隐藏表示与验收分布也可能改变。[草稿复用与验证](topics/draft-reuse-and-verification.md)分别讨论 DraftPort 的边界对齐、VECD-MoE 的低精度误差修正和 SpecInterp 对采样目标的调整。

### 候选来源、训练信号与验证成本

候选来源决定草稿器可以利用哪些信息。代码中已经出现过的片段可以通过前缀匹配直接取回，新的调用组合则可能需要模型预测。两种来源若反复提出相同续写，增加候选数量只会占用验证位置。[Hybrid Spark](papers/2611.05611-hybrid-spark.md) 将两类候选纳入同一预算，研究重复程度改变时如何分配位置。[Soft-MTP](papers/2610.38331-soft-mtp.md) 将问题推进到训练阶段，通过梯度分解考察真实后续词元和模型自身预测分别为多词元预测提供了什么信号。

拒绝位置还影响下一轮的缓存构造。[Adversarial Speculative Reasoning](papers/2611.05345-adversarial-speculative-reasoning.md) 研究拒绝后补出的词元在下一块中的计算位置。即使验收规则保持不变，计算分块也可能改变有限精度下的数值结果。长程推理中，较早的微小差异可以经后续前缀传播。分析这种现象时，应把计算顺序的影响与主动放宽验收引起的分布偏移分开。

当目标模型采用扩散生成时，下一次提交的位置本身也可能需要预测。[SPOT](papers/2610.22543-spot.md) 将提交顺序纳入投机对象。[Speculative Diffusion](papers/2610.31819-speculative-diffusion.md) 则以扩散模型为自回归目标起草，联合考虑去噪步数和允许的分布偏移。前者需要说明如何保持扩散过程的生成轨迹，后者需要界定验证后相对于自回归目标的偏差，详见[扩散草稿与自投机](topics/diffusion-drafters.md)。

### 验证成本来自抽样、状态恢复和数据搬运

同一棵候选树在低温下表现很好，升温后却可能频繁落空。增加节点只能扩大覆盖范围，动态剪枝还会改变最终保留候选的概率。[Gumbo](papers/2612.44440-gumbo.md) 让草稿与目标共享抽样噪声。目标模型独立于剪枝结果决定输出，剪枝决定的是能否沿已有分支继续计算。

即使候选完全相同，验证成本仍取决于状态结构与存放位置。在混合递归模型里，[TurboDecode](papers/2612.43779-turbodecode.md) 研究验证一条长序列后怎样恢复被接受前缀的矩阵状态。若完整 KV 缓存在主机内存中，[PanoSpec](papers/2612.42594-panospec.md) 则利用显卡上已有的量化草稿缩减每轮传输。比较这三项工作时，应分别观察命中后的连续提交长度、恢复一次前缀的时间、每个提交词元分摊的传输字节。

## 1. 生成规则与性能判据

### 1.1 单轮提交长度由连续前缀决定

考虑长度为 $K$ 的候选链。记 $A_i$ 为在前 $i-1$ 个候选均通过的条件下，第 $i$ 个候选也通过的概率。令 $L$ 为连续通过的候选数，则第 $i$ 个候选能被提交的概率等于到达它并接受它的概率。由非负整数随机变量的尾和公式可得

$$
\mathbb{E}[L]=\sum_{i=1}^{K}\Pr(L\ge i)=\sum_{i=1}^{K}\prod_{j=1}^{i} A_j .
$$

这个表达式只用到了条件概率的乘法规则。同样幅度的接受率改善发生在较早位置时，会同时提高许多后续位置的到达概率。在首个拒绝处由目标模型补采样、全部通过时再生成一个额外词元的算法中，未触及停止条件的一轮平均提交 $1+\mathbb{E}[L]$ 个词元。增长候选链带来的边际收益等于新增位置的到达与接受概率，而草稿前向和缓存分配仍要为这一位置付费。

### 1.2 并行生成与投机验证的关系

块式草稿允许模型在一轮中同时预测多个位置。它将一部分串行依赖转化为对未确定前驱的估计，因此远端预测更容易受到前驱误差影响。[扩散语言模型](../../LLM/DiffusionLM/report.md)可以直接以迭代去噪定义生成过程，也可以充当自回归模型的草稿器。后一种情形下，草稿提出的内容要经过目标模型验收，最终分布由提议与校正规则共同决定。训练目标相近的模型由此可能对应不同的生成算法和延迟构成。

### 1.3 贪心一致、分布保持与经验质量

贪心解码只需在相同前缀、约束和并列处理规则下恢复目标模型的首选。若两个词元的概率分别为 0.7 与 0.3，始终输出第一个词元就能满足这一要求。随机采样则需保留第二个词元出现的机会。逐位置恢复每个可达前缀上的条件分布，可以由概率链式法则推出整段序列分布一致。多个候选之间存在依赖时，还须将选择、剪枝与拒绝后的校正纳入分析。[遍历验证](papers/2505.12398-traversal-verification.md)与 [RheoSampling](papers/2609.21827-rheosampling.md)分别讨论了路径验收和随机候选选择的影响。

部分工作允许改变生成规则以获得更高接受率。[SpecInterp](topics/draft-reuse-and-verification.md) 给出特定的局部偏差约束，从一步偏差推广到长序列需要考虑前缀分布随之变化的影响。[Medusa 的典型接受规则](papers/2401.10774-medusa.md)则通过下游任务观察经验质量。HeteroSpec 在论文中说明沿用了 EAGLE-3 的验证规则，其保证依赖实际使用的接受条件，详见[异质预算分配](topics/heterogeneous-budget-allocation.md)。

### 1.4 接受率、每轮产出与吞吐量

以两轮互相独立的教学算例说明统计口径。第一轮提出两个候选并全部通过，第二轮提出六个候选、前三个通过。两轮的草稿接受率分别为 100% 与 50%。若每轮另有一个目标词元，实际提交量分别为三个与四个。第二轮只有在耗时低于第一轮的 $4/3$ 倍时，单位时间产出才更高。下表列出固定版本 vLLM 中的相关指标。

| 指标 | 定义 | 分母 |
| :-- | :-- | :-- |
| `draft_acceptance_rate` | 被接受草稿 / 提议草稿 | **提议 token 数** |
| `mean_acceptance_length` | 1 + 被接受草稿 / 验证步数 | **验证步数**（含 bonus token） |
| `per_position_acceptance` | 逐位置接受率 | 验证步数 |
| `num_draft_tokens` | 总提议数 | **已扣除结构化约束作废的草稿** |

实际比较还取决于额外词元的计入方式，以及结构化约束提前排除的候选是否进入统计。影响执行时间的主要变量包括并发量、采样温度、序列长度、硬件和候选树大小。

---

## 2. 谱系

### 2.1 四大家族

```mermaid
flowchart LR
    A[投机解码] --> B[I 独立 draft]
    A --> C[II 自投机]
    A --> D[III 免训练]
    A --> E[IV 块/扩散]
    B --> B1[SpecInfer 多 SSM]
    B --> B2[standalone draft]
    C --> C1[并行头 Medusa/Hydra]
    C --> C2[特征级 EAGLE-1/2/3]
    C --> C3[层跳过 SWIFT/CLaSp]
    D --> D1[Lookahead]
    D --> D2[PLD/REST/DictSpec]
    E --> E1[DFlash]
    E --> E2[DSpark]
    E --> E3[BASTION]
```

上述分类按主要设计特征划分，实际方法经常同时属于多个分支。独立草稿使用另一套模型权重，容易替换，却需要独立维护历史。自投机复用目标模型的隐藏表示或部分层，降低重复计算的代价是增加对具体模型的依赖。检索和轨迹复用减少额外训练，对输入中的重复结构更加敏感。块式起草改变的是位置间的执行顺序，可以与特征复用同时使用。详细比较见[草稿算法谱系](topics/algorithm-families.md)。

### 2.2 时间线（2022–2026）

| 阶段 | 主线 | 代表 | 阅读依据 |
| :-- | :-- | :-- | :-- |
| 2022–2023 | 从单链起草与采样校正到树状验证 | Leviathan 等、Chen 等、SpecInfer | [Leviathan 等的预印本](https://arxiv.org/abs/2211.17192)、[SpecInfer 分册](papers/2305.09781-specinfer.md) |
| 2024 H1 | 并行头/树验证 | Medusa；Lookahead | [Medusa](papers/2401.10774-medusa.md)、[Lookahead](papers/2402.02057-lookahead.md) |
| 2024 H1 | 特征级自投机 + 动态树 | EAGLE-1 / EAGLE-2 | [EAGLE 分册](papers/2401.15077-eagle-series.md) |
| 2025 | 多步预测训练与扩散模型自身的去噪加速 | EAGLE-3、Spiffy | [EAGLE 系列](papers/2401.15077-eagle-series.md)、[Spiffy](papers/2509.18085-spiffy.md) |
| 2026 H1 | 块扩散草稿、树验证、质量桥接与长序列在线适应 | DFlash / DFlare / DDTree / PoE-Bridge；D-PACE / Test-Time Speculation | [扩散交叉综合](topics/diffusion-drafters.md)、[D-PACE](papers/2605.18810-dpace.md)、[TTS](papers/2605.09329-test-time-speculation.md) |
| 2026 H2 | T>0 正确性、安全边界、跨轮状态复用与负载感知 draft/verify | RheoSampling；SecureSD；SpecStream；DFlow；DSpark | [RheoSampling](papers/2609.21827-rheosampling.md)、[SecureSD](papers/2610.08678-secure-sd.md)、[SpecStream](papers/2609.33184-specstream.md)、[DFlow](papers/2609.06498-dflow.md)、[DSpark](papers/2607.05147-dspark.md) |
| 2026 H2 | 扩散草稿的前缀与分支校正；Agent 场景复用 target 上下文；异质位置/上下文预算 | PRESTO、DARTree、DLite、HCSpec、HeteroSpec | [PRESTO](papers/2607.22634-presto.md)、[DARTree](papers/2608.13524-dartree.md)、[DLite](papers/2610.23787-dlite.md)、[异质预算专题](topics/heterogeneous-budget-allocation.md) |
| 2026 H2 | 块并行草稿怎样恢复前驱依赖，并把候选扩为可验证树 | DSpine；UBTree | [DSpine](papers/2609.36173-dspine.md) 注入层间相邻预测并做单路径 transition selection；[UBTree](papers/2609.39972-ubtree.md) 以并行 bigram edge scores 构造多路径树。机制对读见[扩散交叉专题](topics/diffusion-drafters.md) |
| 2026 H2 | 草稿预算自适应（按硬件与 batch 实测成本调树） | EAGLE-4 | [EAGLE-4 分册](papers/eagle4-one-flexible-drafter.md) |
| 2026 年 12 月 | 从复用长前缀到降低每次验证的开销 | DSparse、LEND、DSpine2 与三条验证路线 | [历史访问](topics/long-context-drafting.md)、[共享随机性](papers/2612.44440-gumbo.md)、[递归状态恢复](papers/2612.43779-turbodecode.md)、[缓存传输](papers/2612.42594-panospec.md) |
| 2026 | 生产框架落地 | vLLM / SGLang | [vLLM](papers/vllm-implementation.md)、[SGLang](papers/sglang-implementation.md) |

### 2.3 从候选生成到运行时优化

早期系统通常先固定草稿模型和长度，再观察目标模型能接受多少候选。这一设定把每个位置的预测代价视为既定条件。并行草稿和树验证引入后，相同节点预算可以分配给不同路径，各个位置的预测代价也会随批量、访问的历史范围和硬件变化。优化目标随之从提高单次预测的一致性扩展到决定每一轮应当计算哪些位置。

### 2.4 近期研究的设计变量

| 工作 | 主要设计选择 | 对照条件与适用范围 |
| :-- | :-- | :-- |
| [DARTree](papers/2608.13524-dartree.md)（8 月） | 对扩散草稿沿多条候选分支分别做因果校正，并把建树与全局 top-B 剪枝分离 | 树验证预算与候选宽度固定时，批量建树是否在目标模型/硬件上减少真实 draft wall-clock？ |
| [DSpine](papers/2609.36173-dspine.md)（9 月） | 在 parallel backbone 每一层把相邻前驱的预测特征门控注入后继，再用 transition cache 预计算 top-K 相邻候选对 | 依赖沿网络深度形成而位置仍并行；实际 T>0 正确性取决于最后使用 transition-cache proposal 概率做标准拒绝采样。 |
| [UBTree](papers/2609.39972-ubtree.md)（9 月） | 用并行 unigram proposer 给各位置提 top-K，再以 bigram selector 给候选边打分并构造预算树；高温重归一化 KL 训练 selector 学替代路径 | 多路径树提升候选覆盖，但额外验证计算受高并发 compute-bound 限制；目标分布保证来自标准 target tree verifier，而非 selector。 |
| [SpecStream](papers/2609.33184-specstream.md)（9 月） | 按 target commit 边界 offload 历史 KV、流式验证、共享 KV 读取，并在传输等待时共卡运行 draft | PCIe 数据搬运能否被 overlap 隐藏到足以补偿每轮全历史传输？它明确显示长输入仍慢于全驻 GPU。 |
| [Adaptive DHiSparse](papers/2610.13708-adaptive-dhisparse.md)（10 月） | 将稀疏 attention 选中的 KV 行放入负载自适应层级，并让一轮多 query 验证共享缺失行搬运 | 它只适用于有 sparse KV selector 的 target；高并发下 staging 可能减少可接纳 session，使单请求变快但总吞吐不增。 |
| [DLite](papers/2610.23787-dlite.md)（10 月） | 把 target 多层 hidden states 当作紧凑上下文，草稿器仅做局部预测，不保存 draft 历史 KV | 免去的是 draft KV 和重复历史建模；target KV 仍在，收益目前由 Qwen3-4B/8B 证据支撑。 |
| [HSD](papers/2601.05724-hsd.md)（3 月） | 在可访问树分支间平衡概率过剩/不足，做严格分布保持的序列级验证 | EAGLE-3 等概率槽位实验不能单独证明 HSD 提升了接受率；其吞吐结果也受 verifier 实现路径影响。 |
| [Delayed Tree Expansion](papers/2602.16994-delayed-tree.md)（2 月） | 先走 trunk，再由 selector 决定分支深度、宽度和数量 | 三模型平均吞吐略高于 Traversal，但 Llama 子项回退；selector 依赖离线轨迹与目标硬件延迟测量。 |
| [CaDDTree](papers/2606.01813-caddtree.md)（6 月） | 将扩散草稿树目标从最大接受长度改为每轮时间归一化收益，按边际验证成本选节点预算 | 停止保证依赖单调凸验证成本；当前主证据仅覆盖 Qwen3-4B/8B + DFlash 与 8×A800。 |
| [TLAR](papers/2610.07350-tlar.md)（10 月） | 检索当前生成轨迹，以此前 target 验证收益调节检索频率与宽度 | B200 上长代码输出有吞吐收益，512-token 短输出略亏；轨迹来源的价值随模型与任务而变。 |
| [Sequoia](papers/2402.12374-sequoia.md) / [Traversal Verification](papers/2505.12398-traversal-verification.md) | 分别改变**候选树拓扑/硬件预算**与**树路径遍历顺序** | Sequoia 的树形最优性依赖位置接受率与拒绝概率假设；Traversal 的严格等价按特定自回归树/残差算法成立，二者不应被概括成同一个 tree verifier。 |
| [Approximate SD](papers/2608.03447-approximate-sd.md) | 在 greedy 验证中用 regret 门槛、块内上限和请求级预算复用部分 mismatch 后缀 | 是显式近似而非严格无损；request regret 预算不等于语义风险上界。 |
| [D-PACE](papers/2605.18810-dpace.md) / [D-PAL](papers/2610.28355-dpal.md) | 在块式并行 drafter 中，从固定位置衰减转向动态接受长度权重；D-PAL 进一步以完整 target–draft overlap 取代单个记录 token 的置信代理，并比较局部分布损失 | D-PACE 的 confidence 是点质量代理；D-PAL 需 target 全分布，且证据以 DFlash 固定块为主，不能直接外推到动态树或任意 drafter。 |
| [长 CoT 位置诊断](papers/2610.30644-long-position-acceptance.md) | 用未在 target 输出上训练的独立 drafts 测量长推理中的跨生成位置接受轨迹，并分离 sampling 下 argmax agreement 与真实分布接受概率 | 报告范围内 sampling 的 \(\alpha\) 与 greedy 的 argmax 前缀一致率均未下降；结论限于一个数学域、单 target 家族与有限有效长度，不否定 D-PACE / D-PAL 的 block 内位置权重。 |
| [Test-Time Speculation](papers/2605.09329-test-time-speculation.md) | 在每条生成轨迹内复用 target 验证 canvas 做在线蒸馏，修复长输出时离线训练前缀与当前 target 分布的失配 | acceptance length 上升不等于 free speedup；反向传播、更新频率和 CUDA stream contention 决定端到端收益。 |
| [DSpark](papers/2607.05147-dspark.md) | 用并行骨干加轻量顺序头修复块内依赖，再以校准前缀生存概率与 engine SPS 曲线联合分配 batch 验证前缀 | offline accepted-length 结果与 live-load scheduler 结果是两类证据；早停最优性依赖吞吐目标单峰，不能简化成置信阈值。 |
| [DFlow](papers/2609.06498-dflow.md) | 将本轮未提交的 verifier hidden states 修正后 relay 到下一轮重叠 draft positions，并用多轮 self-conditioning 训练 | rejected token 仍不成为已确认上下文；收益来自表示复用，仍要保存/投影状态，且 training rollout 必须对齐实际拒绝边界。 |
| [VSD](papers/2602.05774-vsd.md)、[AAT](papers/2609.24150-acceptance-aware-training.md)、[EDR](papers/2610.10411-expected-decoding-rounds.md) | 将训练目标从逐 token 匹配扩展到 path acceptance、window accepted length 与 whole-sequence round count | 目标粒度不同，目前没有同一 target/drafter/预算下的控制比较；接受长度/round count不等同 wall-clock。 |
| [SpecLA](papers/2607.16673-specla.md) | 为线性注意力 target 的树验证设计 state-aware kernels 与 accepted-state 恢复 | 论文级 GDN/H100 机制与结果；不是当前 vLLM/SGLang 主线内核已具备该实现的证据，算子层见[系统专题](topics/systems-throughput-latency.md)。 |

## 3. 草稿生成与验证的联合设计

### 3.1 单链提议的分布校正

设前缀已确定，目标分布为 $p$，草稿实际抽样的分布为 $q$。对从 $q$ 抽得的候选 $x$，以 $\min(1,p(x)/q(x))$ 的概率接受。直接通过的质量恰为 $\min(p(x),q(x))$，其总和就是两个分布的重叠量。余下需要生成的质量只出现在 $p(x)>q(x)$ 的词元上，拒绝后从归一化的正残差 $(p-q)_+$ 中抽样，两个分支相加便恢复目标分布。

例如，目标在三个词元上的概率为 $(0.5,0.3,0.2)$，草稿为 $(0.7,0.2,0.1)$。直接接受的质量依次为 $(0.5,0.2,0.1)$，其余 0.2 都来自第一个词元被过量提议。拒绝时等概率选取第二或第三个词元，恰好补回各缺少的 0.1。若拒绝后再次从完整的目标分布抽样，第一个词元又会获得 0.1 的额外质量。这个算例也说明为什么验证器需要知道草稿经过温度、截断和归一化后的实际抽样概率。

对整条链，目标模型在一次前向中计算各个假定前缀下的分布。首个拒绝发生以前，所有假定前缀与已提交内容一致，因此上述校正可逐位置应用。发生拒绝后，后续计算对应的前缀改变，本轮随即结束。完整推导见[验证原理](topics/verification-acceptance.md)。

### 3.2 从并行预测头到特征递推

独立草稿的每一步仍需运行小模型。Medusa 利用目标模型已有的隐藏表示训练多个预测头，一次给出不同距离上的候选。执行路径缩短的同时，较远的头在预测时还没有观察到近处实际选择的词元。若同一前缀允许两种语法结构，分别取不同位置最可能的词元，组合起来可能与其中任何一种结构都不一致。

EAGLE 将依赖关系移到特征空间。第一代方法利用目标模型靠近输出端的隐藏特征，并加入已经选中的词元，递推预测后续表示。选中的词元提供了前一步随机选择的信息，避免模型只凭一个可以通向多种后续的特征猜测实际走向。EAGLE-2 用草稿置信度分配树节点，EAGLE-3 则放宽对特定中间特征的拟合要求，融合多层信息，以连续起草时的预测表现为训练目标。[系列精读](papers/2401.15077-eagle-series.md)分别讨论了训练与推理时前驱来源的差异。

沿着这一思路，[G-MTP](papers/2611.25813-g-mtp.md) 让浅层模块直接查询目标已有的键值缓存。在连续起草的几步中，缓存保持固定，刚产生的词和草稿隐藏状态通过一个小的递推回路改变下一次查询。这省去了单独处理整段提示的工作。若保留的是长历史，查询本身仍要访问大量键值。[H-Spec](papers/2609.24197-hspec.md) 的设计可以用来比较哪些历史适合按位置读取，哪些可以压缩进末位摘要。

另一条路线把多个位置合入一次前向。[DFlash](papers/2602.06036-dflash.md) 给不同位置提供同一前缀，后面的位置预测时还不知道前面会选中什么。改善并行预测需要分别处理两种条件不足。第一种来自历史信息不够充分。[DFlare](papers/2606.02091-dflare.md) 让每层草稿分别选择来自目标各层的特征，[DSpine2](papers/2612.42290-dspine2.md) 进一步利用目标已有的递推状态。第二种来自当前块内尚未确定的前驱。[DSpark](papers/2607.05147-dspark.md) 在并行骨干之后逐步修正分数，[DSpruce](papers/2612.25909-dspruce.md) 把修正限制在短名单内，同时保留名单之外的基础概率，[ChainFlow](papers/2611.08669-chainflow.md) 让多条具体路径共享隐藏状态的连续外推，再分别根据已选择的前缀调整。历史读取和路径校正可以同时使用，两者的开销却分别随上下文长度和候选分支数增长。

并行块的最远位置还受到前缀存活的限制。假如每一百轮只有五轮走到了原窗口末端，追加四个位置即使全部预测正确，平均每轮也至多多接受 0.2 个草稿词元。这个上界假设原来各位置的预测不受追加部分影响。[DStretch](papers/2612.47706-dstretch.md) 通过控制注意力可见性保护原有位置。若错误更常发生在中途，优先改进分歧处的候选覆盖就更有希望。推导和反例见[块内依赖与预测长度](topics/block-conditioning-and-horizon.md)。

[DNeo](papers/2611.21925-dneo.md) 把目标层特征按层加权，在对应坐标之间融合。作者将一般稠密投影限制为保留坐标对应关系后，观察到它与按层加权的效果接近，说明融合方式对有限数据下的学习有实际影响。它还把上一轮被拒绝的后缀藏在独立的辅助记忆里。前缀决定目标模型将验证什么，被拒绝的状态只向下一轮起草提供线索。

### 3.3 候选树中的路径竞争

树验证将多条共享前缀的候选放进一次目标前向。每个位置只读取公共历史和自己的祖先节点，兄弟分支互相隔离。若两个分支在同一深度各包含一个节点，它们都需要执行计算，一轮却至多沿其中一条路径提交。因此，节点的价值应按整条祖先路径能够到达它的概率折算。

[Sequoia](papers/2402.12374-sequoia.md) 用位置接受率估计这种概率，借助动态规划在树的深度和宽度之间分配预算。若某条路径成功到达的概率只有 0.2，在其尾部增加一个条件接受率为 0.8 的节点，期望产出也只增加 0.16。此时，根部一个概率为 0.18 的备选分支可能更有价值。实际选择还取决于增加一层起草和增加同层一个位置各自需要的时间。

[Delayed Tree Expansion](papers/2602.16994-delayed-tree.md) 允许草稿先沿主路径推进，积累局部信息后再决定分叉位置。[CaDDTree](papers/2606.01813-caddtree.md) 进一步比较新增节点带来的期望产出和验证代价。前者利用不同前缀的不确定性，后者利用同一设备上验证耗时随候选规模的变化。两项研究从不同角度解释了固定树形为何容易在任务或负载改变时失去优势。

在一次预测多个位置的草稿器中，分叉有时发生在主干计算完成之后。各位置的高分词元彼此未必相容。[PASTree](papers/2612.38485-pastree.md) 重新估计给定前驱的后继排序，[PA-Tree](papers/2612.47627-pa-tree.md) 则在逆累积分布采样中估计这一次随机数可能落入的区间。前者修正分支间共享排序造成的误配，后者处理已知候选概率仍无法确定抽样结果的问题。对同一位置独立抽取多个候选时，[QuotaAccept](papers/2612.31275-quotaaccept.md) 进一步表明，为后续检查保留部分可接受的概率质量，有时可以提高整组至少命中一次的机会。

[DDTree](papers/2604.12989-ddtree.md) 采用逐位置边际分数的乘积。以国家和首都为例，假如两组正确配对拥有相近的概率，同一套边际排序就容易把第一组的国家接上第二组的首都。[Multi-Future Drafting](papers/2611.13017-multi-future-drafting.md) 在生成时用不同模式各自预测整块，保留几种内部连贯的解释。[DForkTree](papers/2611.12356-dforktree.md) 则从分支偏离首选路径的位置入手，用目标轨迹中的局部条件统计修正后继排序。若正确词一开始就没有被列入，重排无从恢复它。若正确路径多次进入名单却在分叉后被剪去，细化条件分数才更有针对性。

候选预算也会改变训练时应当优先减少的误差。只抽一个词时，目标与提议的概率重叠直接给出接受率。若按草稿前缀概率选取一棵大树，一次严重低估会把整段后继的路径概率同时压低。[交叉熵率研究](papers/2612.04869-budget-decides-drafter.md)证明，在有限词表、草稿概率存在统一正下界且目标轨迹上的单位负对数概率收敛到 $C>0$ 等条件下，这种树保留 $B$ 个非根节点时，期望接受量的首项为 $\log B/C$。单链上让概率更集中的校准方式移到树上，可能损害少见路径的覆盖。论文还把链和树固定在同样的八个候选，观察到合适的分数集中程度仍有差别。

候选排列成树后，注意力层需要屏蔽兄弟分支，递推层还要保存以后可能回到的岔口。[TreeStack](papers/2612.44947-treestack.md) 通过把状态需求最高的子树留到最后处理，减少同时保留的矩阵。相同的节点预算因此可能对应不同的显存占用。把上述方法放在一起，完整的比较应依次说明候选依赖怎样建模、验证采用什么规则，以及额外的计算是否换来足够长的可提交前缀。具体推导见[投机树的设计与验证](topics/tree-construction-and-execution.md)。

### 3.4 利用既有文本与并行迭代轨迹

程序、文档和多轮交互中经常出现重复片段。提示查找可以用当前后缀匹配历史文本，把过去紧随其后的词元作为候选。REST 将检索范围扩展到外部材料。此类方法几乎省去了神经草稿器的计算，收益主要由重复片段的长度、位置以及检索开销决定。只有局部词形相同而语义发生变化时，验证往往很早就会截断候选。

Lookahead 使用另一种候选来源。它对多个未来位置并行迭代更新，将中间轨迹中出现的连续词组保存下来，再对与当前前缀相合的片段进行验证。额外算力在这里用于增加潜在续写的覆盖范围。在目标前向已经充分利用设备的负载下，这部分计算会与其他请求竞争资源。

当更新一个已有文件时，前半段函数名可能被改写，后半段参数与缩进却完全沿用。[DraftBridge](papers/2612.23924-draftbridge.md) 先利用神经草稿跨过编辑位置，再用尚未确认的续写查找后面的重复文本。[CoPyro](papers/2611.27217-copyro.md) 把复制片段直接作为并行预测的输入，模型可以在看到复用内容的条件下调整续写。两者都利用了“错误集中在改动附近”的结构。若修改引发长距离连锁变化，命中旧片段的价值便会降低。

[CalTree](papers/2612.31111-caltree.md) 进一步区分候选频次与路径可达性。即使排序正确，远处一个常见词能否被利用还要乘以前面各步通过的机会。结构化输出可以额外利用显式约束。[Grammar-as-a-Drafter](papers/2611.28349-grammar-as-a-drafter.md) 从文法取得可预先确定的续写，[FactorSpec](papers/2611.02297-factorspec.md) 则考虑多个字段之间的可行组合。合法的约束能压缩搜索空间，剩余可选项仍需按约定的目标规则处理。不同策略怎样影响检索、起草与验收，见[检索和结构化草稿](topics/retrieval-and-structured-drafts.md)。

### 3.5 随机提议经过剪枝后的选择偏差

动态树常按草稿置信度选择有限数量的节点。贪心任务关心目标模型的首选是否出现在树中。随机任务则要计算某个词元经过提议和裁剪后实际进入验证的概率。若先随机抽样，再按抽得的词元自身概率决定保留与否，高概率词元更易留下，最终候选分布已经受到选择过程的影响。继续使用剪枝前的提议概率可能破坏前述残差推导。

[RheoSampling](papers/2609.21827-rheosampling.md) 将若干确定性候选与剩余分布中的随机候选结合。随机候选在排序时使用代理分数，以限制词元取值对保留决策的影响，验证时则使用真实提议概率，并通过最优传输分配剩余质量。这样做引入额外采样与验证开销。评估收益时需要同时考察新增候选能够延伸多少有效路径，以及校正过程消耗多少时间。

另一种安排是让目标模型始终在原先允许的整个词表上抽样，候选只决定哪些后续前缀已经算好。[DICE](papers/2611.27891-dice.md) 把随机数绑定到请求的逻辑输出位置，用已知扰动帮助分配分支，再由目标使用同一扰动和自己的分数选词。即使目标选中的词落在树外，也照常提交这个词并结束本轮。若先用某个扰动预测分支，再在未命中时重新抽取这个位置的扰动，就可能产生选择偏差。保持每个逻辑位置的随机输入是相同轨迹论证的一部分。

还有一类问题关注给定规则何时通过。[When Is a Draft Accepted?](papers/2606.30265-when-is-draft-accepted.md) 根据分布距离研究局部贪心和候选集合的接受条件。[QuotaAccept](papers/2612.31275-quotaaccept.md) 研究同一位置多次随机提议如何分配目标概率质量。前者解释给定分数差距时选择是否稳定，后者构造保持输出分布的决策规则。二者的保证对象不同。

### 3.6 从固定长度到负载自适应

设当前一轮平均产出为 $g$，耗时为 $t$。若增加候选使平均产出增加 $\Delta g$，时间增加 $\Delta t>0$，则新配置提高单位时间产出的条件是 $\Delta g/\Delta t>g/t$。这条关系把算法和系统联系起来。新增位置的到达概率主要影响分子，额外前向、内存访问与调度等待主要影响分母。并发服务中还需考虑其他请求的排队时间，因此单请求上的最优长度只提供了一个起点。

同一个“减少候选”的动作可以发生在三个阶段。[HCSpec](papers/2026.acl-long.353-hcspec.md) 让靠近前端的关键位置得到更强的草稿模块，后段使用较轻的计算。[HeteroSpec](papers/2026.acl-long.589-heterospec.md) 根据上下文信号选择本轮树形与预算。[ValuSpec](papers/2610.31338-valuspec.md) 在树已经构造后才筛掉不太可能进入目标贪心路径的节点。只有在相应开销发生之前作决定，才能省去那一部分计算。[位置与上下文预算](topics/heterogeneous-budget-allocation.md)分别比较这些决策的输入和可省成本。

草稿本身也能复用目标模型。[分组件自投机](papers/2605.01106-component-aware-self-spec.md)用部分组件快速产生候选，保留完整网络作最后验证。[SoloSpec](papers/2612.23239-solospec.md)在同一套冻结权重上切换注意力可见范围与低秩适配器，把本轮验证和下轮并行预测合入一次前向。这样可以少读一次权重，下一轮却要在本轮尚未确认时开始预测。论文通过更换调度时保留或重新训练适配器的对照，显示了训练所见条件对合并效果的影响。

把决策扩展到整个批次，还会出现单个请求无法观察的代价。例如代码补全多验证八个位置，自己能多输出几个词，旁边的问答请求却同样多等了一轮中的新增时间。[Cadence](papers/2612.04294-cadence.md) 把这种额外等待纳入调度。对多轮智能体，[ORAS](../KVCachePD/papers/2612.31797-oras.md) 则利用等待恢复完整历史的时间，仅用仍留在显存的片段起草。判断这些策略时，需要一起看服务器的总产出、每类请求的延迟及整项任务何时完成，详见[负载感知调度](topics/load-aware-speculation.md)。

在设备上，减少送验位置要经过两次转换才能体现为延迟收益。调度器必须赶在对应计算发生前作出选择，执行引擎还要将缩短的前缀变成更小的矩阵或计算图。[BudgetSpec](papers/2612.17739-budgetspec.md) 在生成草稿词之前估计哪些位置值得投影到完整词表，并将打包后的结果直接交给采样内核。若只增加筛选而仍计算完整词表，原文消融观察到步时上升。

### 3.7 从模型输出到可复用状态

目标模型完成并行前向后，每个候选位置都可能已经占用键值缓存。验证选出前缀后，调度器必须将下一步可见的历史限定在获选路径上。对标准注意力，可以保留对应位置并回收其他槽位。对递推层，末状态已经混入整个试算过程的信息，单纯缩短序列长度很难恢复中途的状态。[TurboDecode](papers/2612.43779-turbodecode.md) 和 [SpecLA](papers/2607.16673-specla.md) 由此将状态恢复与验证算子的设计联系起来。

[Uno](papers/2612.33910-uno-hybrid.md) 的混合架构研究给出了另一种空间与时间交换。验证时从已提交状态出发，逐行算出输出却不逐行保存完整矩阵。边界确定后，仅沿通过的部分重放递推，并使短卷积窗口与之对齐。减少临时矩阵会释放显存，重放和额外的状态传送也必须计入轮时延。[腾讯 DSpine2 插件](implementation/dspine2.md)展示了独立草稿器如何通过行号选择与同一个已确认前缀相符的状态。对照这两种实现思路，重要的是验证结束时究竟有哪些信息会成为下一轮可见的历史。

### 3.8 推理引擎中的执行路径

下表依据 vLLM 的 `llm_base_proposer.py:511` 和 SGLang 的 `eagle_worker_v2.py:671` 附近调用路径整理。两套实现的术语不同，关键交接点在于候选、提议概率以及已经确认的长度分别由谁产生。

| 步 | 做什么 | vLLM 对应 | SGLang 对应 |
| --: | :-- | :-- | :-- |
| 1 | 判定是否开投机、开哪种 | `speculative_config` | `get_spec()` |
| 2 | draft 采样 | `_sample_draft_tokens` | `draft_forward` |
| 3 | 组装验证输入 | `propose` + `draft_probs` 装配 | `build_eagle_verify_input` |
| 4 | 并行验证 | `rejection_sample` | `eagle_sample` |
| 5 | 接受/拒绝、写回 KV | `_rejection_*` kernel | `verify_tree_greedy_func` / sampling kernel |
| 6 | 记录指标 | `metrics.py` | 调度侧统计 |

[vLLM 分册](papers/vllm-implementation.md)与 [SGLang 分册](papers/sglang-implementation.md)进一步区分了确定性提议与随机提议的概率传递路径。

---

同一轮的逻辑提交与物理状态也可能暂时分离。[静态图上的树验证](papers/2611.35587-in-call-kv-repair.md)在下一次目标调用的前几行重建因分支选择而错位的键值，剩余位置才用于新树。[SplitVerify](papers/2611.39543-splitverify.md)则在主存与显存分担历史读取，按各分区的归一化质量恢复全量注意力。跨网络执行时，[SpecRelay](papers/2611.18963-specrelay.md)允许边缘设备提前发送下一棵树，由云端核对依赖的前缀是否真的成立。三者分别付出修复行、主机算力和在途失效的代价，详见[跨设备验证](topics/heterogeneous-verification.md)。

### 3.9 专家路由改变了并行验证的成本

候选共享前缀，并不保证它们会使用相同的前馈权重。混合专家模型中，同一层的每个位置只访问少量专家，一批候选却需要读取它们的并集。[验证成本分解](papers/2612.47734-moe-verification-cost.md) 在固定输入下比较真实路由与强制共享专家的目标前向，再把接受不足、起草时间和引擎开销分别放回。作者在 Qwen3.6 的单序列 MTP 对照中观察到，扩大验证宽度使稠密和稀疏目标每轮都多产生约一个词元，实际速度的变化方向却相反。

专家驻留位置会改变改善空间。若权重主要放在主机，继续起草几个暂时不参与验证的词元，可以帮助缓存预测哪些专家即将再次被访问。将其直接送给目标验证反而可能增加传输。若全部权重已经驻留，批内其他请求的路由又会改变多一个节点的边际成本。有关选择树形、预测驻留与删减专家对输出规则的不同影响，见[专家路由与验证预算](topics/moe-routing-and-verification.md)。

### 3.10 在完整验证结束前启动下一轮

一条候选链即将通过几个词、目标会在其后补出哪个词，通常到验证结束时才知道。若草稿器必须等这两个结果，起草和验证的时间就沿同一串行路径相加。若能提前覆盖几种结局，命中的下一段草稿便可以直接使用。代价是为没有发生的结局也付出了计算。

[D3D](papers/2611.06425-d3d.md) 让独立草稿器在另一张卡上同时准备若干种后续，减少对本轮目标特征的等待。[DStream](papers/2612.46599-dstream.md) 在另一块设备上利用逐层到达的特征，保留更多目标信息，但必须付出传输与对齐成本。[Spec-MK](papers/2612.30452-spec-mk.md) 则尝试把两项计算安排到同一 GPU 的不同计算单元。若目标计算块分配不均，分出少数单元后最长的队列可能仍然不变。再分走一些单元，最长队列多一个完整计算块，原本用于隐藏起草的收益便可能消失。

[FuseSpec](papers/2612.37709-fusespec.md) 将验证行和若干组下一轮查询一起送入目标主干，只有查询行使用草稿适配器。假设预先准备了从第一位和第三位继续的两组查询，目标却只确认前两位。从第三位继续的分支已经读入一个错误前缀，需要丢弃。从第一位准备的查询中仍有与真实边界重叠的后缀，经过重新对齐和校正可以提供较短的草稿。于是提前计算的价值既与完整命中有关，也与猜错后还有多少计算可以恢复有关。

循环网络还允许在同一组权重的不同深度交错安排多个词元。[LoopLattice](papers/2612.33353-looplattice.md) 在前一块尚未执行完全部循环时，按各位置已经获得的最深表示启动下一块。[CASS](papers/2612.46493-cass.md) 研究哪些候选提早一轮计算会缩短最终完成时间。某个高概率位置即使提前完成，若仍要等待尚未完成的前驱，它就没有改变关键路径。沿四个位置和四次循环逐步展开这一依赖，见[循环语言模型的自投机](topics/looped-self-speculation.md)。

### 3.11 训练时怎样估计一条路径的价值

单个位置的接受概率容易估计，连续通过多步却要求每一步都在正确的前缀上评估。设固定起点下目标与草稿的条件概率为 $p_i$ 和 $q_i$。对于经典抽样链，一条具体前缀 $x_{1:d}$ 被提出并全部通过的概率为

$$
\prod_{i=1}^{d}
\min\{p_i(x_i\mid x_{<i}),q_i(x_i\mid x_{<i})\}.
$$

将它对长度为 $d$ 的前缀求和，就得到至少连续通过 $d$ 步的概率。再对所有可能深度求和，得到期望接受草稿数。这条等式也给出了两种获取训练样本的方式。

[REAL Loss](papers/2611.14399-real-loss.md) 沿已有目标轨迹计算，每一步乘以 $\min(1,q_i/p_i)$。目标采样已有的 $p_i$ 与这个比例相乘，恰好恢复上式中的最小值。优点是同一批目标轨迹可以重复使用。[D-REAL](papers/2611.10432-d-real.md) 从当前草稿分布出发，沿自己实际产生的路径使用 $\min(1,p_i/q_i)$。这样能直接观察草稿容易走到的错误前缀，但也要取得这些前缀上的目标预测。草稿参数一旦变化，抽到哪条路径的概率也会变化。对期望求导时，固定样本后只对通过率求导会漏掉这一项。两项工作围绕同一个接受量，差别在于抽样、监督和梯度的来源。

在模型训练与服务之间，还要选择什么时候刷新监督。[TorchSpec](papers/2612.40677-torchspec.md) 将目标特征生成和草稿更新安排给不同的设备组，利用冻结目标的特征在若干次更新间仍然有效的性质。若目标本身也在强化学习中变化，[DStreamer](papers/2612.04814-dstreamer.md) 则把每轮使用的策略固定在相应版本，区分提高草稿命中率的信号和更新目标策略的任务奖励。对这一类系统，除生成阶段的速度，还要计入特征生产、传输、重新对齐及同步等待。

上述目标决定同一条轨迹的哪些位置值得学习。另一个约束是训练集覆盖了哪些起点。[少样本提示扩充](papers/2612.46107-few-seed-prompts.md) 在相同轨迹数量下比较重复采样与增加问题种类，发现同题回答的草稿梯度方向更为相近。针对少量真实请求，让教师组合不同种子任务可以覆盖新的前缀。原文进一步配平回答词元预算，仍观察到适应收益。对于真实流量，新增问题是否覆盖后续业务中的分歧位置，以及生成成本需要多少次服务才能收回，仍是独立问题。

## 4. 实验设置与跨系统比较

各项结果保留原论文的实验条件。空白项表示该表未收录相应测量。

| 系统 | 年份/出处 | 族 | 草稿来源 | 训练 | 拓扑 | 报告加速比 | 条件 | 证据 |
| :-- | :-- | :-- | :-- | :-- | :-- | :-- | :-- | :-- |
| Leviathan / Chen | 2023 | I | 独立小模型 | 预训练 | 链 | 2–3× | T5-XXL、同族 draft | 背景（未设分册） |
| **SpecInfer** | 2023–24 | I | 多 SSM | 用现成 | 树 | 分布式 1.5–2.8×；offloading 2.6–3.5× | 单机/多机；A10 24GB | [分册](papers/2305.09781-specinfer.md) |
| **Medusa** | 2024 | II | 并行头 | 训头 | 树 | Medusa-1 >2.2×；Medusa-2 2.3–2.8× | Vicuna-7B/13B、batch=1 | [分册](papers/2401.10774-medusa.md) |
| **Lookahead** | 2024 | III | Jacobi 轨迹 | 免训练 | n-gram | 1.5–2.3×；MT-Bench 7B 1.8×；8 卡 4× | A100/3090、代码任务 | [分册](papers/2402.02057-lookahead.md) |
| **EAGLE-1** | 2024 | II | 特征自回归 | 训头 | 静态树 | LLaMA2-70B 2.7–3.5× | T=0、batch=1 | [分册](papers/2401.15077-eagle-series.md) |
| **EAGLE-2** | 2024 | II | 特征自回归 | 训头 | 动态树 | 3.05–4.26× | T=0、三系列模型、六任务 | 同上 |
| **EAGLE-3** | 2025 | II | 多层特征 + 直接 token | 训头（8× 数据） | 动态树 | 3.0–6.5× | 五任务、chat+reasoning | 同上 |
| **EAGLE-3 @ SGLang** | 2025 | II | 同上 | — | 链（链长 3，不用树） | 1.38× 吞吐（batch=64）；2.36× 吞吐（batch=1） | 1×H100、LLaMA3.1-8B、MT-Bench | 同上（Table 3/4） |
| **MagicDec** | 2024–25 | I/自投机 | 稀疏 KV 自投机 | 免训练 | 链 | 最高 2.51× | 长上下文、batch 32–256、8×H100 | [分册](papers/2408.11049-magicdec.md) |
| **RheoSampling** | 2026 | II+验证 | EAGLE-3 官方 draft | 不重训 | 动态树 | τ 5.04→5.25；加速 2.84→2.93× | T=1.0、单 A6000、树 60/8 | [分册](papers/2609.21827-rheosampling.md) |
| **DARTree** | 2026 | IV+校正 | DFlash/扩散块 + Domino correction | 不重训 | 路径校正树 | GSM8K 9.73×；τ=12.97 | Qwen3-4B、T=0、batch=1、RTX 6000 Ada、B=64 | [分册](papers/2608.13524-dartree.md) |
| **DLite** | 2026 | II/IV 交叉 | target hidden-state + 局部块草稿 | 两段蒸馏 | 块 + 顺序头 | SWE-Bench 2.74×；τ=3.19 | Qwen3-8B、H800、K=7、相对本地 AR | [分册](papers/2610.23787-dlite.md) |
| **SpecStream** | 2026 | serving 系统 | Draft 与 Target 共卡 | 使用现成模型 | 流式多-query 验证 | vs TriForce 1.41×/1.32×；vs SD+Offload 1.44×/1.62× | 2×A800 PCIe、8 并发汇总；长输入仍逊于 GPU-resident SGLang | [分册](papers/2609.33184-specstream.md) |
| **HSD** | 2026 | verifier | 现有 draft | 不改 draft | 分层序列验证 | 32.52 / 27.48 / 12.33 tokens/s | Qwen2.5-72B/0.5B、1×H20、T=1；GSM8K/HumanEval/CNN-DM；相对 tokenwise +3.3–4.4% | [分册](papers/2601.05724-hsd.md) |
| **Delayed Tree Expansion** | 2026 | tree 拓扑 | 独立 i.i.d. draft | selector 需训练 | trunk 后动态分支 | 平均 16.69 vs 15.89 tokens/s | 三模型、五数据集、八采样设置；2×A100；Llama 子项回退 | [分册](papers/2602.16994-delayed-tree.md) |
| **CaDDTree** | 2026 | 成本感知树预算 | DFlash 块草稿 | 不新增训练 | 每轮按成本选树大小 | 不报单一加速倍数；多数配置贴近/优于 DDTree 网格 oracle | Qwen3-4B/8B、8×A800；PyTorch tree attention 与快速 AR/DFlash kernel 条件不同 | [分册](papers/2606.01813-caddtree.md) |
| **TLAR** | 2026 | 检索式候选来源 | 当前生成历史 + SmallDraft | 免训练控制器 | 匹配后缀并入 target 验证树 | Qwen B=1/32 +8.3%/+7.6%；Mistral +4.1%/+3.5% | 单张 B200、1024 输出 token、代码任务；Qwen 512-token 输出略慢 | [分册](papers/2610.07350-tlar.md) |
| **vLLM** | 2026 | 框架 | EAGLE/MTP/DFlash/standalone | 取决 draft | 链/树 | 本分册不报 | commit 2b85d9cb | [分册](papers/vllm-implementation.md) |
| **SGLang** | 2026 | 框架 | EAGLE/MTP/DFlash | 取决 draft | 链（topk=1）/树 | 本分册不报 | commit 2a08e261 | [分册](papers/sglang-implementation.md) |

### 4.1 对照基线决定加速比的含义

[Sequoia 表 1](papers/2402.12374-sequoia.md) 在 A100 上使用 Llama2-7B 与 Llama-68M，测试 C4 贪心解码，树大小为 128、深度为 10。作者对同一配置给出两个加速比。相对 Hugging Face 增量解码为 4.04 倍，涵盖了并行验证、树结构和实现路径的总体差异。相对已经采用树验证的 SpecInfer 为 1.17 倍，更接近两套树系统之间的增量收益。若要进一步解释采样规则本身的贡献，论文图 4 提供了固定树形、改变验证方法与温度的对照。

### 4.2 代表实验的条件与结果

| 条件 | 数字 | 出处 |
| :-- | :-- | :-- |
| LLaMA2-Chat 70B、T=0、MT-Bench | EAGLE 2.7–3.5×；EAGLE-2 3.51× | EAGLE / EAGLE-2 |
| LLaMA3-Instruct 8B、T=0、MT-Bench | EAGLE-2 3.46×，τ 4.53 | EAGLE-2 |
| Vicuna-7B、batch=1 | Medusa-1 >2.2×；Medusa-2 2.3–2.8× | Medusa |
| LLaMA-2-7B、MT-Bench、A100、FlashAttention | Lookahead 1.8× | Lookahead |
| 8 卡、ClassEval、强扩展 | Lookahead 4× | Lookahead |
| LLaMA-65B/OPT-30B、单机/多机 | SpecInfer 1.5–2.8× | SpecInfer |
| OPT-13B/30B、单 A10 24GB、vs FlexGen | SpecInfer 2.6–3.5× | SpecInfer |
| LLaMA-3.1-8B、长上下文、batch 32–256、8×H100 | MagicDec 2.51× | MagicDec |
| LLaMA-3.1-8B、S≥4000 | 加速随 batch 上升 | MagicDec |
| LLaMA-3.1-8B、S<4000 | 加速随 batch 下降 | MagicDec |
| 1×H100、LLaMA3.1-8B、MT-Bench、链长 3 | EAGLE b=24 0.93×；EAGLE-3 b=64 1.38× | EAGLE-3 Table 3 |
| 1×H100、batch=1、MT-Bench | 158.34 → 373.25 tokens/s（2.36×） | EAGLE-3 Table 4 |
| T=1.0、单 A6000、树 60/8 | RheoSampling τ 5.04→5.25；2.84→2.93× | RheoSampling |
| T=1.0、Vicuna-13B | Rheo τ 5.75→5.89；3.37→3.43× | RheoSampling |
| Qwen3-4B、T=0、batch=1、RTX 6000 Ada、GSM8K | DARTree τ=12.97；9.73× vs local AR | DARTree Table 1 |
| Qwen3-8B、T=0、H800、K=7、SWE-Bench | DLite τ=3.19；2.74× vs local AR；DSpark 1.60× | DLite Table 3 |
| Qwen3/InternLM2.5、2×A800 PCIe、8 并发、CPU KV offload | SpecStream vs TriForce 1.41×/1.32×；vs SD+Offload 1.44×/1.62× | SpecStream §5.2.2 |

MagicDec 报告的 2.51 倍加速对应长上下文与大批量负载，EAGLE-3 的 6.5 倍取自五项任务中的最高结果。前者考察历史读取占主导时的收益，后者描述特定任务和配置下的表现。要比较两种草稿方案的效率，还需统一目标模型、上下文长度、批量、采样规则和基线实现。

---

## 5. 上下文长度、温度和并发量的交互

### 5.1 温度改变了两个分布的重叠

对单候选精确采样，接受概率为 $\sum_x\min(p(x),q(x))$。升温后目标分布通常更平缓，实际重叠量还取决于草稿是否同步变化、支持集是否截断，以及如何从多个候选中选择分支。对确定性提议，接受概率就是目标给该候选的质量。对随机提议，即使某个词元本身的概率很低，草稿与目标对它的概率接近时，抽到后也可能被接受。两类提议因而会呈现不同的温度曲线。

### 5.2 批量增大时，额外位置如何竞争资源

小批量解码中，读取整套权重只服务少量位置。并行验证增加每次读取能服务的位置数，新增计算可能只引起有限的耗时增长。并发增加后，常规解码本身就能在多个请求间共享权重读取，候选位置需要占用更多计算与缓存容量。在此条件下缩短草稿可能提高整体吞吐，即使它降低了单轮产出。

### 5.3 长前缀改变带宽分配

[MagicDec](papers/2408.11049-magicdec.md) 分析了另一种负载。随着每个请求的历史增长，读取历史键值的流量可能超过读取模型权重的流量。若多个候选位置能够复用相同的前缀读取，验证又有机会减少每个输出词元对应的历史访问量。分组查询注意力减少了需要保存的键值头数，因此这一转变发生的序列长度还随模型结构而变。不同硬件上的计算与带宽比、缓存布局及可利用的并行度共同决定转折位置。

## 6. 失效机制与证据范围

### 6.1 局部接受规则对长序列的影响

即便草稿和目标的原始分布完全相同，将草稿限制为概率最高的少数词元并重新归一化，也会降低两者的重叠量。正确的拒绝校正可以恢复目标分布，代价是部分路径提前结束。若放宽校正以追求更长路径，输出变化还可能沿后续前缀累积。[SecureSD](papers/2610.08678-secure-sd.md) 在所测宽松验证设置中观察到，部分安全任务的归一化保留率早于通用任务表现下降。这里的 PRR 衡量草稿与目标之间的性能差距保留了多少，解释时需同时给出两端的基准表现。

### 6.2 不同失效现象的区分

| 观测 | 可能机制 | 有辨别力的对照 |
| --- | --- | --- |
| 长输入接受长度下降 | 局部草稿遗漏远处信息 | 固定模型与验证规则，比较局部窗口和[检索头复用](papers/2612.45079-lend.md) |
| 接受长度增加而吞吐下降 | 起草、验证或搬运开销增加 | 在同一负载下分解[每轮执行时间](topics/systems-throughput-latency.md) |
| 结构化输出的接受率变化 | 语法约束改变候选集合和统计分母 | 分开记录被规则排除的位置和进入[目标验证](topics/verification-acceptance.md)的位置 |
| 更换目标后远端位置更早失败 | 词表边界、特征空间或分布发生变化 | 分别比较[词元对齐、特征适配](topics/draft-reuse-and-verification.md)与逐位置接受率 |
| 随机采样路径缺少草稿概率 | 提议方式与验证器要求不一致 | 对照 [vLLM](papers/vllm-implementation.md) 与 [SGLang](papers/sglang-implementation.md) 的具体分支和配置 |

## 7. 投机解码与相邻研究方向

### 7.1 模型变化与训练成本

草稿器迁移到新的目标时，词表、隐藏表示和输出偏好都可能变化。[RelaySpec](papers/2612.46444-relayspec.md) 在原有融合层之前学习新的表示映射，连续的线性变换可以在部署前合并。若微调主要改变表达方式，映射有机会恢复旧草稿的用途。若目标已学会新的解题行为，重建中间表示并不能自动教会草稿选择新的延续。G-MTP 的领域适配对照说明了重新蒸馏的价值。[草稿复用与验证](topics/draft-reuse-and-verification.md)进一步比较了分词边界、表示迁移与输出分布的变化。

[FLASHLight](papers/2612.46042-flashlight.md) 关注低比特草稿造成的连续误差。即使单个词的平均误差较小，关键位置上的一次次序翻转也会使整段验证提前终止。[GGUFlash](papers/2612.48743-gguflash.md) 则把目标检查点、缓存精度、归约次序和抽样方式纳入参照，研究实际执行怎样保持逐词一致。前者影响候选效率，后者影响能否复现同一条生成轨迹。两者都与[模型量化](../QuantizationEdge/report.md)有关。

草稿训练也有自己的成本结构。若每条长样本只在少量起点训练短窗口，发起查询的行数会远小于历史键值的数量。[Split-KV](../TrainingInfra/papers/2611.05926-split-kv.md) 将较长的历史分片，交换较短的查询与注意力结果。与推理期间裁剪历史相比，它保留了所有允许访问的键。特征生成与训练过程怎样搭配，见[训练基础设施](../TrainingInfra/report.md)。

### 7.2 扩散生成的参照过程

[扩散草稿研究](topics/diffusion-drafters.md)把并行预测能力引入自回归解码。若扩散模型只提出词元，最终约束来自自回归目标。若扩散模型自己生成文本，则可以尝试提前计算之后的去噪步骤。[SPOT](papers/2610.22543-spot.md) 预测下一步提交的位置，[CD-Spec](../../LLM/DiffusionLM/papers/2612.49068-cd-spec.md) 用暂定离散读出提前启动下一块。能否使用已经完成的计算，取决于下一步所需的条件有没有变化。

另一类方法有意改变生成规则。[PV-Decoding](papers/2026.findings-emnlp.2228-pv-decoding.md) 暂填中等置信度的词，下一轮再决定是否撤回。由于临时内容已改变相邻位置的双向注意力，撤回本身无法确保原轨迹。以自回归模型为质量参照的 [PoE-Bridge](papers/2606.08048-poe-bridge.md) 使用有限候选做重要性重采样，候选没有覆盖的延续也无法靠重加权恢复。比较这些方案，需要说明原生成过程、允许改变的部分，以及任务质量和时间怎样测量。

### 7.3 视觉、语音与动作的历史条件

多模态交互要求确定输入何时可见。长视频中，草稿器可以查询此前的所有画面，瓶颈在于重复读取。[SparseDFlash](papers/2612.30324-sparsedflash.md) 利用低分辨率索引找出相关片段，再读取相应的原始键值。多轮屏幕操作中，新截图可能已经取代旧页面，[VistaSpec](papers/2612.14598-vistaspec.md) 需要考虑旧画面经目标特征和草稿自身历史进入预测的两条路径。流式语音则有尚未到达的输入，[Speculative Listening](papers/2611.06982-speculative-listening.md) 利用两段音频到达之间的空闲时间准备可能的后续，真实观察到达后再决定哪些工作有效。

模态还决定了可接受的误差应当怎样定义。[VSpark](papers/2611.22666-vspark.md) 用动作相似性帮助草稿从被拒绝的分支提取线索，最终仍按目标贪心选择提交。语音合成中的 [RAPID](papers/2612.36890-rapid.md) 则允许最终单步分布在散度预算内变化。前者的运动相似性影响候选，后者的偏移预算改变输出。评价真实效果还要分别观察机器人闭环中的动作执行与语音的可懂度。[多模态投机解码](topics/multimodal-speculation.md)将这些条件与视觉生成中的近似验收并列比较。

## 8. 固定版本源码中的采样概率与拒绝验证

### 8.1 EAGLE 官方代码对 top-K 下 draft 概率的处理

在 [EAGLE 固定版本](https://github.com/SafeAILab/EAGLE/tree/cb7e0841fe0c206c6ed74a197ad5e2a1f13f5a2b) 中，树形评测和另一套模型接口使用了不同的概率输入。树形评测由 `eagle/model/ea_model.py:270,452` 等位置调用验证函数，评测入口还包括 `gen_ea_alpha_llama2chat.py:87` 与 `gen_ea_alpha_vicuna.py:93`。[utils.py 第 398–399 行](https://github.com/SafeAILab/EAGLE/blob/cb7e0841fe0c206c6ed74a197ad5e2a1f13f5a2b/eagle/model/utils.py#L398-L399) 将当前候选的提议概率设为 1，再计算目标概率与该值之比。另一条路径在 [modeling_eagle.py 第 1427 行](https://github.com/SafeAILab/EAGLE/blob/cb7e0841fe0c206c6ed74a197ad5e2a1f13f5a2b/eagle/modeling_eagle.py#L1427) 从候选概率张量取值。

对确定性候选 $d$，单候选接受概率是 $p(d)$。若改用按 $q$ 随机抽样的候选和相应校正，平均接受概率为 $\sum_x\min(p(x),q(x))$。两者的相对大小取决于实际分布。若 $q$ 与 $p$ 完全相同，随机提议可以全部接受。如果 $q$ 把大量质量分给目标极少选择的其他词元，确定性首选反而可能更有利。多分支树还需考虑拒绝后的剩余分布以及其他分支的可达性。

### 8.2 SGLang 固定版本中的 topk=1 拒绝采样

[SGLang 实现分析](papers/sglang-implementation.md)追踪了提交 `2a08e261` 中提议概率从生成到使用的过程。`eagle_worker_v2.py:178–180` 将拒绝采样限制为单链。满足这一条件并采用随机采样时，第 727–733 行构造 `draft_probs`，由 `eagle_info.py:35,162` 定义的起草与验证输入传递。这个限制使每个位置都对应一个确定前缀，验证器可以将该位置的提议分布与目标分布逐项配对。

验证端在 `eagle_utils.py:947` 选择链式采样内核，第 1000–1013 行检查概率是否存在、词表维度是否一致，第 1032–1038 行将均匀随机数、目标概率与提议概率传入内核。若走第 951–959 行的目标侧树采样路径，候选用于提前算出可能访问的前缀，验证器直接使用目标分布采样。由此可见，解释草稿概率字段的作用，需要先确定候选怎样产生，再确认运行时选择了哪一种采样规则。

[vLLM 的对应实现](papers/vllm-implementation.md)进一步将草稿采样方式和验证方式拆为两个配置项。对照两个引擎时，共同的比较单位是一次具体请求实际采用的分支及其输入条件。上述结论限定在列明的源码版本，相关问题记录未给出足以确认引入该功能的提交关系。

## 9. 研究分歧与开放问题

投机解码把逐词生成中的顺序依赖集中到几个关键位置。起草阶段估计尚未确定的前驱，验证阶段恢复目标规则，执行阶段则将已经确认的结果转化为下一轮可用的状态。近年的研究分歧在于哪一种依赖最值得优先消除。高重复文本可能只需廉价的历史检索，开放式续写往往需要更细致的分布建模，混合架构还需承担恢复递推状态的成本。

区分草稿器的贡献和系统实现的贡献，需要两组互补证据。固定验证器与节点预算，更换候选来源，可以观察到达各位置的概率如何变化。固定候选轨迹，更换缓存、验证与调度实现，则有助于解释单轮耗时。真实服务还有一个尚未充分解决的问题，当长短请求混合到达时，调度器能否用较低的测量成本判断下一份计算预算应交给当前候选还是等待中的请求。

本文实验数据取自论文和官方报告，实际阅读版本见[来源清单](sources/MANIFEST.md)。关于不同输出保证的形式化条件，见[验证专题](topics/verification-acceptance.md#6-分布保证轨迹一致与经验质量)。

## 10. 术语与延伸阅读

### 10.1 术语对照

| 中文 | 英文/缩写 | 一句话解释 |
| :-- | :-- | :-- |
| 投机解码 | speculative decoding (SD) | 草稿 + 并行验证的加速范式 |
| 草稿模型 | draft model / drafter | 产生候选的便宜模型 |
| 目标模型 | target model / verifier | 做最终验证的大模型 |
| 接受率 | acceptance rate | 被接受草稿 / 提议草稿 |
| 平均接受长度 | mean acceptance length (τ) | 每轮平均接受的草稿词元数。部分论文另将目标补出的词元计入产出 |
| 拒绝采样 | rejection sampling | `min(1,p/q)` 接受 + 残差重采 |
| 典型接受 | typical acceptance | Medusa 的阈值接受（有损） |
| 动态草稿树 | dynamic draft tree | 按上下文/置信度建树 |
| 树注意 | tree attention | 一次前向验证整棵树 |
| 前缀依赖 | prefix dependency | 草稿是否依赖前一个草稿 token |
| 有界风险 | risk-bounded | 分布偏移受控但非严格等价（见 [验证专题 §6](topics/verification-acceptance.md#6-分布保证轨迹一致与经验质量)） |
| 稀疏 KV | sparse KV | 只保留部分 KV 做 draft |
| 临界序列长度 | critical/inflection sequence length | 投机收益随 batch 反转的分界 |
| 逐位置接受率 | per-position acceptance rate | 第 j 个草稿位置的历史接受率 |

---

## 深度阅读导航

从 [DFlash](papers/2602.06036-dflash.md) 到 [DSpine](papers/2609.36173-dspine.md) 和 [DSpine2](papers/2612.42290-dspine2.md)，可以连续追踪块内并行、前驱信息和混合架构的历史访问。将最后一篇与[腾讯插件执行路径](implementation/dspine2.md)对读，能看清论文中的前缀长度怎样对应到代码里的状态行。若关注验证侧，可从 [Sequoia](papers/2402.12374-sequoia.md) 进入 [PASTree](papers/2612.38485-pastree.md)、[PA-Tree](papers/2612.47627-pa-tree.md) 与 [TreeStack](papers/2612.44947-treestack.md)，分别比较路径相容性、随机抽样与状态内存。原文版本和实现依据见[来源清单](sources/MANIFEST.md)。

### 逐篇精读入口（按研究环节）

| 想理解的问题 | 推荐阅读 |
|---|---|
| 草稿来源与结构怎样演进？ | 先读 [Medusa](papers/2401.10774-medusa.md) 的并行头与 [EAGLE 系列](papers/2401.15077-eagle-series.md) 的特征级自回归；再对读 [DSpark](papers/2607.05147-dspark.md) 的后置顺序头与 [DSpine](papers/2609.36173-dspine.md) 的逐层前驱注入，理解块式并行怎样恢复因果依赖；最后看 [UBTree](papers/2609.39972-ubtree.md) 如何把备选 bigram 边扩展成树。总路线见[算法家族谱系](topics/algorithm-families.md)与[草稿侧专题](topics/draft-side-and-training.md)。 |
| 草稿怎样训练，优化什么？ | 先对照 [D-PACE](papers/2605.18810-dpace.md) 的块内动态位置权重、[D-PAL](papers/2610.28355-dpal.md) 的全分布接受信号与[长 CoT 位置诊断](papers/2610.30644-long-position-acceptance.md)的跨生成位置测量；再读 [AdaSPEC](papers/2510.19779-adaspec.md) 的选择性蒸馏、[Attention Drift](papers/2605.09992-attention-drift.md) 的表征归一化、[VSD](papers/2602.05774-vsd.md) 的路径目标、[Acceptance-Aware Training](papers/2609.24150-acceptance-aware-training.md) 的窗口接受长度、[EDR](papers/2610.10411-expected-decoding-rounds.md) 的全序列轮数，以及 [TTS](papers/2605.09329-test-time-speculation.md) 的单轨迹在线适应和 [TLT](papers/2511.16665-tlt-adaptive-drafter.md) 的 RL rollout 内更新。 |
| 树形验证如何选树、遍历并保证正确？ | 从 [SpecInfer](papers/2305.09781-specinfer.md) 看树 mask 与共享前缀；读 [Sequoia](papers/2402.12374-sequoia.md) 看预算内树形与硬件映射；用 [UBTree](papers/2609.39972-ubtree.md) 比较并行 bigram 边如何服务多路径候选，再读 [Traversal Verification](papers/2505.12398-traversal-verification.md) 与 [Exit-Guided](papers/2610.11750-exit-guided-tree-verification.md) 区分遍历、固定树上限与执行成本；最后对照 [HSD](papers/2601.05724-hsd.md)、[RheoSampling](papers/2609.21827-rheosampling.md) 和有损的 [Approximate SD](papers/2608.03447-approximate-sd.md)。 |
| target 的算子与状态怎样决定真实成本？ | [SpecLA](papers/2607.16673-specla.md) 展示线性注意力状态上的链/树验证与 accepted-state 恢复；再读固定版本 [vLLM](papers/vllm-implementation.md)、[SGLang](papers/sglang-implementation.md) 代码路径，并进入[吞吐、延迟与算子专题](topics/systems-throughput-latency.md)。 |
| 并行块草稿怎样恢复依赖、覆盖备选路径？ | 从 [DFlash](papers/2602.06036-dflash.md) 的位置独立草稿出发，对照 [DSpark](papers/2607.05147-dspark.md) 的后置顺序头、[DSpine](papers/2609.36173-dspine.md) 的层内前驱注入和 [UBTree](papers/2609.39972-ubtree.md) 的并行 bigram 树构造；再接 [DARTree](papers/2608.13524-dartree.md) 与 [DFlow](papers/2609.06498-dflow.md)，比较候选路径校正和跨轮 verifier 状态复用。综合比较见[扩散交叉专题](topics/diffusion-drafters.md)。 |
| 内容重复时如何比较不同来源的草稿？ | 从 prompt lookup / n-gram 与模型草稿互补性进入，[Hybrid Spark](papers/2611.05611-hybrid-spark.md) 展示两者如何共享在线验证槽位；它承接 DSpark 与 adaptive verification，但正确性仍由 target verifier 提供。 |
| 拒绝边界能否成为研究变量？ | 先读接受率与位置训练路线，再读 [Adversarial Speculative Reasoning](papers/2611.05345-adversarial-speculative-reasoning.md)：它刻意让 drafter 在决策点被拒绝，让补出的词更可能在下一块开头写入缓存，需同时检查有限精度与长程任务边界。 |
| diffusion 的候选目标和保证怎样变化？ | 对读 [SPOT](papers/2610.22543-spot.md)（dLLM 自身的 commit-order speculation 与 coupled-noise exactness）和 [Speculative Diffusion](papers/2610.31819-speculative-diffusion.md)（AR target 下联合调去噪步数与单步分布宽松度），区分严格轨迹保持与有界偏移。 |
| MTP 训练为何能服务推测解码？ | [Soft-MTP](papers/2610.38331-soft-mtp.md) 从梯度分解解释标准 MTP 中的 self-distillation 信号，并指出小规模实验到前沿预训练的证据距离。 |

### 跨论文对照

| 研究环节 | 比较要点 |
|---|---|
| [草稿来源](topics/algorithm-families.md)与[结构化候选](topics/retrieval-and-structured-drafts.md) | 独立模型、特征、历史片段和语法约束分别提供哪些信息 |
| [草稿训练](topics/draft-side-and-training.md)与[块内条件化](topics/block-conditioning-and-horizon.md) | 为什么靠后的预测难以转化为连续接受，增加依赖会付出多少串行成本 |
| [长上下文起草](topics/long-context-drafting.md)与[跨模型复用](topics/draft-reuse-and-verification.md) | 区分三项同名 DSparse 工作，比较可迁移的参数和必须重新读取的状态 |
| [候选树构造与执行](topics/tree-construction-and-execution.md)与[接受规则](topics/verification-acceptance.md) | 从有限节点的分配追踪到剪枝后分布、拒绝校正和有限精度差异 |
| [循环模型自投机](topics/looped-self-speculation.md)与[扩散草稿](topics/diffusion-drafters.md) | 提前结束内部计算、并行产生候选和改变采样顺序各自需要何种验证 |
| [验证预算](topics/heterogeneous-budget-allocation.md)与[专家路由](topics/moe-routing-and-verification.md) | 将候选的边际价值与涉及的专家、权重驻留和计算资源对应起来 |
| [跨设备验证](topics/heterogeneous-verification.md)与[吞吐和延迟](topics/systems-throughput-latency.md) | 历史分区、传输和缓存修复如何影响单轮耗时与状态提交 |
| [负载与调度](topics/load-aware-speculation.md) | 区分单请求的加速、共享批次的等待和多轮工作流的完成时间 |
| [多模态投机](topics/multimodal-speculation.md) | 视觉、语音、视频与机器人动作使用哪些证据核对候选，哪些结果仍然可以修订 |

## 附录 A：相关拓展阅读

以下 legacy 文档是探索性补充材料，不单独支撑正文中的事实或实验判断；引用结论时以论文分册、固定版本源码和官方来源为准。

| 拓展阅读 | 主题 | 与本报告主线的关系 |
| :-- | :-- | :-- |
| [`speculative-classical-and-self.md`](legacy/speculative-classical-and-self.md) | 经典与自投机 | 与第 2–3 章的算法谱系相邻 |
| [`speculative-eagle-series.md`](legacy/speculative-eagle-series.md) | EAGLE 系列补充材料 | 论文编号和机制以 [EAGLE 精读](papers/2401.15077-eagle-series.md)为准 |
| [`speculative-stochastic-verification.md`](legacy/speculative-stochastic-verification.md) | 随机采样验证 | 与[验证专题](topics/verification-acceptance.md)相邻 |
| [`speculative-block-diffusion.md`](legacy/speculative-block-diffusion.md) | 块扩散和检索式草稿 | 与谱系 IV 相邻 |
| [`speculative-cascade-heterogeneous.md`](legacy/speculative-cascade-heterogeneous.md) | 级联与异构草稿 | 补充系统条件 |
| [`speculative-draft-training-2026.md`](legacy/speculative-draft-training-2026.md) | 草稿模型训练旧稿 | 旧版梳理；学习入口见[草稿侧与训练专题](topics/draft-side-and-training.md) |
| [`speculative-training-optimization.md`](legacy/speculative-training-optimization.md) | 草稿训练优化旧稿 | 有待核验/重复材料不再作主线依据；使用新的 draft-side topic 与 `papers/` 精读 |
| [`speculative-edge-cloud-hardware.md`](legacy/speculative-edge-cloud-hardware.md) | 端侧与硬件 | 补充部署条件 |
| [`speculative-domain-language.md`](legacy/speculative-domain-language.md) | 领域与语种 | 补充检索式或结构化输出场景 |
| [`speculative-multimodal.md`](legacy/speculative-multimodal.md) | 多模态投机 | 与当前自回归语言模型主线相邻 |
| [`speculative-systems-and-frameworks.md`](legacy/speculative-systems-and-frameworks.md) | 系统与框架 | 与 vLLM、SGLang 分册和吞吐专题相邻 |

---

## 来源与固定版本

**证据等级约定（单一主等级）**：

| 等级 | 含义 | 在结论中的用法 |
| :-- | :-- | :-- |
| `[精读原文]` | 固定论文版本并定位到支撑结论的正文；代码类须有 `仓库@commit:文件:行` | 每篇分册标出具体阅读范围；代码实现另标静态核验范围 |
| `[摘要级]` | 仅核验官方摘要/会议页/项目页，未通读正文 | 只用于“登记存在”，不进结论数字 |
| `[二手]` | 第三方解读、工程博客、周报 | 只作线索，不入对照表 |
| `[⚠️受限核验]` | 一手对象无法直接读取，只能由镜像或元数据辅助定位 | 仅用于说明来源限制，不独立支撑机制或实验结论 |

论文、技术报告和官方材料的实际阅读版本、章节表图定位与来源类型统一见[原文清单](sources/MANIFEST.md)；选入和暂不精读的边界见[选文说明](sources/CANDIDATES.md)。代码行为仅限报告及实现分册中明确列出的固定 commit 与文件范围；未列出的 attention backend/kernel 不视为已经源码核验。
