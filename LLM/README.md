<div align="center" markdown="1">

# 💬 LLM

**18 条** · 从训练数据、推理和对齐读到长文档、检索与实时对话。

[← 返回首页](<../README.md>) · [完整索引](<../INDEX.md>) · [发展历程与技术谱系](<../docs/lineages/llm.md>) · [跨领域学习路线](<../docs/learning-paths.md>)

</div>

<!-- SCRIPT:panel-readme START · 由 scripts/library_index.py 生成，勿手改 -->

![Entries](https://img.shields.io/badge/Entries-18-3f51b5?style=flat-square)
![Panel](https://img.shields.io/badge/Panel-LLM-9e9e9e?style=flat-square)

## 专题内分析

| 所属报告 | 分册入口 |
| --- | --- |
| 扩散语言模型 | [扩散语言模型的强化学习如何分配奖励与压缩去噪步骤](<DiffusionLM/topics/agentic-rl-and-gibbs-alignment.md>) |
| 扩散语言模型 | [连续扩散与投机验证中的状态、条件和计算复用](<DiffusionLM/topics/continuous-diffusion-and-verification.md>) |
| 扩散语言模型 | [扩散语言模型的词元提交、缓存刷新与位置依赖](<DiffusionLM/topics/when-to-commit-and-refresh.md>) |
| OCR 与文档解析 | [跨页表格的结构恢复与问答证据](<DocumentParsing/topics/cross-page-evidence.md>) |
| OCR 与文档解析 | [文档 OCR 的错误分级与无参考检测](<DocumentParsing/topics/ocr-errors-that-look-right.md>) |
| 大模型辅助运筹建模与求解 | [运筹建模与求解评测：正确性、反馈与基准边界](<OperationsResearch/topics/evaluation-protocols.md>) |
| 训练数据策展 | [预训练数据配比：从稳健重加权到代理回归](<TrainingData/topics/data-mixture.md>) |
| 视觉语言模型（VLM） | [VLM 评测的输入预算与 grounding：模型究竟看到了什么？](<VLM/topics/evaluation-input-budget.md>) |
| 视觉语言模型（VLM） | [VLMEvalKit 如何把 Video-MME 的回答变成分数](<VLM/topics/vlmevalkit-video-mme-path.md>) |

[查看研究专题与分析分册](<../index/by-topic.md>)

## 主报告

| 条目 | 报告 | 规模 |
| :-- | :-- | --: |
| **模型对齐与后训练** | [模型对齐与后训练：方法、目标与证据边界](<Alignment/report.md>) | 182 行 |
| **决策模型（Decision Models）** | [决策模型综述：把概率判断变成可行动的选择](<DecisionModels/report.md>) | 272 行 |
| **扩散语言模型** | [扩散语言模型：从随机遮盖到大规模并行生成](<DiffusionLM/report.md>) | 158 行 |
| **OCR 与文档解析** | [OCR 与文档解析：从字符识别到结构还原](<DocumentParsing/report.md>) | 168 行 |
| **知识编辑与机器遗忘** | [知识编辑与机器遗忘：参数更新、信息隔离与删除评测](<KnowledgeEditing/report.md>) | 133 行 |
| **长上下文** | [长上下文：从可接收长度到有效利用](<LongContext/report.md>) | 208 行 |
| **机制可解释性** | [机制可解释性：从特征猜想走向可检验的计算机制](<MechanisticInterpretability/report.md>) | 133 行 |
| **混合专家模型（MoE）** | [混合专家模型：路由、负载均衡与系统通信](<MoE/report.md>) | 173 行 |
| **模型安全与越狱评测** | [大语言模型安全：攻击面、行为防御与评测边界](<ModelSafety/report.md>) | 110 行 |
| **大模型辅助运筹建模与求解** | [大模型辅助运筹建模与求解：从自然语言到可验证的决策](<OperationsResearch/report.md>) | 138 行 |
| **检索增强生成（RAG）** | [检索增强生成：检索误差怎样传到答案](<RAG/report.md>) | 184 行 |
| **实时多模态交互** | [实时多模态交互：流式输入、全双工轮次与在线评测](<RealtimeMultimodal/report.md>) | 133 行 |
| **推理模型与测试时计算** | [推理模型：测试时计算怎样变成更可靠的解题](<ReasoningModels/report.md>) | 196 行 |
| **LLM 后训练中的强化学习** | [LLM 后训练中的强化学习：轨迹从哪里来，策略何时更新](<ReinforcementLearning/report.md>) | 164 行 |
| **合成数据与自训练** | [合成数据与自训练：模型生成的数据怎样变成训练信号？](<SyntheticData/report.md>) | 127 行 |
| **测试时学习与适应** | [测试时学习与适应：模型在使用时如何更新](<TestTimeAdaptation/report.md>) | 97 行 |
| **训练数据策展** | [训练数据策展：筛选、去重与配比如何改变训练结果](<TrainingData/report.md>) | 99 行 |
| **视觉语言模型（VLM）** | [视觉语言模型：视觉表示如何进入语言模型](<VLM/report.md>) | 153 行 |

## 📎 子文档

<details markdown="1">
<summary><b>模型对齐与后训练</b>（1 份）</summary>

**论文精读**

* [验证器错在哪里，策略会朝哪里更新？从混淆矩阵到梯度几何](<Alignment/papers/2612.24033-gradient-geometry.md>)

</details>

<details markdown="1">
<summary><b>决策模型（Decision Models）</b>（20 份）</summary>

**专题分册**

* [Decision Models 校准证据链：ECE / Brier / 可靠性曲线的实际行为](<DecisionModels/calibration.md>)
* [Decision Models 可执行实验协议（复核清单的可运行化）](<DecisionModels/experiments.md>)
* [Decision Models 分类学：边界、接口谱系与训练目标谱系](<DecisionModels/taxonomy.md>)

**论文精读**

* [2609.23886 — this-that-model-1.0：30 ms / 百万分之一美分的类型化决策模型](<DecisionModels/papers/2609.23886-this-that-model.md>)
* [2609.23986 — Jev-Mem：System One 控制的 Agent 记忆](<DecisionModels/papers/2609.23986-jev-mem.md>)
* [2609.24052 — 大规模校准决策：把警方事故叙述转成概率化事故变量](<DecisionModels/papers/2609.24052-crash-narrative-calibration.md>)
* [2609.24574 — CSS 文本标注中的决策模型横评](<DecisionModels/papers/2609.24574-css-text-annotation.md>)
* [2609.25845 — Visual Jev：共享视觉上下文下的决策](<DecisionModels/papers/2609.25845-visual-jev.md>)
* [2609.26532 — REFLEX：用 Jev 做 Agent 的选择性控制](<DecisionModels/papers/2609.26532-reflex-selective-control.md>)
* [JEV-as-a-Judge：费用优势、门控收益与样本扩容](<DecisionModels/papers/2609.26550-jev-as-a-judge.md>)
* [类型化决策中的选项名称与定义冲突](<DecisionModels/papers/2609.26758-option-name-vs-definition.md>)
* [2609.28613 — Decision Hijacking：对 Jev 类型化概率决策的提示注入](<DecisionModels/papers/2609.28613-decision-hijacking.md>)
* [JevOut 与自然背景下的决策稳定性](<DecisionModels/papers/2609.30243-jevout-natural-context-flip.md>)
* [2609.33209 — 超越校准：类型化决策模型的概率是否满足概率公理？](<DecisionModels/papers/2609.33209-probability-axioms-coherence.md>)
* [2610.09683 — System Switch：快速决策模型何时该停下来思考？](<DecisionModels/papers/2610.09683-system-switch.md>)
* [BayesReAct 如何把不断变化的证据组织成行动依据](<DecisionModels/papers/2612.38526-bayesreact.md>)
* [DECIBEL 如何区分决策模型的位置偏好、权威线索与基座偏好](<DecisionModels/papers/2612.41429-decibel.md>)

**源码分析**

* [决策模型开源实现：实现路径、可复现性与模型卡口径](<DecisionModels/open-implementations.md>)

**辅助来源**

* [选文依据与范围](<DecisionModels/sources/CANDIDATES.md>)
* [来源与版本清单](<DecisionModels/sources/MANIFEST.md>)

</details>

<details markdown="1">
<summary><b>扩散语言模型</b>（20 份）</summary>

**跨论文综合**

* [扩散语言模型的强化学习如何分配奖励与压缩去噪步骤](<DiffusionLM/topics/agentic-rl-and-gibbs-alignment.md>)
* [连续扩散与投机验证中的状态、条件和计算复用](<DiffusionLM/topics/continuous-diffusion-and-verification.md>)
* [扩散语言模型的词元提交、缓存刷新与位置依赖](<DiffusionLM/topics/when-to-commit-and-refresh.md>)

**论文精读**

* [Large Language Diffusion Models（LLaDA）](<DiffusionLM/papers/2502.09992-llada.md>)
* [Block Diffusion: Interpolating Between Autoregressive and Diffusion Language Models](<DiffusionLM/papers/2503.09573-block-diffusion.md>)
* [LLaDA 1.5: Variance-Reduced Preference Optimization for Large Language Diffusion Models](<DiffusionLM/papers/2505.19223-llada-1.5-vrpo.md>)
* [SDAR: A Synergistic Diffusion-AutoRegression Paradigm for Scalable Sequence Generation](<DiffusionLM/papers/2510.06303-sdar.md>)
* [Causal Autoregressive Diffusion Language Model (CARD)](<DiffusionLM/papers/2601.22031-card.md>)
* [并行填词的两种误差如何分离](<DiffusionLM/papers/2612.06600-coordination-conditioning.md>)
* [TriAD 在同一主干上切换因果生成、扩散生成与自投机](<DiffusionLM/papers/2612.29567-triad.md>)
* [Basil 1B 如何同时利用循环深度和扩散块内的并行预测](<DiffusionLM/papers/2612.37545-basil.md>)
* [FloMoT 如何在没有逐词验证的情况下决定提交长度](<DiffusionLM/papers/2612.40371-flomot.md>)
* [连续扩散模型的奖励应当改变词元概率还是嵌入均值](<DiffusionLM/papers/2612.45930-reward-weighted-denoising.md>)
* [DecoDLM 如何分离连续去噪与离散词元分类](<DiffusionLM/papers/2612.47820-decodlm.md>)
* [CD-Spec 如何让连续扩散模型提前计算下一块](<DiffusionLM/papers/2612.49068-cd-spec.md>)
* [LLaDA 2.0：从自回归基座到千亿参数的分块扩散模型](<DiffusionLM/papers/LLaDA2.0-Scaling-to-100B.md>)
* [LLaDA 2.1：可修订的并行解码与跨块编辑](<DiffusionLM/papers/LLaDA2.1-Token-Editing.md>)
* [LLaDA 2.2：面向智能体任务的插入、删除与结构编辑](<DiffusionLM/papers/LLaDA2.2-Levenshtein-Editing.md>)

**辅助来源**

* [选文依据与范围](<DiffusionLM/sources/CANDIDATES.md>)
* [来源与版本清单](<DiffusionLM/sources/MANIFEST.md>)

</details>

<details markdown="1">
<summary><b>OCR 与文档解析</b>（30 份）</summary>

**跨论文综合**

* [跨页表格的结构恢复与问答证据](<DocumentParsing/topics/cross-page-evidence.md>)
* [文档 OCR 的错误分级与无参考检测](<DocumentParsing/topics/ocr-errors-that-look-right.md>)

**论文精读**

* [MiniCPM-OCR：1.3B 只做区域转写，2B 专门判"这段要不要复核"](<DocumentParsing/papers/20261027-minicpm-ocr.md>)
* [OmniDocBench：文档解析分数分别在测什么](<DocumentParsing/papers/2412.07626-omnidocbench.md>)
* [Dolphin：先读版面，再并行解析文档元素](<DocumentParsing/papers/2505.14059-bytedance-dolphin.md>)
* [Logics-Parsing：让强化学习直接惩罚错误的阅读顺序](<DocumentParsing/papers/2509.19760-alibaba-logics-parsing.md>)
* [PaddleOCR-VL：把文档解析拆成版面定位与元素识别](<DocumentParsing/papers/2510.14528-paddleocr-vl.md>)
* [DeepSeek-OCR：把文档文字映射成可压缩的视觉上下文](<DocumentParsing/papers/2510.18234-deepseek-ocr.md>)
* [Doc-Researcher：把文档解析接到多轮证据检索](<DocumentParsing/papers/2510.21603-huawei-doc-researcher.md>)
* [HunyuanOCR：把多类文字视觉任务统一到轻量端到端模型](<DocumentParsing/papers/2511.19575-hunyuan-ocr.md>)
* [DeepSeek-OCR 2：让视觉 token 按阅读逻辑进入语言模型](<DocumentParsing/papers/2601.20552-deepseek-ocr2.md>)
* [FireRed-OCR：把通用 VLM 专门化为结构文档解析器](<DocumentParsing/papers/2603.01840-firered-ocr.md>)
* [GLM-OCR 的两阶段解析与多词元预测](<DocumentParsing/papers/2603.10910-glm-ocr.md>)
* [Multimodal OCR：把图表和示意图也变成文档结构](<DocumentParsing/papers/2603.13032-multimodal-ocr.md>)
* [Qianfan-OCR：把版面分析塞进“思维”里，一个 4B 端到端模型](<DocumentParsing/papers/2603.13398-qianfan-ocr.md>)
* [用粗到细视觉处理降低文档解析成本：PaddleOCR-VL](<DocumentParsing/papers/2603.24326-coarse-to-fine.md>)
* [MDPBench：文档解析的语言与拍摄条件盲区](<DocumentParsing/papers/2603.28130-mdpbench.md>)
* [MinerU2.5-Pro：不动架构，把分数从数据里榨出来——顺手重写了 v1.6 的尺子](<DocumentParsing/papers/2604.04771-mineru2-5-pro.md>)
* [FastOCR：文档图像很稠密，但每一步只需看局部](<DocumentParsing/papers/2605.17447-jd-fastocr.md>)
* [ABot-OCR：先学会看内容，再用奖励修文档结构](<DocumentParsing/papers/2605.27978-amap-abot-ocr.md>)
* [Unlimited OCR：把解码缓存钉成常数，从长时程走向“不限页数”](<DocumentParsing/papers/2606.23050-unlimited-ocr.md>)
* [HunyuanOCR-1.5：用短板驱动的数据和并行草稿加快文档生成](<DocumentParsing/papers/2607.04884-hunyuan-ocr-15.md>)
* [FaithC4：VLM 会照着字抄，还是把它“改正确”](<DocumentParsing/papers/2607.21617-amazon-faithc4.md>)
* [Xiaomi-OCR-0：0.8B 两阶段，一套权重同时干解析与理解](<DocumentParsing/papers/2609.36136-xiaomi-ocr-0.md>)
* [PaddleOCR-VL-1.8：双关系阅读顺序与跨页结构恢复](<DocumentParsing/papers/2612.04209-paddleocr-vl-18.md>)
* [WordPin：如何把重复出现的词放回正确的页面位置](<DocumentParsing/papers/2612.16237-wordpin.md>)
* [OpenOCRv2：文字定位与识别怎样共用数据，又保留不同的监督](<DocumentParsing/papers/2612.19433-openocr-v2.md>)
* [DocRLVR：从页面重排和图块定位学习跨页文档理解](<DocumentParsing/papers/2612.19987-docrlvr.md>)
* [FinixDoc 2.0：财务文档的表格还原、纠错与证据追溯](<DocumentParsing/papers/2612.47992-finixdoc-2.md>)
* [JEV 判别线：把“判断”做成一次前向的分类分布](<DocumentParsing/papers/jev-decision-line.md>)

</details>

<details markdown="1">
<summary><b>知识编辑与机器遗忘</b>（7 份）</summary>

**论文精读**

* [MEMIT：把多条事实更新分配到一组 MLP 层](<KnowledgeEditing/papers/edit-memit-mass.md>)
* [MEND：学习把编辑梯度变成局部权重更新](<KnowledgeEditing/papers/edit-mend-hypernetwork.md>)
* [ROME：把一条事实写入 MLP 的 key–value 关联](<KnowledgeEditing/papers/edit-rome-local-weight.md>)
* [WISE：为持续知识编辑增加可路由的 side memory](<KnowledgeEditing/papers/edit-wise-side-memory.md>)
* [MUSE：把遗忘评测扩展到数据拥有者与模型部署者的六项要求](<KnowledgeEditing/papers/unlearning-muse.md>)
* [Recoverability：表面拒答与信息真正不可恢复之间的差别](<KnowledgeEditing/papers/unlearning-recoverability.md>)
* [TOFU：用可控的虚构作者数据定义遗忘任务](<KnowledgeEditing/papers/unlearning-tofu.md>)

</details>

<details markdown="1">
<summary><b>长上下文</b>（2 份）</summary>

**论文精读**

* [You Don’t Need Long Context：把长历史改写成可持续更新的短状态](<LongContext/papers/2611.05306-you-dont-need-long-context.md>)
* [RoPE-Filter 如何识别真正依赖远处信息的训练文档](<LongContext/papers/2612.45342-rope-filter.md>)

</details>

<details markdown="1">
<summary><b>机制可解释性</b>（5 份）</summary>

**论文精读**

* [Scaling Monosemanticity：大字典提取出什么，又还缺什么](<MechanisticInterpretability/papers/2024-scaling-monosemanticity.md>)
* [On the Biology of a Large Language Model：归因图是机制假说，不是思维转录](<MechanisticInterpretability/papers/2025-attribution-graphs.md>)
* [In-context Learning and Induction Heads：模式复制如何成为可检验电路](<MechanisticInterpretability/papers/2209.11895-induction-heads.md>)
* [Interpretability in the Wild：IOI 电路如何暴露解释的冗余与不完整](<MechanisticInterpretability/papers/2211.00593-ioi-circuit.md>)
* [A Circuit for In-Context Learning：示例怎样写入，再怎样被读出](<MechanisticInterpretability/papers/2611.05344-in-context-learning-circuit.md>)

</details>

<details markdown="1">
<summary><b>模型安全与越狱评测</b>（9 份）</summary>

**论文精读**

* [AutoDAN：把攻击目标与语言可读性一起优化](<ModelSafety/papers/attack-autodan-readable.md>)
* [GCG：对齐模型的离散后缀优化攻击](<ModelSafety/papers/attack-gcg-suffix.md>)
* [PAIR：用攻击模型与目标模型对话式改进提示](<ModelSafety/papers/attack-pair-black-box.md>)
* [Circuit Breakers：从拒答输出改为干预有害生成路径](<ModelSafety/papers/defense-circuit-breakers.md>)
* [Constitutional Classifiers：从规则生成到上下文分类级联](<ModelSafety/papers/defense-constitutional-classifiers.md>)
* [Instruction Hierarchy：训练模型分辨谁有权下达指令](<ModelSafety/papers/defense-instruction-hierarchy.md>)
* [跨语言越狱评测：攻击和防御会不会随语言改变？](<ModelSafety/papers/eval-cross-language.md>)
* [StrongREJECT：评估模型是否提供了可用的有害帮助](<ModelSafety/papers/eval-strongreject.md>)
* [XSTest：把过度拒答作为一类独立测量](<ModelSafety/papers/eval-xstest.md>)

</details>

<details markdown="1">
<summary><b>大模型辅助运筹建模与求解</b>（12 份）</summary>

**跨论文综合**

* [运筹建模与求解评测：正确性、反馈与基准边界](<OperationsResearch/topics/evaluation-protocols.md>)

**论文精读**

* [NL4Opt：从实体识别到优化逻辑表示](<OperationsResearch/papers/2022-nl4opt.md>)
* [EoH：让算法思想和代码一起进化](<OperationsResearch/papers/2401.02051-eoh.md>)
* [OptiMUS：把建模、编码和评估拆成可回修的工作流](<OperationsResearch/papers/2402.10172-optimus.md>)
* [MIPLIB-NL：把大规模 MIP 转成可对照的文本建模任务](<OperationsResearch/papers/2602.10450-miplib-nl.md>)
* [LLM4Branch：按完整求解成本优化分支策略](<OperationsResearch/papers/2605.10401-llm4branch.md>)
* [运筹建模中的需求澄清：最优解为何会随隐含假设改变](<OperationsResearch/papers/2612.08245-problem-specification.md>)
* [OR-Kernel：从最优状态追溯到单个约束块的几何诊断](<OperationsResearch/papers/2612.36606-or-kernel.md>)
* [Step-Opt++：用求解反馈修复失败轨迹，再学习修复后的建模方法](<OperationsResearch/papers/2612.46786-step-opt-plus-plus.md>)
* [FunSearch：固定语言模型，演化被评价的程序](<OperationsResearch/papers/funsearch.md>)
* [LLM-LNS：让 LLM 选择大邻域搜索中的变量](<OperationsResearch/papers/llm-lns.md>)

**辅助来源**

* [来源与版本清单](<OperationsResearch/sources/MANIFEST.md>)

</details>

<details markdown="1">
<summary><b>检索增强生成（RAG）</b>（1 份）</summary>

**论文精读**

* [继续检索会纠正答案，还是引入新的错误？](<RAG/papers/2612.44877-evidence-fragility.md>)

</details>

<details markdown="1">
<summary><b>实时多模态交互</b>（10 份）</summary>

**论文精读**

* [Fish Audio ATD：为什么可以先准备回答，再确认是否开口](<RealtimeMultimodal/papers/2612.21921-fish-atd.md>)
* [LiveDraft：新画面出现时，如何判断上一条描述是否需要改写](<RealtimeMultimodal/papers/2612.40183-livedraft.md>)
* [LLaDA3.0-Live：全双工语音交互中的块扩散自投机与异步委派](<RealtimeMultimodal/papers/2612.44721-llada-live.md>)
* [BayLing-Duplex：用交织通道和状态 token 学会何时听、何时说](<RealtimeMultimodal/papers/duplex-bayling.md>)
* [Moshi：用并行语音流取消预先分段的说话轮次](<RealtimeMultimodal/papers/duplex-moshi.md>)
* [TurnFSM：把语义端点检测和输入拒绝写成状态转移](<RealtimeMultimodal/papers/duplex-turnfsm.md>)
* [Coupled but Late：模型互相说话时，轮次时间会怎样演化？](<RealtimeMultimodal/papers/eval-coupled-but-late.md>)
* [Full-Duplex-Bench：把暂停、回馈、接管和打断拆开测](<RealtimeMultimodal/papers/eval-full-duplex-bench.md>)
* [InstructS2S-Eval：语音指令遵循、输出对齐与响应延迟](<RealtimeMultimodal/papers/eval-instructs2s-eval.md>)
* [TurnBench：把话轮边界预测与对话内容质量分开](<RealtimeMultimodal/papers/eval-turnbench.md>)

</details>

<details markdown="1">
<summary><b>推理模型与测试时计算</b>（4 份）</summary>

**论文精读**

* [循环深度增加时，模型是在组合推理步骤还是修订预测](<ReasoningModels/papers/2612.25599-loops-and-reasoning.md>)
* [ReDAPT：推理模型如何学会在同一词元上反复计算](<ReasoningModels/papers/2612.44397-redapt.md>)
* [Think Long, Read Once：多跳推理中的候选竞争与记忆刷新](<ReasoningModels/papers/2612.46915-think-long-read-once.md>)
* [Dory2.0 如何在同一组权重中训练多种计算深度](<ReasoningModels/papers/2612.47240-dory2.md>)

</details>

<details markdown="1">
<summary><b>LLM 后训练中的强化学习</b>（11 份）</summary>

**论文精读**

* [PRM800K 的过程监督如何改善数学解答的选择](<ReinforcementLearning/papers/2305.20050-prm800k.md>)
* [过程奖励模型的标签含义与评测选择](<ReinforcementLearning/papers/2501.07301-process-reward-model-lessons.md>)
* [仅验证最终答案的强化学习何时能够改善推理过程](<ReinforcementLearning/papers/2506.14245-rlvr-correct-reasoning.md>)
* [Where the Verifier Fails：RLVR 奖励信号的类别级审计](<ReinforcementLearning/papers/2609.01354-category-level-verifier-audit.md>)
* [Verifier Errors in RLVR：奖励黑客、反馈边界与选择性控制](<ReinforcementLearning/papers/2609.35677-verifier-errors-selective-control.md>)
* [FS-OPSD：在推理分岔处限制参考解的影响](<ReinforcementLearning/papers/2612.42611-fs-opsd.md>)
* [LOOP：长时序交互中更新 token、turn 还是整条轨迹](<ReinforcementLearning/papers/loop.md>)
* [Online Preference Optimisation：偏好数据分布随策略移动](<ReinforcementLearning/papers/online-preference.md>)
* [PRIME：用终局标签在线学习 token 级隐式过程奖励](<ReinforcementLearning/papers/prime.md>)

**辅助来源**

* [选文依据与范围](<ReinforcementLearning/sources/CANDIDATES.md>)
* [来源与版本清单](<ReinforcementLearning/sources/MANIFEST.md>)

</details>

<details markdown="1">
<summary><b>合成数据与自训练</b>（9 份）</summary>

**论文精读**

* [KITE：迭代指令调优中的合成数据怎样避免技能极化？](<SyntheticData/papers/feedback-iterative-instruction.md>)
* [Demystifying Synthetic Data：预训练中的合成数据何时有益？](<SyntheticData/papers/feedback-pretraining-mixtures.md>)
* [The Curse of Recursion：递归训练何时会丢失分布尾部？](<SyntheticData/papers/feedback-recursive-model-collapse.md>)
* [Evol-Instruct：沿难度轴演化指令，再用过滤器阻止无效变异](<SyntheticData/papers/instruction-evol-instruct.md>)
* [Self-Instruct：让模型从少量种子任务逐步扩展指令池](<SyntheticData/papers/instruction-self-instruct.md>)
* [UltraFeedback：把多模型回答转成带理由的 AI 偏好反馈](<SyntheticData/papers/instruction-ultrafeedback.md>)
* [Orca：以分阶段教师轨迹教学生解释复杂答案](<SyntheticData/papers/reasoning-orca.md>)
* [ReST：把模型生成候选变成可重复利用的离线提升集](<SyntheticData/papers/reasoning-rest.md>)
* [STaR：正确答案过滤与答案提示下的 rationale bootstrapping](<SyntheticData/papers/reasoning-star.md>)

</details>

<details markdown="1">
<summary><b>测试时学习与适应</b>（4 份）</summary>

**论文精读**

* [Test-Time Training on Nearest Neighbors：为单个测试样本建立局部适应](<TestTimeAdaptation/papers/2305.18466-test-time-training-nearest-neighbors.md>)
* [Test-Time Learning for Large Language Models：用无标签输入适应目标域](<TestTimeAdaptation/papers/2505.20633-test-time-learning-llms.md>)
* [Learning to Discover at Test Time：为一个问题持续训练出一个更好解](<TestTimeAdaptation/papers/2601.16175-learning-to-discover.md>)
* [In-Place Test-Time Training：把 MLP 投影变成快速可更新的上下文状态](<TestTimeAdaptation/papers/2604.06169-in-place-ttt.md>)

</details>

<details markdown="1">
<summary><b>训练数据策展</b>（6 份）</summary>

**跨论文综合**

* [预训练数据配比：从稳健重加权到代理回归](<TrainingData/topics/data-mixture.md>)

**论文精读**

* [Deduplicating Training Data：去重对记忆与困惑度的影响](<TrainingData/papers/2107.06499-deduplicating-training-data.md>)
* [DataComp-LM：用固定训练预算比较数据策展](<TrainingData/papers/2406.11794-datacomp-lm.md>)
* [FineWeb：抽取、过滤与去重的条件效应](<TrainingData/papers/2406.17557-fineweb.md>)

**辅助来源**

* [选文依据与范围](<TrainingData/sources/CANDIDATES.md>)
* [来源与版本清单](<TrainingData/sources/MANIFEST.md>)

</details>

<details markdown="1">
<summary><b>视觉语言模型（VLM）</b>（3 份）</summary>

**跨论文综合**

* [VLM 评测的输入预算与 grounding：模型究竟看到了什么？](<VLM/topics/evaluation-input-budget.md>)
* [VLMEvalKit 如何把 Video-MME 的回答变成分数](<VLM/topics/vlmevalkit-video-mme-path.md>)

**论文精读**

* [Video-MME：长视频评测测到的是什么](<VLM/papers/2405.21075-videomme.md>)

</details>

<!-- SCRIPT:panel-readme END -->

---

<sub>本 README 由 `scripts/library_index.py` 自动生成（`scripts/panels.json` 驱动）；详见[完整索引](<../INDEX.md>)与[研究专题](<../index/by-topic.md>)。</sub>
