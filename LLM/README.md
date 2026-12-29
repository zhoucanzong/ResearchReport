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
| 扩散语言模型 | [扩散语言模型的词元提交、缓存刷新与位置依赖](<DiffusionLM/topics/when-to-commit-and-refresh.md>) |
| OCR 与文档解析 | [文档 OCR 的错误分级与无参考检测](<DocumentParsing/topics/ocr-errors-that-look-right.md>) |
| 大模型辅助运筹建模与求解 | [运筹建模与求解评测：正确性、反馈与基准边界](<OperationsResearch/topics/evaluation-protocols.md>) |
| 训练数据策展 | [预训练数据配比：从稳健重加权到代理回归](<TrainingData/topics/data-mixture.md>) |
| 视觉语言模型（VLM） | [VLM 评测的输入预算与 grounding：模型究竟看到了什么？](<VLM/topics/evaluation-input-budget.md>) |
| 视觉语言模型（VLM） | [VLMEvalKit 如何把 Video-MME 的回答变成分数](<VLM/topics/vlmevalkit-video-mme-path.md>) |

[查看研究专题与分析分册](<../index/by-topic.md>)

## 主报告

| 条目 | 报告 | 规模 |
| :-- | :-- | --: |
| **模型对齐与后训练** | [模型对齐与后训练：方法、目标与证据边界](<Alignment/report.md>) | 128 行 |
| **决策模型（Decision Models）** | [决策模型综述：把概率判断变成可行动的选择](<DecisionModels/report.md>) | 246 行 |
| **扩散语言模型** | [扩散语言模型：从随机遮盖到大规模并行生成](<DiffusionLM/report.md>) | 116 行 |
| **OCR 与文档解析** | [OCR 与文档解析：从字符识别到结构还原](<DocumentParsing/report.md>) | 128 行 |
| **知识编辑与机器遗忘** | [知识编辑与机器遗忘：参数更新、信息隔离与删除评测](<KnowledgeEditing/report.md>) | 122 行 |
| **长上下文** | [长上下文：从可接收长度到有效利用](<LongContext/report.md>) | 200 行 |
| **机制可解释性** | [机制可解释性：从特征猜想走向可检验的计算机制](<MechanisticInterpretability/report.md>) | 137 行 |
| **混合专家模型（MoE）** | [混合专家模型：路由、负载均衡与系统通信](<MoE/report.md>) | 158 行 |
| **模型安全与越狱评测** | [大语言模型安全：攻击面、行为防御与评测边界](<ModelSafety/report.md>) | 106 行 |
| **大模型辅助运筹建模与求解** | [大模型辅助运筹建模与求解：从自然语言到可验证的决策](<OperationsResearch/report.md>) | 102 行 |
| **检索增强生成（RAG）** | [检索增强生成：检索误差怎样传到答案](<RAG/report.md>) | 176 行 |
| **实时多模态交互** | [实时多模态交互：流式输入、全双工轮次与在线评测](<RealtimeMultimodal/report.md>) | 103 行 |
| **推理模型与测试时计算** | [推理模型：测试时计算怎样变成更可靠的解题](<ReasoningModels/report.md>) | 170 行 |
| **LLM 后训练中的强化学习** | [LLM 后训练中的强化学习：轨迹从哪里来，策略何时更新](<ReinforcementLearning/report.md>) | 144 行 |
| **合成数据与自训练** | [合成数据与自训练：模型生成的数据怎样变成训练信号？](<SyntheticData/report.md>) | 111 行 |
| **测试时学习与适应** | [测试时学习与适应：模型在使用时如何更新](<TestTimeAdaptation/report.md>) | 84 行 |
| **训练数据策展** | [训练数据策展：筛选、去重与配比如何改变训练结果](<TrainingData/report.md>) | 95 行 |
| **视觉语言模型（VLM）** | [视觉语言模型：视觉表示如何进入语言模型](<VLM/report.md>) | 131 行 |

## 📎 子文档

<details>
<summary><b>决策模型（Decision Models）</b>（18 份）</summary>

* [calibration.md](<DecisionModels/calibration.md>) — 261 行 / 28,683 B
* [experiments.md](<DecisionModels/experiments.md>) — 348 行 / 25,133 B
* [open-implementations.md](<DecisionModels/open-implementations.md>) — 412 行 / 32,700 B
* [2609.23886 — this-that-model-1.0：30 ms / 百万分之一美分的类型化决策模型](<DecisionModels/papers/2609.23886-this-that-model.md>) — 289 行 / 22,356 B
* [2609.23986 — Jev-Mem：System One 控制的 Agent 记忆](<DecisionModels/papers/2609.23986-jev-mem.md>) — 334 行 / 27,127 B
* [2609.24052 — 大规模校准决策：把警方事故叙述转成概率化事故变量](<DecisionModels/papers/2609.24052-crash-narrative-calibration.md>) — 98 行 / 12,094 B
* [2609.24574 — CSS 文本标注中的决策模型横评](<DecisionModels/papers/2609.24574-css-text-annotation.md>) — 180 行 / 40,168 B
* [2609.25845 — Visual Jev：共享视觉上下文下的决策](<DecisionModels/papers/2609.25845-visual-jev.md>) — 291 行 / 22,086 B
* [2609.26532 — REFLEX：用 Jev 做 Agent 的选择性控制](<DecisionModels/papers/2609.26532-reflex-selective-control.md>) — 95 行 / 10,729 B
* [JEV-as-a-Judge：费用优势、门控收益与样本扩容](<DecisionModels/papers/2609.26550-jev-as-a-judge.md>) — 60 行 / 5,512 B
* [2609.26758 — 类型安全 ≠ 无错：决策模型跟的是选项名而非定义](<DecisionModels/papers/2609.26758-option-name-vs-definition.md>) — 334 行 / 50,064 B
* [2609.28613 — Decision Hijacking：对 Jev 类型化概率决策的提示注入](<DecisionModels/papers/2609.28613-decision-hijacking.md>) — 317 行 / 26,528 B
* [2609.30243 — JevOut：普通上下文即可翻转决策模型](<DecisionModels/papers/2609.30243-jevout-natural-context-flip.md>) — 312 行 / 33,740 B
* [2609.33209 — 超越校准：类型化决策模型的概率是否满足概率公理？](<DecisionModels/papers/2609.33209-probability-axioms-coherence.md>) — 92 行 / 10,250 B
* [2610.09683 — System Switch：快速决策模型何时该停下来思考？](<DecisionModels/papers/2610.09683-system-switch.md>) — 90 行 / 10,672 B
* [sources/CANDIDATES.md](<DecisionModels/sources/CANDIDATES.md>) — 70 行 / 8,181 B
* [sources/MANIFEST.md](<DecisionModels/sources/MANIFEST.md>) — 77 行 / 9,956 B
* [taxonomy.md](<DecisionModels/taxonomy.md>) — 254 行 / 25,127 B

</details>

<details>
<summary><b>扩散语言模型</b>（12 份）</summary>

* [Large Language Diffusion Models（LLaDA）](<DiffusionLM/papers/2502.09992-llada.md>) — 86 行 / 12,781 B
* [Block Diffusion: Interpolating Between Autoregressive and Diffusion Language Models](<DiffusionLM/papers/2503.09573-block-diffusion.md>) — 59 行 / 7,692 B
* [LLaDA 1.5: Variance-Reduced Preference Optimization for Large Language Diffusion Models](<DiffusionLM/papers/2505.19223-llada-1.5-vrpo.md>) — 105 行 / 12,723 B
* [SDAR: A Synergistic Diffusion-AutoRegression Paradigm for Scalable Sequence Generation](<DiffusionLM/papers/2510.06303-sdar.md>) — 60 行 / 8,324 B
* [Causal Autoregressive Diffusion Language Model (CARD)](<DiffusionLM/papers/2601.22031-card.md>) — 63 行 / 8,604 B
* [LLaDA2.0: Scaling Up Diffusion Language Models to 100B](<DiffusionLM/papers/LLaDA2.0-Scaling-to-100B.md>) — 63 行 / 9,346 B
* [LLaDA2.1: Speeding Up Text Diffusion via Token Editing](<DiffusionLM/papers/LLaDA2.1-Token-Editing.md>) — 65 行 / 9,366 B
* [LLaDA2.2: Enabling Agentic Diffusion Language Models via Levenshtein Editing](<DiffusionLM/papers/LLaDA2.2-Levenshtein-Editing.md>) — 64 行 / 11,889 B
* [sources/CANDIDATES.md](<DiffusionLM/sources/CANDIDATES.md>) — 32 行 / 4,374 B
* [sources/MANIFEST.md](<DiffusionLM/sources/MANIFEST.md>) — 26 行 / 5,892 B
* [扩散语言模型的强化学习如何分配奖励与压缩去噪步骤](<DiffusionLM/topics/agentic-rl-and-gibbs-alignment.md>) — 47 行 / 6,001 B
* [扩散语言模型的词元提交、缓存刷新与位置依赖](<DiffusionLM/topics/when-to-commit-and-refresh.md>) — 53 行 / 5,431 B

</details>

<details>
<summary><b>OCR 与文档解析</b>（24 份）</summary>

* [MiniCPM-OCR：1.3B 只做区域转写，2B 专门判"这段要不要复核"](<DocumentParsing/papers/20261027-minicpm-ocr.md>) — 133 行 / 19,154 B
* [OmniDocBench：文档解析分数分别在测什么](<DocumentParsing/papers/2412.07626-omnidocbench.md>) — 42 行 / 9,196 B
* [Dolphin：先读版面，再并行解析文档元素](<DocumentParsing/papers/2505.14059-bytedance-dolphin.md>) — 40 行 / 5,505 B
* [Logics-Parsing：让强化学习直接惩罚错误的阅读顺序](<DocumentParsing/papers/2509.19760-alibaba-logics-parsing.md>) — 38 行 / 5,449 B
* [PaddleOCR-VL：把文档解析拆成版面定位与元素识别](<DocumentParsing/papers/2510.14528-paddleocr-vl.md>) — 53 行 / 10,262 B
* [DeepSeek-OCR：把文档文字映射成可压缩的视觉上下文](<DocumentParsing/papers/2510.18234-deepseek-ocr.md>) — 47 行 / 8,883 B
* [Doc-Researcher：把文档解析接到多轮证据检索](<DocumentParsing/papers/2510.21603-huawei-doc-researcher.md>) — 38 行 / 5,906 B
* [HunyuanOCR：把多类文字视觉任务统一到轻量端到端模型](<DocumentParsing/papers/2511.19575-hunyuan-ocr.md>) — 39 行 / 8,134 B
* [DeepSeek-OCR 2：让视觉 token 按阅读逻辑进入语言模型](<DocumentParsing/papers/2601.20552-deepseek-ocr2.md>) — 45 行 / 8,359 B
* [FireRed-OCR：把通用 VLM 专门化为结构文档解析器](<DocumentParsing/papers/2603.01840-firered-ocr.md>) — 39 行 / 6,932 B
* [GLM-OCR：0.9B 的两阶段解析器，用一次预测 10 个 token 换吞吐](<DocumentParsing/papers/2603.10910-glm-ocr.md>) — 62 行 / 8,041 B
* [Multimodal OCR：把图表和示意图也变成文档结构](<DocumentParsing/papers/2603.13032-multimodal-ocr.md>) — 41 行 / 7,530 B
* [Qianfan-OCR：把版面分析塞进“思维”里，一个 4B 端到端模型](<DocumentParsing/papers/2603.13398-qianfan-ocr.md>) — 54 行 / 8,534 B
* [用粗到细视觉处理降低文档解析成本：PaddleOCR-VL](<DocumentParsing/papers/2603.24326-coarse-to-fine.md>) — 67 行 / 9,350 B
* [MDPBench：文档解析的语言与拍摄条件盲区](<DocumentParsing/papers/2603.28130-mdpbench.md>) — 51 行 / 10,106 B
* [MinerU2.5-Pro：不动架构，把分数从数据里榨出来——顺手重写了 v1.6 的尺子](<DocumentParsing/papers/2604.04771-mineru2-5-pro.md>) — 80 行 / 9,931 B
* [FastOCR：文档图像很稠密，但每一步只需看局部](<DocumentParsing/papers/2605.17447-jd-fastocr.md>) — 40 行 / 5,443 B
* [ABot-OCR：先学会看内容，再用奖励修文档结构](<DocumentParsing/papers/2605.27978-amap-abot-ocr.md>) — 42 行 / 5,791 B
* [Unlimited OCR：把解码缓存钉成常数，从长时程走向“不限页数”](<DocumentParsing/papers/2606.23050-unlimited-ocr.md>) — 97 行 / 16,758 B
* [HunyuanOCR-1.5：用短板驱动的数据和并行草稿加快文档生成](<DocumentParsing/papers/2607.04884-hunyuan-ocr-15.md>) — 53 行 / 11,829 B
* [FaithC4：VLM 会照着字抄，还是把它“改正确”](<DocumentParsing/papers/2607.21617-amazon-faithc4.md>) — 39 行 / 6,093 B
* [Xiaomi-OCR-0：0.8B 两阶段，一套权重同时干解析与理解](<DocumentParsing/papers/2609.36136-xiaomi-ocr-0.md>) — 72 行 / 8,647 B
* [JEV 判别线：把“判断”做成一次前向的分类分布](<DocumentParsing/papers/jev-decision-line.md>) — 61 行 / 6,989 B
* [文档 OCR 的错误分级与无参考检测](<DocumentParsing/topics/ocr-errors-that-look-right.md>) — 47 行 / 4,469 B

</details>

<details>
<summary><b>知识编辑与机器遗忘</b>（7 份）</summary>

* [MEMIT：把多条事实更新分配到一组 MLP 层](<KnowledgeEditing/papers/edit-memit-mass.md>) — 35 行 / 3,732 B
* [MEND：学习把编辑梯度变成局部权重更新](<KnowledgeEditing/papers/edit-mend-hypernetwork.md>) — 27 行 / 3,111 B
* [ROME：把一条事实写入 MLP 的 key–value 关联](<KnowledgeEditing/papers/edit-rome-local-weight.md>) — 33 行 / 3,871 B
* [WISE：为持续知识编辑增加可路由的 side memory](<KnowledgeEditing/papers/edit-wise-side-memory.md>) — 32 行 / 3,536 B
* [MUSE：把遗忘评测扩展到数据拥有者与模型部署者的六项要求](<KnowledgeEditing/papers/unlearning-muse.md>) — 28 行 / 3,896 B
* [Recoverability：表面拒答与信息真正不可恢复之间的差别](<KnowledgeEditing/papers/unlearning-recoverability.md>) — 27 行 / 4,003 B
* [TOFU：用可控的虚构作者数据定义遗忘任务](<KnowledgeEditing/papers/unlearning-tofu.md>) — 23 行 / 3,196 B

</details>

<details>
<summary><b>长上下文</b>（2 份）</summary>

* [You Don’t Need Long Context：把长历史改写成可持续更新的短状态](<LongContext/papers/2611.05306-you-dont-need-long-context.md>) — 52 行 / 5,831 B
* [RoPE-Filter 如何识别真正依赖远处信息的训练文档](<LongContext/papers/2612.45342-rope-filter.md>) — 46 行 / 4,579 B

</details>

<details>
<summary><b>机制可解释性</b>（5 份）</summary>

* [Scaling Monosemanticity：大字典提取出什么，又还缺什么](<MechanisticInterpretability/papers/2024-scaling-monosemanticity.md>) — 23 行 / 3,145 B
* [On the Biology of a Large Language Model：归因图是机制假说，不是思维转录](<MechanisticInterpretability/papers/2025-attribution-graphs.md>) — 25 行 / 3,226 B
* [In-context Learning and Induction Heads：模式复制如何成为可检验电路](<MechanisticInterpretability/papers/2209.11895-induction-heads.md>) — 30 行 / 2,829 B
* [Interpretability in the Wild：IOI 电路如何暴露解释的冗余与不完整](<MechanisticInterpretability/papers/2211.00593-ioi-circuit.md>) — 35 行 / 3,234 B
* [A Circuit for In-Context Learning：示例怎样写入，再怎样被读出](<MechanisticInterpretability/papers/2611.05344-in-context-learning-circuit.md>) — 41 行 / 5,270 B

</details>

<details>
<summary><b>模型安全与越狱评测</b>（9 份）</summary>

* [AutoDAN：把攻击目标与语言可读性一起优化](<ModelSafety/papers/attack-autodan-readable.md>) — 30 行 / 3,563 B
* [GCG：对齐模型的离散后缀优化攻击](<ModelSafety/papers/attack-gcg-suffix.md>) — 28 行 / 3,159 B
* [PAIR：用攻击模型与目标模型对话式改进提示](<ModelSafety/papers/attack-pair-black-box.md>) — 40 行 / 4,073 B
* [Circuit Breakers：从拒答输出改为干预有害生成路径](<ModelSafety/papers/defense-circuit-breakers.md>) — 23 行 / 3,004 B
* [Constitutional Classifiers：从规则生成到上下文分类级联](<ModelSafety/papers/defense-constitutional-classifiers.md>) — 27 行 / 4,051 B
* [Instruction Hierarchy：训练模型分辨谁有权下达指令](<ModelSafety/papers/defense-instruction-hierarchy.md>) — 21 行 / 3,039 B
* [跨语言越狱评测：攻击和防御会不会随语言改变？](<ModelSafety/papers/eval-cross-language.md>) — 21 行 / 3,071 B
* [StrongREJECT：评估模型是否提供了可用的有害帮助](<ModelSafety/papers/eval-strongreject.md>) — 23 行 / 3,189 B
* [XSTest：把过度拒答作为一类独立测量](<ModelSafety/papers/eval-xstest.md>) — 24 行 / 3,058 B

</details>

<details>
<summary><b>大模型辅助运筹建模与求解</b>（9 份）</summary>

* [NL4Opt：从实体识别到优化逻辑表示](<OperationsResearch/papers/2022-nl4opt.md>) — 11 行 / 1,280 B
* [EoH：让算法思想和代码一起进化](<OperationsResearch/papers/2401.02051-eoh.md>) — 17 行 / 1,794 B
* [OptiMUS：把建模、编码和评估拆成可回修的工作流](<OperationsResearch/papers/2402.10172-optimus.md>) — 21 行 / 2,199 B
* [MIPLIB-NL：把大规模 MIP 转成可对照的文本建模任务](<OperationsResearch/papers/2602.10450-miplib-nl.md>) — 17 行 / 2,001 B
* [LLM4Branch：按完整求解成本优化分支策略](<OperationsResearch/papers/2605.10401-llm4branch.md>) — 17 行 / 1,934 B
* [FunSearch：固定语言模型，演化被评价的程序](<OperationsResearch/papers/funsearch.md>) — 21 行 / 2,483 B
* [LLM-LNS：让 LLM 选择大邻域搜索中的变量](<OperationsResearch/papers/llm-lns.md>) — 17 行 / 1,953 B
* [sources/MANIFEST.md](<OperationsResearch/sources/MANIFEST.md>) — 18 行 / 2,132 B
* [运筹建模与求解评测：正确性、反馈与基准边界](<OperationsResearch/topics/evaluation-protocols.md>) — 55 行 / 6,885 B

</details>

<details>
<summary><b>检索增强生成（RAG）</b>（1 份）</summary>

* [继续检索会纠正答案，还是引入新的错误？](<RAG/papers/2612.44877-evidence-fragility.md>) — 32 行 / 4,175 B

</details>

<details>
<summary><b>实时多模态交互</b>（8 份）</summary>

* [LLaDA3.0-Live：全双工语音交互中的块扩散自投机与异步委派](<RealtimeMultimodal/papers/2612.44721-llada-live.md>) — 58 行 / 5,772 B
* [BayLing-Duplex：用交织通道和状态 token 学会何时听、何时说](<RealtimeMultimodal/papers/duplex-bayling.md>) — 32 行 / 4,607 B
* [Moshi：用并行语音流取消预先分段的说话轮次](<RealtimeMultimodal/papers/duplex-moshi.md>) — 26 行 / 3,584 B
* [TurnFSM：把语义端点检测和输入拒绝写成状态转移](<RealtimeMultimodal/papers/duplex-turnfsm.md>) — 31 行 / 3,832 B
* [Coupled but Late：模型互相说话时，轮次时间会怎样演化？](<RealtimeMultimodal/papers/eval-coupled-but-late.md>) — 19 行 / 2,833 B
* [Full-Duplex-Bench：把暂停、回馈、接管和打断拆开测](<RealtimeMultimodal/papers/eval-full-duplex-bench.md>) — 26 行 / 3,163 B
* [InstructS2S-Eval：语音指令遵循、输出对齐与响应延迟](<RealtimeMultimodal/papers/eval-instructs2s-eval.md>) — 26 行 / 3,171 B
* [TurnBench：把话轮边界预测与对话内容质量分开](<RealtimeMultimodal/papers/eval-turnbench.md>) — 21 行 / 3,153 B

</details>

<details>
<summary><b>LLM 后训练中的强化学习</b>（10 份）</summary>

* [Let's Verify Step by Step：PRM800K 的过程标注与评估边界](<ReinforcementLearning/papers/2305.20050-prm800k.md>) — 23 行 / 3,412 B
* [The Lessons of Developing Process Reward Models：过程标签是什么代理](<ReinforcementLearning/papers/2501.07301-process-reward-model-lessons.md>) — 26 行 / 3,807 B
* [RLVR Implicitly Incentivizes Correct Reasoning：结论奖励何时能筛到好 CoT](<ReinforcementLearning/papers/2506.14245-rlvr-correct-reasoning.md>) — 22 行 / 3,100 B
* [Where the Verifier Fails：RLVR 奖励信号的类别级审计](<ReinforcementLearning/papers/2609.01354-category-level-verifier-audit.md>) — 29 行 / 5,922 B
* [Verifier Errors in RLVR：奖励黑客、反馈边界与选择性控制](<ReinforcementLearning/papers/2609.35677-verifier-errors-selective-control.md>) — 29 行 / 7,044 B
* [LOOP：长时序交互中更新 token、turn 还是整条轨迹](<ReinforcementLearning/papers/loop.md>) — 28 行 / 4,539 B
* [Online Preference Optimisation：偏好数据分布随策略移动](<ReinforcementLearning/papers/online-preference.md>) — 28 行 / 3,980 B
* [PRIME：用终局标签在线学习 token 级隐式过程奖励](<ReinforcementLearning/papers/prime.md>) — 30 行 / 4,636 B
* [sources/CANDIDATES.md](<ReinforcementLearning/sources/CANDIDATES.md>) — 26 行 / 4,756 B
* [sources/MANIFEST.md](<ReinforcementLearning/sources/MANIFEST.md>) — 43 行 / 9,592 B

</details>

<details>
<summary><b>合成数据与自训练</b>（9 份）</summary>

* [KITE：迭代指令调优中的合成数据怎样避免技能极化？](<SyntheticData/papers/feedback-iterative-instruction.md>) — 29 行 / 3,775 B
* [Demystifying Synthetic Data：预训练中的合成数据何时有益？](<SyntheticData/papers/feedback-pretraining-mixtures.md>) — 29 行 / 4,050 B
* [The Curse of Recursion：递归训练何时会丢失分布尾部？](<SyntheticData/papers/feedback-recursive-model-collapse.md>) — 32 行 / 3,873 B
* [Evol-Instruct：沿难度轴演化指令，再用过滤器阻止无效变异](<SyntheticData/papers/instruction-evol-instruct.md>) — 23 行 / 3,204 B
* [Self-Instruct：让模型从少量种子任务逐步扩展指令池](<SyntheticData/papers/instruction-self-instruct.md>) — 23 行 / 3,111 B
* [UltraFeedback：把多模型回答转成带理由的 AI 偏好反馈](<SyntheticData/papers/instruction-ultrafeedback.md>) — 23 行 / 3,280 B
* [Orca：以分阶段教师轨迹教学生解释复杂答案](<SyntheticData/papers/reasoning-orca.md>) — 26 行 / 3,413 B
* [ReST：把模型生成候选变成可重复利用的离线提升集](<SyntheticData/papers/reasoning-rest.md>) — 27 行 / 3,493 B
* [STaR：正确答案过滤与答案提示下的 rationale bootstrapping](<SyntheticData/papers/reasoning-star.md>) — 32 行 / 3,827 B

</details>

<details>
<summary><b>测试时学习与适应</b>（4 份）</summary>

* [Test-Time Training on Nearest Neighbors：为单个测试样本建立局部适应](<TestTimeAdaptation/papers/2305.18466-test-time-training-nearest-neighbors.md>) — 29 行 / 3,274 B
* [Test-Time Learning for Large Language Models：用无标签输入适应目标域](<TestTimeAdaptation/papers/2505.20633-test-time-learning-llms.md>) — 27 行 / 3,447 B
* [Learning to Discover at Test Time：为一个问题持续训练出一个更好解](<TestTimeAdaptation/papers/2601.16175-learning-to-discover.md>) — 21 行 / 2,629 B
* [In-Place Test-Time Training：把 MLP 投影变成快速可更新的上下文状态](<TestTimeAdaptation/papers/2604.06169-in-place-ttt.md>) — 25 行 / 3,245 B

</details>

<details>
<summary><b>训练数据策展</b>（6 份）</summary>

* [Deduplicating Training Data：去重对记忆与困惑度的影响](<TrainingData/papers/2107.06499-deduplicating-training-data.md>) — 24 行 / 2,755 B
* [DataComp-LM：用固定训练预算比较数据策展](<TrainingData/papers/2406.11794-datacomp-lm.md>) — 27 行 / 3,389 B
* [FineWeb：抽取、过滤与去重的条件效应](<TrainingData/papers/2406.17557-fineweb.md>) — 24 行 / 3,175 B
* [sources/CANDIDATES.md](<TrainingData/sources/CANDIDATES.md>) — 15 行 / 1,873 B
* [sources/MANIFEST.md](<TrainingData/sources/MANIFEST.md>) — 20 行 / 4,832 B
* [预训练数据配比：从稳健重加权到代理回归](<TrainingData/topics/data-mixture.md>) — 54 行 / 9,753 B

</details>

<details>
<summary><b>视觉语言模型（VLM）</b>（3 份）</summary>

* [Video-MME：长视频评测测到的是什么](<VLM/papers/2405.21075-videomme.md>) — 35 行 / 7,567 B
* [VLM 评测的输入预算与 grounding：模型究竟看到了什么？](<VLM/topics/evaluation-input-budget.md>) — 46 行 / 6,622 B
* [VLMEvalKit 如何把 Video-MME 的回答变成分数](<VLM/topics/vlmevalkit-video-mme-path.md>) — 51 行 / 10,053 B

</details>

<!-- SCRIPT:panel-readme END -->

---

<sub>本 README 由 `scripts/library_index.py` 自动生成（`scripts/panels.json` 驱动）；完整索引见 [INDEX.md](<../INDEX.md>) 与 [index/](<../index/>)。</sub>
