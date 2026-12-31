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
| **条目数**（`report.md`） | **91** |
| 板块（[`scripts/panels.json`](<scripts/panels.json>)） | Models 23 · LLM 18 · Agents 11 · AIGC 9 · WorldModel 3 · AI4Science 10 · Evaluation 2 · Infra 6 · OpenSource 9 |
| 附属文档总数（含来源与存档） | 629 |
| 其中 · 专题分册 | 10 |
| 其中 · 跨论文综合 | 53 |
| 其中 · 论文精读 | 473 |
| 其中 · 源码分析 | 18 |
| 其中 · 辅助来源 | 60 |
| 其中 · 历史归档 | 11 |
| 其中 · 工作材料 | 4 |
| 条目正文行数（剔除 front-matter） | 21,489 |
| 条目字节 | 2,505,268 B |
| 带 front-matter 的条目 | 91 |
| 带合法 `date` 的条目 | 71 |
| 文档（除生成物外的全部 `.md`） | 755 |
| 其中文件名 `README.md` | 11 |
| 纳入版本控制的文件 | 796 |
| 纳入版本控制的 `.md` | 763 |

> 条目 = `report.md`；`README.md`（根 / 子库 / `scripts/`）、`docs/*.md`、`notes/`、`raw-extracts/`、`plan.md`、`sources-index.md`、`knowledge-graph.md` 均按文档统计。学习分册按内容分类，包含专题分册、跨论文综合、论文精读与源码分析。辅助来源、历史归档与工作材料单列。分册数统计的是文档，一篇分册可能讨论多篇论文。
> **板块**是逻辑视图（跨物理目录），映射全部在 [`scripts/panels.json`](<scripts/panels.json>)；每个条目恰好归入一个板块，未归类 / 重复归类 / 代表条目缺 `report.md` 都会让脚本在生成前非零退出。

## 按板块入口

| 资料库 | 条目数 | 文档（`.md`） | 条目行数 | 条目字节 | 入口 |
| --- | --: | --: | --: | --: | --- |
| Models | 23 | 46 | 7,995 | 771,715 B | [板块页 →](<Models/README.md>) |
| LLM | 18 | 173 | 2,828 | 406,009 B | [板块页 →](<LLM/README.md>) |
| Agents | 11 | 129 | 1,343 | 202,959 B | [板块页 →](<Agents/README.md>) |
| AIGC | 9 | 35 | 3,825 | 370,255 B | [板块页 →](<AIGC/README.md>) |
| WorldModel | 3 | 55 | 968 | 128,766 B | [板块页 →](<WorldModel/README.md>) |
| AI4Science | 10 | 59 | 980 | 164,172 B | [板块页 →](<AI4Science/README.md>) |
| Evaluation | 2 | 16 | 273 | 46,127 B | [板块页 →](<Evaluation/README.md>) |
| Infra | 6 | 179 | 1,493 | 208,113 B | [板块页 →](<Infra/README.md>) |
| OpenSource | 9 | 39 | 1,784 | 207,152 B | [板块页 →](<OpenSource/README.md>) |
| **合计** | **91** | **755** | **21,489** | **2,505,268 B** | — |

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

### Models（23 条目 / 46 文档）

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
<summary><b>DeepSeek</b> · 7 份附属文档</summary>

**[主报告](<Models/DeepSeek/report.md>)** · `Models/DeepSeek/report.md`

**专题分册（3）**

* [DeepSeek 多模态与专业模型发展脉络](<Models/DeepSeek/deepseek-multimodal-and-specialized.md>)
* [精读：分块 KV 压缩为何产生周期性检索弱点](<Models/DeepSeek/deepseek-phase-sensitivity.md>)
* [DeepSeek 纯文本模型系列发展脉络](<Models/DeepSeek/deepseek-text-models.md>)

**论文精读（2）**

* [精读：基座模型从训练数据线索中调用推理](<Models/DeepSeek/papers/2610.06851-base-model-cues.md>)
* [Linear Indexer 如何降低稀疏注意力的检索开销](<Models/DeepSeek/papers/2612.38694-linear-indexer.md>)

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
<summary><b>Nemotron</b> · 1 份附属文档</summary>

**[主报告](<Models/Nemotron/report.md>)** · `Models/Nemotron/report.md`

**论文精读（1）**

* [Nemotron 3.5 Bolt 的对话后训练与小模型投机解码](<Models/Nemotron/papers/2611.20771-nemotron35-bolt.md>)

</details>

<details markdown="1">
<summary><b>OpenAI 生成模型</b> · 0 份附属文档</summary>

**[主报告](<Models/OpenAI-Gen/report.md>)** · `Models/OpenAI-Gen/report.md`

</details>

<details markdown="1">
<summary><b>Qwen</b> · 8 份附属文档</summary>

**[主报告](<Models/Qwen/report.md>)** · `Models/Qwen/report.md`

**专题分册（3）**

* [Qwen 音频与全模态模型](<Models/Qwen/qwen-omni-and-ecosystem.md>)
* [Qwen 文本基座与推理模型](<Models/Qwen/qwen-text-models.md>)
* [Qwen-VL 视觉语言模型](<Models/Qwen/qwen-vl-models.md>)

**论文精读（3）**

* [Qwen3.8-Next 的混合注意力与训练稳定性](<Models/Qwen/papers/2608.30320-qwen38-next.md>)
* [精读：文本优先的 Omni 推理后训练](<Models/Qwen/papers/2610.02819-text-centric-omni.md>)
* [Qwen-Audio-3.1-Captioner：长录音中的说话人、声音事件与共同时间轴](<Models/Qwen/papers/2612.14740-qwen-audio-31-captioner.md>)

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

### LLM（18 条目 / 173 文档）

<details markdown="1">
<summary><b>模型对齐与后训练</b> · 1 份附属文档</summary>

**[主报告](<LLM/Alignment/report.md>)** · `LLM/Alignment/report.md`

**论文精读（1）**

* [验证器错在哪里，策略会朝哪里更新？从混淆矩阵到梯度几何](<LLM/Alignment/papers/2612.24033-gradient-geometry.md>)

</details>

<details markdown="1">
<summary><b>决策模型（Decision Models）</b> · 20 份附属文档</summary>

**[主报告](<LLM/DecisionModels/report.md>)** · `LLM/DecisionModels/report.md`

**专题分册（3）**

* [Decision Models 校准证据链：ECE / Brier / 可靠性曲线的实际行为](<LLM/DecisionModels/calibration.md>)
* [Decision Models 可执行实验协议（复核清单的可运行化）](<LLM/DecisionModels/experiments.md>)
* [Decision Models 分类学：边界、接口谱系与训练目标谱系](<LLM/DecisionModels/taxonomy.md>)

**论文精读（14）**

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
* [BayesReAct 如何把不断变化的证据组织成行动依据](<LLM/DecisionModels/papers/2612.38526-bayesreact.md>)
* [DECIBEL 如何区分决策模型的位置偏好、权威线索与基座偏好](<LLM/DecisionModels/papers/2612.41429-decibel.md>)

**源码分析（1）**

* [决策模型开源实现：实现路径、可复现性与模型卡口径](<LLM/DecisionModels/open-implementations.md>)

**辅助来源（2）**

* [选文依据与范围](<LLM/DecisionModels/sources/CANDIDATES.md>)
* [来源与版本清单](<LLM/DecisionModels/sources/MANIFEST.md>)

</details>

<details markdown="1">
<summary><b>扩散语言模型</b> · 20 份附属文档</summary>

**[主报告](<LLM/DiffusionLM/report.md>)** · `LLM/DiffusionLM/report.md`

**跨论文综合（3）**

* [扩散语言模型的强化学习如何分配奖励与压缩去噪步骤](<LLM/DiffusionLM/topics/agentic-rl-and-gibbs-alignment.md>)
* [连续扩散与投机验证中的状态、条件和计算复用](<LLM/DiffusionLM/topics/continuous-diffusion-and-verification.md>)
* [扩散语言模型的词元提交、缓存刷新与位置依赖](<LLM/DiffusionLM/topics/when-to-commit-and-refresh.md>)

**论文精读（15）**

* [Large Language Diffusion Models（LLaDA）](<LLM/DiffusionLM/papers/2502.09992-llada.md>)
* [Block Diffusion: Interpolating Between Autoregressive and Diffusion Language Models](<LLM/DiffusionLM/papers/2503.09573-block-diffusion.md>)
* [LLaDA 1.5: Variance-Reduced Preference Optimization for Large Language Diffusion Models](<LLM/DiffusionLM/papers/2505.19223-llada-1.5-vrpo.md>)
* [SDAR: A Synergistic Diffusion-AutoRegression Paradigm for Scalable Sequence Generation](<LLM/DiffusionLM/papers/2510.06303-sdar.md>)
* [Causal Autoregressive Diffusion Language Model (CARD)](<LLM/DiffusionLM/papers/2601.22031-card.md>)
* [并行填词的两种误差如何分离](<LLM/DiffusionLM/papers/2612.06600-coordination-conditioning.md>)
* [TriAD 在同一主干上切换因果生成、扩散生成与自投机](<LLM/DiffusionLM/papers/2612.29567-triad.md>)
* [Basil 1B 如何同时利用循环深度和扩散块内的并行预测](<LLM/DiffusionLM/papers/2612.37545-basil.md>)
* [FloMoT 如何在没有逐词验证的情况下决定提交长度](<LLM/DiffusionLM/papers/2612.40371-flomot.md>)
* [连续扩散模型的奖励应当改变词元概率还是嵌入均值](<LLM/DiffusionLM/papers/2612.45930-reward-weighted-denoising.md>)
* [DecoDLM 如何分离连续去噪与离散词元分类](<LLM/DiffusionLM/papers/2612.47820-decodlm.md>)
* [CD-Spec 如何让连续扩散模型提前计算下一块](<LLM/DiffusionLM/papers/2612.49068-cd-spec.md>)
* [LLaDA 2.0：从自回归基座到千亿参数的分块扩散模型](<LLM/DiffusionLM/papers/LLaDA2.0-Scaling-to-100B.md>)
* [LLaDA 2.1：可修订的并行解码与跨块编辑](<LLM/DiffusionLM/papers/LLaDA2.1-Token-Editing.md>)
* [LLaDA 2.2：面向智能体任务的插入、删除与结构编辑](<LLM/DiffusionLM/papers/LLaDA2.2-Levenshtein-Editing.md>)

**辅助来源（2）**

* [选文依据与范围](<LLM/DiffusionLM/sources/CANDIDATES.md>)
* [来源与版本清单](<LLM/DiffusionLM/sources/MANIFEST.md>)

</details>

<details markdown="1">
<summary><b>OCR 与文档解析</b> · 30 份附属文档</summary>

**[主报告](<LLM/DocumentParsing/report.md>)** · `LLM/DocumentParsing/report.md`

**跨论文综合（2）**

* [跨页表格的结构恢复与问答证据](<LLM/DocumentParsing/topics/cross-page-evidence.md>)
* [文档 OCR 的错误分级与无参考检测](<LLM/DocumentParsing/topics/ocr-errors-that-look-right.md>)

**论文精读（28）**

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
* [PaddleOCR-VL-1.8：双关系阅读顺序与跨页结构恢复](<LLM/DocumentParsing/papers/2612.04209-paddleocr-vl-18.md>)
* [WordPin：如何把重复出现的词放回正确的页面位置](<LLM/DocumentParsing/papers/2612.16237-wordpin.md>)
* [OpenOCRv2：文字定位与识别怎样共用数据，又保留不同的监督](<LLM/DocumentParsing/papers/2612.19433-openocr-v2.md>)
* [DocRLVR：从页面重排和图块定位学习跨页文档理解](<LLM/DocumentParsing/papers/2612.19987-docrlvr.md>)
* [FinixDoc 2.0：财务文档的表格还原、纠错与证据追溯](<LLM/DocumentParsing/papers/2612.47992-finixdoc-2.md>)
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
<summary><b>大模型辅助运筹建模与求解</b> · 12 份附属文档</summary>

**[主报告](<LLM/OperationsResearch/report.md>)** · `LLM/OperationsResearch/report.md`

**跨论文综合（1）**

* [运筹建模与求解评测：正确性、反馈与基准边界](<LLM/OperationsResearch/topics/evaluation-protocols.md>)

**论文精读（10）**

* [NL4Opt：从实体识别到优化逻辑表示](<LLM/OperationsResearch/papers/2022-nl4opt.md>)
* [EoH：让算法思想和代码一起进化](<LLM/OperationsResearch/papers/2401.02051-eoh.md>)
* [OptiMUS：把建模、编码和评估拆成可回修的工作流](<LLM/OperationsResearch/papers/2402.10172-optimus.md>)
* [MIPLIB-NL：把大规模 MIP 转成可对照的文本建模任务](<LLM/OperationsResearch/papers/2602.10450-miplib-nl.md>)
* [LLM4Branch：按完整求解成本优化分支策略](<LLM/OperationsResearch/papers/2605.10401-llm4branch.md>)
* [运筹建模中的需求澄清：最优解为何会随隐含假设改变](<LLM/OperationsResearch/papers/2612.08245-problem-specification.md>)
* [OR-Kernel：从最优状态追溯到单个约束块的几何诊断](<LLM/OperationsResearch/papers/2612.36606-or-kernel.md>)
* [Step-Opt++：用求解反馈修复失败轨迹，再学习修复后的建模方法](<LLM/OperationsResearch/papers/2612.46786-step-opt-plus-plus.md>)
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
<summary><b>实时多模态交互</b> · 10 份附属文档</summary>

**[主报告](<LLM/RealtimeMultimodal/report.md>)** · `LLM/RealtimeMultimodal/report.md`

**论文精读（10）**

* [Fish Audio ATD：为什么可以先准备回答，再确认是否开口](<LLM/RealtimeMultimodal/papers/2612.21921-fish-atd.md>)
* [LiveDraft：新画面出现时，如何判断上一条描述是否需要改写](<LLM/RealtimeMultimodal/papers/2612.40183-livedraft.md>)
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
<summary><b>推理模型与测试时计算</b> · 4 份附属文档</summary>

**[主报告](<LLM/ReasoningModels/report.md>)** · `LLM/ReasoningModels/report.md`

**论文精读（4）**

* [循环深度增加时，模型是在组合推理步骤还是修订预测](<LLM/ReasoningModels/papers/2612.25599-loops-and-reasoning.md>)
* [ReDAPT：推理模型如何学会在同一词元上反复计算](<LLM/ReasoningModels/papers/2612.44397-redapt.md>)
* [Think Long, Read Once：多跳推理中的候选竞争与记忆刷新](<LLM/ReasoningModels/papers/2612.46915-think-long-read-once.md>)
* [Dory2.0 如何在同一组权重中训练多种计算深度](<LLM/ReasoningModels/papers/2612.47240-dory2.md>)

</details>

<details markdown="1">
<summary><b>LLM 后训练中的强化学习</b> · 11 份附属文档</summary>

**[主报告](<LLM/ReinforcementLearning/report.md>)** · `LLM/ReinforcementLearning/report.md`

**论文精读（9）**

* [PRM800K 的过程监督如何改善数学解答的选择](<LLM/ReinforcementLearning/papers/2305.20050-prm800k.md>)
* [过程奖励模型的标签含义与评测选择](<LLM/ReinforcementLearning/papers/2501.07301-process-reward-model-lessons.md>)
* [仅验证最终答案的强化学习何时能够改善推理过程](<LLM/ReinforcementLearning/papers/2506.14245-rlvr-correct-reasoning.md>)
* [Where the Verifier Fails：RLVR 奖励信号的类别级审计](<LLM/ReinforcementLearning/papers/2609.01354-category-level-verifier-audit.md>)
* [Verifier Errors in RLVR：奖励黑客、反馈边界与选择性控制](<LLM/ReinforcementLearning/papers/2609.35677-verifier-errors-selective-control.md>)
* [FS-OPSD：在推理分岔处限制参考解的影响](<LLM/ReinforcementLearning/papers/2612.42611-fs-opsd.md>)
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

### Agents（11 条目 / 129 文档）

<details markdown="1">
<summary><b>智能体记忆</b> · 11 份附属文档</summary>

**[主报告](<Agents/AgentMemory/report.md>)** · `Agents/AgentMemory/report.md`

**跨论文综合（1）**

* [从找对材料到恢复执行，长期记忆的三种成功标准](<Agents/AgentMemory/topics/retrieval-and-continuation.md>)

**论文精读（10）**

* [Generative Agents 如何从日常观察形成可检索的经验与计划](<Agents/AgentMemory/papers/2304.03442-generative-agents.md>)
* [MemGPT 如何在固定上下文中调度可增长的历史](<Agents/AgentMemory/papers/2310.08560-memgpt.md>)
* [LongMemEval 如何把长期记忆拆成索引、检索与阅读](<Agents/AgentMemory/papers/2410.10813-longmemeval.md>)
* [A-Mem 让新证据重新组织旧记忆](<Agents/AgentMemory/papers/2502.12110-a-mem.md>)
* [Mem0 把长期对话中的事实提取和更新放到写入阶段](<Agents/AgentMemory/papers/2504.19413-mem0.md>)
* [CompAct-Bench 用继续执行检验上下文压缩保留了什么](<Agents/AgentMemory/papers/2611.25673-compact-bench.md>)
* [WorkMem 如何从持续变化的工作记录中恢复项目状态](<Agents/AgentMemory/papers/2612.20547-workmem.md>)
* [T-MEM 怎样从多条相近记录中找回当前有效的事实](<Agents/AgentMemory/papers/2612.34037-t-mem.md>)
* [局部规则变化为什么会使过去有效的智能体经验失效](<Agents/AgentMemory/papers/2612.38409-local-drift.md>)
* [ProvGauge 怎样判断长期记忆的收益来自组织方式还是额外计算](<Agents/AgentMemory/papers/2612.43880-provgauge.md>)

</details>

<details markdown="1">
<summary><b>智能体规划与搜索</b> · 8 份附属文档</summary>

**[主报告](<Agents/AgentPlanning/report.md>)** · `Agents/AgentPlanning/report.md`

**论文精读（8）**

* [ReAct 如何让环境观测改变语言模型的后续决策](<Agents/AgentPlanning/papers/2210.03629-react.md>)
* [Reflexion 把失败转化为下一次尝试可用的反馈](<Agents/AgentPlanning/papers/2303.11366-reflexion.md>)
* [RAP 如何用语言模型预测行动后果并搜索可行计划](<Agents/AgentPlanning/papers/2305.14992-rap.md>)
* [ReWOO 为什么能在看到工具结果之前安排多步任务](<Agents/AgentPlanning/papers/2305.18323-rewoo.md>)
* [LATS 如何利用环境反馈分配语言智能体的搜索预算](<Agents/AgentPlanning/papers/2310.04406-lats.md>)
* [LLMCompiler 如何从语言计划中提取可以并行执行的工作](<Agents/AgentPlanning/papers/2312.04511-llmcompiler.md>)
* [怎样区分模型想到了后果与后果实际改变了选择](<Agents/AgentPlanning/papers/2612.24075-plan-signals.md>)
* [DECAF 如何为探索、执行和计划修复分配同一份预算](<Agents/AgentPlanning/papers/2612.47551-decaf.md>)

</details>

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
<summary><b>智能体系统</b> · 24 份附属文档</summary>

**[主报告](<Agents/AgentSystems/report.md>)** · `Agents/AgentSystems/report.md`

**跨论文综合（5）**

* [长程 Agent 的执行恢复：诊断、回滚与学习修正](<Agents/AgentSystems/topics/long-horizon-execution-recovery.md>)
* [长程 Agent 可靠性：从看见状态到保留经过验证的进展](<Agents/AgentSystems/topics/long-horizon-reliability.md>)
* [智能体长期记忆：授权状态、派生记录与删除后的信息残留](<Agents/AgentSystems/topics/memory-consent-and-deletion.md>)
* [长期记忆的写入、检索与事件归属](<Agents/AgentSystems/topics/memory-write-retrieval-events.md>)
* [智能体的投机执行：从候选动作到外部状态提交](<Agents/AgentSystems/topics/speculative-action-commit.md>)

**论文精读（18）**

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
* [ToolVisor：在真实服务上推演工具调用，何时能还原写入后的视图](<Agents/AgentSystems/papers/2612.17637-toolvisor.md>)
* [TriggerDSL 如何在智能体暂停后保留正确的恢复时机](<Agents/AgentSystems/papers/2612.45175-triggerdsl.md>)
* [Vayl 的记忆写入规则：名称归并、过期值与多值字段](<Agents/AgentSystems/papers/2612.46553-incomplete-schemas.md>)
* [MnemBound：引用片段各有出处，整件事为何仍可能记错](<Agents/AgentSystems/papers/2612.46914-mnembound.md>)
* [RASC：智能体的动作置信度与错误后果怎样共同决定分工](<Agents/AgentSystems/papers/2612.47899-rasc.md>)
* [SparseMem：从稀疏语义检索到间接证据召回](<Agents/AgentSystems/papers/2612.47959-sparsemem.md>)

**辅助来源（1）**

* [来源与版本清单](<Agents/AgentSystems/sources/MANIFEST.md>)

</details>

<details markdown="1">
<summary><b>智能体训练与信用分配</b> · 12 份附属文档</summary>

**[主报告](<Agents/AgentTraining/report.md>)** · `Agents/AgentTraining/report.md`

**跨论文综合（1）**

* [同一条失败轨迹能说明哪个动作需要修改吗](<Agents/AgentTraining/topics/credit-and-intervention.md>)

**论文精读（11）**

* [AgentTuning：从多环境示范中学习交互规则](<Agents/AgentTraining/papers/2310.12823-agenttuning.md>)
* [Search-R1：检索结果参与推理时，策略究竟学习哪些词元](<Agents/AgentTraining/papers/2503.09516-search-r1.md>)
* [WebAgent-R1：怎样让终局奖励在网页交互中产生有效信号](<Agents/AgentTraining/papers/2505.16421-webagent-r1.md>)
* [Agent Lightning：如何把智能体的多次模型调用转成训练样本](<Agents/AgentTraining/papers/2508.03680-agent-lightning.md>)
* [Agent Lightning v1.0：重分词与样本拆分怎样改变策略更新](<Agents/AgentTraining/papers/2608.17528-harnessed-rl.md>)
* [PACT：图形界面操作出错后，怎样保留正确的局部计划](<Agents/AgentTraining/papers/2611.22591-pact.md>)
* [FocalRL：从关键失误之前重新采样局部轨迹](<Agents/AgentTraining/papers/2612.37570-focalrl.md>)
* [RICA：借助后续结果解释早期动作的贡献](<Agents/AgentTraining/papers/2612.42666-rica.md>)
* [稀有成功与长尾知识：策略更新的稳定化会舍弃哪些经验](<Agents/AgentTraining/papers/2612.45716-rare-successes.md>)
* [特权价值网络：训练时怎样利用评分规则判断任务进展](<Agents/AgentTraining/papers/2612.46772-privileged-critics.md>)
* [动作覆盖与学习权重：稀有的停止动作怎样进入训练](<Agents/AgentTraining/papers/2612.48111-coverage-credit.md>)

</details>

<details markdown="1">
<summary><b>电脑使用 Agent</b> · 6 份附属文档</summary>

**[主报告](<Agents/ComputerUse/report.md>)** · `Agents/ComputerUse/report.md`

**跨论文综合（1）**

* [电脑智能体的实时交互：观测时效、动作决策与计算复用](<Agents/ComputerUse/topics/realtime-control.md>)

**论文精读（5）**

* [WeaveBench：测量 Agent 在 GUI 与 CLI/code 之间编织长任务的能力](<Agents/ComputerUse/papers/2606.09426-weavebench.md>)
* [OSWorld 2.0：把电脑使用评测从单步操作推向完整工作流](<Agents/ComputerUse/papers/2606.29537-osworld2.md>)
* [Eidolon：在策略推理期间预演桌面动作](<Agents/ComputerUse/papers/2612.21689-eidolon.md>)
* [EchoCUA：界面更新期间的提前推理与双来源投机解码](<Agents/ComputerUse/papers/2612.47105-echocua.md>)
* [SkyCUA：用动作前状态蒸馏和按需推理缩短界面响应时间](<Agents/ComputerUse/papers/2612.48821-skycua.md>)

</details>

<details markdown="1">
<summary><b>深度研究智能体</b> · 13 份附属文档</summary>

**[主报告](<Agents/DeepResearch/report.md>)** · `Agents/DeepResearch/report.md`

**跨论文综合（1）**

* [研究报告的证据覆盖：引用准确、结论可信与问题完整性](<Agents/DeepResearch/topics/claim-evidence-coverage.md>)

**论文精读（12）**

* [WebGPT：让网页取证成为可以学习和评价的行动](<Agents/DeepResearch/papers/2112.09332-webgpt.md>)
* [BrowseComp：为什么已知答案后容易核实，反向搜索却很困难](<Agents/DeepResearch/papers/2504.12516-browsecomp.md>)
* [WebThinker：让报告写作暴露新的检索需求](<Agents/DeepResearch/papers/2504.21776-webthinker.md>)
* [WebDancer：从合成问题到真实网页交互轨迹](<Agents/DeepResearch/papers/2505.22648-webdancer.md>)
* [DeepResearch Bench：报告质量和引文支持怎样分别评价](<Agents/DeepResearch/papers/2506.11763-deepresearch-bench.md>)
* [WebSailor：用交织的实体关系构造高不确定性搜索任务](<Agents/DeepResearch/papers/2507.02592-websailor.md>)
* [BrowseComp-Plus：固定语料之后，怎样区分检索和推理失误](<Agents/DeepResearch/papers/2508.06600-browsecomp-plus.md>)
* [Tongyi DeepResearch：持续预训练、在线搜索与多路径综合](<Agents/DeepResearch/papers/2510.24701-tongyi-deepresearch.md>)
* [搜索智能体能否纠正先前的错误：从命中网页到交付答案](<Agents/DeepResearch/papers/2611.30243-correcting-search.md>)
* [A Good Hunch：查询中预先写入的数字如何影响搜索证据](<Agents/DeepResearch/papers/2612.40000-good-hunch.md>)
* [EvolvingResearch：用户改变范围后，研究报告该保留哪些内容](<Agents/DeepResearch/papers/2612.41016-evolvingresearch.md>)
* [TETHER：当上下文淘汰旧材料时，怎样恢复原文并清除过期判断](<Agents/DeepResearch/papers/2612.44278-tether.md>)

</details>

<details markdown="1">
<summary><b>人机协作与需求澄清</b> · 9 份附属文档</summary>

**[主报告](<Agents/HumanAgentCollaboration/report.md>)** · `Agents/HumanAgentCollaboration/report.md`

**跨论文综合（1）**

* [何时查询工具、向用户澄清或暂停执行](<Agents/HumanAgentCollaboration/topics/clarify-or-verify.md>)

**论文精读（8）**

* [Collaborative Gym：把等待、沟通和共同编辑纳入智能体评测](<Agents/HumanAgentCollaboration/papers/2412.15701-collaborative-gym.md>)
* [τ²-Bench：当用户也能改变环境时，怎样测量协调能力](<Agents/HumanAgentCollaboration/papers/2506.07982-tau2-bench.md>)
* [错误的完成声明：为什么用户听到的结果可能与外部状态不一致](<Agents/HumanAgentCollaboration/papers/2606.09863-false-success.md>)
* [ReSHAPE：如何发现用户愿意接受、却被原始条件排除的方案](<Agents/HumanAgentCollaboration/papers/2611.16466-reshape.md>)
* [协作体验与任务表现：同一个助手在不同身份说明下怎样被评价](<Agents/HumanAgentCollaboration/papers/2612.26126-partner-identity.md>)
* [Parallax：把专业工具中的人工操作带回共同理解](<Agents/HumanAgentCollaboration/papers/2612.33706-parallax.md>)
* [ClarifyVA：用分析结果可能发生的变化决定是否追问](<Agents/HumanAgentCollaboration/papers/2612.34785-clarifyva.md>)
* [对话结束之后：用户模拟遗漏了哪些任务行为](<Agents/HumanAgentCollaboration/papers/2612.45938-beyond-chat.md>)

</details>

<details markdown="1">
<summary><b>多智能体协作</b> · 9 份附属文档</summary>

**[主报告](<Agents/MultiAgent/report.md>)** · `Agents/MultiAgent/report.md`

**跨论文综合（1）**

* [协作判断的独立性：从多数意见到可复查的证据](<Agents/MultiAgent/topics/coordination-and-evidence.md>)

**论文精读（8）**

* [AutoGen：把多智能体对话写成可执行的控制流程](<Agents/MultiAgent/papers/2308.08155-autogen.md>)
* [Magentic-One：怎样区分局部停滞与全局计划失效](<Agents/MultiAgent/papers/2411.04468-magentic-one.md>)
* [MAST：从一条失败轨迹定位多智能体系统的失误](<Agents/MultiAgent/papers/2503.13657-mast.md>)
* [多智能体系统的扩展规律：任务分解和通信开销怎样共同影响结果](<Agents/MultiAgent/papers/2512.08296-scaling-agents.md>)
* [增加智能体带来了什么：固定工作流之后比较独立上下文](<Agents/MultiAgent/papers/2612.28759-additional-agents.md>)
* [同事的结论为何让智能体提前结束取证](<Agents/MultiAgent/papers/2612.43858-noted-not-checked.md>)
* [执行声明与外部状态：回执丢失后如何恢复协作](<Agents/MultiAgent/papers/2612.45840-claim-vs-state.md>)
* [MAS-World：共享环境中的协作速度与建造质量](<Agents/MultiAgent/papers/2612.46738-mas-world.md>)

</details>

<details markdown="1">
<summary><b>软件工程 Agent</b> · 12 份附属文档</summary>

**[主报告](<Agents/SoftwareEngineeringAgents/report.md>)** · `Agents/SoftwareEngineeringAgents/report.md`

**论文精读（12）**

* [编程智能体应在何时使用历史修复记录](<Agents/SoftwareEngineeringAgents/papers/2612.41406-memory-last-place.md>)
* [编程工具调用中断之后，智能体依据哪些记录恢复执行](<Agents/SoftwareEngineeringAgents/papers/2612.46686-interrupted-tools.md>)
* [编程智能体的重复运行：中途重启、候选覆盖与补丁选择](<Agents/SoftwareEngineeringAgents/papers/2612.47484-harness-retries.md>)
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

<details markdown="1">
<summary><b>工具使用与技能学习</b> · 9 份附属文档</summary>

**[主报告](<Agents/ToolLearning/report.md>)** · `Agents/ToolLearning/report.md`

**论文精读（9）**

* [Toolformer：从普通文本中学习何时调用工具](<Agents/ToolLearning/papers/2302.04761-toolformer.md>)
* [Voyager：从环境反馈中积累可组合的程序技能](<Agents/ToolLearning/papers/2305.16291-voyager.md>)
* [ToolLLM：从接口检索到多步调用路径的监督](<Agents/ToolLearning/papers/2307.16789-toolllm.md>)
* [LifecycleSkillBench：技能更新后怎样检查旧任务是否仍然成立](<Agents/ToolLearning/papers/2611.39662-lifecycle.md>)
* [S1Skills：把程序技能的召回、适用性与执行效果分开](<Agents/ToolLearning/papers/2612.33864-s1skills.md>)
* [TBS：哪些执行记录足以支持一次技能修改](<Agents/ToolLearning/papers/2612.38377-tbs.md>)
* [SMARTool：用检索结果衡量哪一段历史值得保留](<Agents/ToolLearning/papers/2612.42692-smartool.md>)
* [VERSA：相同工具接口下如何处理未知的执行规则](<Agents/ToolLearning/papers/2612.45800-versa.md>)
* [工具调用前的复查：定位错误和提供纠错信息](<Agents/ToolLearning/papers/2612.48948-second-look.md>)

</details>

### AIGC（9 条目 / 35 文档）

<details markdown="1">
<summary><b>3D 生成</b> · 1 份附属文档</summary>

**[主报告](<AIGC/3DGen/report.md>)** · `AIGC/3DGen/report.md`

**论文精读（1）**

* [TRELLIS.3：三维生成如何保留可反复修改的几何状态](<AIGC/3DGen/papers/2612.49085-trellis-3.md>)

</details>

<details markdown="1">
<summary><b>音频与音乐生成</b> · 2 份附属文档</summary>

**[主报告](<AIGC/AudioGen/report.md>)** · `AIGC/AudioGen/report.md`

**论文精读（2）**

* [FoleyStream：流式视频拟音中的因果边界与跨块连续性](<AIGC/AudioGen/papers/2612.12604-foleystream.md>)
* [Tora-live：用接触状态约束流式声画生成的时序](<AIGC/AudioGen/papers/2612.36346-tora-live.md>)

</details>

<details markdown="1">
<summary><b>数字人与 Avatar</b> · 1 份附属文档</summary>

**[主报告](<AIGC/AvatarGen/report.md>)** · `AIGC/AvatarGen/report.md`

**论文精读（1）**

* [DofiAvatar：流式数字人如何跨片段保持身份与连续动作](<AIGC/AvatarGen/papers/2612.47762-dofiavatar.md>)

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
<summary><b>图像编辑与修复</b> · 1 份附属文档</summary>

**[主报告](<AIGC/ImageEditing/report.md>)** · `AIGC/ImageEditing/report.md`

**论文精读（1）**

* [FlashIn：从真实图像估计适合编辑的初始噪声](<AIGC/ImageEditing/papers/2612.48538-flashin.md>)

</details>

<details markdown="1">
<summary><b>图像生成</b> · 13 份附属文档</summary>

**[主报告](<AIGC/ImageGeneration/report.md>)** · `AIGC/ImageGeneration/report.md`

**跨论文综合（1）**

* [组合性提示与图像生成评测：从单个对象到开放条件](<AIGC/ImageGeneration/topics/compositionality-and-evaluation.md>)

**论文精读（12）**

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
* [T2ISpec 如何检验图像生成加速对文字、计数和构图的影响](<AIGC/ImageGeneration/papers/2611.29029-t2ispec.md>)
* [GiR：场景表示的粒度如何影响图像生成](<AIGC/ImageGeneration/papers/2612.49053-gir.md>)

</details>

<details markdown="1">
<summary><b>视频生成</b> · 7 份附属文档</summary>

**[主报告](<AIGC/VideoGen/report.md>)** · `AIGC/VideoGen/report.md`

**跨论文综合（1）**

* [代码引导的视频生成如何保留事件顺序与画面细节](<AIGC/VideoGen/topics/code-guided-video.md>)

**论文精读（6）**

* [Context Forcing：让长上下文监督跟上自回归学生](<AIGC/VideoGen/papers/2602.06028-context-forcing.md>)
* [Stream4D：一致性奖励如何避免把真实运动冻住](<AIGC/VideoGen/papers/2608.19556-stream4d.md>)
* [Draft Forcing 如何在视频生成中判断哪些片段可以交给小模型](<AIGC/VideoGen/papers/2611.30328-draft-forcing.md>)
* [ViSPaC：用虚拟地标连接相机位姿和画面运动](<AIGC/VideoGen/papers/2612.30852-vispac.md>)
* [相机控制信号晚到时，视频模型怎样修正已完成的去噪](<AIGC/VideoGen/papers/2612.38546-late-camera.md>)
* [CamDoctor：相机运动不足、背景漂移与主体失真的分离诊断](<AIGC/VideoGen/papers/2612.48447-camdoctor.md>)

</details>

### WorldModel（3 条目 / 55 文档）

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
<summary><b>机器人视觉语言动作模型（VLA）</b> · 26 份附属文档</summary>

**[主报告](<WorldModel/EmbodiedVLA/report.md>)** · `WorldModel/EmbodiedVLA/report.md`

**跨论文综合（5）**

* [动作表征与生成：从逐维分箱到整段轨迹建模](<WorldModel/EmbodiedVLA/topics/action-representation.md>)
* [横切专题：机器人闭环控制与 VLA](<WorldModel/EmbodiedVLA/topics/closed-loop-control.md>)
* [VLA 的闭环执行与失效边界](<WorldModel/EmbodiedVLA/topics/deployment-boundaries.md>)
* [VLA 的数据与评测：从示范覆盖到真机策略排序](<WorldModel/EmbodiedVLA/topics/evaluation-and-datasets.md>)
* [世界模型怎样把预测变成 VLA 的真实改进？](<WorldModel/EmbodiedVLA/topics/world-model-to-vla-transfer.md>)

**论文精读（19）**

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
* [SparseSpec 如何区分有效的具身推理与可复用的历史文字](<WorldModel/EmbodiedVLA/papers/2612.32213-sparsespec.md>)
* [AsyncRUA 如何将下一步指令的预测、核对与机器人运动重叠](<WorldModel/EmbodiedVLA/papers/2612.35234-asyncrua.md>)
* [CR-VLA：视频压缩误差如何进入远程机器人的动作回路](<WorldModel/EmbodiedVLA/papers/2612.48262-cr-vla.md>)

**辅助来源（2）**

* [选文依据与范围](<WorldModel/EmbodiedVLA/sources/CANDIDATES.md>)
* [来源与版本清单](<WorldModel/EmbodiedVLA/sources/MANIFEST.md>)

</details>

<details markdown="1">
<summary><b>世界模型</b> · 21 份附属文档</summary>

**[主报告](<WorldModel/WorldModels/report.md>)** · `WorldModel/WorldModels/report.md`

**跨论文综合（4）**

* [横切专题：环境动力学与动作条件化](<WorldModel/WorldModels/topics/dynamics-and-action-conditioning.md>)
* [横切专题：不可比性清单（评测碎片化）](<WorldModel/WorldModels/topics/incomparability-checklist.md>)
* [交互式视频世界模型：控制接口、状态记忆与可用证据](<WorldModel/WorldModels/topics/interactive-world-models.md>)
* [世界模型作为训练与评测环境：预测误差如何改变动作选择](<WorldModel/WorldModels/topics/world-model-as-env.md>)

**论文精读（14）**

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
* [TwoPass 如何在固定去噪预算内复用动作条件视频的预测](<WorldModel/WorldModels/papers/2611.25553-twopass.md>)
* [世界模型的预测残差何时能够指示环境变化](<WorldModel/WorldModels/papers/2612.48619-interaction-contrast.md>)
* [Dual-Sim：用机器人运动学约束视频与本体状态的联合生成](<WorldModel/WorldModels/papers/2612.48815-dual-sim.md>)

**辅助来源（3）**

* [选文依据与范围](<WorldModel/WorldModels/sources/CANDIDATES.md>)
* [来源与版本清单](<WorldModel/WorldModels/sources/MANIFEST.md>)
* [Genie 4 官方发布材料：实时交互、音频与机制边界](<WorldModel/WorldModels/sources/genie4-official-release.md>)

</details>

### AI4Science（10 条目 / 59 文档）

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
<summary><b>天文图像异常发现</b> · 4 份附属文档</summary>

**[主报告](<AI4Science/Astronomy/report.md>)** · `AI4Science/Astronomy/report.md`

**论文精读（2）**

* [Astronomaly at scale: searching for anomalies amongst 4 million galaxies](<AI4Science/Astronomy/papers/2309.08660.md>)
* [Digital Tycho：如何选择能区分两种物理解释的天文观测](<AI4Science/Astronomy/papers/2612.40894-digital-tycho.md>)

**辅助来源（2）**

* [选文依据与范围](<AI4Science/Astronomy/sources/CANDIDATES.md>)
* [来源与版本清单](<AI4Science/Astronomy/sources/MANIFEST.md>)

</details>

<details markdown="1">
<summary><b>自主实验室</b> · 3 份附属文档</summary>

**[主报告](<AI4Science/AutonomousLabs/report.md>)** · `AI4Science/AutonomousLabs/report.md`

**论文精读（1）**

* [REACTOR：机器人指尖的实物进化与测量条件](<AI4Science/AutonomousLabs/papers/2612.45486-reactor.md>)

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
<summary><b>天气与气候预测</b> · 11 份附属文档</summary>

**[主报告](<AI4Science/WeatherClimate/report.md>)** · `AI4Science/WeatherClimate/report.md`

**跨论文综合（1）**

* [集合预报的可靠性：从随机扰动到流域风险](<AI4Science/WeatherClimate/topics/ensemble-reliability.md>)

**论文精读（8）**

* [DIAL：在集合预报推进过程中调节随机扰动](<AI4Science/WeatherClimate/papers/2610.21639-dial.md>)
* [次季节降水校准：逐格概率、空间结构与流域预报为何给出不同结论](<AI4Science/WeatherClimate/papers/2612.06736-subseasonal-precipitation.md>)
* [Loocas：有限参数下的天气演化与集合分歧](<AI4Science/WeatherClimate/papers/2612.49145-loocas.md>)
* [Aurora：跨任务地球系统基础模型](<AI4Science/WeatherClimate/papers/aurora.md>)
* [GenCast：扩散式概率集合预报](<AI4Science/WeatherClimate/papers/gencast.md>)
* [GraphCast：确定性天气场的图网络模拟](<AI4Science/WeatherClimate/papers/graphcast.md>)
* [NeuralGCM：混合动力学与气候模拟](<AI4Science/WeatherClimate/papers/neuralgcm.md>)
* [PBC：次季节概率偏差校正](<AI4Science/WeatherClimate/papers/pbc-subseasonal.md>)

**辅助来源（2）**

* [选文依据与范围](<AI4Science/WeatherClimate/sources/CANDIDATES.md>)
* [来源与版本清单](<AI4Science/WeatherClimate/sources/MANIFEST.md>)

</details>

### Evaluation（2 条目 / 16 文档）

<details markdown="1">
<summary><b>评测科学</b> · 10 份附属文档</summary>

**[主报告](<Evaluation/EvaluationScience/report.md>)** · `Evaluation/EvaluationScience/report.md`

**跨论文综合（2）**

* [交互评测的有效性：运行故障、工具语义与参考答案](<Evaluation/EvaluationScience/topics/agent-execution-validity.md>)
* [评测结论的敏感性：检索预算、参考答案与评分偏差](<Evaluation/EvaluationScience/topics/when-the-winner-changes.md>)

**论文精读（6）**

* [WebArena 的网页状态评估与任务变体稳定性](<Evaluation/EvaluationScience/papers/2307.13854-webarena.md>)
* [OSWorld 的桌面环境重建、动作定位与任务级评估](<Evaluation/EvaluationScience/papers/2404.07972-osworld.md>)
* [τ-bench 的多轮交互评测与重复成功率](<Evaluation/EvaluationScience/papers/2406.12045-tau-bench.md>)
* [智能体评测中的运行故障：分数、有效响应与风险暴露](<Evaluation/EvaluationScience/papers/2612.42603-broken-runs.md>)
* [工具修复后的评分盲区：用交叉回放区分一致性与事务正确性](<Evaluation/EvaluationScience/papers/2612.44186-tool-repair.md>)
* [强化学习后训练的种子波动：重复解码与独立训练能支持哪些判断](<Evaluation/EvaluationScience/papers/2612.47345-rl-seed-noise.md>)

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

### Infra（6 条目 / 179 文档）

<details markdown="1">
<summary><b>KV Cache 与预填充／解码分离</b> · 9 份附属文档</summary>

**[主报告](<Infra/KVCachePD/report.md>)** · `Infra/KVCachePD/report.md`

**论文精读（6）**

* [Coda 如何用一次完整的历史读取验证多个词元](<Infra/KVCachePD/papers/2612.22688-coda.md>)
* [ORAS 如何让多轮智能体在等待恢复缓存时继续生成](<Infra/KVCachePD/papers/2612.31797-oras.md>)
* [SSP 与 ACSSP：预填充时如何判断哪些历史状态值得重算](<Infra/KVCachePD/papers/2612.33266-self-speculative-prefill.md>)
* [CacheSplice：按需补回长上下文键值的低位信息](<Infra/KVCachePD/papers/2612.45583-cachesplice.md>)
* [LMCache 的分层存储与跨实例传输](<Infra/KVCachePD/papers/lmcache-system-paper.md>)
* [Mooncake 的缓存放置与预填充调度](<Infra/KVCachePD/papers/mooncake-fast25.md>)

**源码分析（1）**

* [LMCache 与 vLLM V1 的异步缓存交接](<Infra/KVCachePD/implementation/lmcache-vllm-v1.md>)

**辅助来源（2）**

* [选文依据与范围](<Infra/KVCachePD/sources/CANDIDATES.md>)
* [来源与版本清单](<Infra/KVCachePD/sources/MANIFEST.md>)

</details>

<details markdown="1">
<summary><b>MoE 执行与专家通信</b> · 5 份附属文档</summary>

**[主报告](<Infra/MoEExecution/report.md>)** · `Infra/MoEExecution/report.md`

**论文精读（4）**

* [LLEP：把过载专家的部分计算临时搬到空闲 GPU](<Infra/MoEExecution/papers/2601.17111-llep.md>)
* [UltraEP：精确负载下的逐层专家复制与重路由](<Infra/MoEExecution/papers/2606.04101-ultraep.md>)
* [FastAFD：注意力与专家分离的收益怎样覆盖额外设备](<Infra/MoEExecution/papers/2611.07149-fastafd.md>)
* [MoE-Suika：用常驻草稿权重减少专家缺页传输](<Infra/MoEExecution/papers/2612.32217-moe-suika.md>)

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
<summary><b>投机解码</b> · 142 份附属文档</summary>

**[主报告](<Infra/SpeculativeDecoding/report.md>)** · `Infra/SpeculativeDecoding/report.md`

**跨论文综合（16）**

* [投机解码的算法家族谱系](<Infra/SpeculativeDecoding/topics/algorithm-families.md>)
* [并行草稿的块内依赖与预测长度](<Infra/SpeculativeDecoding/topics/block-conditioning-and-horizon.md>)
* [扩散语言模型与投机解码的交汇](<Infra/SpeculativeDecoding/topics/diffusion-drafters.md>)
* [草稿器跨模型复用与验证分布的选择](<Infra/SpeculativeDecoding/topics/draft-reuse-and-verification.md>)
* [草稿器的条件信息、训练目标与接受长度](<Infra/SpeculativeDecoding/topics/draft-side-and-training.md>)
* [草稿与验证的预算怎样分给不同位置和分支](<Infra/SpeculativeDecoding/topics/heterogeneous-budget-allocation.md>)
* [跨设备验证：历史分区、前缀承诺与缓存修复](<Infra/SpeculativeDecoding/topics/heterogeneous-verification.md>)
* [投机调度如何在吞吐、请求延迟与工作流完成时间之间取舍](<Infra/SpeculativeDecoding/topics/load-aware-speculation.md>)
* [长上下文投机解码：稀疏检索、注意力头复用与递推状态](<Infra/SpeculativeDecoding/topics/long-context-drafting.md>)
* [循环语言模型的自投机：深度、位置与关键路径](<Infra/SpeculativeDecoding/topics/looped-self-speculation.md>)
* [MoE 投机解码中，验证预算怎样受专家路由约束](<Infra/SpeculativeDecoding/topics/moe-routing-and-verification.md>)
* [多模态投机的验证对象：从视频问答到闭环动作](<Infra/SpeculativeDecoding/topics/multimodal-speculation.md>)
* [检索、文法与约束求解如何共同构造草稿](<Infra/SpeculativeDecoding/topics/retrieval-and-structured-drafts.md>)
* [投机解码的执行成本、吞吐与延迟](<Infra/SpeculativeDecoding/topics/systems-throughput-latency.md>)
* [投机树的设计与验证：路径覆盖、抽样规则和设备成本](<Infra/SpeculativeDecoding/topics/tree-construction-and-execution.md>)
* [投机验证的概率校正、接受长度与输出一致性](<Infra/SpeculativeDecoding/topics/verification-acceptance.md>)

**论文精读（109）**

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
* [FactorSpec 如何把跨字段的可行性变成可验证的草稿](<Infra/SpeculativeDecoding/papers/2611.02297-factorspec.md>)
* [Adversarial Speculative Reasoning：把草稿器变成“精度调度器”](<Infra/SpeculativeDecoding/papers/2611.05345-adversarial-speculative-reasoning.md>)
* [Hybrid Spark：让内容为每个请求选择草稿器](<Infra/SpeculativeDecoding/papers/2611.05611-hybrid-spark.md>)
* [D3D 怎样在目标验证时提前准备下一轮扩散草稿](<Infra/SpeculativeDecoding/papers/2611.06425-d3d.md>)
* [Speculative Listening 如何利用下一段音频到达前的空闲时间](<Infra/SpeculativeDecoding/papers/2611.06982-speculative-listening.md>)
* [ChainFlow 如何从隐藏状态外推并构造有前缀条件的草稿](<Infra/SpeculativeDecoding/papers/2611.08669-chainflow.md>)
* [D-REAL 沿草稿实际提出的路径训练连续验收](<Infra/SpeculativeDecoding/papers/2611.10432-d-real.md>)
* [DForkTree 如何修正分叉后的路径分数](<Infra/SpeculativeDecoding/papers/2611.12356-dforktree.md>)
* [Multi-Future Drafting 如何保留多条内部一致的候选路径](<Infra/SpeculativeDecoding/papers/2611.13017-multi-future-drafting.md>)
* [REAL Loss 如何从目标轨迹估计真正的连续接受长度](<Infra/SpeculativeDecoding/papers/2611.14399-real-loss.md>)
* [SpecRelay：端云投机如何隐藏往返等待，何时保留本地计算](<Infra/SpeculativeDecoding/papers/2611.18963-specrelay.md>)
* [DNeo：并行草稿如何读取目标特征与被拒绝的后缀](<Infra/SpeculativeDecoding/papers/2611.21925-dneo.md>)
* [VSpark 如何在动作词元被拒绝后复用后续预测](<Infra/SpeculativeDecoding/papers/2611.22666-vspark.md>)
* [Gemma 4 的 G-MTP 如何复用固定历史并逐词推进草稿](<Infra/SpeculativeDecoding/papers/2611.25813-g-mtp.md>)
* [CoPyro 把复制片段变成并行草稿的输入](<Infra/SpeculativeDecoding/papers/2611.27217-copyro.md>)
* [DICE 如何用预先抽取的随机数分配投机树预算](<Infra/SpeculativeDecoding/papers/2611.27891-dice.md>)
* [Grammar-as-a-Drafter 如何让文法直接填入投机槽位](<Infra/SpeculativeDecoding/papers/2611.28349-grammar-as-a-drafter.md>)
* [静态图上的树验证：在下一次前向中修复错位的键值缓存](<Infra/SpeculativeDecoding/papers/2611.35587-in-call-kv-repair.md>)
* [SplitVerify：长上下文验证如何在 CPU 与 GPU 之间切分注意力](<Infra/SpeculativeDecoding/papers/2611.39543-splitverify.md>)
* [Cadence 如何控制同一批请求分担的投机延迟](<Infra/SpeculativeDecoding/papers/2612.04294-cadence.md>)
* [DStreamer 如何让并行草稿跟上持续更新的强化学习策略](<Infra/SpeculativeDecoding/papers/2612.04814-dstreamer.md>)
* [从单词接受率到整树覆盖，草稿器的评价为何随预算改变](<Infra/SpeculativeDecoding/papers/2612.04869-budget-decides-drafter.md>)
* [HiDraft 怎样把长前缀的草稿缓存放到主机内存](<Infra/SpeculativeDecoding/papers/2612.14420-hidraft.md>)
* [VistaSpec 如何缓解多轮视觉交互中的草稿退化](<Infra/SpeculativeDecoding/papers/2612.14598-vistaspec.md>)
* [BudgetSpec：减少送验位置怎样转化为更少的设备计算](<Infra/SpeculativeDecoding/papers/2612.17739-budgetspec.md>)
* [DSparse（Shen 等）：一块草稿为何可以共用一份历史索引](<Infra/SpeculativeDecoding/papers/2612.19852-dsparse-block-shared.md>)
* [SoloSpec：同一套权重怎样并行起草并逐词验证](<Infra/SpeculativeDecoding/papers/2612.23239-solospec.md>)
* [DraftBridge 如何用尚未确认的草稿查找下一段可复制文本](<Infra/SpeculativeDecoding/papers/2612.23924-draftbridge.md>)
* [DSpruce 的串行校正如何保留完整词表](<Infra/SpeculativeDecoding/papers/2612.25909-dspruce.md>)
* [SparseDFlash 如何在长视频中选择草稿需要的历史片段](<Infra/SpeculativeDecoding/papers/2612.30324-sparsedflash.md>)
* [Spec-MK 如何在同一块 GPU 上重叠起草与目标验证](<Infra/SpeculativeDecoding/papers/2612.30452-spec-mk.md>)
* [CalTree 为什么检索频率排对了候选，仍会分错验证预算](<Infra/SpeculativeDecoding/papers/2612.31111-caltree.md>)
* [QuotaAccept 如何分配同一位置上多次验收的概率质量](<Infra/SpeculativeDecoding/papers/2612.31275-quotaaccept.md>)
* [LoopLattice 如何在完整验证之前启动下一块](<Infra/SpeculativeDecoding/papers/2612.33353-looplattice.md>)
* [Uno 在混合模型上如何共享权重、隔离状态与降低起草成本](<Infra/SpeculativeDecoding/papers/2612.33910-uno-hybrid.md>)
* [RAPID 如何约束语音投机采样最终输出的偏差](<Infra/SpeculativeDecoding/papers/2612.36890-rapid.md>)
* [FuseSpec 如何在一次目标前向中同时验证本轮和准备下轮](<Infra/SpeculativeDecoding/papers/2612.37709-fusespec.md>)
* [DASH 如何用目标递推状态和上轮分歧修正并行草稿](<Infra/SpeculativeDecoding/papers/2612.38234-dash.md>)
* [PASTree 如何用相邻词元的相容性分配验证节点](<Infra/SpeculativeDecoding/papers/2612.38485-pastree.md>)
* [TorchSpec 如何分离目标前向与草稿训练](<Infra/SpeculativeDecoding/papers/2612.40677-torchspec.md>)
* [DSpine2：混合架构的双路记忆与块内前驱预测](<Infra/SpeculativeDecoding/papers/2612.42290-dspine2.md>)
* [PanoSpec 如何利用量化草稿减少验证时的 KV 传输](<Infra/SpeculativeDecoding/papers/2612.42594-panospec.md>)
* [TurboDecode 如何恢复超长投机验证后的递归状态](<Infra/SpeculativeDecoding/papers/2612.43779-turbodecode.md>)
* [Gumbo 如何让动态草稿树支持高温采样](<Infra/SpeculativeDecoding/papers/2612.44440-gumbo.md>)
* [TreeStack 如何控制树状验证的递推状态开销](<Infra/SpeculativeDecoding/papers/2612.44947-treestack.md>)
* [LEND：长上下文草稿中的目标模型检索头复用](<Infra/SpeculativeDecoding/papers/2612.45079-lend.md>)
* [DSparse（Fan 等）：基于历史续写片段的稀疏草稿注意力](<Infra/SpeculativeDecoding/papers/2612.45354-dsparse.md>)
* [FLASHLight 如何让低比特草稿更容易通过目标验证](<Infra/SpeculativeDecoding/papers/2612.46042-flashlight.md>)
* [草稿器的少样本适应：增加提示，还是增加每道题的回答](<Infra/SpeculativeDecoding/papers/2612.46107-few-seed-prompts.md>)
* [RelaySpec 如何让旧草稿器适应新的目标模型](<Infra/SpeculativeDecoding/papers/2612.46444-relayspec.md>)
* [CASS 如何找出真正能缩短循环解码的候选](<Infra/SpeculativeDecoding/papers/2612.46493-cass.md>)
* [DStream 如何在本轮验证期间准备下一轮草稿](<Infra/SpeculativeDecoding/papers/2612.46599-dstream.md>)
* [DSparse（Feng 等）：从目标注意力重建草稿所需的历史位置](<Infra/SpeculativeDecoding/papers/2612.46644-draft-sparse-attention.md>)
* [Bifocal 如何让草稿器共享远处的键值，同时保留局部表示](<Infra/SpeculativeDecoding/papers/2612.47059-bifocal.md>)
* [PA-Tree 如何为一次确定的随机抽样分配候选节点](<Infra/SpeculativeDecoding/papers/2612.47627-pa-tree.md>)
* [DStretch 如何在不改变原块预测的条件下延长草稿](<Infra/SpeculativeDecoding/papers/2612.47706-dstretch.md>)
* [混合专家模型的投机解码还有多少加速空间](<Infra/SpeculativeDecoding/papers/2612.47734-moe-verification-cost.md>)
* [GGUFlash 如何让多行投机验证与单步量化解码保持一致](<Infra/SpeculativeDecoding/papers/2612.48743-gguflash.md>)
* [EAGLE-4 精读：把「这轮草稿多深、多宽」交给实测成本](<Infra/SpeculativeDecoding/papers/eagle4-one-flexible-drafter.md>)

**源码分析（3）**

* [DSpine2 的 SGLang 插件如何提交已验证的状态](<Infra/SpeculativeDecoding/implementation/dspine2.md>)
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
<summary><b>分布式训练基础设施</b> · 4 份附属文档</summary>

**[主报告](<Infra/TrainingInfra/report.md>)** · `Infra/TrainingInfra/report.md`

**论文精读（4）**

* [PyTorch FSDP：参数分片如何变成可执行的训练流程](<Infra/TrainingInfra/papers/2304.11277-pytorch-fsdp.md>)
* [Zero Bubble Pipeline Parallelism：把参数梯度移出关键路径](<Infra/TrainingInfra/papers/2401.10241-zero-bubble.md>)
* [Pipeline Parallelism with Controllable Memory：从 building block 看激活生命周期](<Infra/TrainingInfra/papers/2405.15362-controllable-memory.md>)
* [Split-KV 为何在扩散草稿训练中复制查询、分片历史](<Infra/TrainingInfra/papers/2611.05926-split-kv.md>)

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
| [AI4Science/README.md](<AI4Science/README.md>) | AI4Science | 200 | 8,423 B |
| [AIGC/README.md](<AIGC/README.md>) | AIGC | 124 | 6,060 B |
| [Agents/README.md](<Agents/README.md>) | Agents | 288 | 19,493 B |
| [Evaluation/README.md](<Evaluation/README.md>) | Evaluation | 77 | 3,629 B |
| [Infra/README.md](<Infra/README.md>) | Infra | 304 | 25,801 B |
| [LLM/README.md](<LLM/README.md>) | LLM | 387 | 25,357 B |
| [Models/README.md](<Models/README.md>) | Models | 149 | 6,122 B |
| [OpenSource/README.md](<OpenSource/README.md>) | OpenSource | 120 | 4,378 B |
| [OpenSource/mini-swe-agent/mini-swe-agent-deep-report.md](<OpenSource/mini-swe-agent/mini-swe-agent-deep-report.md>) | OpenSource | 708 | 35,748 B |
| [OpenSource/mini-swe-agent/sources/MANIFEST.md](<OpenSource/mini-swe-agent/sources/MANIFEST.md>) | OpenSource | 14 | 2,178 B |
| [README.md](<README.md>) |  | 198 | 15,993 B |
| [WorldModel/README.md](<WorldModel/README.md>) | WorldModel | 137 | 9,414 B |
| [docs/aigc-learning-path.md](<docs/aigc-learning-path.md>) | docs | 60 | 6,769 B |
| [docs/archive/verification-history-2026-10.md](<docs/archive/verification-history-2026-10.md>) | docs | 307 | 22,103 B |
| [docs/harness-feedback.md](<docs/harness-feedback.md>) | docs | 102 | 7,365 B |
| [docs/issue-index-single-pass.md](<docs/issue-index-single-pass.md>) | docs | 15 | 1,280 B |
| [docs/learning-paths.md](<docs/learning-paths.md>) | docs | 116 | 15,540 B |
| [docs/lineages.md](<docs/lineages.md>) | docs | 97 | 11,883 B |
| [docs/lineages/agents.md](<docs/lineages/agents.md>) | docs | 150 | 26,385 B |
| [docs/lineages/ai4science.md](<docs/lineages/ai4science.md>) | docs | 104 | 19,136 B |
| [docs/lineages/aigc.md](<docs/lineages/aigc.md>) | docs | 122 | 23,181 B |
| [docs/lineages/evaluation.md](<docs/lineages/evaluation.md>) | docs | 105 | 16,563 B |
| [docs/lineages/infra.md](<docs/lineages/infra.md>) | docs | 120 | 20,028 B |
| [docs/lineages/llm.md](<docs/lineages/llm.md>) | docs | 135 | 23,222 B |
| [docs/lineages/models.md](<docs/lineages/models.md>) | docs | 125 | 20,062 B |
| [docs/lineages/opensource.md](<docs/lineages/opensource.md>) | docs | 106 | 17,935 B |
| [docs/lineages/worldmodel.md](<docs/lineages/worldmodel.md>) | docs | 114 | 17,560 B |
| [docs/maintenance.md](<docs/maintenance.md>) | docs | 187 | 11,064 B |
| [docs/research-method.md](<docs/research-method.md>) | docs | 33 | 2,731 B |
| [docs/research-source-sites.md](<docs/research-source-sites.md>) | docs | 44 | 3,816 B |
| [docs/statistics.md](<docs/statistics.md>) | docs | 215 | 15,316 B |
| [docs/team.md](<docs/team.md>) | docs | 91 | 10,905 B |
| [docs/verification.md](<docs/verification.md>) | docs | 21 | 1,991 B |
| [scripts/README.md](<scripts/README.md>) | scripts | 78 | 6,625 B |


## 说明

* 本索引是**派生数据**，仓库里的条目文件才是唯一事实来源；重建索引只需重跑脚本。
* 当前 91 份条目带 front-matter；缺失的 `type` / `date` / `status` 显示为 `—`，domain / subject / topic 缺失时由路径推断。
* 可选元数据：`title` / `display_name` / `type` / `domain` / `subject` / `topic` / `upstream` / `date` / `evidence` / `status`。
* 脚本只读扫描、只写生成物；**不会删除或改写任何条目文件**。
