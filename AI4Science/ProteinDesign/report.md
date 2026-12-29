---
display_name: 蛋白质与肽结合体设计
type: research
domain: AI4Science
subject: ProteinDesign
date: 2026-10-23
evidence: fixed-primary-papers
status: completed
---

# 蛋白质 binder 发现：从复合物生成到候选筛选

蛋白质与肽结合分子（binder）的计算研究涉及三个相互关联的判断。候选在结构上是否合理，测量能否支持预期的结合关系，以及这种结合是否伴随研究所关心的功能变化。本文比较四项研究在这三个层面提供的证据。

## 核心结论

模型输出的结构和代理评分描述计算条件下的预期，实际结合与功能则来自不同的测量。若论文只对高分候选报告后续结果，其观察范围已受到前一轮选择的影响。此时某一批次的实验结果可以说明入选样品中存在符合要求的实例，判断评分对整个候选分布的预测能力则需要知道各分数区间的覆盖情况。

1. **APM** 将多链复合物、序列、主链和侧链构象纳入统一生成框架；其抗体与肽设计结果是基准和计算能量证据。作者明确指出，实际有效性仍需湿实验确认。
2. **PepEDiff** 在蛋白语言模型嵌入空间中直接生成肽序列，减少生成阶段对中间结构预测的依赖；但 TIGIT 案例的构象、能量和稳定性评估仍调用 Boltz-2、Rosetta 与分子动力学，不能称为实验确认的 binder。
3. **自然语言引导的候选短名单**不训练新的 binder 生成器，而是在固定的候选池中组合 AF2-Multimer、Boltz-2、Protenix 和 Rosetta 的 17 个代理分数。对 10 个留出靶标，迭代 GPT-4o 策略的 Recall@10 为 0.589，单分数最强基线 Protenix binder ipTM 为 0.571；差距有限，且结果来自回顾性历史实验池（[arXiv 2608.20755v2, Table 3 / §6](https://arxiv.org/html/2608.20755v2)）。
4. **Bits to Binders**把评估延伸到 CAR-T 功能：12,000 个针对 CD20 的 80-aa 设计经 pooled assay 筛出 707 个显著富集候选，但前十候选的单独测定显示，增殖、扩增和细胞因子读数并不保证特异杀伤；回顾性序列过滤提高了这组数据中的命中比例，仍需独立靶标和前瞻实验验证（[Mol Syst Biol 2026, Figs. 2–5 / Discussion](https://link.springer.com/article/10.1038/s44320-026-00246-1)；[论文分册](papers/2026-bits-to-binders.md)）。

所以阅读这条研究线时，应把证据拆成**候选生成、结构/界面代理、候选排序、实验测定**四层。代理分数的改善有价值，但只有在指定 assay、细胞背景与构建设计中直接测得的结果，才支持相应功能结论；也不能自动推出其他靶点上的成功率或临床可开发性。

## 从生成到实验：一条分层证据链

```mermaid
flowchart LR
    T[靶点与结合界面] --> G[候选生成]
    G --> S[序列 / 主链 / 复合物表示]
    S --> F[结构与界面代理筛选]
    F --> R[候选排序与短名单]
    R --> X[表达、结合与细胞功能实验]
    X --> D{终点是否符合目标?}
    D -->|否：回查候选、构建或 assay| G
    D -->|是：积累验证证据| DB[更新验证数据]
    DB --> R
```

不同论文可能只研究其中一个环节：PepEDiff 主要改生成表示，Shortlisting 主要改既有候选的排序，Bits to Binders 则把候选送入细胞功能实验。代理指标提升不会自动沿流程传递到下一环；实验阴性也可能来自表达、构建或 assay，而不只是生成模型。

| 环节 | 论文中的做法 | 能回答的问题 | 不能单独证明的事 |
| :-- | :-- | :-- | :-- |
| 复合物生成 | APM 联合生成序列、主链和侧链构象 | 能否直接表示多链原子级相互作用？ | 生成结构是否真实结合、表达稳定或具备功能 |
| 序列生成 | PepEDiff 在 ProtT5 嵌入空间做条件扩散 | 不先生成复合物结构，能否探索肽序列？ | 预测能量是否对应真实亲和力 |
| 候选排序 | LLM 将多模型置信度和界面描述组合成排序规则 | 在已生成候选中，哪些值得优先实验？ | 新靶点、不同 assay 或未见生成流程上的性能 |
| 实验确认 | Bits to Binders 将设计的短 binder 装入统一 CAR 架构，测量 CD20 依赖的增殖、扩增、细胞因子与杀伤 | 候选是否在具体构建、细胞背景和功能测定中有效？ | 其他 CAR 架构、供者、抗原或临床表现 |

这些环节使用的 benchmark 和数据源不相同。APM 的 RAbD、PepBench/LNR 结果，PepEDiff 的 TIGIT 计算案例、短名单论文从公开实验结果汇总的 hit labels，以及 Bits to Binders 的单一靶标 CAR-T 实验，均须按各自 split、assay 和指标分别阅读。

## 论文关系：生成、排序与功能测定是三个不同决策点

APM 与 PepEDiff 都提出候选，但它们选择的设计空间不同。APM 在同一生成框架中共同建模氨基酸序列与 backbone，再补 sidechain 并做全原子 refinement；作者将 sidechain 拆成后续模块，是因为它的监督需要真实序列，而 flow matching 中的序列/结构处于加噪状态，直接联合会泄漏序列信息或使侧链训练不稳定。[APM §3.2、Fig. 2](https://arxiv.org/html/2504.13075v3) PepEDiff 则在 ProtT5 embedding 中扩散生成肽序列；它免去了生成阶段的显式复合物坐标，但 TIGIT 案例仍通过 Boltz-2 预测结构，再经 Rosetta/MD 计算评估。因此“结构-free generation”表示生成器不预测结构，不表示证据链不依赖结构模型。[PepEDiff §§2–4](https://arxiv.org/html/2601.13327v2)

后两项工作把问题往实验资源端推进。Shortlisting 将预生成的候选池视为固定输入，学习怎样用多种结构/界面代理排序；它没有提升候选生成本身，也没有新增实验验证。[Shortlisting §§3–7](https://arxiv.org/html/2608.20755v2) Bits to Binders 则以一个统一 CAR scaffold 对 CD20 binder 进行细胞实验，发现 pooled enrichment、单独扩增/细胞因子、结合和杀伤并非同一终点。由此可见，这四篇研究不是按分数递增的模型竞赛：生成空间、排序目标、湿实验构建和验证终点均不同，比较应沿候选从模型到功能的接口进行。

### 表示选择如何改变验证链

APM 和 PepEDiff 都试图扩大可搜索的 binder 空间，但将序列—结构耦合放在不同位置。APM 在 Seq&BB 中联合生成序列与主链，再用 Sidechain 补 torsion，并以 Refine 将全原子信息送回序列/主链；作者把侧链拆成后续模块，是因为准确的侧链标签要求真实序列，而 flow 输入是受噪的序列/结构，直接把两者同一时刻生成会引入序列泄漏。这个分解提高了原子级建模的连贯性，却没有消除预测结构与真实结合的距离。[APM §3.2、Fig. 2](https://arxiv.org/html/2504.13075v3)

PepEDiff 则只在 ProtT5 连续 embedding 中生成 peptide 序列：受体表征由口袋残基 mask 调制，denoiser 用 noise-MSE 与 residue-wise cosine loss 学条件生成；作者再向已知 peptide embedding 注入不同尺度噪声，尝试离开训练序列邻域。这里结构不是生成器的中间状态，而是候选生成后的验证工具——TIGIT 结果需经过 Boltz-2、Rosetta、MD 和 umbrella sampling。因此它减少了结构生成链，但没有取消结构推断不确定性或实验验证缺口。[PepEDiff §§2.2–2.4、§3.3](https://arxiv.org/html/2601.13327v2)

短名单论文把问题再往下游移动：它接收已生成候选与 17 个结构/界面 proxy features，输出 top-K 实验队列；它并不改造 APM、PepEDiff 或上游生成器。其 Recall@10 分母是 `min(10, n_binders)`，并先按 target pool 计算再平均；这衡量“既有实验阳性候选是否排入前十”，与 Bits to Binders 的 pooled enrichment、单独 CAR-T 增殖/杀伤读数不是同一指标。比较时应沿候选漏斗读分母、数据 split 和 assay，而不是把 0.589、活性率和功能阳性比例排成一个模型排名。[Shortlisting §5.2、Table 3](https://arxiv.org/html/2608.20755v2) [Bits to Binders Figs. 2–3、Discussion](https://doi.org/10.1038/s44320-026-00246-1)

跨论文比较还面临分析单位的差异。按候选计数时，同一目标中一组高度相似的样品可能占据多数。按研究目标分别汇总时，困难目标和容易目标的权重又会改变。解释总体表现前，应区分对同类候选的重复观察和对不同目标的独立证据。

## 代表工作

### 1. APM：多链、全原子复合物生成

APM 把单链蛋白建模扩展到多链复合物。论文的表示包含氨基酸类型、SE(3) 主链刚体帧和侧链 torsion angles。架构由 Seq&BB、Sidechain、Refine 三个模块组成：Seq&BB 用 flow matching 联合生成序列与主链，Sidechain 补侧链构象，Refine 作结构细化（§3.1–3.2）。

训练数据包括 187,494 条单链样本和 11,620 条多链样本；多链训练对超过 384 个残基的样本围绕界面随机裁剪（[arXiv 2504.13075v3, §4.1](https://arxiv.org/html/2504.13075v3)）。论文在 RAbD 抗体 CDR-H3 以及 PepBench/LNR 肽设计等任务上使用 AAR、RMSD、Rosetta 能量、折叠置信度和 DockQ 评估（[§4.4、Appendix D](https://arxiv.org/html/2504.13075v3)）。这些指标反映序列相似、预测结构或能量函数上的性质，并非 binder 的湿实验结合率。

一个值得注意的失败边界是：APM 的 zero-shot 抗体设计在计算结合能上可以较好，但序列/结构与天然 CDR-H3 差异较大；论文还展示了生成的环可能结合抗体轻链而非目标抗原（Appendix D.4）。这说明“能生成相互作用结构”与“生成符合生物学机制的目标特异性抗体”是不同判据。

### 2. PepEDiff：在蛋白嵌入空间生成肽序列

PepEDiff 接收目标受体序列与口袋残基 mask，将受体和 peptide 表示编码到 ProtT5 embedding 空间，再以条件扩散模型生成 peptide embedding 并解码为序列（§2）。作者报告 peptide binder 数据为 4,758 条（§2.4、§3.1）。

在 TIGIT 案例中，每种方法生成 100 条 15-aa 候选；论文从每种方法各取一个最高分候选做动力学模拟和 umbrella sampling（[arXiv 2601.13327v2, §3.3](https://arxiv.org/html/2601.13327v2)）。PepEDiff 候选的表面接触面积、分子动力学相互作用能和模拟自由能优于论文列出的两条计算基线（[§4.2](https://arxiv.org/html/2601.13327v2)）。但这一流程仍用 Boltz-2 预测 PepEDiff 序列的复合物构象，再通过 Rosetta 和 MD 评估；论文没有报告新生成候选的湿实验结合验证。

这篇工作的实质贡献是**把生成阶段从结构坐标转到蛋白语言模型的连续嵌入空间**，不是消除了结构预测或物理评估。TIGIT 只有一个靶标案例，不能据此得出普遍的靶点泛化结论。

### 3. 自然语言引导的短名单：把实验预算纳入问题定义

这项 2026 年工作将生成后的筛选形式化为 top-K 决策：固定每个靶点的候选池，用 17 个预计算特征组合排序。特征来自 AF2-Multimer、Boltz-2、Protenix/PXDesign 与 Rosetta 界面描述符（§3–4）。

10-target held-out split 含 2,269 个候选、251 个已验证 binder；迭代 GPT-4o 的五个策略样本平均 Recall@10 为 0.589，超过最强单特征基线 Protenix binder ipTM 的 0.571，但这是约 1.8 个百分点的增益。三靶点子集上 GPT-5.4 target-conditioned 迭代策略 Recall@10 为 0.519，固定 Protenix binder ipTM 为 0.504；小样本结果适合作为探索证据，不宜写成稳定普遍优势（[arXiv 2608.20755v2, Tables 1/3, §6](https://arxiv.org/html/2608.20755v2)）。

这里的标签来自既有实验释放数据，论文回顾的是**已有候选池的筛选**，没有报告本研究重新设计并进行湿实验。作者进行模型知识截止时间与标签公开日期的审计，但这不等于对新靶点、新 assay 或未来实验流程完成前瞻验证（Appendix B）。

### 4. Bits to Binders：从 binder 命中走向 CAR-T 功能

这项竞赛用一个共同的 CAR scaffold 比较 28 个团队提交的 12,000 个、长度固定为 80 aa 的 CD20 minibinder。Pooled primary T-cell assay 在单一供者来源的细胞中测得 707 个设计相对无 Raji 对照至少两倍、且统计显著富集；队伍命中率为 0.6%–38.4%（Fig. 2）。对排名前十的非冗余设计做单独测定后，7/10 高于阴性对照的 CD20 特异增殖、扩增和细胞因子响应，但只有 4/10 显示高于对照的 CD20 特异杀伤；定量结合信号也只见于少数候选（design 2383 的孤立 binder KD 为 643 nM；Fig. 3、EV1）。作者指出 pooled screen 比较 CD20+ Raji 与无 Raji 条件，而非 CD20− Raji，因此严格说该筛查的特异性是 Raji-specific；结合测定支持将其近似解读为 CD20 特异，但不能完全替代 CD20 阴性靶细胞对照（Discussion）。因此，“pool 中富集”“CAR-T 被激活”“靶细胞被特异杀伤”是不同终点，不能把 707/12,000 直接解读成治疗有效率。[原文定位、cache 检索范围及许可见本篇](papers/2026-bits-to-binders.md)

论文还将超过 400 个序列与结构特征用于回顾性分析：GC 含量、低序列熵、重复序列和富含 K/E 的螺旋等规则过滤后，数据集内 CD20 特异增殖比例提高；单独按结构预测的 ipTM 筛选却会误删有功能的候选（Fig. 5、Appendix Tables EV2–EV4）。作者指出，这些是对同一竞赛池的事后过滤，团队方法的关联也不能证明因果；该研究使用单一 CAR 架构，且主 pooled screen 来自一个供者，前十的单独功能实验同样只有技术重复。它最有力的启示是：合成、细胞恢复、受体表达、靶点依赖激活和杀伤都属于设计成功链条，单靠结构/界面分数无法替代功能读数。

## 阅读时应逐项核对的判据

- **新靶点隔离**：train/dev/test 是否按靶点、序列同源性和 assay 来源分开，而非只随机切分候选？
- **候选池来源**：正负标签来自哪些实验？未测试候选是否当作负例？同一候选跨公开 release 重复出现时如何处理？
- **代理指标**：ipTM、pDockQ2、Rosetta ΔG 与 MD 分别是预测置信度、经验打分还是模拟量，不能统称为“亲和力”。
- **实验闭环**：是否有本研究新做的表达、结合或功能实验？若没有，结论停留在计算筛选或回顾性排序。
- **可开发性**：结合之外，还需表达量、溶解度、聚集、稳定性、特异性与免疫原性等指标；结构和 docking 分数不覆盖这些要求。

## 当前结论与待跟进

这条线最值得关注的研究问题，是如何把结构预测与生成模型的 proxy scores 校准到前瞻性湿实验结果，并验证跨靶点、跨 assay 和跨生成器的泛化。近期工作已经开始优化候选筛选，但公开证据仍以计算评估和历史实验标签为主。本条目不推断候选可成为治疗分子，也不把不同论文的分数横向合并。来源范围与证据边界见 [sources/MANIFEST.md](sources/MANIFEST.md)。

本报告仅为 AI4Science 的蛋白质 binder 方向首轮专题，尚未覆盖小分子药物发现、酶设计、材料科学或天气气候模型。

## 原文与分册

- [APM：An All-Atom Generative Model for Designing Protein Complexes](papers/2504.13075-apm.md)
- [PepEDiff：Zero-Shot Peptide Binder Design via Protein Embedding Diffusion](papers/2601.13327-pepediff.md)
- [候选短名单：Natural-Language-Guided Generator-Agnostic Shortlisting](papers/2608.20755-shortlisting.md)
- [Bits to Binders：12,000 个 AI 驱动 CAR-T 设计的验证与分析](papers/2026-bits-to-binders.md)
- 固定版本、许可与原文位置见 [sources/MANIFEST.md](sources/MANIFEST.md)；入选与暂缓候选见 [sources/CANDIDATES.md](sources/CANDIDATES.md)。
