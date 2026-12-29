# 投机解码：随机采样与验证正确性（T>0 下的无损性边界）

> **历史资料**　本文保留早期研究记录。方法比较与当前结论见[投机解码综述](../report.md)，随机提议的分布条件见[验证原理](../topics/verification-acceptance.md)。

## 1. 动态树的选择与验证

建树分数决定候选的保留顺序，验证概率则要对应实际提议方式。若某个位置总是选取给定前缀下的首选词元，验证时可按确定性提议处理。若随机采样后再按候选取值剪枝，保留下来的样本可能已经偏离原始分布。RheoSampling 研究如何调整排序依据，使随机候选仍可按预定概率验证。Traversal Verification 研究遍历方向和序列验收。ARC-Decode 则考察允许一定偏差时可以获得多少额外收益。

## 2. 问题的准确表述

### 2.1 两个被混用的概率角色 **[精读原文]**

RheoSampling 把矛盾说得很清楚：**同一个 draft 概率分布被用于两件互相冲突的事**。

| 角色 | 用途 | 需要的性质 |
|---|---|---|
| **建树（构造/扩展/重排/剪枝）** | 决定哪些 token 进入树、树的拓扑长什么样 | 排序要稳定、要能反映"哪条路径更可能被接受" |
| **验证（接受/拒绝）** | 决定最终输出分布是否等于 $p$ | 必须使用草稿**真实采样分布**的概率 |

贪心解码关心目标首选是否出现在可达路径上。随机采样需要进一步考察提议与验收的联合概率。若实际提议为 $q$，在给定候选 $x$ 时，经典拒绝采样的接受概率为 $\min(1,p(x)/q(x))$。若候选保留概率依赖 $x$，剪枝后的分布通常发生变化，沿用剪枝前的概率就可能产生偏差。这一问题取决于具体的筛选与校正规则。

### 2.2 指标口径的陷阱 **[精读原文]**

vLLM 官方 *Per-Request Acceptance Metrics* 文档给出的定义即口径基准：

| 字段 | 定义 | 说明 |
|---|---|---|
| `mean_acceptance_length` | $1 + \text{num\_accepted\_draft\_tokens} / \text{num\_spec\_steps}$ | 每次验证步平均产出 token 数（**含**必得的 bonus token），范围 $[1, k+1]$ |
| `draft_acceptance_rate` | $\text{num\_accepted\_draft\_tokens} / \text{num\_draft\_tokens}$ | 被提议的草稿 token 中被接受的比例 |
| `acceptance_histogram` | 长度 $k+1$ 的稠密数组，下标 $j$ = "恰好接受 $j$ 个草稿 token"的步数 | 排除 bonus token |
| `num_draft_tokens` | 总提议草稿数，**已扣除被结构化输出约束作废的草稿** | 结构化输出场景下口径会变 |

两个指标的**分母不同**（一个按验证步、一个按提议 token），因此：

> **必须成对报告。** 例如"加深草稿树"通常降低 acceptance rate（多提议了低命中率的 token）却提高 mean accepted length（一旦命中就一次吃更多），只看其中之一都会得出相反的系统结论。

这一提醒在工程侧被反复强调（本报告原计划引用 Morph 的指标说明页，但该链接在核验时被 Vercel 安全检查拦截，见 §6 核验清单，故改用 vLLM 官方文档作为口径依据）。

---

## 3. 三条代表性解法

### 3.1 RheoSampling：双身份解耦（arXiv:2609.21827）**[精读原文]**

**基本信息**：Qiao Hu, Yepeng Weng, Bo Zhang, Takehisa Yairi；arXiv 2609.21827，v1 提交 2026-09-18。

**核心机制**

1. **混合采样**：每个扩展步分配 $K$ 个槽位
   - 前 $m$ 个：按 $q$ **确定性**取 top-$m$（lead tokens，保住高质量骨架）
   - 第 $m+1$ 个：从**残差分布** $\tilde q$（top-$m$ 之外的尾部）**采样**一个代表性 token $x_s$
   - 余下 $K-m-1$ 个：用剩余词表中排名最高者填充（fill tokens）
2. **同一个 token，两个概率身份**
   - 建树期用 **proxy 概率** $q_{\text{proxy}}(x_s) = \min\{q(x_m),\, z\}$，其中 $z = 1-\sum_{i=1}^{m} q(x_i)$ 为残差质量，$q(x_m)$ 为第 $m$ 个确定性概率
   - 验证期用**真实采样概率** $\tilde q(x_s)$
   - 由于 proxy 与 $x_s$ 的**取值无关**，$x_s$ 穿过全局剪枝的存活与否与它采到什么 token 独立——这是保住无损性的关键
   - 边界情形 $m=0$：取 $q_{\text{proxy}} = q(x_1)+\epsilon\ (\epsilon>0)$，把采样 token 锚在首位
3. **rheostat 参数 $m$**：$m$ 小 → proxy 大 → 采样 token 更易存活、随机探索更能落到实处，但确定性骨架变弱；$m$ 大 → 拓扑质量高，但采样节点可能被剪掉。$m$ 是"随机存活 vs 结构质量"的连续调节旋钮。
4. **稀疏分布实现**：softmax 前把 logits 截到 top-128、其余置 $-\infty$。只要**验证阶段使用同一截断分布**，无损性不受影响——这是一个容易被忽略的实现前提。
5. **RheoVerification（OT 验证）**：若 $x_s$ 存活，先用**真实采样概率**独立验证 $\min(1, p(x_s)/\tilde q(x_s))$；若被拒，用残差 $r=\text{norm}(\max(0,p-\tilde q))$ 在候选集上递归拒绝采样。作者论证 OT 方案比 RRSw（无放回递归拒绝采样）能取得更高的采样 token 接受率，因为它全局重分配质量、与 $p$ 的重叠更大。
6. **温度与建树解耦**：建树（扩展 + 重排）**不做温度缩放**，沿用原始 draft 概率排序；温度只作用于采样与验证阶段。理由：低温会破坏 token 相对排序的序信息。

**理论结果**

- **Theorem 1（无损性）**：对任意剪枝预算 $R \ge 1$ 与任意 token 序列 $\mathbf{Seq}$，
  $\mathbb{E}_{T_R}\big[\Pr(\mathrm{Rheo}(T_R)=\mathbf{Seq})\big] = p(\mathbf{Seq})$。
  证明难点在于**动态树本身是随机的**：$Y\sim\tilde q$ 同时决定自身取值和后续 fill tokens 的身份，进而影响更深节点的路径分数与剪枝结果，两层随机性强耦合。作者用**等价类分析**把随机树空间压缩为可处理类别。
- **Lemma 1（proxy 的必要条件）**：proxy 与 $\tilde q$ 独立是**必要但非充分**的，还必须满足排序下界 $q_{\text{proxy}} \ge q(x_{m+1})$；否则采样槽的存活仍依赖采样 token，无损性被破坏。论文给出反例：词表 $\{A,B,C\}$ 上 $q=\{0.5,0.3,0.2\}$、$K=3,m=1$ 时，用 $q_{\text{proxy}}=0.25$ 会让存活 token 被强制为 $B$（概率 1）而非 $\tilde q(B)=0.6$。

**实验（已公布的正文数字）** **[精读原文]**

设定：6 个 benchmark（Alpaca / GSM8K / HumanEval / MT-bench / Natural Questions / CNN-DailyMail），每个 80 题；target 为 Llama-3.1-8B-Instruct、Vicuna-13B-v1.3、DeepSeek-R1-Distill-Llama-8B；draft 全部使用官方 EAGLE-3 checkpoint、不额外微调；单张 A6000；默认 $T=1.0$；树宽 60、深度 8（沿用 EAGLE-3 设置）；3 个随机种子。

| 模型 | 采样方式 | 平均接受长度 $\tau$ | 端到端加速比 | $\tau$ 增益 |
|---|---|---|---|---|
| Vicuna-13B | Top-$K$ | 5.75 ±0.03 | 3.37× | — |
| Vicuna-13B | Rheo | **5.89** ±0.03 | **3.43×** | +0.14 |
| Llama-3.1-8B | Top-$K$ | 5.04 ±0.02 | 2.84× | — |
| Llama-3.1-8B | Rheo | **5.25** ±0.03 | **2.93×** | +0.21（+4.2%） |
| DeepSeek-R1-Distill-8B | Top-$K$ | 4.99 ±0.01 | 2.89× | — |
| DeepSeek-R1-Distill-8B | Rheo | **5.21** ±0.02 | **2.99×** | +0.22 |

- **加速比增益小于 $\tau$ 增益**（Llama-3.1-8B：$\tau$ +4.2%，speedup 只 +3.2%），因为随机探针的采样与验证本身有额外开销。作者称净加速在所有模型上严格为正。
- **rheostat 消融**：$m=1$ 在多数设定下最好或接近最好；$m=0,2$ 也可行且优于 Top-$K$ 基线；$m\ge3$ 时 proxy 概率被摊薄，采样 token 在重排阶段被剪掉，收益退化。
- **温度影响**：温度降低 → 分布尖锐化 → 任何基于概率的采样都退化为确定性取 top token → Top-$K$ / RRS / OT 三类验证策略趋于等价。**这意味着该章方法的价值集中在"温度不是极低"的采样区间。**

**该文自述的定位与边界**：作者称 RheoSampling 是"首个同时具备上下文感知 top-K 建树与随机采样、且保持无损的动态树方法"，并希望这套框架成为分析随机树结构的模板。

**数字的跨论文可比性提醒**：上表 $\tau$ 约为 5（树深 8），而主报告表 2 中 EAGLE-3 的"4-5× 加速"是在另一套设定下得到的；两处不可直接对齐。

---

### 3.2 Traversal Verification：换验证的遍历顺序（NeurIPS 2025）**[精读原文]**

**基本信息**：Yepeng Weng, Qiao Hu, Xujie Chen, Li Liu, Dianwen Mei, Huishi Qiu, Jiang Tian, Zhongchao Shi（联想 AI 技术中心 + 中国科学院数学与系统科学研究院 NCMIS）；NeurIPS 2025 主会；arXiv 2505.12398。

**问题定位**：验证机制沿用了 vanilla speculative decoding 的 **token 级**判据，搬到树上产生两个缺陷：

1. **序列概率 ≠ 逐 token 概率之积**：逐 token 判接受牺牲了全局（序列级）最优性。
2. **自顶向下逐层验证的浪费**：父节点一被拒，其全部子节点被丢弃——但这些子节点可能构成**合法且概率更高**的序列。

**机制**：改为**叶到根（leaf-to-root）**遍历。从叶子出发，若节点被接受，则从该节点到根整条序列一起被接受；若被拒，转去验证其兄弟节点（或其兄弟的最深子节点）；兄弟全被拒则回溯到父节点，直到某节点被接受或全树被拒。父节点只有当其所有子节点都被拒后才被验证，从而最小化草稿浪费。作者称这是"首个用满整棵 token 树的验证算法"。

**理论结果**：证明输出分布与目标模型**完全相同**（无损）；并证明在**单链**情形下该遍历策略理论上最优。

**实验（已公布的正文数字）** **[精读原文]**

- 模型：Llama3 系列与 Llama2；数据集 **Spec-Bench**（多轮对话 / 翻译 / 摘要 / 问答 / 数学推理 / RAG 六类任务）；跨多种树结构。
- 结果：**平均接受长度一致优于 token 级验证 2.2%–5.7%**；作者指出更**深、更大**的解码树可能获得更大增益。
- 定位：plug-and-play，可直接替换既有验证过程，无需改动投机解码流水线的其他部分。

**与 RheoSampling 的分工**：Traversal Verification 改的是**验证的遍历顺序与判据粒度**（序列级），RheoSampling 改的是**建树期的随机性注入 + 验证的概率重分配（OT）**。两者是互补维度，理论上可以叠加（RheoVerification 的 OT 方案与 RRSw 的对比，本身也属于"验证策略"这一维度）。

---

### 3.3 ARC-Decode：把"无损"换成"风险可控"（ICML 2026）**[摘要级]**

**基本信息**：Ying Li, Zhaode Wang, Zhiwen Chen, Chengfei Lv, Huan Wang；ICML 2026 poster；核验页 <https://icml.cc/virtual/2026/poster/66788>。**未找到公开 arXiv 版本**，本报告结论全部来自 ICML 会议页摘要与 Lay Summary，**未读正文**。

**问题定位**：T>0 下观测到的加速比**一贯低于** greedy 设定，原因是经典无损验证规则**过度拒绝低风险草稿**——被拒的草稿虽然与 target 的精确选择不同，但会导向"相似且合法"的续写。

**机制（摘要级）**：

- **训练无关（training-free）**，不需要额外前向传播。
- 通过**风险界定（risk-bounded）**判据放宽接受：识别那些"接受后仍保持 target 输出分布"的草稿，风险用 **Jensen–Shannon 散度**度量，并给出潜在分布偏移的**解析上界**。
- 组合两个部件：**基于置信度的预验证过滤**（先剪掉明显无用的分支，减少浪费的计算）+ **风险界定接受判据**。
- 引入 **Local Tolerance Score** 估计"接受一个被拒草稿是否会显著改变 target 后续行为"，低风险 → 软接受，高风险 → 回退标准验证。
- 集成进 EAGLE-3 流水线后：**接受长度提高、验证计算减少、在采样设定下相对 EAGLE-3 最高 1.6× 端到端加速，跨 benchmark 质量变化可忽略**。

**为什么必须与 §3.1/§3.2 分开读**：ARC-Decode 的"无损"是**有界风险意义下的**（JS 散度受控），不是严格分布等价。它的 1.6× 是**相对 EAGLE-3 的端到端加速**、且限定"under sampling"；RheoSampling 的 2.93× 是**相对自回归解码**的绝对加速比。两个数字不同量纲、不同基准、不同保证等级，**不可相减**。

---

## 4. 综合：无损性的边界条件分类

| 方法/机制 | 随机采样（T>0）支持 | 输出分布保证 | 建树与验证是否解耦 | 证据等级 |
|---|---|---|---|---|
| 经典 draft-then-verify（单链） | ✅ 原生支持 | 严格等于 $p$ | 不涉及树 | — |
| EAGLE-2/EAGLE-3 动态树 | 依具体提议路径 | 前缀分数决定拓扑 | 需要检查实际提议与残差 | [固定版本说明](../report.md) |
| 静态树 + 随机采样 | ✅ | 严格（静态拓扑与取值无关） | 部分解耦 | 由 RheoSampling 对比论述 [精读原文] |
| **RheoSampling** | ✅ | **严格等于 $p$**（Theorem 1） | ✅ proxy / 真概率双身份 | [精读原文] |
| **Traversal Verification** | ✅（不改采样语义） | **严格等于 $p$** | 改验证遍历，不动建树 | [精读原文] |
| **ARC-Decode** | ✅（专为采样设计） | **有界风险**（JS 散度上界） | 放宽验证判据 | [摘要级] |

**三条实践含义**：

1. **若产品需要严格可复现的分布等价**（例如对采样分布有审计要求的场景）→ 走 RheoSampling / Traversal Verification 这条线，并在配置中显式记录树宽、深度、$m$、top-$K$ 截断（top-128）等会改变无损性前提的参数。
2. **若接受"质量几乎不变"的工程口径** → ARC-Decode 提供另一条精度-速度前沿，但必须把"有界风险"写进验收标准，不能对外宣称严格无损。
3. **无论走哪条线，指标都要成对报告**（`mean_acceptance_length` + `draft_acceptance_rate` + histogram），否则无法区分"草稿树变深"与"系统变快"。

---

## 5. 不同实现路径的证据

在 SafeAILab/EAGLE 的 `cb7e0841` 版本中，树评估路径 `eagle/model/utils.py:398–399` 使用 `qx = 1.0`，对应确定性候选的处理。另一条路径 `eagle/modeling_eagle.py:1427` 读取候选概率。仅观察其中一个分支容易混淆两种提议方式。SGLang 的单候选与多候选实现也需要分别考察。具体调用点、拒绝后的校正与适用配置见[主报告](../report.md)和[SGLang 源码分析](../papers/sglang-implementation.md)。

## 参考文献

| # | 论文 | 年份 / 出处 | 链接 | 证据等级 |
|---|---|---|---|---|
| 1 | RheoSampling, *Resolving the One-Hot Dilemma in Stochastic Dynamic-Tree Speculative Decoding* | 2026-09-18, arXiv 2609.21827 | https://arxiv.org/abs/2609.21827 | **精读原文** |
| 2 | Traversal Verification, *Traversal Verification for Speculative Tree Decoding* | NeurIPS 2025 | https://proceedings.neurips.cc/paper_files/paper/2025/hash/70596d70542c51c8d9b4e423f4bf2736-Abstract-Conference.html | **精读原文**（arXiv:2505.12398） |
| 3 | ARC-Decode, *Accelerated Decoding with Risk-Bounded Acceptance* | ICML 2026 poster | https://icml.cc/virtual/2026/poster/66788 | 摘要级 |
| 4 | EAGLE-2（动态草稿树背景） | EMNLP 2024 | https://arxiv.org/abs/2406.16858 | 精读原文（背景） |
| 5 | EAGLE-3（被本章限定的对象） | NeurIPS 2025 | https://arxiv.org/abs/2503.01840 | 精读原文（背景） |
| 6 | vLLM, *Per-Request Acceptance Metrics* | 官方文档（latest dev preview） | https://docs.vllm.ai/en/latest/features/speculative_decoding/acceptance_metrics/ | **精读原文** |

---

> **报告说明**：本报告按**单一主等级**标注证据（精读原文 / 摘要级 / 二手 / 受限核验；混合来源取最弱等级，来源类型写在括号里）。RheoSampling 与 Traversal Verification 的关键结论已基于正文逐节核对；ARC-Decode 仅有 ICML 会议页可核验，全部标为摘要级，**未读正文**。§5.1 第 ① 项已于 2026-10-16 完成官方代码核验（`SafeAILab/EAGLE` @ `cb7e0841…`，`eagle/model/utils.py:398–399`），结论与边界见该表。加速比与接受长度数字均为论文自报值，跨论文、跨设定不可直接比较。
>
> *数据截至 2026-10-16。*
