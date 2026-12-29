# Research 仓库图书馆索引

> 本文件由 scripts/library_index.py 自动生成，请勿手改。
> 生成命令：`python3 scripts/library_index.py --repo-root . --out-root .`
> 输出根目录：`.`
> 条目口径：条目 = `report.md`

---

## 统计总览

> 数字由 `scripts/library_index.py` 产出；机器可读版见 [index/stats.json](<index/stats.json>)。生成物（本文件、`index/*`）不计入**条目与文档**计数；「纳入版本控制」两行取自 `git ls-files`，**含**生成物本身。

| 指标 | 数量 |
| --- | --- |
| **条目数**（`report.md`） | **84** |
| 板块（[`scripts/panels.json`](<scripts/panels.json>)） | Models 23 · LLM 18 · Agents 4 · AIGC 9 · WorldModel 3 · AI4Science 10 · Evaluation 2 · Infra 6 · OpenSource 9 |
| 附属文档总数（含来源与存档） | 420 |
| 其中 · 专题分册 | 10 |
| 其中 · 跨论文综合 | 33 |
| 其中 · 论文精读 | 285 |
| 其中 · 源码分析 | 17 |
| 其中 · 辅助来源 | 60 |
| 其中 · 历史归档 | 11 |
| 其中 · 工作材料 | 4 |
| 条目正文行数（剔除 front-matter） | 19,996 |
| 条目字节 | 2,227,275 B |
| 带 front-matter 的条目 | 84 |
| 带合法 `date` 的条目 | 54 |
| 文档（除生成物外的全部 `.md`） | 539 |
| 其中文件名 `README.md` | 11 |
| 纳入版本控制的文件 | 576 |
| 纳入版本控制的 `.md` | 547 |

> 条目 = `report.md`；`README.md`（根 / 子库 / `scripts/`）、`docs/*.md`、`notes/`、`raw-extracts/`、`plan.md`、`sources-index.md`、`knowledge-graph.md` 均按文档统计。学习分册按内容分类，包含专题分册、跨论文综合、论文精读与源码分析。辅助来源、历史归档与工作材料单列。分册数统计的是文档，一篇分册可能讨论多篇论文。
> **板块**是逻辑视图（跨物理目录），映射全部在 [`scripts/panels.json`](<scripts/panels.json>)；每个条目恰好归入一个板块，未归类 / 重复归类 / 代表条目缺 `report.md` 都会让脚本在生成前非零退出。

## 按板块入口

| 资料库 | 条目数 | 文档（`.md`） | 条目行数 | 条目字节 | 入口 |
| --- | --: | --: | --: | --: | --- |
| Models | 23 | 42 | 7,920 | 754,667 B | [板块页 →](<Models/README.md>) |
| LLM | 18 | 146 | 2,569 | 355,572 B | [板块页 →](<LLM/README.md>) |
| Agents | 4 | 37 | 622 | 88,984 B | [板块页 →](<Agents/README.md>) |
| AIGC | 9 | 24 | 3,718 | 346,853 B | [板块页 →](<AIGC/README.md>) |
| WorldModel | 3 | 49 | 907 | 114,570 B | [板块页 →](<WorldModel/README.md>) |
| AI4Science | 10 | 53 | 940 | 155,666 B | [板块页 →](<AI4Science/README.md>) |
| Evaluation | 2 | 12 | 245 | 41,202 B | [板块页 →](<Evaluation/README.md>) |
| Infra | 6 | 113 | 1,303 | 165,115 B | [板块页 →](<Infra/README.md>) |
| OpenSource | 9 | 39 | 1,772 | 204,646 B | [板块页 →](<OpenSource/README.md>) |
| **合计** | **84** | **539** | **19,996** | **2,227,275 B** | — |

## 分面索引

| 分面 | 说明 |
| --- | --- |
| [index/by-domain.md](<index/by-domain.md>) | 按领域（domain） |
| [index/by-subject.md](<index/by-subject.md>) | 按主题（subject） |
| [index/by-repo.md](<index/by-repo.md>) | 按来源仓库（upstream / 本地库根） |
| [index/by-topic.md](<index/by-topic.md>) | 研究专题与分析分册 |
| [index/by-report.md](<index/by-report.md>) | 按条目（report.md）平铺 |
| [index/recent.md](<index/recent.md>) | 最近更新 |
| [index/stale.md](<index/stale.md>) | 陈旧 / 待复核（status 或超期） |

## 条目索引（按板块目录折叠，可直达条目与子报告）

### Models（23 条目 / 42 文档）

<details markdown="1">
<summary><b>阿里通义生成模型</b> · 0 份附属文档</summary>

**[主报告](<Models/Alibaba-Gen/report.md>)** · `Models/Alibaba-Gen/report.md`

</details>

<details markdown="1">
<summary><b>字节跳动生成模型</b> · 0 份附属文档</summary>

**[主报告](<Models/ByteDance-Gen/report.md>)** · `Models/ByteDance-Gen/report.md`

</details>

<details markdown="1">
<summary><b>Claude</b> · 0 份附属文档</summary>

**[主报告](<Models/Claude/report.md>)** · `Models/Claude/report.md`

</details>

<details markdown="1">
<summary><b>DeepSeek</b> · 6 份附属文档</summary>

**[主报告](<Models/DeepSeek/report.md>)** · `Models/DeepSeek/report.md`

**专题分册（3）**

* [DeepSeek 多模态与专业模型发展脉络](<Models/DeepSeek/deepseek-multimodal-and-specialized.md>)
* [精读：分块 KV 压缩为何产生周期性检索弱点](<Models/DeepSeek/deepseek-phase-sensitivity.md>)
* [DeepSeek 纯文本模型系列发展脉络](<Models/DeepSeek/deepseek-text-models.md>)

**论文精读（1）**

* [精读：基座模型从训练数据线索中调用推理](<Models/DeepSeek/papers/2610.06851-base-model-cues.md>)

**辅助来源（2）**

* [选文依据与范围](<Models/DeepSeek/sources/CANDIDATES.md>)
* [来源与版本清单](<Models/DeepSeek/sources/MANIFEST.md>)

</details>

<details markdown="1">
<summary><b>Doubao-Seed</b> · 0 份附属文档</summary>

**[主报告](<Models/Doubao-Seed/report.md>)** · `Models/Doubao-Seed/report.md`

</details>

<details markdown="1">
<summary><b>GLM</b> · 0 份附属文档</summary>

**[主报告](<Models/GLM/report.md>)** · `Models/GLM/report.md`

</details>

<details markdown="1">
<summary><b>GPT</b> · 0 份附属文档</summary>

**[主报告](<Models/GPT/report.md>)** · `Models/GPT/report.md`

</details>

<details markdown="1">
<summary><b>Gemini</b> · 1 份附属文档</summary>

**[主报告](<Models/Gemini/report.md>)** · `Models/Gemini/report.md`

**论文精读（1）**

* [EmbeddingGemma 2：把多模态检索压进一个共享向量空间](<Models/Gemini/papers/2610.37364-embeddinggemma2.md>)

</details>

<details markdown="1">
<summary><b>Google 生成模型</b> · 1 份附属文档</summary>

**[主报告](<Models/Google-Gen/report.md>)** · `Models/Google-Gen/report.md`

**论文精读（1）**

* [Vision Banana：把「视觉任务输出」压成 RGB，让图像生成器当视觉骨干（arXiv:2604.20329）](<Models/Google-Gen/papers/2604.20329-vision-banana.md>)

</details>

<details markdown="1">
<summary><b>Grok</b> · 0 份附属文档</summary>

**[主报告](<Models/Grok/report.md>)** · `Models/Grok/report.md`

</details>

<details markdown="1">
<summary><b>Hunyuan</b> · 1 份附属文档</summary>

**[主报告](<Models/Hunyuan/report.md>)** · `Models/Hunyuan/report.md`

**辅助来源（1）**

* [来源与版本清单](<Models/Hunyuan/sources/MANIFEST.md>)

</details>

<details markdown="1">
<summary><b>Kimi</b> · 2 份附属文档</summary>

**[主报告](<Models/Kimi/report.md>)** · `Models/Kimi/report.md`

**论文精读（1）**

* [Kimi K3：KDA、Block AttnRes 与 Stable LatentMoE 的联合设计](<Models/Kimi/papers/2607.24653-kimi-k3.md>)

**辅助来源（1）**

* [来源与版本清单](<Models/Kimi/sources/MANIFEST.md>)

</details>

<details markdown="1">
<summary><b>Kling</b> · 0 份附属文档</summary>

**[主报告](<Models/Kling/report.md>)** · `Models/Kling/report.md`

</details>

<details markdown="1">
<summary><b>LLaMA</b> · 0 份附属文档</summary>

**[主报告](<Models/LLaMA/report.md>)** · `Models/LLaMA/report.md`

</details>

<details markdown="1">
<summary><b>MiMo</b> · 1 份附属文档</summary>

**[主报告](<Models/MiMo/report.md>)** · `Models/MiMo/report.md`

**论文精读（1）**

* [MiMo-V2.6：把「只 RL 一次」做成可复现的规模化实验（2026-10）](<Models/MiMo/papers/2610.11959-mimo-v2-6.md>)

</details>

<details markdown="1">
<summary><b>Midjourney</b> · 0 份附属文档</summary>

**[主报告](<Models/Midjourney/report.md>)** · `Models/Midjourney/report.md`

</details>

<details markdown="1">
<summary><b>MiniMax</b> · 0 份附属文档</summary>

**[主报告](<Models/MiniMax/report.md>)** · `Models/MiniMax/report.md`

</details>

<details markdown="1">
<summary><b>Mistral</b> · 0 份附属文档</summary>

**[主报告](<Models/Mistral/report.md>)** · `Models/Mistral/report.md`

</details>

<details markdown="1">
<summary><b>Nemotron</b> · 0 份附属文档</summary>

**[主报告](<Models/Nemotron/report.md>)** · `Models/Nemotron/report.md`

</details>

<details markdown="1">
<summary><b>OpenAI 生成模型</b> · 0 份附属文档</summary>

**[主报告](<Models/OpenAI-Gen/report.md>)** · `Models/OpenAI-Gen/report.md`

</details>

<details markdown="1">
<summary><b>Qwen</b> · 6 份附属文档</summary>

**[主报告](<Models/Qwen/report.md>)** · `Models/Qwen/report.md`

**专题分册（3）**

* [Qwen 音频与全模态模型](<Models/Qwen/qwen-omni-and-ecosystem.md>)
* [Qwen 文本基座与推理模型](<Models/Qwen/qwen-text-models.md>)
* [Qwen-VL 视觉语言模型](<Models/Qwen/qwen-vl-models.md>)

**论文精读（1）**

* [精读：文本优先的 Omni 推理后训练](<Models/Qwen/papers/2610.02819-text-centric-omni.md>)

**辅助来源（2）**

* [选文依据与范围](<Models/Qwen/sources/CANDIDATES.md>)
* [来源与版本清单](<Models/Qwen/sources/MANIFEST.md>)

</details>

<details markdown="1">
<summary><b>Runway</b> · 0 份附属文档</summary>

**[主报告](<Models/Runway/report.md>)** · `Models/Runway/report.md`

</details>

<details markdown="1">
<summary><b>StabilityAI</b> · 0 份附属文档</summary>

**[主报告](<Models/StabilityAI/report.md>)** · `Models/StabilityAI/report.md`

</details>

### LLM（18 条目 / 146 文档）

<details markdown="1">
<summary><b>模型对齐与后训练</b> · 0 份附属文档</summary>

**[主报告](<LLM/Alignment/report.md>)** · `LLM/Alignment/report.md`

</details>

<details markdown="1">
<summary><b>决策模型（Decision Models）</b> · 18 份附属文档</summary>

**[主报告](<LLM/DecisionModels/report.md>)** · `LLM/DecisionModels/report.md`

**专题分册（3）**

* [Decision Models 校准证据链：ECE / Brier / 可靠性曲线的实际行为](<LLM/DecisionModels/calibration.md>)
* [Decision Models 可执行实验协议（复核清单的可运行化）](<LLM/DecisionModels/experiments.md>)
* [Decision Models 分类学：边界、接口谱系与训练目标谱系](<LLM/DecisionModels/taxonomy.md>)

**论文精读（12）**

* [2609.23886 — this-that-model-1.0：30 ms / 百万分之一美分的类型化决策模型](<LLM/DecisionModels/papers/2609.23886-this-that-model.md>)
* [2609.23986 — Jev-Mem：System One 控制的 Agent 记忆](<LLM/DecisionModels/papers/2609.23986-jev-mem.md>)
* [2609.24052 — 大规模校准决策：把警方事故叙述转成概率化事故变量](<LLM/DecisionModels/papers/2609.24052-crash-narrative-calibration.md>)
* [2609.24574 — CSS 文本标注中的决策模型横评](<LLM/DecisionModels/papers/2609.24574-css-text-annotation.md>)
* [2609.25845 — Visual Jev：共享视觉上下文下的决策](<LLM/DecisionModels/papers/2609.25845-visual-jev.md>)
* [2609.26532 — REFLEX：用 Jev 做 Agent 的选择性控制](<LLM/DecisionModels/papers/2609.26532-reflex-selective-control.md>)
* [JEV-as-a-Judge：费用优势、门控收益与样本扩容](<LLM/DecisionModels/papers/2609.26550-jev-as-a-judge.md>)
* [类型化决策中的选项名称与定义冲突](<LLM/DecisionModels/papers/2609.26758-option-name-vs-definition.md>)
* [2609.28613 — Decision Hijacking：对 Jev 类型化概率决策的提示注入](<LLM/DecisionModels/papers/2609.28613-decision-hijacking.md>)
* [JevOut 与自然背景下的决策稳定性](<LLM/DecisionModels/papers/2609.30243-jevout-natural-context-flip.md>)
* [2609.33209 — 超越校准：类型化决策模型的概率是否满足概率公理？](<LLM/DecisionModels/papers/2609.33209-probability-axioms-coherence.md>)
* [2610.09683 — System Switch：快速决策模型何时该停下来思考？](<LLM/DecisionModels/papers/2610.09683-system-switch.md>)

**源码分析（1）**

* [决策模型开源实现：实现路径、可复现性与模型卡口径](<LLM/DecisionModels/open-implementations.md>)

**辅助来源（2）**

* [选文依据与范围](<LLM/DecisionModels/sources/CANDIDATES.md>)
* [来源与版本清单](<LLM/DecisionModels/sources/MANIFEST.md>)

</details>

<details markdown="1">
<summary><b>扩散语言模型</b> · 12 份附属文档</summary>

**[主报告](<LLM/DiffusionLM/report.md>)** · `LLM/DiffusionLM/report.md`

**跨论文综合（2）**

* [扩散语言模型的强化学习如何分配奖励与压缩去噪步骤](<LLM/DiffusionLM/topics/agentic-rl-and-gibbs-alignment.md>)
* [扩散语言模型的词元提交、缓存刷新与位置依赖](<LLM/DiffusionLM/topics/when-to-commit-and-refresh.md>)

**论文精读（8）**

* [Large Language Diffusion Models（LLaDA）](<LLM/DiffusionLM/papers/2502.09992-llada.md>)
* [Block Diffusion: Interpolating Between Autoregressive and Diffusion Language Models](<LLM/DiffusionLM/papers/2503.09573-block-diffusion.md>)
* [LLaDA 1.5: Variance-Reduced Preference Optimization for Large Language Diffusion Models](<LLM/DiffusionLM/papers/2505.19223-llada-1.5-vrpo.md>)
* [SDAR: A Synergistic Diffusion-AutoRegression Paradigm for Scalable Sequence Generation](<LLM/DiffusionLM/papers/2510.06303-sdar.md>)
* [Causal Autoregressive Diffusion Language Model (CARD)](<LLM/DiffusionLM/papers/2601.22031-card.md>)
* [LLaDA 2.0：从自回归基座到千亿参数的分块扩散模型](<LLM/DiffusionLM/papers/LLaDA2.0-Scaling-to-100B.md>)
* [LLaDA 2.1：可修订的并行解码与跨块编辑](<LLM/DiffusionLM/papers/LLaDA2.1-Token-Editing.md>)
* [LLaDA 2.2：面向智能体任务的插入、删除与结构编辑](<LLM/DiffusionLM/papers/LLaDA2.2-Levenshtein-Editing.md>)

**辅助来源（2）**

* [选文依据与范围](<LLM/DiffusionLM/sources/CANDIDATES.md>)
* [来源与版本清单](<LLM/DiffusionLM/sources/MANIFEST.md>)

</details>

<details markdown="1">
<summary><b>OCR 与文档解析</b> · 24 份附属文档</summary>

**[主报告](<LLM/DocumentParsing/report.md>)** · `LLM/DocumentParsing/report.md`

**跨论文综合（1）**

* [文档 OCR 的错误分级与无参考检测](<LLM/DocumentParsing/topics/ocr-errors-that-look-right.md>)

**论文精读（23）**

* [MiniCPM-OCR：1.3B 只做区域转写，2B 专门判"这段要不要复核"](<LLM/DocumentParsing/papers/20261027-minicpm-ocr.md>)
* [OmniDocBench：文档解析分数分别在测什么](<LLM/DocumentParsing/papers/2412.07626-omnidocbench.md>)
* [Dolphin：先读版面，再并行解析文档元素](<LLM/DocumentParsing/papers/2505.14059-bytedance-dolphin.md>)
* [Logics-Parsing：让强化学习直接惩罚错误的阅读顺序](<LLM/DocumentParsing/papers/2509.19760-alibaba-logics-parsing.md>)
* [PaddleOCR-VL：把文档解析拆成版面定位与元素识别](<LLM/DocumentParsing/papers/2510.14528-paddleocr-vl.md>)
* [DeepSeek-OCR：把文档文字映射成可压缩的视觉上下文](<LLM/DocumentParsing/papers/2510.18234-deepseek-ocr.md>)
* [Doc-Researcher：把文档解析接到多轮证据检索](<LLM/DocumentParsing/papers/2510.21603-huawei-doc-researcher.md>)
* [HunyuanOCR：把多类文字视觉任务统一到轻量端到端模型](<LLM/DocumentParsing/papers/2511.19575-hunyuan-ocr.md>)
* [DeepSeek-OCR 2：让视觉 token 按阅读逻辑进入语言模型](<LLM/DocumentParsing/papers/2601.20552-deepseek-ocr2.md>)
* [FireRed-OCR：把通用 VLM 专门化为结构文档解析器](<LLM/DocumentParsing/papers/2603.01840-firered-ocr.md>)
* [GLM-OCR 的两阶段解析与多词元预测](<LLM/DocumentParsing/papers/2603.10910-glm-ocr.md>)
* [Multimodal OCR：把图表和示意图也变成文档结构](<LLM/DocumentParsing/papers/2603.13032-multimodal-ocr.md>)
* [Qianfan-OCR：把版面分析塞进“思维”里，一个 4B 端到端模型](<LLM/DocumentParsing/papers/2603.13398-qianfan-ocr.md>)
* [用粗到细视觉处理降低文档解析成本：PaddleOCR-VL](<LLM/DocumentParsing/papers/2603.24326-coarse-to-fine.md>)
* [MDPBench：文档解析的语言与拍摄条件盲区](<LLM/DocumentParsing/papers/2603.28130-mdpbench.md>)
* [MinerU2.5-Pro：不动架构，把分数从数据里榨出来——顺手重写了 v1.6 的尺子](<LLM/DocumentParsing/papers/2604.04771-mineru2-5-pro.md>)
* [FastOCR：文档图像很稠密，但每一步只需看局部](<LLM/DocumentParsing/papers/2605.17447-jd-fastocr.md>)
* [ABot-OCR：先学会看内容，再用奖励修文档结构](<LLM/DocumentParsing/papers/2605.27978-amap-abot-ocr.md>)
* [Unlimited OCR：把解码缓存钉成常数，从长时程走向“不限页数”](<LLM/DocumentParsing/papers/2606.23050-unlimited-ocr.md>)
* [HunyuanOCR-1.5：用短板驱动的数据和并行草稿加快文档生成](<LLM/DocumentParsing/papers/2607.04884-hunyuan-ocr-15.md>)
* [FaithC4：VLM 会照着字抄，还是把它“改正确”](<LLM/DocumentParsing/papers/2607.21617-amazon-faithc4.md>)
* [Xiaomi-OCR-0：0.8B 两阶段，一套权重同时干解析与理解](<LLM/DocumentParsing/papers/2609.36136-xiaomi-ocr-0.md>)
* [JEV 判别线：把“判断”做成一次前向的分类分布](<LLM/DocumentParsing/papers/jev-decision-line.md>)

</details>

<details markdown="1">
<summary><b>知识编辑与机器遗忘</b> · 7 份附属文档</summary>

**[主报告](<LLM/KnowledgeEditing/report.md>)** · `LLM/KnowledgeEditing/report.md`

**论文精读（7）**

* [MEMIT：把多条事实更新分配到一组 MLP 层](<LLM/KnowledgeEditing/papers/edit-memit-mass.md>)
* [MEND：学习把编辑梯度变成局部权重更新](<LLM/KnowledgeEditing/papers/edit-mend-hypernetwork.md>)
* [ROME：把一条事实写入 MLP 的 key–value 关联](<LLM/KnowledgeEditing/papers/edit-rome-local-weight.md>)
* [WISE：为持续知识编辑增加可路由的 side memory](<LLM/KnowledgeEditing/papers/edit-wise-side-memory.md>)
* [MUSE：把遗忘评测扩展到数据拥有者与模型部署者的六项要求](<LLM/KnowledgeEditing/papers/unlearning-muse.md>)
* [Recoverability：表面拒答与信息真正不可恢复之间的差别](<LLM/KnowledgeEditing/papers/unlearning-recoverability.md>)
* [TOFU：用可控的虚构作者数据定义遗忘任务](<LLM/KnowledgeEditing/papers/unlearning-tofu.md>)

</details>

<details markdown="1">
<summary><b>长上下文</b> · 2 份附属文档</summary>

**[主报告](<LLM/LongContext/report.md>)** · `LLM/LongContext/report.md`

**论文精读（2）**

* [You Don’t Need Long Context：把长历史改写成可持续更新的短状态](<LLM/LongContext/papers/2611.05306-you-dont-need-long-context.md>)
* [RoPE-Filter 如何识别真正依赖远处信息的训练文档](<LLM/LongContext/papers/2612.45342-rope-filter.md>)

</details>

<details markdown="1">
<summary><b>机制可解释性</b> · 5 份附属文档</summary>

**[主报告](<LLM/MechanisticInterpretability/report.md>)** · `LLM/MechanisticInterpretability/report.md`

**论文精读（5）**

* [Scaling Monosemanticity：大字典提取出什么，又还缺什么](<LLM/MechanisticInterpretability/papers/2024-scaling-monosemanticity.md>)
* [On the Biology of a Large Language Model：归因图是机制假说，不是思维转录](<LLM/MechanisticInterpretability/papers/2025-attribution-graphs.md>)
* [In-context Learning and Induction Heads：模式复制如何成为可检验电路](<LLM/MechanisticInterpretability/papers/2209.11895-induction-heads.md>)
* [Interpretability in the Wild：IOI 电路如何暴露解释的冗余与不完整](<LLM/MechanisticInterpretability/papers/2211.00593-ioi-circuit.md>)
* [A Circuit for In-Context Learning：示例怎样写入，再怎样被读出](<LLM/MechanisticInterpretability/papers/2611.05344-in-context-learning-circuit.md>)

</details>

<details markdown="1">
<summary><b>混合专家模型（MoE）</b> · 0 份附属文档</summary>

**[主报告](<LLM/MoE/report.md>)** · `LLM/MoE/report.md`

</details>

<details markdown="1">
<summary><b>模型安全与越狱评测</b> · 9 份附属文档</summary>

**[主报告](<LLM/ModelSafety/report.md>)** · `LLM/ModelSafety/report.md`

**论文精读（9）**

* [AutoDAN：把攻击目标与语言可读性一起优化](<LLM/ModelSafety/papers/attack-autodan-readable.md>)
* [GCG：对齐模型的离散后缀优化攻击](<LLM/ModelSafety/papers/attack-gcg-suffix.md>)
* [PAIR：用攻击模型与目标模型对话式改进提示](<LLM/ModelSafety/papers/attack-pair-black-box.md>)
* [Circuit Breakers：从拒答输出改为干预有害生成路径](<LLM/ModelSafety/papers/defense-circuit-breakers.md>)
* [Constitutional Classifiers：从规则生成到上下文分类级联](<LLM/ModelSafety/papers/defense-constitutional-classifiers.md>)
* [Instruction Hierarchy：训练模型分辨谁有权下达指令](<LLM/ModelSafety/papers/defense-instruction-hierarchy.md>)
* [跨语言越狱评测：攻击和防御会不会随语言改变？](<LLM/ModelSafety/papers/eval-cross-language.md>)
* [StrongREJECT：评估模型是否提供了可用的有害帮助](<LLM/ModelSafety/papers/eval-strongreject.md>)
* [XSTest：把过度拒答作为一类独立测量](<LLM/ModelSafety/papers/eval-xstest.md>)

</details>

<details markdown="1">
<summary><b>大模型辅助运筹建模与求解</b> · 9 份附属文档</summary>

**[主报告](<LLM/OperationsResearch/report.md>)** · `LLM/OperationsResearch/report.md`

**跨论文综合（1）**

* [运筹建模与求解评测：正确性、反馈与基准边界](<LLM/OperationsResearch/topics/evaluation-protocols.md>)

**论文精读（7）**

* [NL4Opt：从实体识别到优化逻辑表示](<LLM/OperationsResearch/papers/2022-nl4opt.md>)
* [EoH：让算法思想和代码一起进化](<LLM/OperationsResearch/papers/2401.02051-eoh.md>)
* [OptiMUS：把建模、编码和评估拆成可回修的工作流](<LLM/OperationsResearch/papers/2402.10172-optimus.md>)
* [MIPLIB-NL：把大规模 MIP 转成可对照的文本建模任务](<LLM/OperationsResearch/papers/2602.10450-miplib-nl.md>)
* [LLM4Branch：按完整求解成本优化分支策略](<LLM/OperationsResearch/papers/2605.10401-llm4branch.md>)
* [FunSearch：固定语言模型，演化被评价的程序](<LLM/OperationsResearch/papers/funsearch.md>)
* [LLM-LNS：让 LLM 选择大邻域搜索中的变量](<LLM/OperationsResearch/papers/llm-lns.md>)

**辅助来源（1）**

* [来源与版本清单](<LLM/OperationsResearch/sources/MANIFEST.md>)

</details>

<details markdown="1">
<summary><b>检索增强生成（RAG）</b> · 1 份附属文档</summary>

**[主报告](<LLM/RAG/report.md>)** · `LLM/RAG/report.md`

**论文精读（1）**

* [继续检索会纠正答案，还是引入新的错误？](<LLM/RAG/papers/2612.44877-evidence-fragility.md>)

</details>

<details markdown="1">
<summary><b>实时多模态交互</b> · 8 份附属文档</summary>

**[主报告](<LLM/RealtimeMultimodal/report.md>)** · `LLM/RealtimeMultimodal/report.md`

**论文精读（8）**

* [LLaDA3.0-Live：全双工语音交互中的块扩散自投机与异步委派](<LLM/RealtimeMultimodal/papers/2612.44721-llada-live.md>)
* [BayLing-Duplex：用交织通道和状态 token 学会何时听、何时说](<LLM/RealtimeMultimodal/papers/duplex-bayling.md>)
* [Moshi：用并行语音流取消预先分段的说话轮次](<LLM/RealtimeMultimodal/papers/duplex-moshi.md>)
* [TurnFSM：把语义端点检测和输入拒绝写成状态转移](<LLM/RealtimeMultimodal/papers/duplex-turnfsm.md>)
* [Coupled but Late：模型互相说话时，轮次时间会怎样演化？](<LLM/RealtimeMultimodal/papers/eval-coupled-but-late.md>)
* [Full-Duplex-Bench：把暂停、回馈、接管和打断拆开测](<LLM/RealtimeMultimodal/papers/eval-full-duplex-bench.md>)
* [InstructS2S-Eval：语音指令遵循、输出对齐与响应延迟](<LLM/RealtimeMultimodal/papers/eval-instructs2s-eval.md>)
* [TurnBench：把话轮边界预测与对话内容质量分开](<LLM/RealtimeMultimodal/papers/eval-turnbench.md>)

</details>

<details markdown="1">
<summary><b>推理模型与测试时计算</b> · 0 份附属文档</summary>

**[主报告](<LLM/ReasoningModels/report.md>)** · `LLM/ReasoningModels/report.md`

</details>

<details markdown="1">
<summary><b>LLM 后训练中的强化学习</b> · 10 份附属文档</summary>

**[主报告](<LLM/ReinforcementLearning/report.md>)** · `LLM/ReinforcementLearning/report.md`

**论文精读（8）**

* [PRM800K 的过程监督如何改善数学解答的选择](<LLM/ReinforcementLearning/papers/2305.20050-prm800k.md>)
* [过程奖励模型的标签含义与评测选择](<LLM/ReinforcementLearning/papers/2501.07301-process-reward-model-lessons.md>)
* [仅验证最终答案的强化学习何时能够改善推理过程](<LLM/ReinforcementLearning/papers/2506.14245-rlvr-correct-reasoning.md>)
* [Where the Verifier Fails：RLVR 奖励信号的类别级审计](<LLM/ReinforcementLearning/papers/2609.01354-category-level-verifier-audit.md>)
* [Verifier Errors in RLVR：奖励黑客、反馈边界与选择性控制](<LLM/ReinforcementLearning/papers/2609.35677-verifier-errors-selective-control.md>)
* [LOOP：长时序交互中更新 token、turn 还是整条轨迹](<LLM/ReinforcementLearning/papers/loop.md>)
* [Online Preference Optimisation：偏好数据分布随策略移动](<LLM/ReinforcementLearning/papers/online-preference.md>)
* [PRIME：用终局标签在线学习 token 级隐式过程奖励](<LLM/ReinforcementLearning/papers/prime.md>)

**辅助来源（2）**

* [选文依据与范围](<LLM/ReinforcementLearning/sources/CANDIDATES.md>)
* [来源与版本清单](<LLM/ReinforcementLearning/sources/MANIFEST.md>)

</details>

<details markdown="1">
<summary><b>合成数据与自训练</b> · 9 份附属文档</summary>

**[主报告](<LLM/SyntheticData/report.md>)** · `LLM/SyntheticData/report.md`

**论文精读（9）**

* [KITE：迭代指令调优中的合成数据怎样避免技能极化？](<LLM/SyntheticData/papers/feedback-iterative-instruction.md>)
* [Demystifying Synthetic Data：预训练中的合成数据何时有益？](<LLM/SyntheticData/papers/feedback-pretraining-mixtures.md>)
* [The Curse of Recursion：递归训练何时会丢失分布尾部？](<LLM/SyntheticData/papers/feedback-recursive-model-collapse.md>)
* [Evol-Instruct：沿难度轴演化指令，再用过滤器阻止无效变异](<LLM/SyntheticData/papers/instruction-evol-instruct.md>)
* [Self-Instruct：让模型从少量种子任务逐步扩展指令池](<LLM/SyntheticData/papers/instruction-self-instruct.md>)
* [UltraFeedback：把多模型回答转成带理由的 AI 偏好反馈](<LLM/SyntheticData/papers/instruction-ultrafeedback.md>)
* [Orca：以分阶段教师轨迹教学生解释复杂答案](<LLM/SyntheticData/papers/reasoning-orca.md>)
* [ReST：把模型生成候选变成可重复利用的离线提升集](<LLM/SyntheticData/papers/reasoning-rest.md>)
* [STaR：正确答案过滤与答案提示下的 rationale bootstrapping](<LLM/SyntheticData/papers/reasoning-star.md>)

</details>

<details markdown="1">
<summary><b>测试时学习与适应</b> · 4 份附属文档</summary>

**[主报告](<LLM/TestTimeAdaptation/report.md>)** · `LLM/TestTimeAdaptation/report.md`

**论文精读（4）**

* [Test-Time Training on Nearest Neighbors：为单个测试样本建立局部适应](<LLM/TestTimeAdaptation/papers/2305.18466-test-time-training-nearest-neighbors.md>)
* [Test-Time Learning for Large Language Models：用无标签输入适应目标域](<LLM/TestTimeAdaptation/papers/2505.20633-test-time-learning-llms.md>)
* [Learning to Discover at Test Time：为一个问题持续训练出一个更好解](<LLM/TestTimeAdaptation/papers/2601.16175-learning-to-discover.md>)
* [In-Place Test-Time Training：把 MLP 投影变成快速可更新的上下文状态](<LLM/TestTimeAdaptation/papers/2604.06169-in-place-ttt.md>)

</details>

<details markdown="1">
<summary><b>训练数据策展</b> · 6 份附属文档</summary>

**[主报告](<LLM/TrainingData/report.md>)** · `LLM/TrainingData/report.md`

**跨论文综合（1）**

* [预训练数据配比：从稳健重加权到代理回归](<LLM/TrainingData/topics/data-mixture.md>)

**论文精读（3）**

* [Deduplicating Training Data：去重对记忆与困惑度的影响](<LLM/TrainingData/papers/2107.06499-deduplicating-training-data.md>)
* [DataComp-LM：用固定训练预算比较数据策展](<LLM/TrainingData/papers/2406.11794-datacomp-lm.md>)
* [FineWeb：抽取、过滤与去重的条件效应](<LLM/TrainingData/papers/2406.17557-fineweb.md>)

**辅助来源（2）**

* [选文依据与范围](<LLM/TrainingData/sources/CANDIDATES.md>)
* [来源与版本清单](<LLM/TrainingData/sources/MANIFEST.md>)

</details>

<details markdown="1">
<summary><b>视觉语言模型（VLM）</b> · 3 份附属文档</summary>

**[主报告](<LLM/VLM/report.md>)** · `LLM/VLM/report.md`

**跨论文综合（2）**

* [VLM 评测的输入预算与 grounding：模型究竟看到了什么？](<LLM/VLM/topics/evaluation-input-budget.md>)
* [VLMEvalKit 如何把 Video-MME 的回答变成分数](<LLM/VLM/topics/vlmevalkit-video-mme-path.md>)

**论文精读（1）**

* [Video-MME：长视频评测测到的是什么](<LLM/VLM/papers/2405.21075-videomme.md>)

</details>

### Agents（4 条目 / 37 文档）

<details markdown="1">
<summary><b>工具 Agent 安全</b> · 4 份附属文档</summary>

**[主报告](<Agents/AgentSecurity/report.md>)** · `Agents/AgentSecurity/report.md`

**论文精读（3）**

* [AgentDojo：把间接提示注入放进有状态工具环境评测](<Agents/AgentSecurity/papers/2406.13352-agentdojo.md>)
* [CaMeL：把提示注入防御做成执行边界](<Agents/AgentSecurity/papers/2503.18813-camel.md>)
* [ARGUS：审计动作背后的因果证据](<Agents/AgentSecurity/papers/2605.03378-argus.md>)

**辅助来源（1）**

* [来源与版本清单](<Agents/AgentSecurity/sources/MANIFEST.md>)

</details>

<details markdown="1">
<summary><b>智能体系统</b> · 17 份附属文档</summary>

**[主报告](<Agents/AgentSystems/report.md>)** · `Agents/AgentSystems/report.md`

**跨论文综合（3）**

* [长程 Agent 的执行恢复：诊断、回滚与学习修正](<Agents/AgentSystems/topics/long-horizon-execution-recovery.md>)
* [长程 Agent 可靠性：从看见状态到保留经过验证的进展](<Agents/AgentSystems/topics/long-horizon-reliability.md>)
* [智能体长期记忆：授权状态、派生记录与删除后的信息残留](<Agents/AgentSystems/topics/memory-consent-and-deletion.md>)

**论文精读（13）**

* [ToolScope：工具太多时，Agent 先要整理候选集](<Agents/AgentSystems/papers/2026-acl-long-1573-toolscope.md>)
* [Fission-GRPO：把在线工具错误变成恢复训练信号](<Agents/AgentSystems/papers/2026-acl-long-1880-fission-grpo.md>)
* [Mem2ActBench：从记得信息到用记忆完成动作](<Agents/AgentSystems/papers/2026-acl-long-370-mem2actbench.md>)
* [AgeMem：让策略本身管理长短期记忆](<Agents/AgentSystems/papers/2026-acl-long-981-agemem.md>)
* [AgentRx：把“Agent 失败了”拆成可定位的关键步骤](<Agents/AgentSystems/papers/2602.02475-agentrx.md>)
* [Argus：让长程研究运行跨任务保留经过审查的状态](<Agents/AgentSystems/papers/2608.05144-argus.md>)
* [TEPA：让长期记忆能够撤销过时证据](<Agents/AgentSystems/papers/2608.07429-tepa.md>)
* [AgentRewind：在受控工作区里回到错误发生前](<Agents/AgentSystems/papers/2608.14380-agentrewind.md>)
* [CivBench：把“主动看状态”与“兑现计划”变成可观察行为](<Agents/AgentSystems/papers/2609.02459-civbench.md>)
* [JAM：把长期记忆检索变成一次运行时研究](<Agents/AgentSystems/papers/2609.34385-jam.md>)
* [Multi-CaMeL：多 Agent 之间，数据不能因转发而变成指令](<Agents/AgentSystems/papers/2610.05640-multicamel.md>)
* [Agent 评测的 oracle 也需要被测试](<Agents/AgentSystems/papers/2610.16067-oracle-integrity.md>)
* [TriggerDSL 如何在智能体暂停后保留正确的恢复时机](<Agents/AgentSystems/papers/2612.45175-triggerdsl.md>)

**辅助来源（1）**

* [来源与版本清单](<Agents/AgentSystems/sources/MANIFEST.md>)

</details>

<details markdown="1">
<summary><b>电脑使用 Agent</b> · 2 份附属文档</summary>

**[主报告](<Agents/ComputerUse/report.md>)** · `Agents/ComputerUse/report.md`

**论文精读（2）**

* [WeaveBench：测量 Agent 在 GUI 与 CLI/code 之间编织长任务的能力](<Agents/ComputerUse/papers/2606.09426-weavebench.md>)
* [OSWorld 2.0：把电脑使用评测从单步操作推向完整工作流](<Agents/ComputerUse/papers/2606.29537-osworld2.md>)

</details>

<details markdown="1">
<summary><b>软件工程 Agent</b> · 9 份附属文档</summary>

**[主报告](<Agents/SoftwareEngineeringAgents/report.md>)** · `Agents/SoftwareEngineeringAgents/report.md`

**论文精读（9）**

* [SWE-bench：把 GitHub issue 变成 patch 与测试通过任务](<Agents/SoftwareEngineeringAgents/papers/eval-swe-bench.md>)
* [SWE-Proof：测试全通过，离实现真正正确还有多远？](<Agents/SoftwareEngineeringAgents/papers/eval-swe-proof.md>)
* [Terminal-Bench 2.0：命令行任务的最终状态怎样验收？](<Agents/SoftwareEngineeringAgents/papers/eval-terminal-bench.md>)
* [Agentless：用分阶段生成与验证替代自由行动循环](<Agents/SoftwareEngineeringAgents/papers/loop-agentless.md>)
* [OpenHands：把代码 Agent、事件状态与沙箱运行时拆成平台接口](<Agents/SoftwareEngineeringAgents/papers/loop-openhands.md>)
* [SWE-agent：把代码 Agent 的工作台设计成接口](<Agents/SoftwareEngineeringAgents/papers/loop-swe-agent.md>)
* [SWE-Gym：把可执行仓库环境变成 Agent 的训练反馈](<Agents/SoftwareEngineeringAgents/papers/train-swe-gym.md>)
* [SWE-RL：从软件演化记录学习修复策略，奖励却不执行代码](<Agents/SoftwareEngineeringAgents/papers/train-swe-rl.md>)
* [SWE-smith：先造可执行的仓库任务，再扩展训练轨迹](<Agents/SoftwareEngineeringAgents/papers/train-swe-smith.md>)

</details>

### AIGC（9 条目 / 24 文档）

<details markdown="1">
<summary><b>3D 生成</b> · 0 份附属文档</summary>

**[主报告](<AIGC/3DGen/report.md>)** · `AIGC/3DGen/report.md`

</details>

<details markdown="1">
<summary><b>音频与音乐生成</b> · 0 份附属文档</summary>

**[主报告](<AIGC/AudioGen/report.md>)** · `AIGC/AudioGen/report.md`

</details>

<details markdown="1">
<summary><b>数字人与 Avatar</b> · 0 份附属文档</summary>

**[主报告](<AIGC/AvatarGen/report.md>)** · `AIGC/AvatarGen/report.md`

</details>

<details markdown="1">
<summary><b>可控生成</b> · 0 份附属文档</summary>

**[主报告](<AIGC/ControllableGen/report.md>)** · `AIGC/ControllableGen/report.md`

</details>

<details markdown="1">
<summary><b>扩散 Transformer（DiT）</b> · 0 份附属文档</summary>

**[主报告](<AIGC/DiT/report.md>)** · `AIGC/DiT/report.md`

</details>

<details markdown="1">
<summary><b>扩散模型</b> · 0 份附属文档</summary>

**[主报告](<AIGC/DiffusionModels/report.md>)** · `AIGC/DiffusionModels/report.md`

</details>

<details markdown="1">
<summary><b>图像编辑与修复</b> · 0 份附属文档</summary>

**[主报告](<AIGC/ImageEditing/report.md>)** · `AIGC/ImageEditing/report.md`

</details>

<details markdown="1">
<summary><b>图像生成</b> · 11 份附属文档</summary>

**[主报告](<AIGC/ImageGeneration/report.md>)** · `AIGC/ImageGeneration/report.md`

**跨论文综合（1）**

* [组合性提示与图像生成评测：从单个对象到开放条件](<AIGC/ImageGeneration/topics/compositionality-and-evaluation.md>)

**论文精读（10）**

* [TextDiffuser：先布局，再让扩散模型画字](<AIGC/ImageGeneration/papers/2305.10855-textdiffuser.md>)
* [T2I-CompBench++：让组合性失败可分项观察](<AIGC/ImageGeneration/papers/2307.06350-t2i-compbench-plus.md>)
* [GenEval：把文生图对齐拆成可检查的对象条件](<AIGC/ImageGeneration/papers/2310.11513-geneval.md>)
* [FonTS：把词级字形与参考风格变成两个控制接口](<AIGC/ImageGeneration/papers/2412.00136-fonts.md>)
* [GenEval 2：基准与判分器都可能随模型进步而漂移](<AIGC/ImageGeneration/papers/2512.16853-geneval2.md>)
* [SANEval：让开放词汇组合性评测能指出错在哪里](<AIGC/ImageGeneration/papers/2602.00249-saneval.md>)
* [DisCo：主体身份由参考图决定，文本只描述要改的部分](<AIGC/ImageGeneration/papers/2604.00849-disco-subject-generation.md>)
* [DynT2I-Eval：动态提示流怎样减少固定题集适应](<AIGC/ImageGeneration/papers/2605.06170-dynt2i-eval.md>)
* [AtelierEval：把“会写提示”与“会画图”分开评估](<AIGC/ImageGeneration/papers/2605.22645-atelier-eval.md>)
* [VIF-Bench：多参考图、视觉指令和条件冲突要一起评测](<AIGC/ImageGeneration/papers/2609.37709-vif-bench.md>)

</details>

<details markdown="1">
<summary><b>视频生成</b> · 3 份附属文档</summary>

**[主报告](<AIGC/VideoGen/report.md>)** · `AIGC/VideoGen/report.md`

**跨论文综合（1）**

* [代码引导的视频生成如何保留事件顺序与画面细节](<AIGC/VideoGen/topics/code-guided-video.md>)

**论文精读（2）**

* [Context Forcing：让长上下文监督跟上自回归学生](<AIGC/VideoGen/papers/2602.06028-context-forcing.md>)
* [Stream4D：一致性奖励如何避免把真实运动冻住](<AIGC/VideoGen/papers/2608.19556-stream4d.md>)

</details>

### WorldModel（3 条目 / 49 文档）

<details markdown="1">
<summary><b>具身预测规划</b> · 4 份附属文档</summary>

**[主报告](<WorldModel/EmbodiedPlanning/report.md>)** · `WorldModel/EmbodiedPlanning/report.md`

**跨论文综合（1）**

* [机器人闭环控制：局部规划、动作分段与异步干预](<WorldModel/EmbodiedPlanning/topics/when-to-replan.md>)

**论文精读（3）**

* [τ₀-WM：先检查动作候选，再用预测未来修订策略](<WorldModel/EmbodiedPlanning/papers/2606.01027-tau0-wm.md>)
* [World-Coherent Decoding：让执行后的真实误差指导下一次候选筛选](<WorldModel/EmbodiedPlanning/papers/2609.02159-wcd.md>)
* [多机器人协作中的共享预测与局部动作生成](<WorldModel/EmbodiedPlanning/papers/2612.45387-shared-prediction.md>)

</details>

<details markdown="1">
<summary><b>机器人视觉语言动作模型（VLA）</b> · 23 份附属文档</summary>

**[主报告](<WorldModel/EmbodiedVLA/report.md>)** · `WorldModel/EmbodiedVLA/report.md`

**跨论文综合（5）**

* [动作表征与生成：从逐维分箱到整段轨迹建模](<WorldModel/EmbodiedVLA/topics/action-representation.md>)
* [横切专题：机器人闭环控制与 VLA](<WorldModel/EmbodiedVLA/topics/closed-loop-control.md>)
* [VLA 的闭环执行与失效边界](<WorldModel/EmbodiedVLA/topics/deployment-boundaries.md>)
* [VLA 的数据与评测：从示范覆盖到真机策略排序](<WorldModel/EmbodiedVLA/topics/evaluation-and-datasets.md>)
* [世界模型怎样把预测变成 VLA 的真实改进？](<WorldModel/EmbodiedVLA/topics/world-model-to-vla-transfer.md>)

**论文精读（16）**

* [Diffusion Policy：Visuomotor Policy Learning via Action Diffusion（正式分册）](<WorldModel/EmbodiedVLA/papers/2303.04137-diffusion-policy.md>)
* [RT-2：Vision-Language-Action Models Transfer Web Knowledge to Robotic Control（正式分册）](<WorldModel/EmbodiedVLA/papers/2307.15818-rt2.md>)
* [Open X-Embodiment: Robotic Learning Datasets and RT-X Models（Open X-Embodiment Collaboration, 2023–2025）](<WorldModel/EmbodiedVLA/papers/2310.08864-open-x-embodiment.md>)
* [DROID：A Large-Scale In-The-Wild Robot Manipulation Dataset（Khazatsky / Pertsch / Nair et al., 2024–2025）](<WorldModel/EmbodiedVLA/papers/2403.12945-droid.md>)
* [2405.05941 SIMPLER — Evaluating Real-World Robot Manipulation Policies in Simulation](<WorldModel/EmbodiedVLA/papers/2405.05941-simpler.md>)
* [OpenVLA: An Open-Source Vision-Language-Action Model（Kim, Pertsch, Karamcheti et al., 2024）](<WorldModel/EmbodiedVLA/papers/2406.09246-openvla.md>)
* [2410.24164 π0 — A Vision-Language-Action Flow Model for General Robot Control](<WorldModel/EmbodiedVLA/papers/2410.24164-pi0.md>)
* [2501.09747 FAST — Efficient Action Tokenization for Vision-Language-Action Models](<WorldModel/EmbodiedVLA/papers/2501.09747-fast.md>)
* [π*0.6 / RECAP：从真实部署经验中学习的 VLA](<WorldModel/EmbodiedVLA/papers/2511.14759-pi-star-0.6-recap.md>)
* [LingBot-VA：让视频世界模型进入动作生成闭环](<WorldModel/EmbodiedVLA/papers/2601.21998-lingbot-va.md>)
* [World-VLA-Loop：用近成功样本与内生奖励闭合世界模型—VLA 训练环](<WorldModel/EmbodiedVLA/papers/2602.06508-world-vla-loop.md>)
* [VLAW：让真实策略轨迹校准世界模型，再用想象数据改进 VLA](<WorldModel/EmbodiedVLA/papers/2602.12063-vlaw.md>)
* [WoVR：把世界模型变成可控的 VLA 强化学习模拟器](<WorldModel/EmbodiedVLA/papers/2602.13977-wovr.md>)
* [VLCP：在单个 episode 内重写失败的控制代码](<WorldModel/EmbodiedVLA/papers/2608.16978-vlcp.md>)
* [SimVLA：用合成监督训练移动操作 VLA，并迁移到真机](<WorldModel/EmbodiedVLA/papers/2610.11248-simvla.md>)
* [Grounded-Dreamer：用物理校验把视频世界模型变成机器人训练数据](<WorldModel/EmbodiedVLA/papers/2610.13164-grounded-dreamer.md>)

**辅助来源（2）**

* [选文依据与范围](<WorldModel/EmbodiedVLA/sources/CANDIDATES.md>)
* [来源与版本清单](<WorldModel/EmbodiedVLA/sources/MANIFEST.md>)

</details>

<details markdown="1">
<summary><b>世界模型</b> · 18 份附属文档</summary>

**[主报告](<WorldModel/WorldModels/report.md>)** · `WorldModel/WorldModels/report.md`

**跨论文综合（4）**

* [横切专题：环境动力学与动作条件化](<WorldModel/WorldModels/topics/dynamics-and-action-conditioning.md>)
* [横切专题：不可比性清单（评测碎片化）](<WorldModel/WorldModels/topics/incomparability-checklist.md>)
* [交互式视频世界模型：控制接口、状态记忆与可用证据](<WorldModel/WorldModels/topics/interactive-world-models.md>)
* [世界模型作为训练与评测环境：预测误差如何改变动作选择](<WorldModel/WorldModels/topics/world-model-as-env.md>)

**论文精读（11）**

* [World Models（Ha & Schmidhuber, 2018）](<WorldModel/WorldModels/papers/1803.10122-world-models.md>)
* [PlaNet: Learning Latent Dynamics for Planning from Pixels（Hafner et al., 2019）](<WorldModel/WorldModels/papers/1811.04551-planet.md>)
* [MuZero：学得隐动力学如何支撑搜索规划](<WorldModel/WorldModels/papers/1911.08265-muzero.md>)
* [Dreamer: Dream to Control, Learning Behaviors by Latent Imagination（Hafner et al., 2019）](<WorldModel/WorldModels/papers/1912.01603-dreamer.md>)
* [DreamerV3: Mastering Diverse Domains through World Models（Hafner et al., 2023）](<WorldModel/WorldModels/papers/2301.04104-dreamerv3.md>)
* [UniSim: Learning Interactive Real-World Simulators（Yang et al., 2023）](<WorldModel/WorldModels/papers/2310.06114-unisim.md>)
* [V-JEPA: Revisiting Feature Prediction for Learning Visual Representations from Video（Bardes et al., 2024）](<WorldModel/WorldModels/papers/2404.08471-vjepa.md>)
* [GameNGen: Diffusion Models Are Real-Time Game Engines（Valevski et al., 2024）](<WorldModel/WorldModels/papers/2408.14837-gamengen.md>)
* [Physics-IQ: Do generative video models understand physical principles?（2025）](<WorldModel/WorldModels/papers/2501.09038-physics-iq.md>)
* [VBench-2.0: Advancing Video Generation Benchmark Suite for Intrinsic Faithfulness（2025）](<WorldModel/WorldModels/papers/2503.21755-vbench-2.md>)
* [World-in-Context：把视角、动作与相机路径放进同一个交互上下文](<WorldModel/WorldModels/papers/2610.33169-world-in-context.md>)

**辅助来源（3）**

* [选文依据与范围](<WorldModel/WorldModels/sources/CANDIDATES.md>)
* [来源与版本清单](<WorldModel/WorldModels/sources/MANIFEST.md>)
* [Genie 4 官方发布材料：实时交互、音频与机制边界](<WorldModel/WorldModels/sources/genie4-official-release.md>)

</details>

### AI4Science（10 条目 / 53 文档）

<details markdown="1">
<summary><b>抗生素发现</b> · 6 份附属文档</summary>

**[主报告](<AI4Science/AntibioticDiscovery/report.md>)** · `AI4Science/AntibioticDiscovery/report.md`

**论文精读（4）**

* [精读：SyntheMol 如何把合成路线写进小分子生成](<AI4Science/AntibioticDiscovery/papers/2024-synthemol-mcts.md>)
* [精读：两条生成路线怎样走到 NG1 与 DN1](<AI4Science/AntibioticDiscovery/papers/2025-cell-de-novo.md>)
* [精读：SyntheMol-RL 的学习式合成空间搜索与实测分母](<AI4Science/AntibioticDiscovery/papers/2026-synthemol-rl.md>)
* [精读：Abaucin 从 AI 筛选命中到结构和转运机制](<AI4Science/AntibioticDiscovery/papers/abaucin-screen-to-mechanism.md>)

**辅助来源（2）**

* [选文依据与范围](<AI4Science/AntibioticDiscovery/sources/CANDIDATES.md>)
* [来源与版本清单](<AI4Science/AntibioticDiscovery/sources/MANIFEST.md>)

</details>

<details markdown="1">
<summary><b>天文图像异常发现</b> · 3 份附属文档</summary>

**[主报告](<AI4Science/Astronomy/report.md>)** · `AI4Science/Astronomy/report.md`

**论文精读（1）**

* [Astronomaly at scale: searching for anomalies amongst 4 million galaxies](<AI4Science/Astronomy/papers/2309.08660.md>)

**辅助来源（2）**

* [选文依据与范围](<AI4Science/Astronomy/sources/CANDIDATES.md>)
* [来源与版本清单](<AI4Science/Astronomy/sources/MANIFEST.md>)

</details>

<details markdown="1">
<summary><b>自主实验室</b> · 2 份附属文档</summary>

**[主报告](<AI4Science/AutonomousLabs/report.md>)** · `AI4Science/AutonomousLabs/report.md`

**辅助来源（2）**

* [选文依据与范围](<AI4Science/AutonomousLabs/sources/CANDIDATES.md>)
* [来源与版本清单](<AI4Science/AutonomousLabs/sources/MANIFEST.md>)

</details>

<details markdown="1">
<summary><b>化学反应条件优化</b> · 2 份附属文档</summary>

**[主报告](<AI4Science/Chemistry/report.md>)** · `AI4Science/Chemistry/report.md`

**辅助来源（2）**

* [选文依据与范围](<AI4Science/Chemistry/sources/CANDIDATES.md>)
* [来源与版本清单](<AI4Science/Chemistry/sources/MANIFEST.md>)

</details>

<details markdown="1">
<summary><b>生成式材料设计</b> · 4 份附属文档</summary>

**[主报告](<AI4Science/MaterialsDiscovery/report.md>)** · `AI4Science/MaterialsDiscovery/report.md`

**论文精读（2）**

* [精读：MatterGen——A generative model for inorganic materials design](<AI4Science/MaterialsDiscovery/papers/2312.03687-mattergen.md>)
* [精读：MnFeCo₄Si₂——GNoME 候选的实验跟进](<AI4Science/MaterialsDiscovery/papers/2603.22748-gnome-experiment.md>)

**辅助来源（2）**

* [选文依据与范围](<AI4Science/MaterialsDiscovery/sources/CANDIDATES.md>)
* [来源与版本清单](<AI4Science/MaterialsDiscovery/sources/MANIFEST.md>)

</details>

<details markdown="1">
<summary><b>数学与算法发现</b> · 6 份附属文档</summary>

**[主报告](<AI4Science/MathematicalDiscovery/report.md>)** · `AI4Science/MathematicalDiscovery/report.md`

**论文精读（4）**

* [精读：AI Feynman——物理归纳偏置如何缩小符号回归](<AI4Science/MathematicalDiscovery/papers/ai-feynman.md>)
* [精读：AlphaProof——在 Lean 中搜索形式证明](<AI4Science/MathematicalDiscovery/papers/alphaproof.md>)
* [精读：独立实现 FunSearch——复现、基准污染与跨尺寸测试](<AI4Science/MathematicalDiscovery/papers/funsearch-reproducibility.md>)
* [精读：FunSearch——LLM 引导的组合构造与算法搜索](<AI4Science/MathematicalDiscovery/papers/funsearch.md>)

**辅助来源（2）**

* [选文依据与范围](<AI4Science/MathematicalDiscovery/sources/CANDIDATES.md>)
* [来源与版本清单](<AI4Science/MathematicalDiscovery/sources/MANIFEST.md>)

</details>

<details markdown="1">
<summary><b>神经活动表征与解码</b> · 2 份附属文档</summary>

**[主报告](<AI4Science/Neuroscience/report.md>)** · `AI4Science/Neuroscience/report.md`

**辅助来源（2）**

* [选文依据与范围](<AI4Science/Neuroscience/sources/CANDIDATES.md>)
* [来源与版本清单](<AI4Science/Neuroscience/sources/MANIFEST.md>)

</details>

<details markdown="1">
<summary><b>蛋白质与肽结合体设计</b> · 6 份附属文档</summary>

**[主报告](<AI4Science/ProteinDesign/report.md>)** · `AI4Science/ProteinDesign/report.md`

**论文精读（4）**

* [Validation and analysis of 12,000 AI-driven CAR-T designs in the Bits to Binders competition](<AI4Science/ProteinDesign/papers/2026-bits-to-binders.md>)
* [An All-Atom Generative Model for Designing Protein Complexes（APM）](<AI4Science/ProteinDesign/papers/2504.13075-apm.md>)
* [PepEDiff: Zero-Shot Peptide Binder Design via Protein Embedding Diffusion](<AI4Science/ProteinDesign/papers/2601.13327-pepediff.md>)
* [Natural-Language-Guided Generator-Agnostic Shortlisting for Protein Binder Design](<AI4Science/ProteinDesign/papers/2608.20755-shortlisting.md>)

**辅助来源（2）**

* [选文依据与范围](<AI4Science/ProteinDesign/sources/CANDIDATES.md>)
* [来源与版本清单](<AI4Science/ProteinDesign/sources/MANIFEST.md>)

</details>

<details markdown="1">
<summary><b>单细胞扰动预测</b> · 4 份附属文档</summary>

**[主报告](<AI4Science/SingleCellPerturbation/report.md>)** · `AI4Science/SingleCellPerturbation/report.md`

**论文精读（2）**

* [P2P：用跨视图监督估计未配对细胞群体的扰动效应](<AI4Science/SingleCellPerturbation/papers/2609.34391-p2p.md>)
* [scEGFlow：在群体状态输运后用能量函数适配条件](<AI4Science/SingleCellPerturbation/papers/2610.02232-scegflow.md>)

**辅助来源（2）**

* [选文依据与范围](<AI4Science/SingleCellPerturbation/sources/CANDIDATES.md>)
* [来源与版本清单](<AI4Science/SingleCellPerturbation/sources/MANIFEST.md>)

</details>

<details markdown="1">
<summary><b>天气与气候预测</b> · 7 份附属文档</summary>

**[主报告](<AI4Science/WeatherClimate/report.md>)** · `AI4Science/WeatherClimate/report.md`

**论文精读（5）**

* [Aurora：跨任务地球系统基础模型](<AI4Science/WeatherClimate/papers/aurora.md>)
* [GenCast：扩散式概率集合预报](<AI4Science/WeatherClimate/papers/gencast.md>)
* [GraphCast：确定性天气场的图网络模拟](<AI4Science/WeatherClimate/papers/graphcast.md>)
* [NeuralGCM：混合动力学与气候模拟](<AI4Science/WeatherClimate/papers/neuralgcm.md>)
* [PBC：次季节概率偏差校正](<AI4Science/WeatherClimate/papers/pbc-subseasonal.md>)

**辅助来源（2）**

* [选文依据与范围](<AI4Science/WeatherClimate/sources/CANDIDATES.md>)
* [来源与版本清单](<AI4Science/WeatherClimate/sources/MANIFEST.md>)

</details>

### Evaluation（2 条目 / 12 文档）

<details markdown="1">
<summary><b>评测科学</b> · 6 份附属文档</summary>

**[主报告](<Evaluation/EvaluationScience/report.md>)** · `Evaluation/EvaluationScience/report.md`

**跨论文综合（1）**

* [评测结论的敏感性：检索预算、参考答案与评分偏差](<Evaluation/EvaluationScience/topics/when-the-winner-changes.md>)

**论文精读（3）**

* [WebArena 的网页状态评估与任务变体稳定性](<Evaluation/EvaluationScience/papers/2307.13854-webarena.md>)
* [OSWorld 的桌面环境重建、动作定位与任务级评估](<Evaluation/EvaluationScience/papers/2404.07972-osworld.md>)
* [τ-bench 的多轮交互评测与重复成功率](<Evaluation/EvaluationScience/papers/2406.12045-tau-bench.md>)

**辅助来源（2）**

* [选文依据与范围](<Evaluation/EvaluationScience/sources/CANDIDATES.md>)
* [来源与版本清单](<Evaluation/EvaluationScience/sources/MANIFEST.md>)

</details>

<details markdown="1">
<summary><b>科学发现的评测方法</b> · 3 份附属文档</summary>

**[主报告](<Evaluation/ScientificDiscovery/report.md>)** · `Evaluation/ScientificDiscovery/report.md`

**跨论文综合（1）**

* [科学 Agent 的评测证据：基准能否跟上，实验是否真正闭环？](<Evaluation/ScientificDiscovery/topics/scientific-agent-evidence.md>)

**论文精读（2）**

* [Closed-loop Transfer：把优化平台转成可检验的化学解释](<Evaluation/ScientificDiscovery/papers/2024-nature-closed-loop-transfer.md>)
* [AutoSciLab：把“找到高性能点”扩展为可读关系](<Evaluation/ScientificDiscovery/papers/2412.12347-autoscilab.md>)

</details>

### Infra（6 条目 / 113 文档）

<details markdown="1">
<summary><b>KV Cache 与预填充／解码分离</b> · 5 份附属文档</summary>

**[主报告](<Infra/KVCachePD/report.md>)** · `Infra/KVCachePD/report.md`

**论文精读（2）**

* [LMCache 的分层存储与跨实例传输](<Infra/KVCachePD/papers/lmcache-system-paper.md>)
* [Mooncake 的缓存放置与预填充调度](<Infra/KVCachePD/papers/mooncake-fast25.md>)

**源码分析（1）**

* [LMCache 与 vLLM V1 的异步缓存交接](<Infra/KVCachePD/implementation/lmcache-vllm-v1.md>)

**辅助来源（2）**

* [选文依据与范围](<Infra/KVCachePD/sources/CANDIDATES.md>)
* [来源与版本清单](<Infra/KVCachePD/sources/MANIFEST.md>)

</details>

<details markdown="1">
<summary><b>MoE 执行与专家通信</b> · 3 份附属文档</summary>

**[主报告](<Infra/MoEExecution/report.md>)** · `Infra/MoEExecution/report.md`

**论文精读（2）**

* [LLEP：把过载专家的部分计算临时搬到空闲 GPU](<Infra/MoEExecution/papers/2601.17111-llep.md>)
* [UltraEP：精确负载下的逐层专家复制与重路由](<Infra/MoEExecution/papers/2606.04101-ultraep.md>)

**源码分析（1）**

* [DeepEP V2：一次 dispatch 怎样变成一次 combine](<Infra/MoEExecution/implementation/deepep-v2-dispatch-compute-combine.md>)

</details>

<details markdown="1">
<summary><b>模型量化与边缘部署</b> · 9 份附属文档</summary>

**[主报告](<Infra/QuantizationEdge/report.md>)** · `Infra/QuantizationEdge/report.md`

**跨论文综合（1）**

* [量化感知适配与原生低精度训练：模型从哪里开始量化？](<Infra/QuantizationEdge/topics/low-precision-training.md>)

**论文精读（8）**

* [AQLM：用多个学得的码本压缩权重向量](<Infra/QuantizationEdge/papers/2401.06118-aqlm.md>)
* [KIVI：Key 和 Value 为什么不沿同一维度量化](<Infra/QuantizationEdge/papers/2402.02750-kivi.md>)
* [QuaRot：让同一个 Transformer 在旋转坐标中更容易量化](<Infra/QuantizationEdge/papers/2404.00456-quarot.md>)
* [QServe：W4A8KV4 为什么需要协同设计](<Infra/QuantizationEdge/papers/2405.04532-qserve.md>)
* [SpinQuant：学习量化友好的旋转，而非接受随机种子](<Infra/QuantizationEdge/papers/2405.16406-spinquant.md>)
* [VecInfer：把 KV 向量码本和 Attention kernel 放在一起设计](<Infra/QuantizationEdge/papers/2510.06175-vecinfer.md>)
* [LC-QAT：把 2-bit 向量码本改写成可微的线性结构](<Infra/QuantizationEdge/papers/2606.10531-lc-qat.md>)
* [QATFactory：让训练期量化数值对齐部署格式](<Infra/QuantizationEdge/papers/2609.39223-qatfactory.md>)

</details>

<details markdown="1">
<summary><b>在线推理服务与评测</b> · 3 份附属文档</summary>

**[主报告](<Infra/ServingEvaluation/report.md>)** · `Infra/ServingEvaluation/report.md`

**论文精读（2）**

* [DistServe: Disaggregating Prefill and Decoding for Goodput-optimized Large Language Model Serving](<Infra/ServingEvaluation/papers/2401.09670-distserve.md>)
* [Revisiting Service Level Objectives and System Level Metrics in Large Language Model Serving](<Infra/ServingEvaluation/papers/2410.14257-slo-goodput.md>)

**辅助来源（1）**

* [来源与版本清单](<Infra/ServingEvaluation/sources/MANIFEST.md>)

</details>

<details markdown="1">
<summary><b>投机解码</b> · 83 份附属文档</summary>

**[主报告](<Infra/SpeculativeDecoding/report.md>)** · `Infra/SpeculativeDecoding/report.md`

**跨论文综合（8）**

* [横切专题①：投机解码的算法家族谱系](<Infra/SpeculativeDecoding/topics/algorithm-families.md>)
* [扩散语言模型与投机解码：草稿、验证和生成目标](<Infra/SpeculativeDecoding/topics/diffusion-drafters.md>)
* [草稿器跨模型复用与验证分布的选择](<Infra/SpeculativeDecoding/topics/draft-reuse-and-verification.md>)
* [横切专题：草稿从哪里来，怎样训练到会被接受](<Infra/SpeculativeDecoding/topics/draft-side-and-training.md>)
* [草稿位置与验证上下文为何需要不同预算](<Infra/SpeculativeDecoding/topics/heterogeneous-budget-allocation.md>)
* [长上下文投机解码：稀疏检索、注意力头复用与递推状态](<Infra/SpeculativeDecoding/topics/long-context-drafting.md>)
* [横切专题③：系统实现与吞吐—延迟权衡](<Infra/SpeculativeDecoding/topics/systems-throughput-latency.md>)
* [横切专题②：验证、接受率与无损性的适用条件](<Infra/SpeculativeDecoding/topics/verification-acceptance.md>)

**论文精读（59）**

* [HCSpec：草稿越往后，是否应该越轻？](<Infra/SpeculativeDecoding/papers/2026.acl-long.353-hcspec.md>)
* [HeteroSpec：把验证预算投向更可能延长接受前缀的上下文](<Infra/SpeculativeDecoding/papers/2026.acl-long.589-heterospec.md>)
* [PV-Decoding：让扩散解码按置信度逐级验证](<Infra/SpeculativeDecoding/papers/2026.findings-emnlp.2228-pv-decoding.md>)
* [SpecInfer：token tree 验证与多步投机采样（Miao et al., 2023–2024）](<Infra/SpeculativeDecoding/papers/2305.09781-specinfer.md>)
* [Medusa：并行解码头与树注意验证（Cai et al., ICML 2024）](<Infra/SpeculativeDecoding/papers/2401.10774-medusa.md>)
* [EAGLE / EAGLE-2 / EAGLE-3：特征级草稿、动态树与训练目标演进（2024–2025）](<Infra/SpeculativeDecoding/papers/2401.15077-eagle-series.md>)
* [Lookahead Decoding：用 Jacobi 轨迹换解码步数（Fu et al., 2024）](<Infra/SpeculativeDecoding/papers/2402.02057-lookahead.md>)
* [Sequoia：把树形草稿、采样鲁棒性和硬件预算放进同一个优化问题](<Infra/SpeculativeDecoding/papers/2402.12374-sequoia.md>)
* [MagicDec：长上下文、大 batch 下投机解码的临界条件（Sadhukhan et al., 2024–2025）](<Infra/SpeculativeDecoding/papers/2408.11049-magicdec.md>)
* [Traversal Verification：先比较整条候选路径，再决定接受哪一段](<Infra/SpeculativeDecoding/papers/2505.12398-traversal-verification.md>)
* [Spiffy：让扩散语言模型为自己草拟后续去噪状态](<Infra/SpeculativeDecoding/papers/2509.18085-spiffy.md>)
* [AdaSPEC：用参考模型挑选草稿蒸馏信号](<Infra/SpeculativeDecoding/papers/2510.19779-adaspec.md>)
* [TLT：把 drafter 更新藏进 reasoning RL 的长尾空档](<Infra/SpeculativeDecoding/papers/2511.16665-tlt-adaptive-drafter.md>)
* [HSD：在可访问分支间分层平衡概率质量](<Infra/SpeculativeDecoding/papers/2601.05724-hsd.md>)
* [VSD：把草稿训练从单 token 拟合改成路径接受](<Infra/SpeculativeDecoding/papers/2602.05774-vsd.md>)
* [DFlash：让块扩散只负责草稿](<Infra/SpeculativeDecoding/papers/2602.06036-dflash.md>)
* [Dynamic Delayed Tree Expansion：把随机分支推迟到更有价值的深度](<Infra/SpeculativeDecoding/papers/2602.16994-delayed-tree.md>)
* [DDTree：用扩散草稿的位置分布搭候选树](<Infra/SpeculativeDecoding/papers/2604.12989-ddtree.md>)
* [Component-Aware Self-Speculation：混合架构能否把内部子网络当草稿器？](<Infra/SpeculativeDecoding/papers/2605.01106-component-aware-self-spec.md>)
* [Test-Time Speculation：把每轮 target 验证变成草稿器的在线学习信号](<Infra/SpeculativeDecoding/papers/2605.09329-test-time-speculation.md>)
* [Attention Drift：草稿链越长，内部注意力为何逐步离开 target 表征？](<Infra/SpeculativeDecoding/papers/2605.09992-attention-drift.md>)
* [D-PACE：按连续接受机会动态分配 draft 训练权重](<Infra/SpeculativeDecoding/papers/2605.18810-dpace.md>)
* [CaDDTree：让扩散草稿树按吞吐而不是接受长度定预算](<Infra/SpeculativeDecoding/papers/2606.01813-caddtree.md>)
* [DFlare 的逐层特征融合与渐进式草稿训练](<Infra/SpeculativeDecoding/papers/2606.02091-dflare.md>)
* [PoE-Bridge：用中间分布缓和 diffusion 与 AR 的差异](<Infra/SpeculativeDecoding/papers/2606.08048-poe-bridge.md>)
* [When Is a Draft Accepted?：给贪心与树形局部接受条件建立 KL 证书](<Infra/SpeculativeDecoding/papers/2606.30265-when-is-draft-accepted.md>)
* [DSpark：并行草稿补上块内依赖，再按负载决定验证多长](<Infra/SpeculativeDecoding/papers/2607.05147-dspark.md>)
* [SpecLA：当 target 的历史是递归状态，树验证怎样并行？](<Infra/SpeculativeDecoding/papers/2607.16673-specla.md>)
* [PRESTO：把 diffusion 边际分数校准到 AR 前缀](<Infra/SpeculativeDecoding/papers/2607.22634-presto.md>)
* [Approximate Speculative Decoding：给 greedy 验证一个可累计的偏离预算](<Infra/SpeculativeDecoding/papers/2608.03447-approximate-sd.md>)
* [DARTree：让扩散草稿保留每条树枝的因果校正](<Infra/SpeculativeDecoding/papers/2608.13524-dartree.md>)
* [DFlow：让被拒绝后缀的 verifier 表示跨轮流向草稿器](<Infra/SpeculativeDecoding/papers/2609.06498-dflow.md>)
* [RheoSampling：随机动态树的 one-hot 困境与双身份解耦（Hu et al., 2026）](<Infra/SpeculativeDecoding/papers/2609.21827-rheosampling.md>)
* [Acceptance-Aware Training：让草稿损失看见“前面拒绝会作废后缀”](<Infra/SpeculativeDecoding/papers/2609.24150-acceptance-aware-training.md>)
* [H-Spec：用目标 KV 与末位摘要，去掉独立草稿 KV 缓存](<Infra/SpeculativeDecoding/papers/2609.24197-hspec.md>)
* [SpecStream：长上下文下把 KV 等待变成可计算窗口](<Infra/SpeculativeDecoding/papers/2609.33184-specstream.md>)
* [DSpine：在并行草稿的每一层，把前驱预测传给后继位置](<Infra/SpeculativeDecoding/papers/2609.36173-dspine.md>)
* [UBTree：用并行 bigram 边评分，把块草稿扩成多条可验证路径](<Infra/SpeculativeDecoding/papers/2609.39972-ubtree.md>)
* [TLAR：让模型在长推理中检索自己的已生成轨迹](<Infra/SpeculativeDecoding/papers/2610.07350-tlar.md>)
* [Secure Speculative Decoding for Large Language Models](<Infra/SpeculativeDecoding/papers/2610.08678-secure-sd.md>)
* [EDR：把草稿目标从窗口接受长度推进到全序列解码轮次](<Infra/SpeculativeDecoding/papers/2610.10411-expected-decoding-rounds.md>)
* [Exit-Guided Speculative Decoding：固定树的接受上限、直接验证与草稿反馈](<Infra/SpeculativeDecoding/papers/2610.11750-exit-guided-tree-verification.md>)
* [Adaptive DHiSparse：稀疏 KV 层级怎样与投机验证共用内存](<Infra/SpeculativeDecoding/papers/2610.13708-adaptive-dhisparse.md>)
* [SPOT：预测扩散语言模型下一步提交哪个位置](<Infra/SpeculativeDecoding/papers/2610.22543-spot.md>)
* [DLite：面向 Agent 的无历史草稿器](<Infra/SpeculativeDecoding/papers/2610.23787-dlite.md>)
* [D-PAL：让接受权重看见完整 target 分布](<Infra/SpeculativeDecoding/papers/2610.28355-dpal.md>)
* [长 CoT 中的投机接受会随生成位置衰减吗？](<Infra/SpeculativeDecoding/papers/2610.30644-long-position-acceptance.md>)
* [ValuSpec：在 target 验证前筛掉低价值候选分支](<Infra/SpeculativeDecoding/papers/2610.31338-valuspec.md>)
* [Speculative Diffusion：联合调节扩散努力与接受宽松度](<Infra/SpeculativeDecoding/papers/2610.31819-speculative-diffusion.md>)
* [Soft-MTP：让多 token 预测头学习“模型自己的未来分布”](<Infra/SpeculativeDecoding/papers/2610.38331-soft-mtp.md>)
* [Adversarial Speculative Reasoning：把草稿器变成“精度调度器”](<Infra/SpeculativeDecoding/papers/2611.05345-adversarial-speculative-reasoning.md>)
* [Hybrid Spark：让内容为每个请求选择草稿器](<Infra/SpeculativeDecoding/papers/2611.05611-hybrid-spark.md>)
* [DSpine2：混合架构的双路记忆与块内前驱预测](<Infra/SpeculativeDecoding/papers/2612.42290-dspine2.md>)
* [PanoSpec 如何利用量化草稿减少验证时的 KV 传输](<Infra/SpeculativeDecoding/papers/2612.42594-panospec.md>)
* [TurboDecode 如何恢复超长投机验证后的递归状态](<Infra/SpeculativeDecoding/papers/2612.43779-turbodecode.md>)
* [Gumbo 如何让动态草稿树支持高温采样](<Infra/SpeculativeDecoding/papers/2612.44440-gumbo.md>)
* [LEND：长上下文草稿中的目标模型检索头复用](<Infra/SpeculativeDecoding/papers/2612.45079-lend.md>)
* [DSparse：基于历史续写片段的稀疏草稿注意力](<Infra/SpeculativeDecoding/papers/2612.45354-dsparse.md>)
* [EAGLE-4 精读：把「这轮草稿多深、多宽」交给实测成本](<Infra/SpeculativeDecoding/papers/eagle4-one-flexible-drafter.md>)

**源码分析（2）**

* [SGLang 的 EAGLE 草稿与拒绝采样](<Infra/SpeculativeDecoding/papers/sglang-implementation.md>)
* [vLLM 的草稿采样与验证路径](<Infra/SpeculativeDecoding/papers/vllm-implementation.md>)

**辅助来源（3）**

* [选文依据与范围](<Infra/SpeculativeDecoding/sources/CANDIDATES.md>)
* [源码审读范围](<Infra/SpeculativeDecoding/sources/CODE-AUDIT.md>)
* [来源与版本清单](<Infra/SpeculativeDecoding/sources/MANIFEST.md>)

**历史归档（11）**

* [投机解码：块扩散与检索式方法](<Infra/SpeculativeDecoding/legacy/speculative-block-diffusion.md>)
* [HCSpec 与 HeteroSpec：旧稿已由正式论文精读替代](<Infra/SpeculativeDecoding/legacy/speculative-cascade-heterogeneous.md>)
* [投机解码：经典方法与自投机](<Infra/SpeculativeDecoding/legacy/speculative-classical-and-self.md>)
* [投机解码：领域与语种特化](<Infra/SpeculativeDecoding/legacy/speculative-domain-language.md>)
* [投机解码：草稿模型训练新法（2026）](<Infra/SpeculativeDecoding/legacy/speculative-draft-training-2026.md>)
* [投机解码中的 EAGLE 系列](<Infra/SpeculativeDecoding/legacy/speculative-eagle-series.md>)
* [投机解码：端侧、边缘与硬件](<Infra/SpeculativeDecoding/legacy/speculative-edge-cloud-hardware.md>)
* [投机解码：多模态投机解码](<Infra/SpeculativeDecoding/legacy/speculative-multimodal.md>)
* [投机解码：随机采样与验证正确性（T>0 下的无损性边界）](<Infra/SpeculativeDecoding/legacy/speculative-stochastic-verification.md>)
* [投机解码：系统级优化与框架生态](<Infra/SpeculativeDecoding/legacy/speculative-systems-and-frameworks.md>)
* [投机解码：训练目标优化](<Infra/SpeculativeDecoding/legacy/speculative-training-optimization.md>)

</details>

<details markdown="1">
<summary><b>分布式训练基础设施</b> · 3 份附属文档</summary>

**[主报告](<Infra/TrainingInfra/report.md>)** · `Infra/TrainingInfra/report.md`

**论文精读（3）**

* [PyTorch FSDP：参数分片如何变成可执行的训练流程](<Infra/TrainingInfra/papers/2304.11277-pytorch-fsdp.md>)
* [Zero Bubble Pipeline Parallelism：把参数梯度移出关键路径](<Infra/TrainingInfra/papers/2401.10241-zero-bubble.md>)
* [Pipeline Parallelism with Controllable Memory：从 building block 看激活生命周期](<Infra/TrainingInfra/papers/2405.15362-controllable-memory.md>)

</details>

### OpenSource（9 条目 / 39 文档）

<details markdown="1">
<summary><b>DeepInfer</b> · 4 份附属文档</summary>

**[主报告](<OpenSource/DeepInfer/report.md>)** · `OpenSource/DeepInfer/report.md`

**源码分析（2）**

* [DeepInfer运行专题：ZOS、回填与借用内存](<OpenSource/DeepInfer/runtime-and-lifetimes.md>)
* [DeepInfer机制专题：DSpark预算、SWA状态与结构化输出](<OpenSource/DeepInfer/speculation-cache-and-so.md>)

**辅助来源（2）**

* [结论与证据范围](<OpenSource/DeepInfer/claim-audit.md>)
* [来源与版本清单](<OpenSource/DeepInfer/sources/MANIFEST.md>)

</details>

<details markdown="1">
<summary><b>DeepSeek Harness</b> · 5 份附属文档</summary>

**[主报告](<OpenSource/DeepSeekHarness/report.md>)** · `OpenSource/DeepSeekHarness/report.md`

**源码分析（4）**

* [DeepSeek Harness 深读：compaction 后端与 base 插件清单（只读）](<OpenSource/DeepSeekHarness/compaction-and-bundles.md>)
* [DSH api/gateway 与"事件→客户端"投影](<OpenSource/DeepSeekHarness/gateway-projection.md>)
* [DSH ptc 线深读：Programmatic Tool Calling 的机制与安全边界](<OpenSource/DeepSeekHarness/ptc.md>)
* [工具副作用与会话持久化的提交边界](<OpenSource/DeepSeekHarness/topics/tool-effect-durability.md>)

**辅助来源（1）**

* [来源与版本清单](<OpenSource/DeepSeekHarness/sources/MANIFEST.md>)

</details>

<details markdown="1">
<summary><b>Harness²</b> · 0 份附属文档</summary>

**[主报告](<OpenSource/Harness2/report.md>)** · `OpenSource/Harness2/report.md`

</details>

<details markdown="1">
<summary><b>REA</b> · 0 份附属文档</summary>

**[主报告](<OpenSource/REA/report.md>)** · `OpenSource/REA/report.md`

</details>

<details markdown="1">
<summary><b>RSIHub</b> · 0 份附属文档</summary>

**[主报告](<OpenSource/RSIHub/report.md>)** · `OpenSource/RSIHub/report.md`

</details>

<details markdown="1">
<summary><b>Nemotron-Labs-Diffusion</b> · 7 份附属文档</summary>

**[主报告](<OpenSource/nemotron/report.md>)** · `OpenSource/nemotron/report.md`

**专题分册（1）**

* [核心概念](<OpenSource/nemotron/knowledge-graph.md>)

**辅助来源（2）**

* [论文来源索引](<OpenSource/nemotron/sources-index.md>)
* [来源与版本清单](<OpenSource/nemotron/sources/MANIFEST.md>)

**工作材料（4）**

* [结构化阅读笔记](<OpenSource/nemotron/notes/structured-reading.md>)
* [早期研究计划](<OpenSource/nemotron/plan.md>)
* [Nemotron-Labs-Diffusion 全文提取](<OpenSource/nemotron/raw-extracts/nemotron-tri-mode-fulltext.md>)
* [早期 PDF 提取记录](<OpenSource/nemotron/raw-extracts/pdf-fu_等__nemotronlabsdiffusion_a_trimode_language_model_unifying_autoregressive_dif.md>)

</details>

<details markdown="1">
<summary><b>SGLang</b> · 5 份附属文档</summary>

**[主报告](<OpenSource/sglang/report.md>)** · `OpenSource/sglang/report.md`

**源码分析（3）**

* [SGLang 在线流式请求：入口、取消与缓存收尾](<OpenSource/sglang/online-request-lifecycle.md>)
* [子文档：调度器、RadixAttention / 前缀缓存与 continuous batching](<OpenSource/sglang/scheduler-and-prefix-cache.md>)
* [子文档：SGLang 投机解码路径与 EAGLE 官方实现对照](<OpenSource/sglang/speculative-decoding-path.md>)

**辅助来源（2）**

* [结论与证据范围](<OpenSource/sglang/claim-audit.md>)
* [来源与版本清单](<OpenSource/sglang/sources/MANIFEST.md>)

</details>

<details markdown="1">
<summary><b>this-that-model</b> · 1 份附属文档</summary>

**[主报告](<OpenSource/this-that-model/report.md>)** · `OpenSource/this-that-model/report.md`

**辅助来源（1）**

* [来源与版本清单](<OpenSource/this-that-model/sources/MANIFEST.md>)

</details>

<details markdown="1">
<summary><b>vLLM</b> · 5 份附属文档</summary>

**[主报告](<OpenSource/vllm/report.md>)** · `OpenSource/vllm/report.md`

**源码分析（3）**

* [子文档：vLLM KV 缓存、块池与前缀复用](<OpenSource/vllm/kv-cache-and-prefix-reuse.md>)
* [vLLM 在线流式请求：从 HTTP 到取消与 KV 回收](<OpenSource/vllm/online-request-lifecycle.md>)
* [子文档：vLLM 调度、投机解码与语法约束的交互](<OpenSource/vllm/scheduling-and-spec-decode.md>)

**辅助来源（2）**

* [结论与证据范围](<OpenSource/vllm/claim-audit.md>)
* [来源与版本清单](<OpenSource/vllm/sources/MANIFEST.md>)

</details>

### 游离文档（不属于任何条目目录）

以下文档位于资料库内，但没有对应的 `report.md` 条目目录，索引在此单独列出以保证可达：

| 文档 | 板块 | 行数 | 字节 |
| --- | --- | --: | --: |
| [AGENTS.md](<AGENTS.md>) |  | 9 | 938 B |
| [AI4Science/README.md](<AI4Science/README.md>) | AI4Science | 178 | 7,386 B |
| [AIGC/README.md](<AIGC/README.md>) | AIGC | 81 | 4,350 B |
| [Agents/README.md](<Agents/README.md>) | Agents | 114 | 6,151 B |
| [Evaluation/README.md](<Evaluation/README.md>) | Evaluation | 72 | 2,932 B |
| [Infra/README.md](<Infra/README.md>) | Infra | 230 | 16,659 B |
| [LLM/README.md](<LLM/README.md>) | LLM | 342 | 21,538 B |
| [Models/README.md](<Models/README.md>) | Models | 137 | 5,560 B |
| [OpenSource/README.md](<OpenSource/README.md>) | OpenSource | 120 | 4,378 B |
| [OpenSource/mini-swe-agent/mini-swe-agent-deep-report.md](<OpenSource/mini-swe-agent/mini-swe-agent-deep-report.md>) | OpenSource | 708 | 35,748 B |
| [OpenSource/mini-swe-agent/sources/MANIFEST.md](<OpenSource/mini-swe-agent/sources/MANIFEST.md>) | OpenSource | 14 | 2,178 B |
| [README.md](<README.md>) |  | 198 | 15,524 B |
| [WorldModel/README.md](<WorldModel/README.md>) | WorldModel | 131 | 8,685 B |
| [docs/aigc-learning-path.md](<docs/aigc-learning-path.md>) | docs | 60 | 6,769 B |
| [docs/archive/verification-history-2026-10.md](<docs/archive/verification-history-2026-10.md>) | docs | 307 | 22,103 B |
| [docs/harness-feedback.md](<docs/harness-feedback.md>) | docs | 102 | 7,365 B |
| [docs/issue-index-single-pass.md](<docs/issue-index-single-pass.md>) | docs | 15 | 1,280 B |
| [docs/learning-paths.md](<docs/learning-paths.md>) | docs | 112 | 14,339 B |
| [docs/lineages.md](<docs/lineages.md>) | docs | 97 | 11,859 B |
| [docs/lineages/agents.md](<docs/lineages/agents.md>) | docs | 98 | 14,058 B |
| [docs/lineages/ai4science.md](<docs/lineages/ai4science.md>) | docs | 96 | 16,109 B |
| [docs/lineages/aigc.md](<docs/lineages/aigc.md>) | docs | 104 | 18,008 B |
| [docs/lineages/evaluation.md](<docs/lineages/evaluation.md>) | docs | 91 | 13,703 B |
| [docs/lineages/infra.md](<docs/lineages/infra.md>) | docs | 114 | 17,902 B |
| [docs/lineages/llm.md](<docs/lineages/llm.md>) | docs | 129 | 21,102 B |
| [docs/lineages/models.md](<docs/lineages/models.md>) | docs | 107 | 16,068 B |
| [docs/lineages/opensource.md](<docs/lineages/opensource.md>) | docs | 100 | 16,777 B |
| [docs/lineages/worldmodel.md](<docs/lineages/worldmodel.md>) | docs | 100 | 14,090 B |
| [docs/maintenance.md](<docs/maintenance.md>) | docs | 187 | 11,064 B |
| [docs/research-method.md](<docs/research-method.md>) | docs | 33 | 2,731 B |
| [docs/research-source-sites.md](<docs/research-source-sites.md>) | docs | 44 | 3,816 B |
| [docs/statistics.md](<docs/statistics.md>) | docs | 215 | 15,316 B |
| [docs/team.md](<docs/team.md>) | docs | 91 | 10,905 B |
| [docs/verification.md](<docs/verification.md>) | docs | 21 | 1,991 B |
| [scripts/README.md](<scripts/README.md>) | scripts | 69 | 5,472 B |


## 说明

* 本索引是**派生数据**，仓库里的条目文件才是唯一事实来源；重建索引只需重跑脚本。
* 当前 84 份条目带 front-matter；缺失的 `type` / `date` / `status` 显示为 `—`，domain / subject / topic 缺失时由路径推断。
* 可选元数据：`title` / `display_name` / `type` / `domain` / `subject` / `topic` / `upstream` / `date` / `evidence` / `status`。
* 脚本只读扫描、只写生成物；**不会删除或改写任何条目文件**。
