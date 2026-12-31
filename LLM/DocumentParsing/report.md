---
display_name: OCR 与文档解析
title: OCR 与文档解析：从字符识别到结构还原
type: research
domain: LLM
subject: DocumentParsing
topic: DocumentParsing
date: 2027-01-01
status: current
---

# OCR 与文档解析：从字符识别到结构还原

文档解析要从二维页面恢复能够被检索、计算和引用的结构。光学字符识别（OCR）提供文字内容，版面分析判断文字属于标题、段落、公式还是表格，结构恢复则建立阅读顺序、层级与跨区域关联。对扫描件而言，这些信息都要从像素中估计。对含文本层的 PDF，字符与坐标有时可以直接取得，段落层次和表格关系仍需重建。

本专题聚焦这条解析链的设计取舍：模块化流水线如何分工，文档 VLM 怎样共同识别不同元素，粗到细处理怎样分配高分辨率视觉预算，以及不同基准的分数各自在测什么。范围覆盖字符转写、页面结构恢复、图形解析，以及解析结果接入文档检索与问答的边界。[VLM 总览](../VLM/report.md)提供视觉语言建模背景，[输入预算与 grounding 分析](../VLM/topics/evaluation-input-budget.md)补充通用视觉评测方法。

## 推荐阅读路线

本页先分解解析任务，再以跨页表格为例比较版面表示、转写训练和下游取证。下表按研究问题列出相应精读。

| 想理解的问题 | 推荐精读 |
|---|---|
| 如何从检测框认出文字，再把重复词定位回原页 | [OpenOCRv2](papers/2612.19433-openocr-v2.md) → [WordPin](papers/2612.16237-wordpin.md) → [DocRLVR](papers/2612.19987-docrlvr.md) |
| 一页文档如何拆成区域、恢复顺序并识别内容 | [PaddleOCR-VL](papers/2510.14528-paddleocr-vl.md) → [Dolphin](papers/2505.14059-bytedance-dolphin.md)；同骨架换解码策略（外置版面 + 多 token 预测）见 [GLM-OCR](papers/2603.10910-glm-ocr.md)；把版面分析做成可选"思维"阶段的端到端做法见 [Qianfan-OCR](papers/2603.13398-qianfan-ocr.md) |
| 高分辨率、视觉压缩和解码预算如何取舍 | [DeepSeek-OCR](papers/2510.18234-deepseek-ocr.md) → [DeepSeek-OCR 2](papers/2601.20552-deepseek-ocr2.md)，再对照 [Coarse-to-Fine](papers/2603.24326-coarse-to-fine.md)、[FastOCR](papers/2605.17447-jd-fastocr.md)；长时程解码见 [Unlimited OCR](papers/2606.23050-unlimited-ocr.md)；按区域类型提示做短程转写、并用专用 draft head 加速见 [MiniCPM-OCR](papers/20261027-minicpm-ocr.md) |
| 数据和奖励怎样教会模型输出文档结构 | [FireRed-OCR](papers/2603.01840-firered-ocr.md)、[Logics-Parsing](papers/2509.19760-alibaba-logics-parsing.md)、[ABot-OCR](papers/2605.27978-amap-abot-ocr.md)；[HunyuanOCR](papers/2511.19575-hunyuan-ocr.md)与 [1.5](papers/2607.04884-hunyuan-ocr-15.md)展示后续演进；把增益全押在数据与分阶段训练上见 [MinerU2.5-Pro](papers/2604.04771-mineru2-5-pro.md)，文本锚定预训练 + 混合任务 RL 见 [Xiaomi-OCR-0](papers/2609.36136-xiaomi-ocr-0.md) |
| 指标、语言、拍摄条件与逐字忠实度怎样影响结论 | [OmniDocBench](papers/2412.07626-omnidocbench.md) → [MDPBench](papers/2603.28130-mdpbench.md) → [FaithC4](papers/2607.21617-amazon-faithc4.md)；v1.6 的 MGAM 匹配与 Base/Hard/Full 三层协议由 [MinerU2.5-Pro](papers/2604.04771-mineru2-5-pro.md) 定义，引用 v1.6 分数前先读其 §5 |
| 图表结构和多文档证据怎样成为下游可用信息 | [Multimodal OCR / dots.mocr](papers/2603.13032-multimodal-ocr.md)、[Doc-Researcher](papers/2510.21603-huawei-doc-researcher.md) |
| 跨页续表如何还原，计算结果如何追溯到原页 | [PaddleOCR-VL-1.8](papers/2612.04209-paddleocr-vl-18.md) → [FinixDoc 2.0](papers/2612.47992-finixdoc-2.md) → [跨页表格与问答证据](topics/cross-page-evidence.md) |
| 不换解析器时，怎样自动判断这份 OCR 结果准不准 | [JEV 判别线](papers/jev-decision-line.md)（判别模型与解析器的分工、概率如何进阈值策略）→ [MiniCPM-OCR Jev](papers/20261027-minicpm-ocr.md) → [从整页评分到逐字复核](topics/ocr-errors-that-look-right.md) |

## 页面结构恢复中的误差传播

以跨页财务表为例，第二页常省去第一页面头中的单位，行名又可能横跨多个子行。即使每个数字都转写正确，系统也可能把它分配给相邻年份，或在转成文本时丢失计量单位。此时字符错误率很低，按年份汇总的结果却会持续偏离原表。要定位错误，需要同时保留数字对应的单元格、表头路径与页面位置。

下图按信息依赖拆解文档解析。模块化系统可以在区域检测后分别调用公式、表格与文字识别器，便于定位中间错误。统一的视觉语言模型则能在转写时利用更大范围的页面上下文，但若生成结果只保留线性文本，局部错误往往难以映射回原始区域。两条路线的分歧集中在何时显式建立结构，以及哪些信息能够传递到下一阶段。

```mermaid
flowchart LR
    A[页面图像 / PDF] --> B[版面检测与区域分类]
    B --> C[文字 / 表格 / 公式 / 图表识别]
    C --> D[阅读顺序与跨区域关系]
    D --> E[Markdown / JSON / HTML 等结构输出]
    E --> F[检索、问答、表格计算等下游任务]
```

这几步的误差会串联：漏检区域后，识别器就看不到内容；文字识别对了但多栏顺序错，段落语义仍会混乱；表格单元格全读出但行列关系错，下游计算会得到错误数值。端到端总分方便比较整套系统，却难以单独定位哪一段出了问题。

## 三种架构如何分配工作

| 设计 | 核心做法 | 换来的能力 | 主要依赖/风险 |
|---|---|---|---|
| **模块化流水线** | 检测版面，按元素类型调用 OCR、公式、表格等专用模型，再排序并组装 | 每个组件可独立优化；区域、文本和结构错误较容易分别诊断 | 上游切分和类别错误会传到下游；多个模型及格式接口增加集成成本 |
| **整页端到端 VLM** | 将页面图像与提示一起输入模型，直接生成结构化文本 | 跨区域语义可由同一模型联合处理，减少显式模块边界 | 密集小字要求高分辨率；长输出易漏项或错序；高视觉 token 带来计算成本 |
| **布局引导的紧凑 VLM** | 先预测元素区域与顺序，再用小型视觉语言模型识别裁剪区域 | 把高分辨率计算集中到有效区域，同时保留显式布局信息 | 前级检测与阅读顺序成了关键门槛；裁剪可能丢掉跨区域上下文 |

[初代 PaddleOCR-VL](papers/2510.14528-paddleocr-vl.md)采用第三种结构。PP-DocLayoutV2 检测区域并预测阅读顺序，0.9B 视觉语言模型按区域识别文本、表格、公式与图表。相同区域可以单独送给识别器，这让研究者能区分漏检与错读。若区域在检测阶段就被丢弃，下游再精确的转写也无法补回内容。

### 专用识别器如何区分位置与转写

[OpenOCRv2](papers/2612.19433-openocr-v2.md) 让多个系统分别提供几何区域与候选转写。某行文字即使内容有争议，仍可在几何条件合格时作为检测样本。识别阶段再比较两类读法，一类保留二维视觉特征并逐字生成，另一类沿高度汇聚后用连接时序分类并行对齐。前者有更多机会利用已读字符解决局部歧义，后者减少了串行依赖。给定裁片的识别延迟与整图的检测加识别延迟必须分开，因为后者还受图像中文字密度和裁片形状影响。

[Caspian OCR Mini §2、§5.3](https://arxiv.org/html/2612.43150v1#S5.SS3) 面向 CPU，把每一行分给合适的识别器，再按栏间空白、行与文字方向恢复阅读顺序。若一张报纸有大量文字框，它贡献的区块对远多于稀疏表单。论文在同一批页面上分别按页平均和按区块对汇总，得到明显不同的顺序一致性。对比文档系统时既要说明是否成功定位每个词，还要交代未覆盖区块和高密度页面怎样进入分母。

## 路线分歧的核心：结构信息放在哪里

三种架构的差异可以进一步归结为结构信息在计算过程中出现的时机。模型在识别前先提出布局假设、在生成中输出可见的锚点，或在训练阶段根据最终结构获得奖励，会承担不同的错误风险。

- **独立版面阶段：PaddleOCR-VL。** PP-DocLayoutV2 先用检测器找元素，再用 pointer network 预测元素间阅读顺序；VLM 接收裁剪区域并识别内容。显式的框、类别和顺序使错序、漏检相对容易定位，也避免把整页都变成很长的生成输入。代价是检测与顺序阶段成为硬接口：上游漏掉元素，后级没有机会恢复；两阶段输出还需可靠地合并为 Markdown/JSON。[PaddleOCR-VL 精读](papers/2510.14528-paddleocr-vl.md)，§2.1.1–2.1.2、Fig. 2–4
- **模型内锚点：Dolphin。** 同一个 encoder-decoder VLM 先生成带类别、坐标和阅读顺序的元素序列，再把这些序列作为异构锚点，以元素类型提示并行解析裁剪内容。它在“多个专用模型”和“整页一次性生成”之间折中：共享权重保留跨模态特征，而第一阶段输出提供了显式结构，第二阶段降低了每次识别所需的页面上下文。错误仍可能在锚点阶段固化；裁剪也可能切断图注、跨栏或表格与正文之间的关系。[Dolphin 精读](papers/2505.14059-bytedance-dolphin.md)，§3.1–3.3、Fig. 2
- **结构奖励：Logics-Parsing。** 它保留单一 LVLM 输出 HTML 的路径，却在 SFT 后增加 layout-centric RL。作者的理由是 next-token 交叉熵只逐 token 对齐标签，未直接表达段落阅读顺序或框坐标差错的严重度；RL 阶段将输出解析成文字、框与段落顺序，分别用字符相似度、定位准确度和 pairwise order inversion 组成奖励。训练用约 8,000 个由 SFT 错误挖掘出的难例，减少 RL 计算集中在已容易样本上的浪费。它免去了独立检测器，但 reward 的归一化、权重和解析器共同定义了“结构正确”，不等于有独立人工真值。[Logics-Parsing 技术报告](https://arxiv.org/html/2509.19760)，§2.2–2.4、§3.1–3.3

这些约束还可以同时使用。[FinixDoc 2.0](papers/2612.47992-finixdoc-2.md)在整页生成中用结构标记表示表头、空位、相邻单元格的延续以及换行。这样一来，“此处没有数字”和“此处属于左侧合并单元格”可以得到不同的编码。训练时先检查网格是否合法，再根据表格内容与跨度计算结构相似度，另行奖励页面阅读顺序。前者决定模型能表达哪些关系，后者决定训练优先修复哪些错误。一个被遗漏的单位注释若在整页奖励中权重很小，仍可能在表格得分较高时造成计算错误。

### 页内次序与跨页关系

[PaddleOCR-VL-1.8](papers/2612.04209-paddleocr-vl-18.md)则细化了独立版面阶段的任务。一页双栏论文中，左栏第二段紧随第一段，右栏正文又整体晚于左栏。前一项约束描述相邻关系，后一项约束描述先后关系。若只比较所有元素对的先后，跨栏产生的大量容易判断的关系可能掩盖少数关键跳转。PP-DocLayoutV4 同时学习两种关系，用可信的直接后继边连接段落，再用全局次序排列剩余片段。这样能保留局部连续性，也使高置信度的错误连边更难在最后一步修复。

跨页表格还要解决对象身份问题。两页相邻的表即使列名完全相同，也可能属于两个独立章节。1.8 在页面识别之后单独判断续表、段落续接和标题层级，再去除重复表头。作者在[表 9](https://arxiv.org/html/2612.04209v1#S5.T9)固定单页输出后比较三种组装方式，MPDocBench 得分由直接拼接的 79.02，经旧版后处理的 82.23，提高到新版的 87.80。对照把改进定位到文档级重组，这也解释了为什么仅根据单页基准选模型可能遗漏一项决定长文可读性的能力。

## 高分辨率不该平均花在每个像素上

细小印刷文字、边注和公式往往需要高分辨率；直接缩小整页会丢掉细节，而把全页升到高分辨率又会显著增加视觉 token。PaddleOCR-VL 的粗到细版本用 VRFM 先定位有效区域及其阅读关系，再将局部交给识别器，减少在背景和空白上的编码开销。[Coarse-to-Fine 精读](papers/2603.24326-coarse-to-fine.md)

论文中的消融支持“结构化选区比单纯裁剪更有用”：在其比较里，朴素区域裁剪减少视觉 token 却降低准确率；加入 VRFM 后，token 数相近而准确率回升。这是特定模型、数据和输入配置下的作者报告结果，说明布局和顺序信息值得保留；它不证明所有页面都能受益。若页面几乎处处有信息，粗检开销、裁切遗漏或跨栏关系损失可能削弱收益。重点应看有效区域召回、细小元素识别和端到端结构，而不是只看 token 数。

## OCR、顺序与结构指标回答不同问题

[OmniDocBench 精读](papers/2412.07626-omnidocbench.md)把页面解析的主要能力拆成 OCR 文本、版面区域检测、阅读顺序、表格和公式结构。归一化编辑距离（NED）适合比较字符/序列差异，mAP 测版面框，TEDS 比较表格树结构，CDM 衡量公式结构相似；这些数值不能互换成一个通用“文档理解分”。阅读顺序分也会被 OCR 漏字和段落合并影响，所以低分未必是排序模块单独出错。

OmniDocBench 的 981 个样本是单页文档，覆盖九类版面和部分语言/扫描条件；它适合诊断页面解析组件，不直接证明多页文档检索、跨页引用或真实业务中的文档问答。页面样本也不是部署业务的自然流量抽样，平均值要结合语言、版式、背景和文字方向切片阅读。

MDPBench 把另一条缺口凸显出来：标准数字文档表现不能代表非拉丁文字或手机实拍页面。其 3,400 张图像覆盖 17 种语言，包含从屏幕或纸张拍摄、倾斜、弯曲、反光和背景变化；作者分别公开与保留测试划分，并报告开源系统在实拍和非拉丁脚本上的明显退化。[MDPBench 精读](papers/2603.28130-mdpbench.md) 这类结果适合说明模型的失效分布，但样本语言和拍摄条件仍不是全球文档的随机样本，不能直接读作现实业务错误率。

### 有效词替换与视觉证据复核

一个字符少了一个点，可能变成另一个完全合法的词。语言模型读起来很通顺，拼写检查也会放行。这时最有用的证据可能就是扫描件里那几个像素。

[一页只错一个字，为什么还得回看原图](topics/ocr-errors-that-look-right.md)把两种工作接起来。TurkishOCR-Bench 先用校对过的页面衡量不同错误会给读者带来多少修订负担。Sindhi-Jev 把识别文字重新绘成图片，再和原图比对，给出可能出错的字符位置。前者能在评测里使用标准答案，后者在实际文件上只有图和候选文字。能在一批词里挑出疑点，离自动改对一整行还有很远。

### 可追溯的位置如何获得

[GroundTeX §3](https://arxiv.org/html/2612.07483v1#S3.SS3) 从生成文档的过程获取位置监督。它把论文源码重新编译成带结构标记的 PDF，沿结构树与页面绘制内容的关联提取区块。若一个段落分在两页，逻辑结构上仍是同一个段落，页面标注却会有两个区域。这个区分有助于把“段落属于哪里”和“引用时应框出哪一部分”分开。该研究的[人工审读样本](https://arxiv.org/html/2612.07483v1#S4.SS1)取自五条处理管线都成功生成标注的论文，结果描述共同成功集合内的质量。对无法重新编译的文档还要另看覆盖率。

页面只有图像和转写时，[WordPin](papers/2612.16237-wordpin.md) 反过来为转写中的词寻找位置。表中两次出现“合计”时，字形与拼写几乎一样，一一分配只能防止两个词占用同一个框。相邻的金额、标题和阅读顺序才能进一步判定哪一个“合计”属于当前行。模型为候选框学习有方向的相邻关系，再把转写的邻接约束带入分配。若转写本身已错行，约束也可能强化原来的错误。

## 从跨页关系到可核对的计算结果

回到开头的财务表。若表头中的“万元”在分页时丢失，本年的 120 和上年的 100 都会被低估一万倍。由于计算增长率时相同的倍率在分子分母中抵消，系统仍会得到 20%。换成求增量，20 万元就会被误报为 20 元。一个看似准确的答案有时掩盖了表头与数据行之间的联系已经断裂。

[Doc-Researcher](papers/2510.21603-huawei-doc-researcher.md)通过文档、页面和元素等不同粒度的检索，让规划器在发现缺失条件时扩大搜索范围。[FinixDoc 2.0](papers/2612.47992-finixdoc-2.md)进一步把候选位置、正式读取的原文和计算派生的结果分开记录。检索到含 120 的片段只能确定大致位置，确定它属于哪个年份、采用什么单位，还要读取表头、定位续表并检查附注。计算工具保存操作数和引文之间的关联，让审阅者有机会区分抄录错误、口径错误与公式选择错误。

[FinixDoc 2.0 表 5](https://arxiv.org/pdf/2612.47992v1#page=16)以 200 道保险条款长图问题为例，作者报告答案正确 183 题、证据完整 190 题，二者同时满足为 180 题。联合指标要求在同一题上同时答对并找全证据。它仍依赖裁判对证据充分性的判断，尤其难以识别答案碰巧正确的情形。[跨页表格与问答证据](topics/cross-page-evidence.md)进一步分析改变单位、年份与附注时，哪些答案应当随之改变。

[DocRLVR](papers/2612.19987-docrlvr.md) 将跨页理解拆成两种能自动生成监督的问题。打乱页序再恢复先后关系，训练的是对文档连续性的识别；从页面裁出图块再找回原页与位置，训练的是局部证据对齐。论文在相同文档上训练两种代理任务时发现，页面重排能改善跨页问答，却可能降低无答案子集的正确率。局部定位任务加入移除来源页的样本，可以同时学习何时不应给出位置。若文档的多个页面包含同一个表头，裁片本身又可能没有唯一来源，评价时要说明允许哪些等价证据。

[Dianjin-DocBench §3–4](https://arxiv.org/html/2612.08145v1#S4.SS3) 保留逐页标注和跨页关联后的文档表示。它区分页面内的文字、表格、公式和视觉区域，还单独检查断开的内容能否重新连接。前者可以暴露页面中的识别错误，后者能发现每一页单独读对、拼起来却发生错接的问题。

## 页面预处理、匹配规则与评测分母

一项文档解析分数经历了 PDF 渲染、缩放和裁切、元素识别、输出规范化、预测与参考匹配、指标聚合等多个步骤。若某些大幅页面在渲染时失败，评测程序又将它们跳过，最终平均值只覆盖能成功进入模型的页面。若另一套系统将失败计零，两者即便采用同一字符距离公式，任务分布也已不同。[VLMEvalKit 的评测路径分析](../VLM/topics/vlmevalkit-video-mme-path.md)提供了从输入采样到答案提取逐步追踪分数的另一种实例。

匹配规则会进一步影响结构评测。参考稿把一段正文标成一个区块，系统却按两栏输出两个区块，逐块匹配就可能把分段差异计为文本缺失。[MinerU2.5-Pro](papers/2604.04771-mineru2-5-pro.md)提出的 OmniDocBench v1.6 协议引入多粒度自适应匹配（MGAM），允许在更合适的粒度对齐预测和参考。它还在 1,355 页 Base 外加入 296 页 Hard，组成 1,651 页 Full。若从 v1.5 切换到 v1.6 时匹配规则、样本构成和推理设置都发生变化，汇总分差反映的是这些因素的共同影响。只有在同一批页面和同一份模型输出上切换匹配规则，才有条件估计规则变化本身的影响。

实验出处也影响分数的含义。[Xiaomi-OCR-0 的对照分析](papers/2609.36136-xiaomi-ocr-0.md)列出论文表 2 在 Real5-OmniDocBench 上报告的 95.24，以及 OpenBMB 对照表所列的 92.73。现有公开材料尚未把这一差异定位到具体的处理环节。将两个结果分别归于各自的评测设置，能避免把第三方评测差异误读为模型版本变化。

### 多语种转写中的真实字形与语言先验

一套系统可能生成符合语法的文本，却改变了原页写法。阿拉伯语的短元音符号提供了一个直接检验。[Nuqta OCR v1，§4.2](https://arxiv.org/pdf/2612.03484v1) 为同一个句子渲染不同的合法标注版本，并生成去掉符号的版本。语义线索基本相同，输出却需要随印刷符号改变。这样的成对样本可以检验模型究竟读取了细小标记，还是依靠语言习惯补全。

输入处理也直接影响细节的可见性。[Inthanon OCR 表 3](https://arxiv.org/html/2612.39360v1#S4.SS2) 对泰文页面分别报告原图与放大图的比较。相同系统之间的分差随处理条件而变，阅读手写与印刷文本的结果时应同时记录输入处理。[MoganOCR-TR §4](https://arxiv.org/html/2612.41708v1#S4.SS1) 则从较大集合中按模型失分情况和类别配额挑出困难土耳其语页面，人工校对时保留原页的拼写与印刷错误。这类样本能放大系统间的差别，估计日常文档的平均错误率还需要按真实页面类型与难度重新加权。

## 研究团队与公开材料

下表按研究团队汇集代表性材料。论文与技术报告用于理解方法、数据和实验条件，产品文档仅用于定位已披露的能力和接口。

| 团队 | 可追溯的一手材料 | 研究问题/路线 | 阅读状态 |
|---|---|---|---|
| 复旦大学 OpenOCR | [OpenOCRv2](papers/2612.19433-openocr-v2.md) | 分离几何监督与文字共识，比较自回归和 CTC 识别 | 原文精读 |
| 百度 PaddleOCR | [PaddleOCR-VL](papers/2510.14528-paddleocr-vl.md)、[PaddleOCR-VL-1.8](papers/2612.04209-paddleocr-vl-18.md)、[PaddleOCR 3.0 技术报告](https://arxiv.org/abs/2507.05595) | 从版面检测和区域识别发展到双关系阅读顺序预测与跨页重组 | 两篇 VL 报告已精读，3.0 报告摘要与题录已核 |
| 蚂蚁集团 | [FinixDoc 2.0](papers/2612.47992-finixdoc-2.md)（[原文 v1](https://arxiv.org/pdf/2612.47992v1)） | 金融文档整页识别、表格结构表示、标注纠错与问答证据追溯 | 已精读 |
| 上海人工智能实验室 / OpenDataLab | [MinerU2.5-Pro 精读](papers/2604.04771-mineru2-5-pro.md)（[原文 v2](https://arxiv.org/abs/2604.04771v2)） | 1.2B 解耦架构不动，只做数据引擎与三阶段训练；同时提出 OmniDocBench v1.6 的 MGAM 匹配与 Base/Hard/Full 三层协议 | v2 已精读 |
| 百度千帆 | [Qianfan-OCR 精读](papers/2603.13398-qianfan-ocr.md)、[原文](https://arxiv.org/abs/2603.13398) | 单个端到端模型联合文档解析和理解；可选的 Layout-as-Thought 阶段先输出框、类别和阅读顺序，再出正文 | v1 已精读 |
| 字节跳动 | [Dolphin 精读](papers/2505.14059-bytedance-dolphin.md)（[原文](https://arxiv.org/abs/2505.14059)） | “先分析、后解析”：先生成带阅读顺序的异构版面锚点，再并行识别各区域，尝试在整页生成和多专家流水线间折中 | v1 已精读 |
| 阿里巴巴通义实验室「读光」OCR Team | [Advanced Literate Machinery 官方仓库](https://github.com/AlibabaResearch/AdvancedLiterateMachinery) | 仓库明确由通义实验室语言技术实验室 OCR Team 维护，汇集文档理解、Platypus 通用文字识别和 CC-OCR 评测等公开项目 | 已核对团队归属和项目入口，具体论文尚未精读 |
| 阿里巴巴 Logics Team / Qwen 产品 | [Logics-Parsing 精读](papers/2509.19760-alibaba-logics-parsing.md)（[原文](https://arxiv.org/abs/2509.19760)）、[Qwen OCR 文档](https://docs.modelstudio.console.alibabacloud.com/zh/model-studio/qwen-vl-ocr) | Logics-Parsing 用布局感知奖励训练端到端解析；Qwen OCR 文档说明有专门产品接口，但不公开足够细节来替代论文 | Logics-Parsing v1 已精读；产品文档只作产品证据 |
| 阿里巴巴高德 AMAP CV Lab | [ABot-OCR 精读](papers/2605.27978-amap-abot-ocr.md)（[原文](https://arxiv.org/abs/2605.27978)）、[官方代码仓库](https://github.com/amap-cvlab/ABot-OCR) | 2B VLM 从页面直接生成 Markdown；训练先分阶段建立文字、公式、表格与布局能力，再用感知奖励和结构奖励优化输出 | v1 已精读 |
| DeepSeek | [DeepSeek-OCR](papers/2510.18234-deepseek-ocr.md)、[DeepSeek-OCR 2](papers/2601.20552-deepseek-ocr2.md) | 把页面视觉编码作为上下文压缩路径；第二版改变视觉 token 的顺序建模，关注长文档解析与生成效率的关系 | 两篇已精读 |
| 小红书 | [FireRed-OCR](papers/2603.01840-firered-ocr.md)、[Multimodal OCR / dots.mocr](papers/2603.13032-multimodal-ocr.md) | 一条路线把通用 VLM 专门化为文档解析器；另一条把图表、示意图等图形也变成可解析的结构内容 | 两篇已精读 |
| 腾讯混元 | [HunyuanOCR](papers/2511.19575-hunyuan-ocr.md)、[HunyuanOCR-1.5](papers/2607.04884-hunyuan-ocr-15.md) | 以小型端到端 OCR VLM 统一识别、结构解析和语义抽取；后续报告进一步讨论训练与推理加速 | 两篇已精读 |
| 腾讯微信 WXG | [微信 OCR 图片文字提取技术介绍](https://developer.cloud.tencent.com/article/1798403) | WXG 工程师明确称微信客户端长按提取文字使用微信自研 OCR；文章描述文字存在性/语种检测、文本图像分类、通用或垂类识别，再做版面重排 | 2021 年工程文章，非近期论文；直接证明微信团队有 OCR 研发与产品实践，不能代表当前模型结构 |
| 面壁智能 OpenBMB | [MiniCPM-OCR 精读](papers/20261027-minicpm-ocr.md)（[仓库](https://github.com/OpenBMB/MiniCPM-OCR)、[1.0 模型卡](https://huggingface.co/openbmb/MiniCPM-OCR-1.0)、[Jev 模型卡](https://huggingface.co/openbmb/MiniCPM-OCR-Jev)、[DSpark 草稿头](https://huggingface.co/openbmb/MiniCPM-OCR-1.0-DSpark)） | 1.3B 只做**区域识别**（版面与读序由外置 PP-DocLayoutV3 提供，故 93.68 是系统分）；2B Jev 把"这段识别对不对"做成**二分类头**；另有 **≈0.3B DSpark 推测解码草稿头**（5 层、每前向 15 token、草稿词表裁至 114,688，必须配 1.0 用），官方 +55% 效率来自这条 draft 路径 | 官方发布稿级（无 arXiv）；1.0、Jev、DSpark 与量化形态均已整理 |
| 智谱 | [GLM-OCR 精读](papers/2603.10910-glm-ocr.md)（[原文 v2](https://arxiv.org/abs/2603.10910)） | 0.4B CogViT + 0.5B GLM 解码器，外置 PP-DocLayout-V3 两阶段；MTP 用共享参数多头，训 10 token/步、推理约 5.2 | v2 已精读 |
| 小米 | [Xiaomi-OCR-0 精读](papers/2609.36136-xiaomi-ocr-0.md)（[原文](https://arxiv.org/abs/2609.36136)） | 0.8B 从 Qwen3.5-0.8B 起，Q-Mask 文本锚定 + CPT + Mix-RL；同一套权重同训解析与 OCR 理解，版面仍外置 | v1 已精读 |
| AutoTrust（JEV 系列） | [JEV 判别线](papers/jev-decision-line.md)（[官方模型卡 JEV-35B](https://huggingface.co/autotrust/JEV-35B)） | 不做解析，做判别：把“问题 + 至多 256 个候选”压成一次前向的概率分布，用按类型标定的温度出概率，用于解析结果质检与多解析器仲裁 | 判别线已整理；无 arXiv 论文可确证，证据等级为官方发布稿 |
| 华为 | [Doc-Researcher 精读](papers/2510.21603-huawei-doc-researcher.md)（[原文](https://arxiv.org/abs/2510.21603)） | 把版面和视觉语义保留、多粒度切分、跨模态检索接到多文档研究流程，关注解析质量如何影响证据检索 | v1 已精读；系统范围超出 OCR 模型 |
| Amazon / AWS AI Labs | [FaithC4 精读](papers/2607.21617-amazon-faithc4.md)（[原文 v2](https://arxiv.org/abs/2607.21617v2)）、[DocVLM](https://arxiv.org/abs/2412.08746)、[TAP-VL](https://www.amazon.science/publications/tap-vl-text-layout-aware-pre-training-for-enriched-vision-language-models) | FaithC4 研究模型会否按语言先验改写可见错字；DocVLM/TAP-VL 则研究将 OCR 文字与版面压缩后接入 VLM | FaithC4 v2 已精读；其余两篇尚未精读 |
| Meta AI | [Nougat](https://arxiv.org/abs/2308.13418)、[Rosetta](https://ai.meta.com/research/publications/rosetta-large-scale-system-for-text-detection-and-recognition-in-images/) | Nougat 把学术 PDF 页转换为结构化标记语言；Rosetta 是面向海量社交图片的文字检测/识别系统 | 研究与系统论文，分别代表文档转写和场景 OCR；尚未精读 |
| NAVER CLOVA | [Donut](https://arxiv.org/abs/2111.15664)、[CLOVA OCR 文档](https://guide.ncloud-docs.com/docs/en/clovaocr-document) | Donut 直接从文档图像生成结构化答案，绕过独立 OCR 引擎；CLOVA OCR 则是文档/证件识别产品 | Donut 是较早且有影响的论文，尚未精读；产品文档只说明公开能力 |
| JD.com 与清华 | [FastOCR 精读](papers/2605.17447-jd-fastocr.md)（[原文](https://arxiv.org/abs/2605.17447)） | 针对文档图像视觉 token 不能被永久丢弃的问题，按解码步骤动态选择注意区域并跨步复用焦点 | v1 已精读 |
| IBM Research | [Docling 技术报告](https://research.ibm.com/publications/docling-technical-report)、[Granite-Docling](https://www.ibm.com/new/announcements/granite-docling-end-to-end-document-conversion) | Docling 是组合版面、表格和 OCR 组件的解析工具链；Granite-Docling 进一步用紧凑 VLM 直接输出结构化文档 | 官方技术报告与产品/模型说明已检索，尚未精读 |
| JPMorgan AI Research | [DocLLM](https://aclanthology.org/2024.acl-long.463/) | 用 OCR 提取的文字框坐标编码版面关系，不依赖视觉编码器，研究表单、收据等视觉文档推理 | ACL 2024 论文，尚未精读 |
| Mistral | [OCR 4 技术介绍](https://mistral.ai/news/ocr-4/) | 产品路线输出文本框、区块类别和置信信息，面向后续搜索与文档工作流；这是厂商发布材料，不是同行评审论文 | 官方产品材料已检索 |
| Upstage | [Document Parse](https://www.upstage.ai/products/document-parse) | 商业解析服务输出 HTML/Markdown、表格和图表结构；现有公开材料主要说明产品能力 | 产品材料已检索，暂未找到足以作为其独立模型研究的公开论文 |
| Google | [Gemini 文档理解说明](https://ai.google.dev/gemini-api/docs/document-processing) | 直接用通用多模态模型读取 PDF 的文本、图表、表格和版式，并支持结构化抽取；文档描述产品能力，不揭示专用 OCR 模型训练机制 | 官方文档已检索 |
| Microsoft | [Azure OCR / Document Intelligence](https://learn.microsoft.com/en-us/azure/ai-services/computer-vision/overview-ocr)、[模型选择说明](https://learn.microsoft.com/en-us/azure/ai-services/document-intelligence/concept/choose-model-feature) | 将 OCR、字段抽取、文档专用模型与生成式内容理解分层提供，体现生产级 IDP 的任务拆分 | 官方文档已检索 |
| Adobe | [Acrobat AI Assistant 文档问答](https://experienceleague.adobe.com/en/docs/document-cloud-learn/acrobat-learning/get-started/ai/ai-assistant) | 以 PDF 阅读、来源定位和多文档问答为产品入口；这说明文档理解应用方向，不等同于公开 OCR 研究 | 官方产品文档已检索 |

阿里至少能确认三条团队/产品线：通义实验室「读光」团队维护 OCR 研究项目，高德 AMAP CV Lab 发布 ABot-OCR，Alibaba Group 的 Logics 团队发布 Logics-Parsing；Qwen OCR 文档则只确认产品能力，不足以据此认定其背后的论文团队。微信也确有腾讯 WXG 工程团队的自研 OCR 公开记录，说明它参与了实际 OCR 研发与产品落地；这篇 2021 年文章不是新模型论文，不能和当前 HunyuanOCR 研究线混为一谈。

其他公司也覆盖了从经典 OCR 到文档 VLM 的不同层次：Amazon 研究 OCR 表征如何补充 VLM，并关注转写的逐字忠实度；Meta 有海量图片 OCR 系统与学术 PDF 转写模型；NAVER 的 Donut 是较早的 OCR-free 文档理解路线；IBM 同时维护解析工具链和紧凑文档 VLM；JD 与清华的 FastOCR 研究如何减少每个生成步骤实际关注的视觉区域。它们不全是近期 OCR 专用模型发布，但都能提供清晰的研究问题或系统路线。

## 仍待解释的误差来源

版面模型决定哪些区域会进入识别器，区域编码影响细小字形能否保留，结构重组决定数值如何关联表头，而检索与问答决定这些关系能否真正参与推理。沿着这条路径，值得优先比较的是同一份原始材料经过不同处理后，最早出现偏差的位置。

例如在同一张表上分别给出原页、正确裁剪和正确结构标注，若仅替换裁剪就能恢复识别，主要限制可能来自选区或分辨率。若只有提供表头跨度和续表关系后才能恢复计算，改进方向更接近结构预测。如果给足证据仍选错统计口径，问题就进一步转向下游推理。这样的对照有助于在固定计算预算下判断，新增资源应优先投入更高分辨率、更细的结构建模，还是按需回看原图。
