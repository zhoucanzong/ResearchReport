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
| 条目子文档数 | 420 |
| 条目正文行数（剔除 front-matter） | 21,613 |
| 条目字节 | 2,259,407 B |
| 带 front-matter 的条目 | 84 |
| 带合法 `date` 的条目 | 54 |
| 文档（除生成物外的全部 `.md`） | 539 |
| 其中文件名 `README.md` | 11 |
| 纳入版本控制的文件 | 566 |
| 纳入版本控制的 `.md` | 547 |

> 条目 = `report.md`；`README.md`（根 / 子库 / `scripts/`）、`docs/*.md`、`notes/`、`raw-extracts/`、`plan.md`、`sources-index.md`、`knowledge-graph.md` 都是**文档而非条目**，仅在所属条目的折叠块里作为子文档出现。
> **板块**是逻辑视图（跨物理目录），映射全部在 [`scripts/panels.json`](<scripts/panels.json>)；每个条目恰好归入一个板块，未归类 / 重复归类 / 代表条目缺 `report.md` 都会让脚本在生成前非零退出。

## 按板块入口

| 资料库 | 条目数 | 文档（`.md`） | 条目行数 | 条目字节 | 入口 |
| --- | --: | --: | --: | --: | --- |
| Models | 23 | 42 | 8,920 | 793,415 B | [板块页 →](<Models/README.md>) |
| LLM | 18 | 146 | 2,457 | 336,733 B | [板块页 →](<LLM/README.md>) |
| Agents | 4 | 37 | 618 | 85,153 B | [板块页 →](<Agents/README.md>) |
| AIGC | 9 | 24 | 3,957 | 346,616 B | [板块页 →](<AIGC/README.md>) |
| WorldModel | 3 | 49 | 1,216 | 139,745 B | [板块页 →](<WorldModel/README.md>) |
| AI4Science | 10 | 53 | 929 | 153,143 B | [板块页 →](<AI4Science/README.md>) |
| Evaluation | 2 | 12 | 232 | 39,064 B | [板块页 →](<Evaluation/README.md>) |
| Infra | 6 | 113 | 1,438 | 163,564 B | [板块页 →](<Infra/README.md>) |
| OpenSource | 9 | 39 | 1,846 | 201,974 B | [板块页 →](<OpenSource/README.md>) |
| **合计** | **84** | **539** | **21,613** | **2,259,407 B** | — |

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

<details>
<summary><b>模型系列 Models（23 条目 / 18 子文档）</b></summary>

  <details>
  <summary><b>阿里通义生成模型</b> · <code>Models/Alibaba-Gen/report.md</code> · 118 行 · —</summary>


    * **条目**：[Models/Alibaba-Gen/report.md](<Models/Alibaba-Gen/report.md>)（118 行 / 15,086 B）
    * **专题目录**：`Models/Alibaba-Gen`
    * **元数据**：type=`—` · domain=`Models` · subject=`Alibaba-Gen` · date=`—` · status=`—`
    * **子文档（0）**
        * _该条目暂无子文档_

  </details>

  <details>
  <summary><b>字节跳动生成模型</b> · <code>Models/ByteDance-Gen/report.md</code> · 192 行 · —</summary>


    * **条目**：[Models/ByteDance-Gen/report.md](<Models/ByteDance-Gen/report.md>)（192 行 / 34,875 B）
    * **专题目录**：`Models/ByteDance-Gen`
    * **元数据**：type=`—` · domain=`Models` · subject=`ByteDance-Gen` · date=`—` · status=`—`
    * **子文档（0）**
        * _该条目暂无子文档_

  </details>

  <details>
  <summary><b>Claude</b> · <code>Models/Claude/report.md</code> · 570 行 · —</summary>


    * **条目**：[Models/Claude/report.md](<Models/Claude/report.md>)（570 行 / 53,184 B）
    * **专题目录**：`Models/Claude`
    * **元数据**：type=`—` · domain=`Models` · subject=`Claude` · date=`—` · status=`—`
    * **子文档（0）**
        * _该条目暂无子文档_

  </details>

  <details>
  <summary><b>DeepSeek</b> · <code>Models/DeepSeek/report.md</code> · 762 行 · —</summary>


    * **条目**：[Models/DeepSeek/report.md](<Models/DeepSeek/report.md>)（762 行 / 68,031 B）
    * **专题目录**：`Models/DeepSeek`
    * **元数据**：type=`—` · domain=`Models` · subject=`DeepSeek` · date=`—` · status=`—`
    * **子文档（6）**
        * [deepseek-multimodal-and-specialized.md](<Models/DeepSeek/deepseek-multimodal-and-specialized.md>) — 367 行 / 24,706 B
        * [deepseek-phase-sensitivity.md](<Models/DeepSeek/deepseek-phase-sensitivity.md>) — 76 行 / 11,595 B
        * [deepseek-text-models.md](<Models/DeepSeek/deepseek-text-models.md>) — 418 行 / 36,554 B
        * [精读：基座模型从训练数据线索中调用推理](<Models/DeepSeek/papers/2610.06851-base-model-cues.md>) — 55 行 / 5,135 B
        * [sources/CANDIDATES.md](<Models/DeepSeek/sources/CANDIDATES.md>) — 7 行 / 745 B
        * [sources/MANIFEST.md](<Models/DeepSeek/sources/MANIFEST.md>) — 128 行 / 18,020 B

  </details>

  <details>
  <summary><b>Doubao-Seed</b> · <code>Models/Doubao-Seed/report.md</code> · 497 行 · —</summary>


    * **条目**：[Models/Doubao-Seed/report.md](<Models/Doubao-Seed/report.md>)（497 行 / 27,719 B）
    * **专题目录**：`Models/Doubao-Seed`
    * **元数据**：type=`—` · domain=`Models` · subject=`Doubao-Seed` · date=`—` · status=`—`
    * **子文档（0）**
        * _该条目暂无子文档_

  </details>

  <details>
  <summary><b>GLM</b> · <code>Models/GLM/report.md</code> · 171 行 · —</summary>


    * **条目**：[Models/GLM/report.md](<Models/GLM/report.md>)（171 行 / 28,588 B）
    * **专题目录**：`Models/GLM`
    * **元数据**：type=`—` · domain=`Models` · subject=`GLM` · date=`—` · status=`—`
    * **子文档（0）**
        * _该条目暂无子文档_

  </details>

  <details>
  <summary><b>GPT</b> · <code>Models/GPT/report.md</code> · 204 行 · —</summary>


    * **条目**：[Models/GPT/report.md](<Models/GPT/report.md>)（204 行 / 28,339 B）
    * **专题目录**：`Models/GPT`
    * **元数据**：type=`—` · domain=`Models` · subject=`GPT` · date=`—` · status=`—`
    * **子文档（0）**
        * _该条目暂无子文档_

  </details>

  <details>
  <summary><b>Gemini</b> · <code>Models/Gemini/report.md</code> · 761 行 · 2026-10-29</summary>


    * **条目**：[Models/Gemini/report.md](<Models/Gemini/report.md>)（761 行 / 50,811 B）
    * **专题目录**：`Models/Gemini`
    * **元数据**：type=`—` · domain=`Models` · subject=`Gemini` · date=`2026-10-29` · status=`—`
    * **子文档（1）**
        * [EmbeddingGemma 2：把多模态检索压进一个共享向量空间](<Models/Gemini/papers/2610.37364-embeddinggemma2.md>) — 71 行 / 9,750 B

  </details>

  <details>
  <summary><b>Google 生成模型</b> · <code>Models/Google-Gen/report.md</code> · 481 行 · —</summary>


    * **条目**：[Models/Google-Gen/report.md](<Models/Google-Gen/report.md>)（481 行 / 36,084 B）
    * **专题目录**：`Models/Google-Gen`
    * **元数据**：type=`—` · domain=`Models` · subject=`Google-Gen` · date=`—` · status=`—`
    * **子文档（1）**
        * [Vision Banana：把「视觉任务输出」压成 RGB，让图像生成器当视觉骨干（arXiv:2604.20329）](<Models/Google-Gen/papers/2604.20329-vision-banana.md>) — 425 行 / 55,004 B

  </details>

  <details>
  <summary><b>Grok</b> · <code>Models/Grok/report.md</code> · 164 行 · —</summary>


    * **条目**：[Models/Grok/report.md](<Models/Grok/report.md>)（164 行 / 18,765 B）
    * **专题目录**：`Models/Grok`
    * **元数据**：type=`—` · domain=`Models` · subject=`Grok` · date=`—` · status=`—`
    * **子文档（0）**
        * _该条目暂无子文档_

  </details>

  <details>
  <summary><b>Hunyuan</b> · <code>Models/Hunyuan/report.md</code> · 466 行 · —</summary>


    * **条目**：[Models/Hunyuan/report.md](<Models/Hunyuan/report.md>)（466 行 / 45,473 B）
    * **专题目录**：`Models/Hunyuan`
    * **元数据**：type=`—` · domain=`Models` · subject=`Hunyuan` · date=`—` · status=`—`
    * **子文档（1）**
        * [sources/MANIFEST.md](<Models/Hunyuan/sources/MANIFEST.md>) — 78 行 / 19,522 B

  </details>

  <details>
  <summary><b>Kimi</b> · <code>Models/Kimi/report.md</code> · 584 行 · —</summary>


    * **条目**：[Models/Kimi/report.md](<Models/Kimi/report.md>)（584 行 / 52,610 B）
    * **专题目录**：`Models/Kimi`
    * **元数据**：type=`—` · domain=`Models` · subject=`Kimi` · date=`—` · status=`—`
    * **子文档（2）**
        * [Kimi K3：KDA、Block AttnRes 与 Stable LatentMoE 的联合设计](<Models/Kimi/papers/2607.24653-kimi-k3.md>) — 247 行 / 28,554 B
        * [sources/MANIFEST.md](<Models/Kimi/sources/MANIFEST.md>) — 56 行 / 6,019 B

  </details>

  <details>
  <summary><b>Kling</b> · <code>Models/Kling/report.md</code> · 106 行 · —</summary>


    * **条目**：[Models/Kling/report.md](<Models/Kling/report.md>)（106 行 / 14,173 B）
    * **专题目录**：`Models/Kling`
    * **元数据**：type=`—` · domain=`Models` · subject=`Kling` · date=`—` · status=`—`
    * **子文档（0）**
        * _该条目暂无子文档_

  </details>

  <details>
  <summary><b>LLaMA</b> · <code>Models/LLaMA/report.md</code> · 484 行 · —</summary>


    * **条目**：[Models/LLaMA/report.md](<Models/LLaMA/report.md>)（484 行 / 42,564 B）
    * **专题目录**：`Models/LLaMA`
    * **元数据**：type=`—` · domain=`Models` · subject=`LLaMA` · date=`—` · status=`—`
    * **子文档（0）**
        * _该条目暂无子文档_

  </details>

  <details>
  <summary><b>MiMo</b> · <code>Models/MiMo/report.md</code> · 719 行 · 2026-12-29</summary>


    * **条目**：[Models/MiMo/report.md](<Models/MiMo/report.md>)（719 行 / 59,923 B）
    * **专题目录**：`Models/MiMo`
    * **元数据**：type=`—` · domain=`Models` · subject=`MiMo` · date=`2026-12-29` · status=`—`
    * **子文档（1）**
        * [MiMo-V2.6：把「只 RL 一次」做成可复现的规模化实验（2026-10）](<Models/MiMo/papers/2610.11959-mimo-v2-6.md>) — 437 行 / 36,488 B

  </details>

  <details>
  <summary><b>Midjourney</b> · <code>Models/Midjourney/report.md</code> · 86 行 · —</summary>


    * **条目**：[Models/Midjourney/report.md](<Models/Midjourney/report.md>)（86 行 / 8,987 B）
    * **专题目录**：`Models/Midjourney`
    * **元数据**：type=`—` · domain=`Models` · subject=`Midjourney` · date=`—` · status=`—`
    * **子文档（0）**
        * _该条目暂无子文档_

  </details>

  <details>
  <summary><b>MiniMax</b> · <code>Models/MiniMax/report.md</code> · 515 行 · —</summary>


    * **条目**：[Models/MiniMax/report.md](<Models/MiniMax/report.md>)（515 行 / 42,536 B）
    * **专题目录**：`Models/MiniMax`
    * **元数据**：type=`—` · domain=`Models` · subject=`MiniMax` · date=`—` · status=`—`
    * **子文档（0）**
        * _该条目暂无子文档_

  </details>

  <details>
  <summary><b>Mistral</b> · <code>Models/Mistral/report.md</code> · 162 行 · —</summary>


    * **条目**：[Models/Mistral/report.md](<Models/Mistral/report.md>)（162 行 / 23,554 B）
    * **专题目录**：`Models/Mistral`
    * **元数据**：type=`—` · domain=`Models` · subject=`Mistral` · date=`—` · status=`—`
    * **子文档（0）**
        * _该条目暂无子文档_

  </details>

  <details>
  <summary><b>Nemotron</b> · <code>Models/Nemotron/report.md</code> · 230 行 · —</summary>


    * **条目**：[Models/Nemotron/report.md](<Models/Nemotron/report.md>)（230 行 / 21,946 B）
    * **专题目录**：`Models/Nemotron`
    * **元数据**：type=`—` · domain=`Models` · subject=`Nemotron` · date=`—` · status=`—`
    * **子文档（0）**
        * _该条目暂无子文档_

  </details>

  <details>
  <summary><b>OpenAI 生成模型</b> · <code>Models/OpenAI-Gen/report.md</code> · 394 行 · —</summary>


    * **条目**：[Models/OpenAI-Gen/report.md](<Models/OpenAI-Gen/report.md>)（394 行 / 24,534 B）
    * **专题目录**：`Models/OpenAI-Gen`
    * **元数据**：type=`—` · domain=`Models` · subject=`OpenAI-Gen` · date=`—` · status=`—`
    * **子文档（0）**
        * _该条目暂无子文档_

  </details>

  <details>
  <summary><b>Qwen</b> · <code>Models/Qwen/report.md</code> · 410 行 · 2026-12-29</summary>


    * **条目**：[Models/Qwen/report.md](<Models/Qwen/report.md>)（410 行 / 36,643 B）
    * **专题目录**：`Models/Qwen`
    * **元数据**：type=`—` · domain=`Models` · subject=`Qwen` · date=`2026-12-29` · status=`—`
    * **子文档（6）**
        * [精读：文本优先的 Omni 推理后训练](<Models/Qwen/papers/2610.02819-text-centric-omni.md>) — 55 行 / 5,761 B
        * [qwen-omni-and-ecosystem.md](<Models/Qwen/qwen-omni-and-ecosystem.md>) — 565 行 / 22,788 B
        * [qwen-text-models.md](<Models/Qwen/qwen-text-models.md>) — 489 行 / 20,718 B
        * [qwen-vl-models.md](<Models/Qwen/qwen-vl-models.md>) — 543 行 / 22,018 B
        * [sources/CANDIDATES.md](<Models/Qwen/sources/CANDIDATES.md>) — 7 行 / 718 B
        * [sources/MANIFEST.md](<Models/Qwen/sources/MANIFEST.md>) — 22 行 / 2,686 B

  </details>

  <details>
  <summary><b>Runway</b> · <code>Models/Runway/report.md</code> · 104 行 · —</summary>


    * **条目**：[Models/Runway/report.md](<Models/Runway/report.md>)（104 行 / 12,525 B）
    * **专题目录**：`Models/Runway`
    * **元数据**：type=`—` · domain=`Models` · subject=`Runway` · date=`—` · status=`—`
    * **子文档（0）**
        * _该条目暂无子文档_

  </details>

  <details>
  <summary><b>StabilityAI</b> · <code>Models/StabilityAI/report.md</code> · 740 行 · —</summary>


    * **条目**：[Models/StabilityAI/report.md](<Models/StabilityAI/report.md>)（740 行 / 46,465 B）
    * **专题目录**：`Models/StabilityAI`
    * **元数据**：type=`—` · domain=`Models` · subject=`StabilityAI` · date=`—` · status=`—`
    * **子文档（0）**
        * _该条目暂无子文档_

  </details>

</details>

### LLM（18 条目 / 146 文档）

<details>
<summary><b>语言模型 LLM（18 条目 / 127 子文档）</b></summary>

  <details>
  <summary><b>模型对齐与后训练</b> · <code>LLM/Alignment/report.md</code> · 128 行 · —</summary>


    * **条目**：[LLM/Alignment/report.md](<LLM/Alignment/report.md>)（128 行 / 13,270 B）
    * **专题目录**：`LLM/Alignment`
    * **元数据**：type=`—` · domain=`LLM` · subject=`Alignment` · date=`—` · status=`—`
    * **子文档（0）**
        * _该条目暂无子文档_

  </details>

  <details>
  <summary><b>决策模型（Decision Models）</b> · <code>LLM/DecisionModels/report.md</code> · 246 行 · 2026-12-29</summary>


    * **条目**：[LLM/DecisionModels/report.md](<LLM/DecisionModels/report.md>)（246 行 / 29,558 B）
    * **专题目录**：`LLM/DecisionModels`
    * **元数据**：type=`—` · domain=`LLM` · subject=`DecisionModels` · date=`2026-12-29` · status=`—`
    * **子文档（18）**
        * [calibration.md](<LLM/DecisionModels/calibration.md>) — 261 行 / 28,683 B
        * [experiments.md](<LLM/DecisionModels/experiments.md>) — 348 行 / 25,133 B
        * [open-implementations.md](<LLM/DecisionModels/open-implementations.md>) — 412 行 / 32,700 B
        * [2609.23886 — this-that-model-1.0：30 ms / 百万分之一美分的类型化决策模型](<LLM/DecisionModels/papers/2609.23886-this-that-model.md>) — 289 行 / 22,356 B
        * [2609.23986 — Jev-Mem：System One 控制的 Agent 记忆](<LLM/DecisionModels/papers/2609.23986-jev-mem.md>) — 334 行 / 27,127 B
        * [2609.24052 — 大规模校准决策：把警方事故叙述转成概率化事故变量](<LLM/DecisionModels/papers/2609.24052-crash-narrative-calibration.md>) — 98 行 / 12,094 B
        * [2609.24574 — CSS 文本标注中的决策模型横评](<LLM/DecisionModels/papers/2609.24574-css-text-annotation.md>) — 180 行 / 40,168 B
        * [2609.25845 — Visual Jev：共享视觉上下文下的决策](<LLM/DecisionModels/papers/2609.25845-visual-jev.md>) — 291 行 / 22,086 B
        * [2609.26532 — REFLEX：用 Jev 做 Agent 的选择性控制](<LLM/DecisionModels/papers/2609.26532-reflex-selective-control.md>) — 95 行 / 10,729 B
        * [JEV-as-a-Judge：费用优势、门控收益与样本扩容](<LLM/DecisionModels/papers/2609.26550-jev-as-a-judge.md>) — 60 行 / 5,512 B
        * [2609.26758 — 类型安全 ≠ 无错：决策模型跟的是选项名而非定义](<LLM/DecisionModels/papers/2609.26758-option-name-vs-definition.md>) — 334 行 / 50,064 B
        * [2609.28613 — Decision Hijacking：对 Jev 类型化概率决策的提示注入](<LLM/DecisionModels/papers/2609.28613-decision-hijacking.md>) — 317 行 / 26,528 B
        * [2609.30243 — JevOut：普通上下文即可翻转决策模型](<LLM/DecisionModels/papers/2609.30243-jevout-natural-context-flip.md>) — 312 行 / 33,740 B
        * [2609.33209 — 超越校准：类型化决策模型的概率是否满足概率公理？](<LLM/DecisionModels/papers/2609.33209-probability-axioms-coherence.md>) — 92 行 / 10,250 B
        * [2610.09683 — System Switch：快速决策模型何时该停下来思考？](<LLM/DecisionModels/papers/2610.09683-system-switch.md>) — 90 行 / 10,672 B
        * [sources/CANDIDATES.md](<LLM/DecisionModels/sources/CANDIDATES.md>) — 70 行 / 8,181 B
        * [sources/MANIFEST.md](<LLM/DecisionModels/sources/MANIFEST.md>) — 77 行 / 9,956 B
        * [taxonomy.md](<LLM/DecisionModels/taxonomy.md>) — 254 行 / 25,127 B

  </details>

  <details>
  <summary><b>扩散语言模型</b> · <code>LLM/DiffusionLM/report.md</code> · 116 行 · 2026-12-30</summary>


    * **条目**：[LLM/DiffusionLM/report.md](<LLM/DiffusionLM/report.md>)（116 行 / 20,287 B）
    * **专题目录**：`LLM/DiffusionLM`
    * **元数据**：type=`topic-research` · domain=`LLM` · subject=`DiffusionLM` · date=`2026-12-30` · status=`current`
    * **子文档（12）**
        * [Large Language Diffusion Models（LLaDA）](<LLM/DiffusionLM/papers/2502.09992-llada.md>) — 86 行 / 12,781 B
        * [Block Diffusion: Interpolating Between Autoregressive and Diffusion Language Models](<LLM/DiffusionLM/papers/2503.09573-block-diffusion.md>) — 59 行 / 7,692 B
        * [LLaDA 1.5: Variance-Reduced Preference Optimization for Large Language Diffusion Models](<LLM/DiffusionLM/papers/2505.19223-llada-1.5-vrpo.md>) — 105 行 / 12,723 B
        * [SDAR: A Synergistic Diffusion-AutoRegression Paradigm for Scalable Sequence Generation](<LLM/DiffusionLM/papers/2510.06303-sdar.md>) — 60 行 / 8,324 B
        * [Causal Autoregressive Diffusion Language Model (CARD)](<LLM/DiffusionLM/papers/2601.22031-card.md>) — 63 行 / 8,604 B
        * [LLaDA2.0: Scaling Up Diffusion Language Models to 100B](<LLM/DiffusionLM/papers/LLaDA2.0-Scaling-to-100B.md>) — 63 行 / 9,346 B
        * [LLaDA2.1: Speeding Up Text Diffusion via Token Editing](<LLM/DiffusionLM/papers/LLaDA2.1-Token-Editing.md>) — 65 行 / 9,366 B
        * [LLaDA2.2: Enabling Agentic Diffusion Language Models via Levenshtein Editing](<LLM/DiffusionLM/papers/LLaDA2.2-Levenshtein-Editing.md>) — 64 行 / 11,889 B
        * [sources/CANDIDATES.md](<LLM/DiffusionLM/sources/CANDIDATES.md>) — 32 行 / 4,374 B
        * [sources/MANIFEST.md](<LLM/DiffusionLM/sources/MANIFEST.md>) — 26 行 / 5,892 B
        * [扩散语言模型的强化学习如何分配奖励与压缩去噪步骤](<LLM/DiffusionLM/topics/agentic-rl-and-gibbs-alignment.md>) — 47 行 / 6,001 B
        * [扩散语言模型的词元提交、缓存刷新与位置依赖](<LLM/DiffusionLM/topics/when-to-commit-and-refresh.md>) — 53 行 / 5,431 B

  </details>

  <details>
  <summary><b>OCR 与文档解析</b> · <code>LLM/DocumentParsing/report.md</code> · 128 行 · 2026-12-29</summary>


    * **条目**：[LLM/DocumentParsing/report.md](<LLM/DocumentParsing/report.md>)（128 行 / 26,707 B）
    * **专题目录**：`LLM/DocumentParsing`
    * **元数据**：type=`research` · domain=`LLM` · subject=`DocumentParsing` · date=`2026-12-29` · status=`current`
    * **子文档（24）**
        * [MiniCPM-OCR：1.3B 只做区域转写，2B 专门判"这段要不要复核"](<LLM/DocumentParsing/papers/20261027-minicpm-ocr.md>) — 133 行 / 19,154 B
        * [OmniDocBench：文档解析分数分别在测什么](<LLM/DocumentParsing/papers/2412.07626-omnidocbench.md>) — 42 行 / 9,196 B
        * [Dolphin：先读版面，再并行解析文档元素](<LLM/DocumentParsing/papers/2505.14059-bytedance-dolphin.md>) — 40 行 / 5,505 B
        * [Logics-Parsing：让强化学习直接惩罚错误的阅读顺序](<LLM/DocumentParsing/papers/2509.19760-alibaba-logics-parsing.md>) — 38 行 / 5,449 B
        * [PaddleOCR-VL：把文档解析拆成版面定位与元素识别](<LLM/DocumentParsing/papers/2510.14528-paddleocr-vl.md>) — 53 行 / 10,262 B
        * [DeepSeek-OCR：把文档文字映射成可压缩的视觉上下文](<LLM/DocumentParsing/papers/2510.18234-deepseek-ocr.md>) — 47 行 / 8,883 B
        * [Doc-Researcher：把文档解析接到多轮证据检索](<LLM/DocumentParsing/papers/2510.21603-huawei-doc-researcher.md>) — 38 行 / 5,906 B
        * [HunyuanOCR：把多类文字视觉任务统一到轻量端到端模型](<LLM/DocumentParsing/papers/2511.19575-hunyuan-ocr.md>) — 39 行 / 8,134 B
        * [DeepSeek-OCR 2：让视觉 token 按阅读逻辑进入语言模型](<LLM/DocumentParsing/papers/2601.20552-deepseek-ocr2.md>) — 45 行 / 8,359 B
        * [FireRed-OCR：把通用 VLM 专门化为结构文档解析器](<LLM/DocumentParsing/papers/2603.01840-firered-ocr.md>) — 39 行 / 6,932 B
        * [GLM-OCR：0.9B 的两阶段解析器，用一次预测 10 个 token 换吞吐](<LLM/DocumentParsing/papers/2603.10910-glm-ocr.md>) — 62 行 / 8,041 B
        * [Multimodal OCR：把图表和示意图也变成文档结构](<LLM/DocumentParsing/papers/2603.13032-multimodal-ocr.md>) — 41 行 / 7,530 B
        * [Qianfan-OCR：把版面分析塞进“思维”里，一个 4B 端到端模型](<LLM/DocumentParsing/papers/2603.13398-qianfan-ocr.md>) — 54 行 / 8,534 B
        * [用粗到细视觉处理降低文档解析成本：PaddleOCR-VL](<LLM/DocumentParsing/papers/2603.24326-coarse-to-fine.md>) — 67 行 / 9,350 B
        * [MDPBench：文档解析的语言与拍摄条件盲区](<LLM/DocumentParsing/papers/2603.28130-mdpbench.md>) — 51 行 / 10,106 B
        * [MinerU2.5-Pro：不动架构，把分数从数据里榨出来——顺手重写了 v1.6 的尺子](<LLM/DocumentParsing/papers/2604.04771-mineru2-5-pro.md>) — 80 行 / 9,931 B
        * [FastOCR：文档图像很稠密，但每一步只需看局部](<LLM/DocumentParsing/papers/2605.17447-jd-fastocr.md>) — 40 行 / 5,443 B
        * [ABot-OCR：先学会看内容，再用奖励修文档结构](<LLM/DocumentParsing/papers/2605.27978-amap-abot-ocr.md>) — 42 行 / 5,791 B
        * [Unlimited OCR：把解码缓存钉成常数，从长时程走向“不限页数”](<LLM/DocumentParsing/papers/2606.23050-unlimited-ocr.md>) — 97 行 / 16,758 B
        * [HunyuanOCR-1.5：用短板驱动的数据和并行草稿加快文档生成](<LLM/DocumentParsing/papers/2607.04884-hunyuan-ocr-15.md>) — 53 行 / 11,829 B
        * [FaithC4：VLM 会照着字抄，还是把它“改正确”](<LLM/DocumentParsing/papers/2607.21617-amazon-faithc4.md>) — 39 行 / 6,093 B
        * [Xiaomi-OCR-0：0.8B 两阶段，一套权重同时干解析与理解](<LLM/DocumentParsing/papers/2609.36136-xiaomi-ocr-0.md>) — 72 行 / 8,647 B
        * [JEV 判别线：把“判断”做成一次前向的分类分布](<LLM/DocumentParsing/papers/jev-decision-line.md>) — 61 行 / 6,989 B
        * [文档 OCR 的错误分级与无参考检测](<LLM/DocumentParsing/topics/ocr-errors-that-look-right.md>) — 47 行 / 4,469 B

  </details>

  <details>
  <summary><b>知识编辑与机器遗忘</b> · <code>LLM/KnowledgeEditing/report.md</code> · 122 行 · 2026-12-30</summary>


    * **条目**：[LLM/KnowledgeEditing/report.md](<LLM/KnowledgeEditing/report.md>)（122 行 / 13,799 B）
    * **专题目录**：`LLM/KnowledgeEditing`
    * **元数据**：type=`topic-research` · domain=`LLM` · subject=`KnowledgeEditing` · date=`2026-12-30` · status=`current`
    * **子文档（7）**
        * [MEMIT：把多条事实更新分配到一组 MLP 层](<LLM/KnowledgeEditing/papers/edit-memit-mass.md>) — 35 行 / 3,732 B
        * [MEND：学习把编辑梯度变成局部权重更新](<LLM/KnowledgeEditing/papers/edit-mend-hypernetwork.md>) — 27 行 / 3,111 B
        * [ROME：把一条事实写入 MLP 的 key–value 关联](<LLM/KnowledgeEditing/papers/edit-rome-local-weight.md>) — 33 行 / 3,871 B
        * [WISE：为持续知识编辑增加可路由的 side memory](<LLM/KnowledgeEditing/papers/edit-wise-side-memory.md>) — 32 行 / 3,536 B
        * [MUSE：把遗忘评测扩展到数据拥有者与模型部署者的六项要求](<LLM/KnowledgeEditing/papers/unlearning-muse.md>) — 28 行 / 3,896 B
        * [Recoverability：表面拒答与信息真正不可恢复之间的差别](<LLM/KnowledgeEditing/papers/unlearning-recoverability.md>) — 27 行 / 4,003 B
        * [TOFU：用可控的虚构作者数据定义遗忘任务](<LLM/KnowledgeEditing/papers/unlearning-tofu.md>) — 23 行 / 3,196 B

  </details>

  <details>
  <summary><b>长上下文</b> · <code>LLM/LongContext/report.md</code> · 200 行 · 2026-12-30</summary>


    * **条目**：[LLM/LongContext/report.md](<LLM/LongContext/report.md>)（200 行 / 26,986 B）
    * **专题目录**：`LLM/LongContext`
    * **元数据**：type=`—` · domain=`LLM` · subject=`LongContext` · date=`2026-12-30` · status=`—`
    * **子文档（2）**
        * [You Don’t Need Long Context：把长历史改写成可持续更新的短状态](<LLM/LongContext/papers/2611.05306-you-dont-need-long-context.md>) — 52 行 / 5,831 B
        * [RoPE-Filter 如何识别真正依赖远处信息的训练文档](<LLM/LongContext/papers/2612.45342-rope-filter.md>) — 46 行 / 4,579 B

  </details>

  <details>
  <summary><b>机制可解释性</b> · <code>LLM/MechanisticInterpretability/report.md</code> · 137 行 · 2026-11-07</summary>


    * **条目**：[LLM/MechanisticInterpretability/report.md](<LLM/MechanisticInterpretability/report.md>)（137 行 / 18,719 B）
    * **专题目录**：`LLM/MechanisticInterpretability`
    * **元数据**：type=`topic-research` · domain=`LLM` · subject=`MechanisticInterpretability` · date=`2026-11-07` · status=`current`
    * **子文档（5）**
        * [Scaling Monosemanticity：大字典提取出什么，又还缺什么](<LLM/MechanisticInterpretability/papers/2024-scaling-monosemanticity.md>) — 23 行 / 3,145 B
        * [On the Biology of a Large Language Model：归因图是机制假说，不是思维转录](<LLM/MechanisticInterpretability/papers/2025-attribution-graphs.md>) — 25 行 / 3,226 B
        * [In-context Learning and Induction Heads：模式复制如何成为可检验电路](<LLM/MechanisticInterpretability/papers/2209.11895-induction-heads.md>) — 30 行 / 2,829 B
        * [Interpretability in the Wild：IOI 电路如何暴露解释的冗余与不完整](<LLM/MechanisticInterpretability/papers/2211.00593-ioi-circuit.md>) — 35 行 / 3,234 B
        * [A Circuit for In-Context Learning：示例怎样写入，再怎样被读出](<LLM/MechanisticInterpretability/papers/2611.05344-in-context-learning-circuit.md>) — 41 行 / 5,270 B

  </details>

  <details>
  <summary><b>混合专家模型（MoE）</b> · <code>LLM/MoE/report.md</code> · 158 行 · —</summary>


    * **条目**：[LLM/MoE/report.md](<LLM/MoE/report.md>)（158 行 / 17,967 B）
    * **专题目录**：`LLM/MoE`
    * **元数据**：type=`—` · domain=`LLM` · subject=`MoE` · date=`—` · status=`—`
    * **子文档（0）**
        * _该条目暂无子文档_

  </details>

  <details>
  <summary><b>模型安全与越狱评测</b> · <code>LLM/ModelSafety/report.md</code> · 106 行 · 2026-10-30</summary>


    * **条目**：[LLM/ModelSafety/report.md](<LLM/ModelSafety/report.md>)（106 行 / 12,934 B）
    * **专题目录**：`LLM/ModelSafety`
    * **元数据**：type=`topic-research` · domain=`LLM` · subject=`ModelSafety` · date=`2026-10-30` · status=`current`
    * **子文档（9）**
        * [AutoDAN：把攻击目标与语言可读性一起优化](<LLM/ModelSafety/papers/attack-autodan-readable.md>) — 30 行 / 3,563 B
        * [GCG：对齐模型的离散后缀优化攻击](<LLM/ModelSafety/papers/attack-gcg-suffix.md>) — 28 行 / 3,159 B
        * [PAIR：用攻击模型与目标模型对话式改进提示](<LLM/ModelSafety/papers/attack-pair-black-box.md>) — 40 行 / 4,073 B
        * [Circuit Breakers：从拒答输出改为干预有害生成路径](<LLM/ModelSafety/papers/defense-circuit-breakers.md>) — 23 行 / 3,004 B
        * [Constitutional Classifiers：从规则生成到上下文分类级联](<LLM/ModelSafety/papers/defense-constitutional-classifiers.md>) — 27 行 / 4,051 B
        * [Instruction Hierarchy：训练模型分辨谁有权下达指令](<LLM/ModelSafety/papers/defense-instruction-hierarchy.md>) — 21 行 / 3,039 B
        * [跨语言越狱评测：攻击和防御会不会随语言改变？](<LLM/ModelSafety/papers/eval-cross-language.md>) — 21 行 / 3,071 B
        * [StrongREJECT：评估模型是否提供了可用的有害帮助](<LLM/ModelSafety/papers/eval-strongreject.md>) — 23 行 / 3,189 B
        * [XSTest：把过度拒答作为一类独立测量](<LLM/ModelSafety/papers/eval-xstest.md>) — 24 行 / 3,058 B

  </details>

  <details>
  <summary><b>大模型辅助运筹建模与求解</b> · <code>LLM/OperationsResearch/report.md</code> · 102 行 · 2026-12-30</summary>


    * **条目**：[LLM/OperationsResearch/report.md](<LLM/OperationsResearch/report.md>)（102 行 / 13,192 B）
    * **专题目录**：`LLM/OperationsResearch`
    * **元数据**：type=`research` · domain=`LLM` · subject=`OperationsResearch` · date=`2026-12-30` · status=`current`
    * **子文档（9）**
        * [NL4Opt：从实体识别到优化逻辑表示](<LLM/OperationsResearch/papers/2022-nl4opt.md>) — 11 行 / 1,280 B
        * [EoH：让算法思想和代码一起进化](<LLM/OperationsResearch/papers/2401.02051-eoh.md>) — 17 行 / 1,794 B
        * [OptiMUS：把建模、编码和评估拆成可回修的工作流](<LLM/OperationsResearch/papers/2402.10172-optimus.md>) — 21 行 / 2,199 B
        * [MIPLIB-NL：把大规模 MIP 转成可对照的文本建模任务](<LLM/OperationsResearch/papers/2602.10450-miplib-nl.md>) — 17 行 / 2,001 B
        * [LLM4Branch：按完整求解成本优化分支策略](<LLM/OperationsResearch/papers/2605.10401-llm4branch.md>) — 17 行 / 1,934 B
        * [FunSearch：固定语言模型，演化被评价的程序](<LLM/OperationsResearch/papers/funsearch.md>) — 21 行 / 2,483 B
        * [LLM-LNS：让 LLM 选择大邻域搜索中的变量](<LLM/OperationsResearch/papers/llm-lns.md>) — 17 行 / 1,953 B
        * [sources/MANIFEST.md](<LLM/OperationsResearch/sources/MANIFEST.md>) — 18 行 / 2,132 B
        * [运筹建模与求解评测：正确性、反馈与基准边界](<LLM/OperationsResearch/topics/evaluation-protocols.md>) — 55 行 / 6,885 B

  </details>

  <details>
  <summary><b>检索增强生成（RAG）</b> · <code>LLM/RAG/report.md</code> · 176 行 · 2026-12-30</summary>


    * **条目**：[LLM/RAG/report.md](<LLM/RAG/report.md>)（176 行 / 24,918 B）
    * **专题目录**：`LLM/RAG`
    * **元数据**：type=`—` · domain=`LLM` · subject=`RAG` · date=`2026-12-30` · status=`—`
    * **子文档（1）**
        * [继续检索会纠正答案，还是引入新的错误？](<LLM/RAG/papers/2612.44877-evidence-fragility.md>) — 32 行 / 4,175 B

  </details>

  <details>
  <summary><b>实时多模态交互</b> · <code>LLM/RealtimeMultimodal/report.md</code> · 103 行 · 2026-12-29</summary>


    * **条目**：[LLM/RealtimeMultimodal/report.md](<LLM/RealtimeMultimodal/report.md>)（103 行 / 10,827 B）
    * **专题目录**：`LLM/RealtimeMultimodal`
    * **元数据**：type=`topic-research` · domain=`LLM` · subject=`RealtimeMultimodal` · date=`2026-12-29` · status=`current`
    * **子文档（8）**
        * [LLaDA3.0-Live：全双工语音交互中的块扩散自投机与异步委派](<LLM/RealtimeMultimodal/papers/2612.44721-llada-live.md>) — 58 行 / 5,772 B
        * [BayLing-Duplex：用交织通道和状态 token 学会何时听、何时说](<LLM/RealtimeMultimodal/papers/duplex-bayling.md>) — 32 行 / 4,607 B
        * [Moshi：用并行语音流取消预先分段的说话轮次](<LLM/RealtimeMultimodal/papers/duplex-moshi.md>) — 26 行 / 3,584 B
        * [TurnFSM：把语义端点检测和输入拒绝写成状态转移](<LLM/RealtimeMultimodal/papers/duplex-turnfsm.md>) — 31 行 / 3,832 B
        * [Coupled but Late：模型互相说话时，轮次时间会怎样演化？](<LLM/RealtimeMultimodal/papers/eval-coupled-but-late.md>) — 19 行 / 2,833 B
        * [Full-Duplex-Bench：把暂停、回馈、接管和打断拆开测](<LLM/RealtimeMultimodal/papers/eval-full-duplex-bench.md>) — 26 行 / 3,163 B
        * [InstructS2S-Eval：语音指令遵循、输出对齐与响应延迟](<LLM/RealtimeMultimodal/papers/eval-instructs2s-eval.md>) — 26 行 / 3,171 B
        * [TurnBench：把话轮边界预测与对话内容质量分开](<LLM/RealtimeMultimodal/papers/eval-turnbench.md>) — 21 行 / 3,153 B

  </details>

  <details>
  <summary><b>推理模型与测试时计算</b> · <code>LLM/ReasoningModels/report.md</code> · 170 行 · —</summary>


    * **条目**：[LLM/ReasoningModels/report.md](<LLM/ReasoningModels/report.md>)（170 行 / 23,014 B）
    * **专题目录**：`LLM/ReasoningModels`
    * **元数据**：type=`—` · domain=`LLM` · subject=`ReasoningModels` · date=`—` · status=`—`
    * **子文档（0）**
        * _该条目暂无子文档_

  </details>

  <details>
  <summary><b>LLM 后训练中的强化学习</b> · <code>LLM/ReinforcementLearning/report.md</code> · 144 行 · 2026-12-30</summary>


    * **条目**：[LLM/ReinforcementLearning/report.md](<LLM/ReinforcementLearning/report.md>)（144 行 / 27,637 B）
    * **专题目录**：`LLM/ReinforcementLearning`
    * **元数据**：type=`research` · domain=`LLM` · subject=`ReinforcementLearning` · date=`2026-12-30` · status=`current`
    * **子文档（10）**
        * [Let's Verify Step by Step：PRM800K 的过程标注与评估边界](<LLM/ReinforcementLearning/papers/2305.20050-prm800k.md>) — 23 行 / 3,412 B
        * [The Lessons of Developing Process Reward Models：过程标签是什么代理](<LLM/ReinforcementLearning/papers/2501.07301-process-reward-model-lessons.md>) — 26 行 / 3,807 B
        * [RLVR Implicitly Incentivizes Correct Reasoning：结论奖励何时能筛到好 CoT](<LLM/ReinforcementLearning/papers/2506.14245-rlvr-correct-reasoning.md>) — 22 行 / 3,100 B
        * [Where the Verifier Fails：RLVR 奖励信号的类别级审计](<LLM/ReinforcementLearning/papers/2609.01354-category-level-verifier-audit.md>) — 29 行 / 5,922 B
        * [Verifier Errors in RLVR：奖励黑客、反馈边界与选择性控制](<LLM/ReinforcementLearning/papers/2609.35677-verifier-errors-selective-control.md>) — 29 行 / 7,044 B
        * [LOOP：长时序交互中更新 token、turn 还是整条轨迹](<LLM/ReinforcementLearning/papers/loop.md>) — 28 行 / 4,539 B
        * [Online Preference Optimisation：偏好数据分布随策略移动](<LLM/ReinforcementLearning/papers/online-preference.md>) — 28 行 / 3,980 B
        * [PRIME：用终局标签在线学习 token 级隐式过程奖励](<LLM/ReinforcementLearning/papers/prime.md>) — 30 行 / 4,636 B
        * [sources/CANDIDATES.md](<LLM/ReinforcementLearning/sources/CANDIDATES.md>) — 26 行 / 4,756 B
        * [sources/MANIFEST.md](<LLM/ReinforcementLearning/sources/MANIFEST.md>) — 43 行 / 9,592 B

  </details>

  <details>
  <summary><b>合成数据与自训练</b> · <code>LLM/SyntheticData/report.md</code> · 111 行 · 2026-10-30</summary>


    * **条目**：[LLM/SyntheticData/report.md](<LLM/SyntheticData/report.md>)（111 行 / 12,163 B）
    * **专题目录**：`LLM/SyntheticData`
    * **元数据**：type=`topic-research` · domain=`LLM` · subject=`SyntheticData` · date=`2026-10-30` · status=`current`
    * **子文档（9）**
        * [KITE：迭代指令调优中的合成数据怎样避免技能极化？](<LLM/SyntheticData/papers/feedback-iterative-instruction.md>) — 29 行 / 3,775 B
        * [Demystifying Synthetic Data：预训练中的合成数据何时有益？](<LLM/SyntheticData/papers/feedback-pretraining-mixtures.md>) — 29 行 / 4,050 B
        * [The Curse of Recursion：递归训练何时会丢失分布尾部？](<LLM/SyntheticData/papers/feedback-recursive-model-collapse.md>) — 32 行 / 3,873 B
        * [Evol-Instruct：沿难度轴演化指令，再用过滤器阻止无效变异](<LLM/SyntheticData/papers/instruction-evol-instruct.md>) — 23 行 / 3,204 B
        * [Self-Instruct：让模型从少量种子任务逐步扩展指令池](<LLM/SyntheticData/papers/instruction-self-instruct.md>) — 23 行 / 3,111 B
        * [UltraFeedback：把多模型回答转成带理由的 AI 偏好反馈](<LLM/SyntheticData/papers/instruction-ultrafeedback.md>) — 23 行 / 3,280 B
        * [Orca：以分阶段教师轨迹教学生解释复杂答案](<LLM/SyntheticData/papers/reasoning-orca.md>) — 26 行 / 3,413 B
        * [ReST：把模型生成候选变成可重复利用的离线提升集](<LLM/SyntheticData/papers/reasoning-rest.md>) — 27 行 / 3,493 B
        * [STaR：正确答案过滤与答案提示下的 rationale bootstrapping](<LLM/SyntheticData/papers/reasoning-star.md>) — 32 行 / 3,827 B

  </details>

  <details>
  <summary><b>测试时学习与适应</b> · <code>LLM/TestTimeAdaptation/report.md</code> · 84 行 · 2026-10-30</summary>


    * **条目**：[LLM/TestTimeAdaptation/report.md](<LLM/TestTimeAdaptation/report.md>)（84 行 / 12,027 B）
    * **专题目录**：`LLM/TestTimeAdaptation`
    * **元数据**：type=`topic-research` · domain=`LLM` · subject=`TestTimeAdaptation` · date=`2026-10-30` · status=`current`
    * **子文档（4）**
        * [Test-Time Training on Nearest Neighbors：为单个测试样本建立局部适应](<LLM/TestTimeAdaptation/papers/2305.18466-test-time-training-nearest-neighbors.md>) — 29 行 / 3,274 B
        * [Test-Time Learning for Large Language Models：用无标签输入适应目标域](<LLM/TestTimeAdaptation/papers/2505.20633-test-time-learning-llms.md>) — 27 行 / 3,447 B
        * [Learning to Discover at Test Time：为一个问题持续训练出一个更好解](<LLM/TestTimeAdaptation/papers/2601.16175-learning-to-discover.md>) — 21 行 / 2,629 B
        * [In-Place Test-Time Training：把 MLP 投影变成快速可更新的上下文状态](<LLM/TestTimeAdaptation/papers/2604.06169-in-place-ttt.md>) — 25 行 / 3,245 B

  </details>

  <details>
  <summary><b>训练数据策展</b> · <code>LLM/TrainingData/report.md</code> · 95 行 · 2026-12-30</summary>


    * **条目**：[LLM/TrainingData/report.md](<LLM/TrainingData/report.md>)（95 行 / 14,821 B）
    * **专题目录**：`LLM/TrainingData`
    * **元数据**：type=`research` · domain=`LLM` · subject=`TrainingData` · date=`2026-12-30` · status=`current`
    * **子文档（6）**
        * [Deduplicating Training Data：去重对记忆与困惑度的影响](<LLM/TrainingData/papers/2107.06499-deduplicating-training-data.md>) — 24 行 / 2,755 B
        * [DataComp-LM：用固定训练预算比较数据策展](<LLM/TrainingData/papers/2406.11794-datacomp-lm.md>) — 27 行 / 3,389 B
        * [FineWeb：抽取、过滤与去重的条件效应](<LLM/TrainingData/papers/2406.17557-fineweb.md>) — 24 行 / 3,175 B
        * [sources/CANDIDATES.md](<LLM/TrainingData/sources/CANDIDATES.md>) — 15 行 / 1,873 B
        * [sources/MANIFEST.md](<LLM/TrainingData/sources/MANIFEST.md>) — 20 行 / 4,832 B
        * [预训练数据配比：从稳健重加权到代理回归](<LLM/TrainingData/topics/data-mixture.md>) — 54 行 / 9,753 B

  </details>

  <details>
  <summary><b>视觉语言模型（VLM）</b> · <code>LLM/VLM/report.md</code> · 131 行 · —</summary>


    * **条目**：[LLM/VLM/report.md](<LLM/VLM/report.md>)（131 行 / 17,907 B）
    * **专题目录**：`LLM/VLM`
    * **元数据**：type=`—` · domain=`LLM` · subject=`VLM` · date=`—` · status=`—`
    * **子文档（3）**
        * [Video-MME：长视频评测测到的是什么](<LLM/VLM/papers/2405.21075-videomme.md>) — 35 行 / 7,567 B
        * [VLM 评测的输入预算与 grounding：模型究竟看到了什么？](<LLM/VLM/topics/evaluation-input-budget.md>) — 46 行 / 6,622 B
        * [VLMEvalKit 如何把 Video-MME 的回答变成分数](<LLM/VLM/topics/vlmevalkit-video-mme-path.md>) — 51 行 / 10,053 B

  </details>

</details>

### Agents（4 条目 / 37 文档）

<details>
<summary><b>Agents Agents（4 条目 / 32 子文档）</b></summary>

  <details>
  <summary><b>工具 Agent 安全</b> · <code>Agents/AgentSecurity/report.md</code> · 67 行 · 2026-10-24</summary>


    * **条目**：[Agents/AgentSecurity/report.md](<Agents/AgentSecurity/report.md>)（67 行 / 11,354 B）
    * **专题目录**：`Agents/AgentSecurity`
    * **元数据**：type=`research` · domain=`Agents` · subject=`AgentSecurity` · date=`2026-10-24` · status=`current`
    * **子文档（4）**
        * [AgentDojo：把间接提示注入放进有状态工具环境评测](<Agents/AgentSecurity/papers/2406.13352-agentdojo.md>) — 61 行 / 11,393 B
        * [CaMeL：把提示注入防御做成执行边界](<Agents/AgentSecurity/papers/2503.18813-camel.md>) — 53 行 / 10,560 B
        * [ARGUS：审计动作背后的因果证据](<Agents/AgentSecurity/papers/2605.03378-argus.md>) — 37 行 / 8,214 B
        * [sources/MANIFEST.md](<Agents/AgentSecurity/sources/MANIFEST.md>) — 8 行 / 1,119 B

  </details>

  <details>
  <summary><b>智能体系统</b> · <code>Agents/AgentSystems/report.md</code> · 343 行 · 2026-12-30</summary>


    * **条目**：[Agents/AgentSystems/report.md](<Agents/AgentSystems/report.md>)（343 行 / 44,134 B）
    * **专题目录**：`Agents/AgentSystems`
    * **元数据**：type=`—` · domain=`Agents` · subject=`AgentSystems` · date=`2026-12-30` · status=`—`
    * **子文档（17）**
        * [ToolScope：工具太多时，Agent 先要整理候选集](<Agents/AgentSystems/papers/2026-acl-long-1573-toolscope.md>) — 19 行 / 2,073 B
        * [Fission-GRPO：把在线工具错误变成恢复训练信号](<Agents/AgentSystems/papers/2026-acl-long-1880-fission-grpo.md>) — 19 行 / 2,332 B
        * [Mem2ActBench：从记得信息到用记忆完成动作](<Agents/AgentSystems/papers/2026-acl-long-370-mem2actbench.md>) — 21 行 / 2,530 B
        * [AgeMem：让策略本身管理长短期记忆](<Agents/AgentSystems/papers/2026-acl-long-981-agemem.md>) — 28 行 / 3,553 B
        * [AgentRx：把“Agent 失败了”拆成可定位的关键步骤](<Agents/AgentSystems/papers/2602.02475-agentrx.md>) — 19 行 / 2,009 B
        * [Argus：让长程研究运行跨任务保留经过审查的状态](<Agents/AgentSystems/papers/2608.05144-argus.md>) — 31 行 / 4,346 B
        * [TEPA：让长期记忆能够撤销过时证据](<Agents/AgentSystems/papers/2608.07429-tepa.md>) — 54 行 / 8,095 B
        * [AgentRewind：在受控工作区里回到错误发生前](<Agents/AgentSystems/papers/2608.14380-agentrewind.md>) — 23 行 / 2,791 B
        * [CivBench：把“主动看状态”与“兑现计划”变成可观察行为](<Agents/AgentSystems/papers/2609.02459-civbench.md>) — 28 行 / 3,450 B
        * [JAM：把长期记忆检索变成一次运行时研究](<Agents/AgentSystems/papers/2609.34385-jam.md>) — 28 行 / 3,638 B
        * [Multi-CaMeL：多 Agent 之间，数据不能因转发而变成指令](<Agents/AgentSystems/papers/2610.05640-multicamel.md>) — 35 行 / 7,660 B
        * [Agent 评测的 oracle 也需要被测试](<Agents/AgentSystems/papers/2610.16067-oracle-integrity.md>) — 41 行 / 7,459 B
        * [TriggerDSL 如何在智能体暂停后保留正确的恢复时机](<Agents/AgentSystems/papers/2612.45175-triggerdsl.md>) — 50 行 / 5,119 B
        * [sources/MANIFEST.md](<Agents/AgentSystems/sources/MANIFEST.md>) — 16 行 / 2,047 B
        * [长程 Agent 的执行恢复：诊断、回滚与学习修正](<Agents/AgentSystems/topics/long-horizon-execution-recovery.md>) — 17 行 / 2,935 B
        * [长程 Agent 可靠性：从看见状态到保留经过验证的进展](<Agents/AgentSystems/topics/long-horizon-reliability.md>) — 53 行 / 7,454 B
        * [智能体长期记忆：授权状态、派生记录与删除后的信息残留](<Agents/AgentSystems/topics/memory-consent-and-deletion.md>) — 44 行 / 3,870 B

  </details>

  <details>
  <summary><b>电脑使用 Agent</b> · <code>Agents/ComputerUse/report.md</code> · 100 行 · 2026-10-26</summary>


    * **条目**：[Agents/ComputerUse/report.md](<Agents/ComputerUse/report.md>)（100 行 / 17,080 B）
    * **专题目录**：`Agents/ComputerUse`
    * **元数据**：type=`research` · domain=`Agents` · subject=`ComputerUse` · date=`2026-10-26` · status=`current`
    * **子文档（2）**
        * [WeaveBench：测量 Agent 在 GUI 与 CLI/code 之间编织长任务的能力](<Agents/ComputerUse/papers/2606.09426-weavebench.md>) — 60 行 / 11,573 B
        * [OSWorld 2.0：把电脑使用评测从单步操作推向完整工作流](<Agents/ComputerUse/papers/2606.29537-osworld2.md>) — 61 行 / 12,141 B

  </details>

  <details>
  <summary><b>软件工程 Agent</b> · <code>Agents/SoftwareEngineeringAgents/report.md</code> · 108 行 · 2026-11-07</summary>


    * **条目**：[Agents/SoftwareEngineeringAgents/report.md](<Agents/SoftwareEngineeringAgents/report.md>)（108 行 / 12,585 B）
    * **专题目录**：`Agents/SoftwareEngineeringAgents`
    * **元数据**：type=`topic-research` · domain=`Agents` · subject=`SoftwareEngineeringAgents` · date=`2026-11-07` · status=`current`
    * **子文档（9）**
        * [SWE-bench：把 GitHub issue 变成 patch 与测试通过任务](<Agents/SoftwareEngineeringAgents/papers/eval-swe-bench.md>) — 38 行 / 5,707 B
        * [SWE-Proof：测试全通过，离实现真正正确还有多远？](<Agents/SoftwareEngineeringAgents/papers/eval-swe-proof.md>) — 39 行 / 4,869 B
        * [Terminal-Bench 2.0：命令行任务的最终状态怎样验收？](<Agents/SoftwareEngineeringAgents/papers/eval-terminal-bench.md>) — 36 行 / 4,711 B
        * [Agentless：用分阶段生成与验证替代自由行动循环](<Agents/SoftwareEngineeringAgents/papers/loop-agentless.md>) — 33 行 / 3,580 B
        * [OpenHands：把代码 Agent、事件状态与沙箱运行时拆成平台接口](<Agents/SoftwareEngineeringAgents/papers/loop-openhands.md>) — 27 行 / 3,279 B
        * [SWE-agent：把代码 Agent 的工作台设计成接口](<Agents/SoftwareEngineeringAgents/papers/loop-swe-agent.md>) — 36 行 / 3,820 B
        * [SWE-Gym：把可执行仓库环境变成 Agent 的训练反馈](<Agents/SoftwareEngineeringAgents/papers/train-swe-gym.md>) — 32 行 / 4,453 B
        * [SWE-RL：从软件演化记录学习修复策略，奖励却不执行代码](<Agents/SoftwareEngineeringAgents/papers/train-swe-rl.md>) — 27 行 / 4,037 B
        * [SWE-smith：先造可执行的仓库任务，再扩展训练轨迹](<Agents/SoftwareEngineeringAgents/papers/train-swe-smith.md>) — 39 行 / 4,635 B

  </details>

</details>

### AIGC（9 条目 / 24 文档）

<details>
<summary><b>内容生成 AIGC（9 条目 / 14 子文档）</b></summary>

  <details>
  <summary><b>3D 生成</b> · <code>AIGC/3DGen/report.md</code> · 389 行 · —</summary>


    * **条目**：[AIGC/3DGen/report.md](<AIGC/3DGen/report.md>)（389 行 / 36,145 B）
    * **专题目录**：`AIGC/3DGen`
    * **元数据**：type=`—` · domain=`AIGC` · subject=`3DGen` · date=`—` · status=`—`
    * **子文档（0）**
        * _该条目暂无子文档_

  </details>

  <details>
  <summary><b>音频与音乐生成</b> · <code>AIGC/AudioGen/report.md</code> · 243 行 · —</summary>


    * **条目**：[AIGC/AudioGen/report.md](<AIGC/AudioGen/report.md>)（243 行 / 41,081 B）
    * **专题目录**：`AIGC/AudioGen`
    * **元数据**：type=`—` · domain=`AIGC` · subject=`AudioGen` · date=`—` · status=`—`
    * **子文档（0）**
        * _该条目暂无子文档_

  </details>

  <details>
  <summary><b>数字人与 Avatar</b> · <code>AIGC/AvatarGen/report.md</code> · 186 行 · —</summary>


    * **条目**：[AIGC/AvatarGen/report.md](<AIGC/AvatarGen/report.md>)（186 行 / 25,558 B）
    * **专题目录**：`AIGC/AvatarGen`
    * **元数据**：type=`—` · domain=`AIGC` · subject=`AvatarGen` · date=`—` · status=`—`
    * **子文档（0）**
        * _该条目暂无子文档_

  </details>

  <details>
  <summary><b>可控生成</b> · <code>AIGC/ControllableGen/report.md</code> · 624 行 · —</summary>


    * **条目**：[AIGC/ControllableGen/report.md](<AIGC/ControllableGen/report.md>)（624 行 / 46,821 B）
    * **专题目录**：`AIGC/ControllableGen`
    * **元数据**：type=`—` · domain=`AIGC` · subject=`ControllableGen` · date=`—` · status=`—`
    * **子文档（0）**
        * _该条目暂无子文档_

  </details>

  <details>
  <summary><b>扩散 Transformer（DiT）</b> · <code>AIGC/DiT/report.md</code> · 605 行 · —</summary>


    * **条目**：[AIGC/DiT/report.md](<AIGC/DiT/report.md>)（605 行 / 41,863 B）
    * **专题目录**：`AIGC/DiT`
    * **元数据**：type=`—` · domain=`AIGC` · subject=`DiT` · date=`—` · status=`—`
    * **子文档（0）**
        * _该条目暂无子文档_

  </details>

  <details>
  <summary><b>扩散模型</b> · <code>AIGC/DiffusionModels/report.md</code> · 867 行 · 2026-12-29</summary>


    * **条目**：[AIGC/DiffusionModels/report.md](<AIGC/DiffusionModels/report.md>)（867 行 / 40,182 B）
    * **专题目录**：`AIGC/DiffusionModels`
    * **元数据**：type=`—` · domain=`AIGC` · subject=`DiffusionModels` · date=`2026-12-29` · status=`—`
    * **子文档（0）**
        * _该条目暂无子文档_

  </details>

  <details>
  <summary><b>图像编辑与修复</b> · <code>AIGC/ImageEditing/report.md</code> · 492 行 · —</summary>


    * **条目**：[AIGC/ImageEditing/report.md](<AIGC/ImageEditing/report.md>)（492 行 / 40,224 B）
    * **专题目录**：`AIGC/ImageEditing`
    * **元数据**：type=`—` · domain=`AIGC` · subject=`ImageEditing` · date=`—` · status=`—`
    * **子文档（0）**
        * _该条目暂无子文档_

  </details>

  <details>
  <summary><b>图像生成</b> · <code>AIGC/ImageGeneration/report.md</code> · 309 行 · 2026-11-07</summary>


    * **条目**：[AIGC/ImageGeneration/report.md](<AIGC/ImageGeneration/report.md>)（309 行 / 40,153 B）
    * **专题目录**：`AIGC/ImageGeneration`
    * **元数据**：type=`—` · domain=`AIGC` · subject=`ImageGeneration` · date=`2026-11-07` · status=`current`
    * **子文档（11）**
        * [TextDiffuser：先布局，再让扩散模型画字](<AIGC/ImageGeneration/papers/2305.10855-textdiffuser.md>) — 37 行 / 3,344 B
        * [T2I-CompBench++：让组合性失败可分项观察](<AIGC/ImageGeneration/papers/2307.06350-t2i-compbench-plus.md>) — 31 行 / 4,408 B
        * [GenEval：把文生图对齐拆成可检查的对象条件](<AIGC/ImageGeneration/papers/2310.11513-geneval.md>) — 31 行 / 4,427 B
        * [FonTS：把词级字形与参考风格变成两个控制接口](<AIGC/ImageGeneration/papers/2412.00136-fonts.md>) — 34 行 / 3,317 B
        * [GenEval 2：基准与判分器都可能随模型进步而漂移](<AIGC/ImageGeneration/papers/2512.16853-geneval2.md>) — 30 行 / 2,725 B
        * [SANEval：让开放词汇组合性评测能指出错在哪里](<AIGC/ImageGeneration/papers/2602.00249-saneval.md>) — 31 行 / 2,677 B
        * [DisCo：主体身份由参考图决定，文本只描述要改的部分](<AIGC/ImageGeneration/papers/2604.00849-disco-subject-generation.md>) — 33 行 / 3,031 B
        * [DynT2I-Eval：动态提示流怎样减少固定题集适应](<AIGC/ImageGeneration/papers/2605.06170-dynt2i-eval.md>) — 35 行 / 2,751 B
        * [AtelierEval：把“会写提示”与“会画图”分开评估](<AIGC/ImageGeneration/papers/2605.22645-atelier-eval.md>) — 35 行 / 3,202 B
        * [VIF-Bench：多参考图、视觉指令和条件冲突要一起评测](<AIGC/ImageGeneration/papers/2609.37709-vif-bench.md>) — 32 行 / 2,995 B
        * [组合性提示与图像生成评测：从单个对象到开放条件](<AIGC/ImageGeneration/topics/compositionality-and-evaluation.md>) — 53 行 / 5,470 B

  </details>

  <details>
  <summary><b>视频生成</b> · <code>AIGC/VideoGen/report.md</code> · 242 行 · 2026-12-30</summary>


    * **条目**：[AIGC/VideoGen/report.md](<AIGC/VideoGen/report.md>)（242 行 / 34,589 B）
    * **专题目录**：`AIGC/VideoGen`
    * **元数据**：type=`—` · domain=`AIGC` · subject=`VideoGen` · date=`2026-12-30` · status=`—`
    * **子文档（3）**
        * [Context Forcing：让长上下文监督跟上自回归学生](<AIGC/VideoGen/papers/2602.06028-context-forcing.md>) — 31 行 / 4,486 B
        * [Stream4D：一致性奖励如何避免把真实运动冻住](<AIGC/VideoGen/papers/2608.19556-stream4d.md>) — 29 行 / 4,016 B
        * [代码引导的视频生成如何保留事件顺序与画面细节](<AIGC/VideoGen/topics/code-guided-video.md>) — 47 行 / 5,833 B

  </details>

</details>

### WorldModel（3 条目 / 49 文档）

<details>
<summary><b>世界模型 WorldModel（3 条目 / 45 子文档）</b></summary>

  <details>
  <summary><b>具身预测规划</b> · <code>WorldModel/EmbodiedPlanning/report.md</code> · 85 行 · 2026-12-30</summary>


    * **条目**：[WorldModel/EmbodiedPlanning/report.md](<WorldModel/EmbodiedPlanning/report.md>)（85 行 / 9,987 B）
    * **专题目录**：`WorldModel/EmbodiedPlanning`
    * **元数据**：type=`—` · domain=`WorldModel` · subject=`EmbodiedPlanning` · date=`2026-12-30` · status=`—`
    * **子文档（4）**
        * [τ₀-WM：先检查动作候选，再用预测未来修订策略](<WorldModel/EmbodiedPlanning/papers/2606.01027-tau0-wm.md>) — 56 行 / 6,965 B
        * [World-Coherent Decoding：让执行后的真实误差指导下一次候选筛选](<WorldModel/EmbodiedPlanning/papers/2609.02159-wcd.md>) — 58 行 / 7,237 B
        * [多机器人协作中的共享预测与局部动作生成](<WorldModel/EmbodiedPlanning/papers/2612.45387-shared-prediction.md>) — 39 行 / 4,032 B
        * [机器人闭环控制：局部规划、动作分段与异步干预](<WorldModel/EmbodiedPlanning/topics/when-to-replan.md>) — 54 行 / 5,684 B

  </details>

  <details>
  <summary><b>机器人视觉语言动作模型（VLA）</b> · <code>WorldModel/EmbodiedVLA/report.md</code> · 587 行 · 2026-12-29</summary>


    * **条目**：[WorldModel/EmbodiedVLA/report.md](<WorldModel/EmbodiedVLA/report.md>)（587 行 / 69,267 B）
    * **专题目录**：`WorldModel/EmbodiedVLA`
    * **元数据**：type=`—` · domain=`WorldModel` · subject=`EmbodiedVLA` · date=`2026-12-29` · status=`—`
    * **子文档（23）**
        * [Diffusion Policy：Visuomotor Policy Learning via Action Diffusion（正式分册）](<WorldModel/EmbodiedVLA/papers/2303.04137-diffusion-policy.md>) — 246 行 / 38,592 B
        * [RT-2：Vision-Language-Action Models Transfer Web Knowledge to Robotic Control（正式分册）](<WorldModel/EmbodiedVLA/papers/2307.15818-rt2.md>) — 222 行 / 29,179 B
        * [Open X-Embodiment: Robotic Learning Datasets and RT-X Models（Open X-Embodiment Collaboration, 2023–2025）](<WorldModel/EmbodiedVLA/papers/2310.08864-open-x-embodiment.md>) — 243 行 / 26,574 B
        * [DROID：A Large-Scale In-The-Wild Robot Manipulation Dataset（Khazatsky / Pertsch / Nair et al., 2024–2025）](<WorldModel/EmbodiedVLA/papers/2403.12945-droid.md>) — 229 行 / 22,951 B
        * [2405.05941 SIMPLER — Evaluating Real-World Robot Manipulation Policies in Simulation](<WorldModel/EmbodiedVLA/papers/2405.05941-simpler.md>) — 289 行 / 37,844 B
        * [OpenVLA: An Open-Source Vision-Language-Action Model（Kim, Pertsch, Karamcheti et al., 2024）](<WorldModel/EmbodiedVLA/papers/2406.09246-openvla.md>) — 252 行 / 28,969 B
        * [2410.24164 π0 — A Vision-Language-Action Flow Model for General Robot Control](<WorldModel/EmbodiedVLA/papers/2410.24164-pi0.md>) — 234 行 / 24,313 B
        * [2501.09747 FAST — Efficient Action Tokenization for Vision-Language-Action Models](<WorldModel/EmbodiedVLA/papers/2501.09747-fast.md>) — 246 行 / 23,964 B
        * [π*0.6 / RECAP：从真实部署经验中学习的 VLA](<WorldModel/EmbodiedVLA/papers/2511.14759-pi-star-0.6-recap.md>) — 68 行 / 8,820 B
        * [LingBot-VA：让视频世界模型进入动作生成闭环](<WorldModel/EmbodiedVLA/papers/2601.21998-lingbot-va.md>) — 68 行 / 7,620 B
        * [World-VLA-Loop：用近成功样本与内生奖励闭合世界模型—VLA 训练环](<WorldModel/EmbodiedVLA/papers/2602.06508-world-vla-loop.md>) — 74 行 / 10,169 B
        * [VLAW：让真实策略轨迹校准世界模型，再用想象数据改进 VLA](<WorldModel/EmbodiedVLA/papers/2602.12063-vlaw.md>) — 69 行 / 9,444 B
        * [WoVR：把世界模型变成可控的 VLA 强化学习模拟器](<WorldModel/EmbodiedVLA/papers/2602.13977-wovr.md>) — 75 行 / 14,446 B
        * [VLCP：在单个 episode 内重写失败的控制代码](<WorldModel/EmbodiedVLA/papers/2608.16978-vlcp.md>) — 69 行 / 7,029 B
        * [SimVLA：用合成监督训练移动操作 VLA，并迁移到真机](<WorldModel/EmbodiedVLA/papers/2610.11248-simvla.md>) — 82 行 / 13,582 B
        * [Grounded-Dreamer：用物理校验把视频世界模型变成机器人训练数据](<WorldModel/EmbodiedVLA/papers/2610.13164-grounded-dreamer.md>) — 45 行 / 5,945 B
        * [sources/CANDIDATES.md](<WorldModel/EmbodiedVLA/sources/CANDIDATES.md>) — 182 行 / 22,830 B
        * [sources/MANIFEST.md](<WorldModel/EmbodiedVLA/sources/MANIFEST.md>) — 108 行 / 19,934 B
        * [横切专题：动作表征三路线（token / flow matching / diffusion head）](<WorldModel/EmbodiedVLA/topics/action-representation.md>) — 175 行 / 14,305 B
        * [横切专题：机器人闭环控制与 VLA](<WorldModel/EmbodiedVLA/topics/closed-loop-control.md>) — 110 行 / 16,751 B
        * [横切专题：失效边界与部署条件](<WorldModel/EmbodiedVLA/topics/deployment-boundaries.md>) — 154 行 / 12,115 B
        * [横切专题：评测与数据集（真机 vs 仿真、协议、规模与许可）](<WorldModel/EmbodiedVLA/topics/evaluation-and-datasets.md>) — 166 行 / 15,913 B
        * [世界模型怎样把预测变成 VLA 的真实改进？](<WorldModel/EmbodiedVLA/topics/world-model-to-vla-transfer.md>) — 50 行 / 10,098 B

  </details>

  <details>
  <summary><b>世界模型</b> · <code>WorldModel/WorldModels/report.md</code> · 544 行 · 2026-12-29</summary>


    * **条目**：[WorldModel/WorldModels/report.md](<WorldModel/WorldModels/report.md>)（544 行 / 60,491 B）
    * **专题目录**：`WorldModel/WorldModels`
    * **元数据**：type=`topic-research` · domain=`WorldModel` · subject=`WorldModels` · date=`2026-12-29` · status=`needs-review`
    * **子文档（18）**
        * [World Models（Ha & Schmidhuber, 2018）](<WorldModel/WorldModels/papers/1803.10122-world-models.md>) — 206 行 / 15,578 B
        * [PlaNet: Learning Latent Dynamics for Planning from Pixels（Hafner et al., 2019）](<WorldModel/WorldModels/papers/1811.04551-planet.md>) — 204 行 / 13,762 B
        * [MuZero：学得隐动力学如何支撑搜索规划](<WorldModel/WorldModels/papers/1911.08265-muzero.md>) — 100 行 / 7,780 B
        * [Dreamer: Dream to Control, Learning Behaviors by Latent Imagination（Hafner et al., 2019）](<WorldModel/WorldModels/papers/1912.01603-dreamer.md>) — 208 行 / 12,686 B
        * [DreamerV3: Mastering Diverse Domains through World Models（Hafner et al., 2023）](<WorldModel/WorldModels/papers/2301.04104-dreamerv3.md>) — 214 行 / 13,148 B
        * [UniSim: Learning Interactive Real-World Simulators（Yang et al., 2023）](<WorldModel/WorldModels/papers/2310.06114-unisim.md>) — 206 行 / 13,348 B
        * [V-JEPA: Revisiting Feature Prediction for Learning Visual Representations from Video（Bardes et al., 2024）](<WorldModel/WorldModels/papers/2404.08471-vjepa.md>) — 206 行 / 11,471 B
        * [GameNGen: Diffusion Models Are Real-Time Game Engines（Valevski et al., 2024）](<WorldModel/WorldModels/papers/2408.14837-gamengen.md>) — 204 行 / 11,946 B
        * [Physics-IQ: Do generative video models understand physical principles?（2025）](<WorldModel/WorldModels/papers/2501.09038-physics-iq.md>) — 206 行 / 12,991 B
        * [VBench-2.0: Advancing Video Generation Benchmark Suite for Intrinsic Faithfulness（2025）](<WorldModel/WorldModels/papers/2503.21755-vbench-2.md>) — 206 行 / 11,671 B
        * [World-in-Context：把视角、动作与相机路径放进同一个交互上下文](<WorldModel/WorldModels/papers/2610.33169-world-in-context.md>) — 49 行 / 6,018 B
        * [sources/CANDIDATES.md](<WorldModel/WorldModels/sources/CANDIDATES.md>) — 63 行 / 6,676 B
        * [sources/MANIFEST.md](<WorldModel/WorldModels/sources/MANIFEST.md>) — 30 行 / 4,329 B
        * [sources/genie4-official-release.md](<WorldModel/WorldModels/sources/genie4-official-release.md>) — 30 行 / 4,232 B
        * [横切专题：环境动力学与动作条件化](<WorldModel/WorldModels/topics/dynamics-and-action-conditioning.md>) — 175 行 / 14,079 B
        * [横切专题：不可比性清单（评测碎片化）](<WorldModel/WorldModels/topics/incomparability-checklist.md>) — 174 行 / 13,264 B
        * [交互式视频世界模型：控制接口、状态记忆与可用证据](<WorldModel/WorldModels/topics/interactive-world-models.md>) — 99 行 / 10,808 B
        * [横切专题：世界模型作训练 / 评测环境](<WorldModel/WorldModels/topics/world-model-as-env.md>) — 153 行 / 13,254 B

  </details>

</details>

### AI4Science（10 条目 / 53 文档）

<details>
<summary><b>科学研究 AI4Science（10 条目 / 42 子文档）</b></summary>

  <details>
  <summary><b>抗生素发现</b> · <code>AI4Science/AntibioticDiscovery/report.md</code> · 58 行 · 2026-10-23</summary>


    * **条目**：[AI4Science/AntibioticDiscovery/report.md](<AI4Science/AntibioticDiscovery/report.md>)（58 行 / 13,056 B）
    * **专题目录**：`AI4Science/AntibioticDiscovery`
    * **元数据**：type=`research` · domain=`AI4Science` · subject=`AntibioticDiscovery` · date=`2026-10-23` · status=`completed`
    * **子文档（6）**
        * [精读：SyntheMol 如何把合成路线写进小分子生成](<AI4Science/AntibioticDiscovery/papers/2024-synthemol-mcts.md>) — 38 行 / 6,361 B
        * [精读：两条生成路线怎样走到 NG1 与 DN1](<AI4Science/AntibioticDiscovery/papers/2025-cell-de-novo.md>) — 47 行 / 7,076 B
        * [精读：SyntheMol-RL 的学习式合成空间搜索与实测分母](<AI4Science/AntibioticDiscovery/papers/2026-synthemol-rl.md>) — 49 行 / 7,988 B
        * [精读：Abaucin 从 AI 筛选命中到结构和转运机制](<AI4Science/AntibioticDiscovery/papers/abaucin-screen-to-mechanism.md>) — 63 行 / 9,379 B
        * [sources/CANDIDATES.md](<AI4Science/AntibioticDiscovery/sources/CANDIDATES.md>) — 24 行 / 3,417 B
        * [sources/MANIFEST.md](<AI4Science/AntibioticDiscovery/sources/MANIFEST.md>) — 19 行 / 6,989 B

  </details>

  <details>
  <summary><b>天文图像异常发现</b> · <code>AI4Science/Astronomy/report.md</code> · 67 行 · 2026-12-29</summary>


    * **条目**：[AI4Science/Astronomy/report.md](<AI4Science/Astronomy/report.md>)（67 行 / 12,112 B）
    * **专题目录**：`AI4Science/Astronomy`
    * **元数据**：type=`research` · domain=`AI4Science` · subject=`Astronomy` · date=`2026-12-29` · status=`completed`
    * **子文档（3）**
        * [Astronomaly at scale: searching for anomalies amongst 4 million galaxies](<AI4Science/Astronomy/papers/2309.08660.md>) — 80 行 / 7,731 B
        * [sources/CANDIDATES.md](<AI4Science/Astronomy/sources/CANDIDATES.md>) — 24 行 / 2,555 B
        * [sources/MANIFEST.md](<AI4Science/Astronomy/sources/MANIFEST.md>) — 17 行 / 3,766 B

  </details>

  <details>
  <summary><b>自主实验室</b> · <code>AI4Science/AutonomousLabs/report.md</code> · 129 行 · 2026-10-23</summary>


    * **条目**：[AI4Science/AutonomousLabs/report.md](<AI4Science/AutonomousLabs/report.md>)（129 行 / 22,331 B）
    * **专题目录**：`AI4Science/AutonomousLabs`
    * **元数据**：type=`research` · domain=`AI4Science` · subject=`AutonomousLabs` · date=`2026-10-23` · status=`completed`
    * **子文档（2）**
        * [sources/CANDIDATES.md](<AI4Science/AutonomousLabs/sources/CANDIDATES.md>) — 21 行 / 2,110 B
        * [sources/MANIFEST.md](<AI4Science/AutonomousLabs/sources/MANIFEST.md>) — 30 行 / 9,932 B

  </details>

  <details>
  <summary><b>化学反应条件优化</b> · <code>AI4Science/Chemistry/report.md</code> · 89 行 · 2026-10-23</summary>


    * **条目**：[AI4Science/Chemistry/report.md](<AI4Science/Chemistry/report.md>)（89 行 / 16,526 B）
    * **专题目录**：`AI4Science/Chemistry`
    * **元数据**：type=`research` · domain=`AI4Science` · subject=`Chemistry` · date=`2026-10-23` · status=`completed`
    * **子文档（2）**
        * [sources/CANDIDATES.md](<AI4Science/Chemistry/sources/CANDIDATES.md>) — 30 行 / 4,195 B
        * [sources/MANIFEST.md](<AI4Science/Chemistry/sources/MANIFEST.md>) — 19 行 / 7,769 B

  </details>

  <details>
  <summary><b>生成式材料设计</b> · <code>AI4Science/MaterialsDiscovery/report.md</code> · 98 行 · 2026-12-30</summary>


    * **条目**：[AI4Science/MaterialsDiscovery/report.md](<AI4Science/MaterialsDiscovery/report.md>)（98 行 / 13,034 B）
    * **专题目录**：`AI4Science/MaterialsDiscovery`
    * **元数据**：type=`research` · domain=`AI4Science` · subject=`MaterialsDiscovery` · date=`2026-12-30` · status=`completed`
    * **子文档（4）**
        * [精读：MatterGen——A generative model for inorganic materials design](<AI4Science/MaterialsDiscovery/papers/2312.03687-mattergen.md>) — 72 行 / 11,778 B
        * [精读：MnFeCo₄Si₂——GNoME 候选的实验跟进](<AI4Science/MaterialsDiscovery/papers/2603.22748-gnome-experiment.md>) — 45 行 / 4,637 B
        * [sources/CANDIDATES.md](<AI4Science/MaterialsDiscovery/sources/CANDIDATES.md>) — 17 行 / 2,844 B
        * [sources/MANIFEST.md](<AI4Science/MaterialsDiscovery/sources/MANIFEST.md>) — 20 行 / 7,215 B

  </details>

  <details>
  <summary><b>数学与算法发现</b> · <code>AI4Science/MathematicalDiscovery/report.md</code> · 78 行 · 2026-10-23</summary>


    * **条目**：[AI4Science/MathematicalDiscovery/report.md](<AI4Science/MathematicalDiscovery/report.md>)（78 行 / 13,747 B）
    * **专题目录**：`AI4Science/MathematicalDiscovery`
    * **元数据**：type=`research` · domain=`AI4Science` · subject=`MathematicalDiscovery` · date=`2026-10-23` · status=`completed`
    * **子文档（6）**
        * [精读：AI Feynman——物理归纳偏置如何缩小符号回归](<AI4Science/MathematicalDiscovery/papers/ai-feynman.md>) — 73 行 / 8,398 B
        * [精读：AlphaProof——在 Lean 中搜索形式证明](<AI4Science/MathematicalDiscovery/papers/alphaproof.md>) — 61 行 / 8,795 B
        * [精读：独立实现 FunSearch——复现、基准污染与跨尺寸测试](<AI4Science/MathematicalDiscovery/papers/funsearch-reproducibility.md>) — 65 行 / 7,952 B
        * [精读：FunSearch——LLM 引导的组合构造与算法搜索](<AI4Science/MathematicalDiscovery/papers/funsearch.md>) — 65 行 / 9,206 B
        * [sources/CANDIDATES.md](<AI4Science/MathematicalDiscovery/sources/CANDIDATES.md>) — 18 行 / 2,521 B
        * [sources/MANIFEST.md](<AI4Science/MathematicalDiscovery/sources/MANIFEST.md>) — 21 行 / 7,959 B

  </details>

  <details>
  <summary><b>神经活动表征与解码</b> · <code>AI4Science/Neuroscience/report.md</code> · 113 行 · 2026-10-23</summary>


    * **条目**：[AI4Science/Neuroscience/report.md](<AI4Science/Neuroscience/report.md>)（113 行 / 18,472 B）
    * **专题目录**：`AI4Science/Neuroscience`
    * **元数据**：type=`research` · domain=`AI4Science` · subject=`Neuroscience` · date=`2026-10-23` · status=`completed`
    * **子文档（2）**
        * [sources/CANDIDATES.md](<AI4Science/Neuroscience/sources/CANDIDATES.md>) — 30 行 / 4,170 B
        * [sources/MANIFEST.md](<AI4Science/Neuroscience/sources/MANIFEST.md>) — 17 行 / 6,089 B

  </details>

  <details>
  <summary><b>蛋白质与肽结合体设计</b> · <code>AI4Science/ProteinDesign/report.md</code> · 109 行 · 2026-10-23</summary>


    * **条目**：[AI4Science/ProteinDesign/report.md](<AI4Science/ProteinDesign/report.md>)（109 行 / 15,752 B）
    * **专题目录**：`AI4Science/ProteinDesign`
    * **元数据**：type=`research` · domain=`AI4Science` · subject=`ProteinDesign` · date=`2026-10-23` · status=`completed`
    * **子文档（6）**
        * [Validation and analysis of 12,000 AI-driven CAR-T designs in the Bits to Binders competition](<AI4Science/ProteinDesign/papers/2026-bits-to-binders.md>) — 21 行 / 3,644 B
        * [An All-Atom Generative Model for Designing Protein Complexes（APM）](<AI4Science/ProteinDesign/papers/2504.13075-apm.md>) — 59 行 / 5,212 B
        * [PepEDiff: Zero-Shot Peptide Binder Design via Protein Embedding Diffusion](<AI4Science/ProteinDesign/papers/2601.13327-pepediff.md>) — 53 行 / 4,657 B
        * [Natural-Language-Guided Generator-Agnostic Shortlisting for Protein Binder Design](<AI4Science/ProteinDesign/papers/2608.20755-shortlisting.md>) — 54 行 / 5,698 B
        * [sources/CANDIDATES.md](<AI4Science/ProteinDesign/sources/CANDIDATES.md>) — 15 行 / 2,209 B
        * [sources/MANIFEST.md](<AI4Science/ProteinDesign/sources/MANIFEST.md>) — 18 行 / 4,610 B

  </details>

  <details>
  <summary><b>单细胞扰动预测</b> · <code>AI4Science/SingleCellPerturbation/report.md</code> · 87 行 · 2026-10-23</summary>


    * **条目**：[AI4Science/SingleCellPerturbation/report.md](<AI4Science/SingleCellPerturbation/report.md>)（87 行 / 12,193 B）
    * **专题目录**：`AI4Science/SingleCellPerturbation`
    * **元数据**：type=`research` · domain=`AI4Science` · subject=`SingleCellPerturbation` · date=`2026-10-23` · status=`completed`
    * **子文档（4）**
        * [P2P：用跨视图监督估计未配对细胞群体的扰动效应](<AI4Science/SingleCellPerturbation/papers/2609.34391-p2p.md>) — 60 行 / 6,419 B
        * [scEGFlow：在群体状态输运后用能量函数适配条件](<AI4Science/SingleCellPerturbation/papers/2610.02232-scegflow.md>) — 61 行 / 6,685 B
        * [sources/CANDIDATES.md](<AI4Science/SingleCellPerturbation/sources/CANDIDATES.md>) — 29 行 / 3,609 B
        * [sources/MANIFEST.md](<AI4Science/SingleCellPerturbation/sources/MANIFEST.md>) — 17 行 / 4,541 B

  </details>

  <details>
  <summary><b>天气与气候预测</b> · <code>AI4Science/WeatherClimate/report.md</code> · 101 行 · 2026-12-29</summary>


    * **条目**：[AI4Science/WeatherClimate/report.md](<AI4Science/WeatherClimate/report.md>)（101 行 / 15,920 B）
    * **专题目录**：`AI4Science/WeatherClimate`
    * **元数据**：type=`research` · domain=`AI4Science` · subject=`WeatherClimate` · date=`2026-12-29` · status=`completed`
    * **子文档（7）**
        * [Aurora：跨任务地球系统基础模型](<AI4Science/WeatherClimate/papers/aurora.md>) — 46 行 / 6,177 B
        * [GenCast：扩散式概率集合预报](<AI4Science/WeatherClimate/papers/gencast.md>) — 47 行 / 5,727 B
        * [GraphCast：确定性天气场的图网络模拟](<AI4Science/WeatherClimate/papers/graphcast.md>) — 48 行 / 6,422 B
        * [NeuralGCM：混合动力学与气候模拟](<AI4Science/WeatherClimate/papers/neuralgcm.md>) — 45 行 / 5,321 B
        * [PBC：次季节概率偏差校正](<AI4Science/WeatherClimate/papers/pbc-subseasonal.md>) — 50 行 / 6,294 B
        * [sources/CANDIDATES.md](<AI4Science/WeatherClimate/sources/CANDIDATES.md>) — 43 行 / 5,243 B
        * [sources/MANIFEST.md](<AI4Science/WeatherClimate/sources/MANIFEST.md>) — 23 行 / 8,594 B

  </details>

</details>

### Evaluation（2 条目 / 12 文档）

<details>
<summary><b>评测科学 Evaluation（2 条目 / 9 子文档）</b></summary>

  <details>
  <summary><b>评测科学</b> · <code>Evaluation/EvaluationScience/report.md</code> · 141 行 · 2026-12-29</summary>


    * **条目**：[Evaluation/EvaluationScience/report.md](<Evaluation/EvaluationScience/report.md>)（141 行 / 25,876 B）
    * **专题目录**：`Evaluation/EvaluationScience`
    * **元数据**：type=`research` · domain=`Evaluation` · subject=`EvaluationScience` · date=`2026-12-29` · status=`current`
    * **子文档（6）**
        * [WebArena：网页状态 checker 与任务变体稳定性](<Evaluation/EvaluationScience/papers/2307.13854-webarena.md>) — 22 行 / 2,809 B
        * [OSWorld：可恢复桌面环境与任务级状态评估](<Evaluation/EvaluationScience/papers/2404.07972-osworld.md>) — 21 行 / 3,382 B
        * [τ-bench：多轮工具交互中的任务正确与重复成功](<Evaluation/EvaluationScience/papers/2406.12045-tau-bench.md>) — 27 行 / 4,006 B
        * [sources/CANDIDATES.md](<Evaluation/EvaluationScience/sources/CANDIDATES.md>) — 24 行 / 6,023 B
        * [sources/MANIFEST.md](<Evaluation/EvaluationScience/sources/MANIFEST.md>) — 30 行 / 16,031 B
        * [评测结论的敏感性：检索预算、参考答案与评分偏差](<Evaluation/EvaluationScience/topics/when-the-winner-changes.md>) — 43 行 / 4,827 B

  </details>

  <details>
  <summary><b>科学发现的评测方法</b> · <code>Evaluation/ScientificDiscovery/report.md</code> · 91 行 · 2026-12-30</summary>


    * **条目**：[Evaluation/ScientificDiscovery/report.md](<Evaluation/ScientificDiscovery/report.md>)（91 行 / 13,188 B）
    * **专题目录**：`Evaluation/ScientificDiscovery`
    * **元数据**：type=`research` · domain=`Evaluation` · subject=`ScientificDiscovery` · date=`2026-12-30` · status=`current`
    * **子文档（3）**
        * [Closed-loop Transfer：把优化平台转成可检验的化学解释](<Evaluation/ScientificDiscovery/papers/2024-nature-closed-loop-transfer.md>) — 27 行 / 4,241 B
        * [AutoSciLab：把“找到高性能点”扩展为可读关系](<Evaluation/ScientificDiscovery/papers/2412.12347-autoscilab.md>) — 23 行 / 3,733 B
        * [科学 Agent 的评测证据：基准能否跟上，实验是否真正闭环？](<Evaluation/ScientificDiscovery/topics/scientific-agent-evidence.md>) — 73 行 / 10,279 B

  </details>

</details>

### Infra（6 条目 / 113 文档）

<details>
<summary><b>基础设施 Infra（6 条目 / 106 子文档）</b></summary>

  <details>
  <summary><b>KV Cache 与预填充／解码分离</b> · <code>Infra/KVCachePD/report.md</code> · 112 行 · 2026-12-30</summary>


    * **条目**：[Infra/KVCachePD/report.md](<Infra/KVCachePD/report.md>)（112 行 / 13,882 B）
    * **专题目录**：`Infra/KVCachePD`
    * **元数据**：type=`research` · domain=`Infra` · subject=`KVCachePD` · date=`2026-12-30` · status=`current`
    * **子文档（5）**
        * [implementation/lmcache-vllm-v1.md](<Infra/KVCachePD/implementation/lmcache-vllm-v1.md>) — 67 行 / 14,287 B
        * [LMCache：把 KV 搬运做成引擎外的分层存储](<Infra/KVCachePD/papers/lmcache-system-paper.md>) — 26 行 / 3,198 B
        * [Mooncake：KVCache-centric 服务与 P/D 分离](<Infra/KVCachePD/papers/mooncake-fast25.md>) — 21 行 / 3,051 B
        * [sources/CANDIDATES.md](<Infra/KVCachePD/sources/CANDIDATES.md>) — 13 行 / 1,614 B
        * [sources/MANIFEST.md](<Infra/KVCachePD/sources/MANIFEST.md>) — 22 行 / 4,882 B

  </details>

  <details>
  <summary><b>MoE 执行与专家通信</b> · <code>Infra/MoEExecution/report.md</code> · 95 行 · 2026-10-30</summary>


    * **条目**：[Infra/MoEExecution/report.md](<Infra/MoEExecution/report.md>)（95 行 / 18,212 B）
    * **专题目录**：`Infra/MoEExecution`
    * **元数据**：type=`repo-research` · domain=`Infra` · subject=`MoEExecution` · date=`2026-10-30` · status=`current`
    * **子文档（3）**
        * [implementation/deepep-v2-dispatch-compute-combine.md](<Infra/MoEExecution/implementation/deepep-v2-dispatch-compute-combine.md>) — 78 行 / 15,317 B
        * [LLEP：把过载专家的部分计算临时搬到空闲 GPU](<Infra/MoEExecution/papers/2601.17111-llep.md>) — 45 行 / 5,234 B
        * [UltraEP：精确负载下的逐层专家复制与重路由](<Infra/MoEExecution/papers/2606.04101-ultraep.md>) — 49 行 / 6,061 B

  </details>

  <details>
  <summary><b>模型量化与边缘部署</b> · <code>Infra/QuantizationEdge/report.md</code> · 259 行 · 2026-10-30</summary>


    * **条目**：[Infra/QuantizationEdge/report.md](<Infra/QuantizationEdge/report.md>)（259 行 / 25,975 B）
    * **专题目录**：`Infra/QuantizationEdge`
    * **元数据**：type=`topic-research` · domain=`Infra` · subject=`QuantizationEdge` · date=`2026-10-30` · status=`current`
    * **子文档（9）**
        * [AQLM：用多个学得的码本压缩权重向量](<Infra/QuantizationEdge/papers/2401.06118-aqlm.md>) — 23 行 / 2,849 B
        * [KIVI：Key 和 Value 为什么不沿同一维度量化](<Infra/QuantizationEdge/papers/2402.02750-kivi.md>) — 21 行 / 2,720 B
        * [QuaRot：让同一个 Transformer 在旋转坐标中更容易量化](<Infra/QuantizationEdge/papers/2404.00456-quarot.md>) — 29 行 / 3,981 B
        * [QServe：W4A8KV4 为什么需要协同设计](<Infra/QuantizationEdge/papers/2405.04532-qserve.md>) — 21 行 / 2,761 B
        * [SpinQuant：学习量化友好的旋转，而非接受随机种子](<Infra/QuantizationEdge/papers/2405.16406-spinquant.md>) — 29 行 / 3,770 B
        * [VecInfer：把 KV 向量码本和 Attention kernel 放在一起设计](<Infra/QuantizationEdge/papers/2510.06175-vecinfer.md>) — 25 行 / 3,279 B
        * [LC-QAT：把 2-bit 向量码本改写成可微的线性结构](<Infra/QuantizationEdge/papers/2606.10531-lc-qat.md>) — 27 行 / 3,718 B
        * [QATFactory：让训练期量化数值对齐部署格式](<Infra/QuantizationEdge/papers/2609.39223-qatfactory.md>) — 32 行 / 4,461 B
        * [量化感知适配与原生低精度训练：模型从哪里开始量化？](<Infra/QuantizationEdge/topics/low-precision-training.md>) — 46 行 / 7,033 B

  </details>

  <details>
  <summary><b>在线推理服务与评测</b> · <code>Infra/ServingEvaluation/report.md</code> · 93 行 · 2026-12-30</summary>


    * **条目**：[Infra/ServingEvaluation/report.md](<Infra/ServingEvaluation/report.md>)（93 行 / 13,179 B）
    * **专题目录**：`Infra/ServingEvaluation`
    * **元数据**：type=`research` · domain=`Infra` · subject=`ServingEvaluation` · date=`2026-12-30` · status=`current`
    * **子文档（3）**
        * [DistServe: Disaggregating Prefill and Decoding for Goodput-optimized Large Language Model Serving](<Infra/ServingEvaluation/papers/2401.09670-distserve.md>) — 23 行 / 3,276 B
        * [Revisiting Service Level Objectives and System Level Metrics in Large Language Model Serving](<Infra/ServingEvaluation/papers/2410.14257-slo-goodput.md>) — 33 行 / 4,110 B
        * [sources/MANIFEST.md](<Infra/ServingEvaluation/sources/MANIFEST.md>) — 9 行 / 1,815 B

  </details>

  <details>
  <summary><b>投机解码</b> · <code>Infra/SpeculativeDecoding/report.md</code> · 584 行 · 2026-12-30</summary>


    * **条目**：[Infra/SpeculativeDecoding/report.md](<Infra/SpeculativeDecoding/report.md>)（584 行 / 58,102 B）
    * **专题目录**：`Infra/SpeculativeDecoding`
    * **元数据**：type=`topic-research` · domain=`Infra` · subject=`SpeculativeDecoding` · date=`2026-12-30` · status=`needs-review`
    * **子文档（83）**
        * [legacy/speculative-block-diffusion.md](<Infra/SpeculativeDecoding/legacy/speculative-block-diffusion.md>) — 230 行 / 18,837 B
        * [legacy/speculative-cascade-heterogeneous.md](<Infra/SpeculativeDecoding/legacy/speculative-cascade-heterogeneous.md>) — 12 行 / 1,084 B
        * [legacy/speculative-classical-and-self.md](<Infra/SpeculativeDecoding/legacy/speculative-classical-and-self.md>) — 157 行 / 12,113 B
        * [legacy/speculative-domain-language.md](<Infra/SpeculativeDecoding/legacy/speculative-domain-language.md>) — 182 行 / 14,598 B
        * [legacy/speculative-draft-training-2026.md](<Infra/SpeculativeDecoding/legacy/speculative-draft-training-2026.md>) — 199 行 / 15,847 B
        * [legacy/speculative-eagle-series.md](<Infra/SpeculativeDecoding/legacy/speculative-eagle-series.md>) — 113 行 / 11,905 B
        * [legacy/speculative-edge-cloud-hardware.md](<Infra/SpeculativeDecoding/legacy/speculative-edge-cloud-hardware.md>) — 182 行 / 18,130 B
        * [legacy/speculative-multimodal.md](<Infra/SpeculativeDecoding/legacy/speculative-multimodal.md>) — 152 行 / 15,666 B
        * [legacy/speculative-stochastic-verification.md](<Infra/SpeculativeDecoding/legacy/speculative-stochastic-verification.md>) — 234 行 / 28,412 B
        * [legacy/speculative-systems-and-frameworks.md](<Infra/SpeculativeDecoding/legacy/speculative-systems-and-frameworks.md>) — 206 行 / 18,540 B
        * [legacy/speculative-training-optimization.md](<Infra/SpeculativeDecoding/legacy/speculative-training-optimization.md>) — 128 行 / 14,089 B
        * [HCSpec：草稿越往后，是否应该越轻？](<Infra/SpeculativeDecoding/papers/2026.acl-long.353-hcspec.md>) — 32 行 / 5,022 B
        * [HeteroSpec：把验证预算投向更可能延长接受前缀的上下文](<Infra/SpeculativeDecoding/papers/2026.acl-long.589-heterospec.md>) — 42 行 / 5,874 B
        * [PV-Decoding：让扩散解码按置信度逐级验证](<Infra/SpeculativeDecoding/papers/2026.findings-emnlp.2228-pv-decoding.md>) — 49 行 / 7,790 B
        * [SpecInfer：token tree 验证与多步投机采样（Miao et al., 2023–2024）](<Infra/SpeculativeDecoding/papers/2305.09781-specinfer.md>) — 201 行 / 15,667 B
        * [Medusa：并行解码头与树注意验证（Cai et al., ICML 2024）](<Infra/SpeculativeDecoding/papers/2401.10774-medusa.md>) — 204 行 / 15,815 B
        * [EAGLE / EAGLE-2 / EAGLE-3：特征级草稿、动态树与训练目标演进（2024–2025）](<Infra/SpeculativeDecoding/papers/2401.15077-eagle-series.md>) — 244 行 / 19,850 B
        * [Lookahead Decoding：用 Jacobi 轨迹换解码步数（Fu et al., 2024）](<Infra/SpeculativeDecoding/papers/2402.02057-lookahead.md>) — 202 行 / 15,270 B
        * [Sequoia：把树形草稿、采样鲁棒性和硬件预算放进同一个优化问题](<Infra/SpeculativeDecoding/papers/2402.12374-sequoia.md>) — 76 行 / 9,166 B
        * [MagicDec：长上下文、大 batch 下投机解码的临界条件（Sadhukhan et al., 2024–2025）](<Infra/SpeculativeDecoding/papers/2408.11049-magicdec.md>) — 200 行 / 14,379 B
        * [Traversal Verification：先比较整条候选路径，再决定接受哪一段](<Infra/SpeculativeDecoding/papers/2505.12398-traversal-verification.md>) — 61 行 / 7,601 B
        * [Spiffy：让扩散语言模型为自己草拟后续去噪状态](<Infra/SpeculativeDecoding/papers/2509.18085-spiffy.md>) — 19 行 / 2,586 B
        * [AdaSPEC：用参考模型挑选草稿蒸馏信号](<Infra/SpeculativeDecoding/papers/2510.19779-adaspec.md>) — 49 行 / 5,391 B
        * [TLT：把 drafter 更新藏进 reasoning RL 的长尾空档](<Infra/SpeculativeDecoding/papers/2511.16665-tlt-adaptive-drafter.md>) — 58 行 / 7,214 B
        * [HSD：在可访问分支间分层平衡概率质量](<Infra/SpeculativeDecoding/papers/2601.05724-hsd.md>) — 84 行 / 8,788 B
        * [VSD：把草稿训练从单 token 拟合改成路径接受](<Infra/SpeculativeDecoding/papers/2602.05774-vsd.md>) — 66 行 / 7,379 B
        * [DFlash：让块扩散只负责草稿](<Infra/SpeculativeDecoding/papers/2602.06036-dflash.md>) — 21 行 / 2,771 B
        * [Dynamic Delayed Tree Expansion：把随机分支推迟到更有价值的深度](<Infra/SpeculativeDecoding/papers/2602.16994-delayed-tree.md>) — 83 行 / 9,007 B
        * [DDTree：用扩散草稿的位置分布搭候选树](<Infra/SpeculativeDecoding/papers/2604.12989-ddtree.md>) — 21 行 / 2,490 B
        * [Component-Aware Self-Speculation：混合架构能否把内部子网络当草稿器？](<Infra/SpeculativeDecoding/papers/2605.01106-component-aware-self-spec.md>) — 51 行 / 7,035 B
        * [Test-Time Speculation：把每轮 target 验证变成草稿器的在线学习信号](<Infra/SpeculativeDecoding/papers/2605.09329-test-time-speculation.md>) — 49 行 / 6,904 B
        * [Attention Drift：草稿链越长，内部注意力为何逐步离开 target 表征？](<Infra/SpeculativeDecoding/papers/2605.09992-attention-drift.md>) — 52 行 / 6,283 B
        * [D-PACE：按连续接受机会动态分配 draft 训练权重](<Infra/SpeculativeDecoding/papers/2605.18810-dpace.md>) — 56 行 / 6,035 B
        * [CaDDTree：让扩散草稿树按吞吐而不是接受长度定预算](<Infra/SpeculativeDecoding/papers/2606.01813-caddtree.md>) — 53 行 / 8,309 B
        * [DFlare：让每层 draft 学会看不同的 target 层](<Infra/SpeculativeDecoding/papers/2606.02091-dflare.md>) — 23 行 / 2,424 B
        * [PoE-Bridge：用中间分布缓和 diffusion 与 AR 的差异](<Infra/SpeculativeDecoding/papers/2606.08048-poe-bridge.md>) — 17 行 / 2,114 B
        * [When Is a Draft Accepted?：给贪心与树形局部接受条件建立 KL 证书](<Infra/SpeculativeDecoding/papers/2606.30265-when-is-draft-accepted.md>) — 32 行 / 3,833 B
        * [DSpark：并行草稿补上块内依赖，再按负载决定验证多长](<Infra/SpeculativeDecoding/papers/2607.05147-dspark.md>) — 50 行 / 7,524 B
        * [SpecLA：当 target 的历史是递归状态，树验证怎样并行？](<Infra/SpeculativeDecoding/papers/2607.16673-specla.md>) — 85 行 / 10,809 B
        * [PRESTO：把 diffusion 边际分数校准到 AR 前缀](<Infra/SpeculativeDecoding/papers/2607.22634-presto.md>) — 19 行 / 2,452 B
        * [Approximate Speculative Decoding：给 greedy 验证一个可累计的偏离预算](<Infra/SpeculativeDecoding/papers/2608.03447-approximate-sd.md>) — 70 行 / 8,066 B
        * [DARTree：让扩散草稿保留每条树枝的因果校正](<Infra/SpeculativeDecoding/papers/2608.13524-dartree.md>) — 31 行 / 3,850 B
        * [DFlow：让被拒绝后缀的 verifier 表示跨轮流向草稿器](<Infra/SpeculativeDecoding/papers/2609.06498-dflow.md>) — 56 行 / 8,514 B
        * [RheoSampling：随机动态树的 one-hot 困境与双身份解耦（Hu et al., 2026）](<Infra/SpeculativeDecoding/papers/2609.21827-rheosampling.md>) — 216 行 / 15,804 B
        * [Acceptance-Aware Training：让草稿损失看见“前面拒绝会作废后缀”](<Infra/SpeculativeDecoding/papers/2609.24150-acceptance-aware-training.md>) — 74 行 / 8,060 B
        * [H-Spec：用目标 KV 与末位摘要，去掉独立草稿 KV 缓存](<Infra/SpeculativeDecoding/papers/2609.24197-hspec.md>) — 47 行 / 6,070 B
        * [SpecStream：长上下文下把 KV 等待变成可计算窗口](<Infra/SpeculativeDecoding/papers/2609.33184-specstream.md>) — 44 行 / 5,416 B
        * [DSpine：在并行草稿的每一层，把前驱预测传给后继位置](<Infra/SpeculativeDecoding/papers/2609.36173-dspine.md>) — 51 行 / 8,483 B
        * [UBTree：用并行 bigram 边评分，把块草稿扩成多条可验证路径](<Infra/SpeculativeDecoding/papers/2609.39972-ubtree.md>) — 42 行 / 6,945 B
        * [TLAR：让模型在长推理中检索自己的已生成轨迹](<Infra/SpeculativeDecoding/papers/2610.07350-tlar.md>) — 54 行 / 9,515 B
        * [Secure Speculative Decoding for Large Language Models](<Infra/SpeculativeDecoding/papers/2610.08678-secure-sd.md>) — 55 行 / 6,108 B
        * [EDR：把草稿目标从窗口接受长度推进到全序列解码轮次](<Infra/SpeculativeDecoding/papers/2610.10411-expected-decoding-rounds.md>) — 56 行 / 7,869 B
        * [Exit-Guided Speculative Decoding：固定树的接受上限、直接验证与草稿反馈](<Infra/SpeculativeDecoding/papers/2610.11750-exit-guided-tree-verification.md>) — 56 行 / 7,463 B
        * [Adaptive DHiSparse：稀疏 KV 层级怎样与投机验证共用内存](<Infra/SpeculativeDecoding/papers/2610.13708-adaptive-dhisparse.md>) — 52 行 / 8,113 B
        * [SPOT：预测扩散语言模型下一步提交哪个位置](<Infra/SpeculativeDecoding/papers/2610.22543-spot.md>) — 52 行 / 5,969 B
        * [DLite：面向 Agent 的无历史草稿器](<Infra/SpeculativeDecoding/papers/2610.23787-dlite.md>) — 48 行 / 6,161 B
        * [D-PAL：让接受权重看见完整 target 分布](<Infra/SpeculativeDecoding/papers/2610.28355-dpal.md>) — 46 行 / 6,551 B
        * [长 CoT 中的投机接受会随生成位置衰减吗？](<Infra/SpeculativeDecoding/papers/2610.30644-long-position-acceptance.md>) — 51 行 / 6,724 B
        * [ValuSpec：在 target 验证前筛掉低价值候选分支](<Infra/SpeculativeDecoding/papers/2610.31338-valuspec.md>) — 33 行 / 4,165 B
        * [Speculative Diffusion：联合调节扩散努力与接受宽松度](<Infra/SpeculativeDecoding/papers/2610.31819-speculative-diffusion.md>) — 53 行 / 5,262 B
        * [Soft-MTP：让多 token 预测头学习“模型自己的未来分布”](<Infra/SpeculativeDecoding/papers/2610.38331-soft-mtp.md>) — 37 行 / 4,662 B
        * [Adversarial Speculative Reasoning：把草稿器变成“精度调度器”](<Infra/SpeculativeDecoding/papers/2611.05345-adversarial-speculative-reasoning.md>) — 46 行 / 6,059 B
        * [Hybrid Spark：让内容为每个请求选择草稿器](<Infra/SpeculativeDecoding/papers/2611.05611-hybrid-spark.md>) — 53 行 / 6,050 B
        * [DSpine2：混合架构的双路记忆与块内前驱预测](<Infra/SpeculativeDecoding/papers/2612.42290-dspine2.md>) — 47 行 / 5,187 B
        * [PanoSpec 如何利用量化草稿减少验证时的 KV 传输](<Infra/SpeculativeDecoding/papers/2612.42594-panospec.md>) — 32 行 / 3,662 B
        * [TurboDecode 如何恢复超长投机验证后的递归状态](<Infra/SpeculativeDecoding/papers/2612.43779-turbodecode.md>) — 46 行 / 4,705 B
        * [Gumbo 如何让动态草稿树支持高温采样](<Infra/SpeculativeDecoding/papers/2612.44440-gumbo.md>) — 43 行 / 4,328 B
        * [LEND：长上下文草稿中的目标模型检索头复用](<Infra/SpeculativeDecoding/papers/2612.45079-lend.md>) — 47 行 / 4,478 B
        * [DSparse：基于历史续写片段的稀疏草稿注意力](<Infra/SpeculativeDecoding/papers/2612.45354-dsparse.md>) — 50 行 / 4,472 B
        * [EAGLE-4 精读：把「这轮草稿多深、多宽」交给实测成本](<Infra/SpeculativeDecoding/papers/eagle4-one-flexible-drafter.md>) — 211 行 / 19,192 B
        * [SGLang 实现核验：EAGLE 草稿链与 topk=1 的拒绝采样（仓库 @ 2a08e261）](<Infra/SpeculativeDecoding/papers/sglang-implementation.md>) — 220 行 / 15,358 B
        * [vLLM 实现核验：投机解码的 draft/verify 两条路径（仓库 @ 2b85d9cb）](<Infra/SpeculativeDecoding/papers/vllm-implementation.md>) — 227 行 / 18,077 B
        * [sources/CANDIDATES.md](<Infra/SpeculativeDecoding/sources/CANDIDATES.md>) — 123 行 / 17,266 B
        * [sources/CODE-AUDIT.md](<Infra/SpeculativeDecoding/sources/CODE-AUDIT.md>) — 99 行 / 12,828 B
        * [sources/MANIFEST.md](<Infra/SpeculativeDecoding/sources/MANIFEST.md>) — 121 行 / 22,135 B
        * [横切专题①：投机解码的算法家族谱系](<Infra/SpeculativeDecoding/topics/algorithm-families.md>) — 166 行 / 12,962 B
        * [扩散语言模型与投机解码：草稿、验证和生成目标](<Infra/SpeculativeDecoding/topics/diffusion-drafters.md>) — 141 行 / 23,985 B
        * [草稿器跨模型复用与验证分布的选择](<Infra/SpeculativeDecoding/topics/draft-reuse-and-verification.md>) — 44 行 / 5,157 B
        * [横切专题：草稿从哪里来，怎样训练到会被接受](<Infra/SpeculativeDecoding/topics/draft-side-and-training.md>) — 115 行 / 19,634 B
        * [草稿位置与验证上下文为何需要不同预算](<Infra/SpeculativeDecoding/topics/heterogeneous-budget-allocation.md>) — 34 行 / 3,978 B
        * [长上下文投机解码：稀疏检索、注意力头复用与递推状态](<Infra/SpeculativeDecoding/topics/long-context-drafting.md>) — 54 行 / 5,360 B
        * [横切专题③：系统实现与吞吐—延迟权衡](<Infra/SpeculativeDecoding/topics/systems-throughput-latency.md>) — 232 行 / 20,155 B
        * [横切专题②：验证、接受率与无损性的适用条件](<Infra/SpeculativeDecoding/topics/verification-acceptance.md>) — 201 行 / 17,444 B

  </details>

  <details>
  <summary><b>分布式训练基础设施</b> · <code>Infra/TrainingInfra/report.md</code> · 295 行 · 2026-10-30</summary>


    * **条目**：[Infra/TrainingInfra/report.md](<Infra/TrainingInfra/report.md>)（295 行 / 34,214 B）
    * **专题目录**：`Infra/TrainingInfra`
    * **元数据**：type=`topic-research` · domain=`Infra` · subject=`TrainingInfra` · date=`2026-10-30` · status=`needs-review`
    * **子文档（3）**
        * [PyTorch FSDP：参数分片如何变成可执行的训练流程](<Infra/TrainingInfra/papers/2304.11277-pytorch-fsdp.md>) — 52 行 / 8,091 B
        * [Zero Bubble Pipeline Parallelism：把参数梯度移出关键路径](<Infra/TrainingInfra/papers/2401.10241-zero-bubble.md>) — 35 行 / 3,802 B
        * [Pipeline Parallelism with Controllable Memory：从 building block 看激活生命周期](<Infra/TrainingInfra/papers/2405.15362-controllable-memory.md>) — 29 行 / 3,941 B

  </details>

</details>

### OpenSource（9 条目 / 39 文档）

<details>
<summary><b>开源仓库 OpenSource（9 条目 / 27 子文档）</b></summary>

  <details>
  <summary><b>DeepInfer</b> · <code>OpenSource/DeepInfer/report.md</code> · 138 行 · 2026-10-22</summary>


    * **条目**：[OpenSource/DeepInfer/report.md](<OpenSource/DeepInfer/report.md>)（138 行 / 31,908 B）
    * **专题目录**：`OpenSource/DeepInfer`
    * **元数据**：type=`repo-research` · domain=`OpenSource` · subject=`DeepInfer` · date=`2026-10-22` · status=`completed`
    * **子文档（4）**
        * [claim-audit.md](<OpenSource/DeepInfer/claim-audit.md>) — 40 行 / 7,404 B
        * [runtime-and-lifetimes.md](<OpenSource/DeepInfer/runtime-and-lifetimes.md>) — 95 行 / 13,293 B
        * [sources/MANIFEST.md](<OpenSource/DeepInfer/sources/MANIFEST.md>) — 41 行 / 6,400 B
        * [speculation-cache-and-so.md](<OpenSource/DeepInfer/speculation-cache-and-so.md>) — 104 行 / 19,862 B

  </details>

  <details>
  <summary><b>DeepSeek Harness</b> · <code>OpenSource/DeepSeekHarness/report.md</code> · 349 行 · 2026-10-20</summary>


    * **条目**：[OpenSource/DeepSeekHarness/report.md](<OpenSource/DeepSeekHarness/report.md>)（349 行 / 27,117 B）
    * **专题目录**：`OpenSource/DeepSeekHarness`
    * **元数据**：type=`repo-research` · domain=`Repo-Research` · subject=`DeepSeekHarness` · date=`2026-10-20` · status=`completed`
    * **子文档（5）**
        * [compaction-and-bundles.md](<OpenSource/DeepSeekHarness/compaction-and-bundles.md>) — 382 行 / 45,773 B
        * [gateway-projection.md](<OpenSource/DeepSeekHarness/gateway-projection.md>) — 125 行 / 10,354 B
        * [ptc.md](<OpenSource/DeepSeekHarness/ptc.md>) — 251 行 / 35,465 B
        * [sources/MANIFEST.md](<OpenSource/DeepSeekHarness/sources/MANIFEST.md>) — 18 行 / 2,823 B
        * [工具副作用与会话持久化：记录“要做”不等于记录“做成了”](<OpenSource/DeepSeekHarness/topics/tool-effect-durability.md>) — 69 行 / 13,042 B

  </details>

  <details>
  <summary><b>Harness²</b> · <code>OpenSource/Harness2/report.md</code> · 119 行 · 2026-10-28</summary>


    * **条目**：[OpenSource/Harness2/report.md](<OpenSource/Harness2/report.md>)（119 行 / 12,647 B）
    * **专题目录**：`OpenSource/Harness2`
    * **元数据**：type=`repo-research` · domain=`Repo-Research` · subject=`Harness2` · date=`2026-10-28` · status=`completed`
    * **子文档（0）**
        * _该条目暂无子文档_

  </details>

  <details>
  <summary><b>REA</b> · <code>OpenSource/REA/report.md</code> · 87 行 · 2026-10-28</summary>


    * **条目**：[OpenSource/REA/report.md](<OpenSource/REA/report.md>)（87 行 / 10,706 B）
    * **专题目录**：`OpenSource/REA`
    * **元数据**：type=`repo-research` · domain=`Repo-Research` · subject=`REA` · date=`2026-10-28` · status=`completed`
    * **子文档（0）**
        * _该条目暂无子文档_

  </details>

  <details>
  <summary><b>RSIHub</b> · <code>OpenSource/RSIHub/report.md</code> · 144 行 · 2026-10-28</summary>


    * **条目**：[OpenSource/RSIHub/report.md](<OpenSource/RSIHub/report.md>)（144 行 / 17,455 B）
    * **专题目录**：`OpenSource/RSIHub`
    * **元数据**：type=`repo-research` · domain=`Repo-Research` · subject=`RSIHub` · date=`2026-10-28` · status=`completed`
    * **子文档（0）**
        * _该条目暂无子文档_

  </details>

  <details>
  <summary><b>Nemotron-Labs-Diffusion</b> · <code>OpenSource/nemotron/report.md</code> · 214 行 · 2026-10-29</summary>


    * **条目**：[OpenSource/nemotron/report.md](<OpenSource/nemotron/report.md>)（214 行 / 16,922 B）
    * **专题目录**：`OpenSource/nemotron`
    * **元数据**：type=`research` · domain=`OpenSource` · subject=`NemotronLabsDiffusion` · date=`2026-10-29` · status=`current`
    * **子文档（7）**
        * [knowledge-graph.md](<OpenSource/nemotron/knowledge-graph.md>) — 136 行 / 10,193 B
        * [notes/structured-reading.md](<OpenSource/nemotron/notes/structured-reading.md>) — 169 行 / 10,647 B
        * [plan.md](<OpenSource/nemotron/plan.md>) — 28 行 / 2,561 B
        * [raw-extracts/nemotron-tri-mode-fulltext.md](<OpenSource/nemotron/raw-extracts/nemotron-tri-mode-fulltext.md>) — 2430 行 / 98,525 B
        * [raw-extracts/pdf-fu_等__nemotronlabsdiffusion_a_trimode_language_model_unifying_autoregressive_dif.md](<OpenSource/nemotron/raw-extracts/pdf-fu_等__nemotronlabsdiffusion_a_trimode_language_model_unifying_autoregressive_dif.md>) — 28 行 / 1,141 B
        * [sources-index.md](<OpenSource/nemotron/sources-index.md>) — 41 行 / 2,547 B
        * [sources/MANIFEST.md](<OpenSource/nemotron/sources/MANIFEST.md>) — 15 行 / 2,335 B

  </details>

  <details>
  <summary><b>SGLang</b> · <code>OpenSource/sglang/report.md</code> · 311 行 · 2026-10-16</summary>


    * **条目**：[OpenSource/sglang/report.md](<OpenSource/sglang/report.md>)（311 行 / 31,432 B）
    * **专题目录**：`OpenSource/sglang`
    * **元数据**：type=`repo-research` · domain=`Repo-Research` · subject=`sglang` · date=`2026-10-16` · status=`completed`
    * **子文档（5）**
        * [claim-audit.md](<OpenSource/sglang/claim-audit.md>) — 164 行 / 12,992 B
        * [online-request-lifecycle.md](<OpenSource/sglang/online-request-lifecycle.md>) — 29 行 / 7,686 B
        * [scheduler-and-prefix-cache.md](<OpenSource/sglang/scheduler-and-prefix-cache.md>) — 178 行 / 21,680 B
        * [sources/MANIFEST.md](<OpenSource/sglang/sources/MANIFEST.md>) — 19 行 / 2,705 B
        * [speculative-decoding-path.md](<OpenSource/sglang/speculative-decoding-path.md>) — 230 行 / 25,401 B

  </details>

  <details>
  <summary><b>this-that-model</b> · <code>OpenSource/this-that-model/report.md</code> · 190 行 · 2026-10-16</summary>


    * **条目**：[OpenSource/this-that-model/report.md](<OpenSource/this-that-model/report.md>)（190 行 / 19,025 B）
    * **专题目录**：`OpenSource/this-that-model`
    * **元数据**：type=`repo-research` · domain=`Repo-Research` · subject=`this-that-model` · date=`2026-10-16` · status=`completed`
    * **子文档（1）**
        * [sources/MANIFEST.md](<OpenSource/this-that-model/sources/MANIFEST.md>) — 14 行 / 2,135 B

  </details>

  <details>
  <summary><b>vLLM</b> · <code>OpenSource/vllm/report.md</code> · 294 行 · 2026-10-16</summary>


    * **条目**：[OpenSource/vllm/report.md](<OpenSource/vllm/report.md>)（294 行 / 34,762 B）
    * **专题目录**：`OpenSource/vllm`
    * **元数据**：type=`repo-research` · domain=`Repo-Research` · subject=`vllm` · date=`2026-10-16` · status=`completed`
    * **子文档（5）**
        * [claim-audit.md](<OpenSource/vllm/claim-audit.md>) — 437 行 / 53,917 B
        * [kv-cache-and-prefix-reuse.md](<OpenSource/vllm/kv-cache-and-prefix-reuse.md>) — 203 行 / 19,007 B
        * [online-request-lifecycle.md](<OpenSource/vllm/online-request-lifecycle.md>) — 50 行 / 11,501 B
        * [scheduling-and-spec-decode.md](<OpenSource/vllm/scheduling-and-spec-decode.md>) — 246 行 / 24,286 B
        * [sources/MANIFEST.md](<OpenSource/vllm/sources/MANIFEST.md>) — 20 行 / 3,351 B

  </details>

</details>

### 游离文档（不属于任何条目目录）

以下文档位于资料库内，但没有对应的 `report.md` 条目目录，索引在此单独列出以保证可达：

| 文档 | 板块 | 行数 | 字节 |
| --- | --- | --: | --: |
| [AGENTS.md](<AGENTS.md>) |  | 9 | 938 B |
| [AI4Science/README.md](<AI4Science/README.md>) | AI4Science | 137 | 7,798 B |
| [AIGC/README.md](<AIGC/README.md>) | AIGC | 71 | 4,529 B |
| [Agents/README.md](<Agents/README.md>) | Agents | 97 | 6,629 B |
| [Evaluation/README.md](<Evaluation/README.md>) | Evaluation | 59 | 2,996 B |
| [Infra/README.md](<Infra/README.md>) | Infra | 191 | 18,631 B |
| [LLM/README.md](<LLM/README.md>) | LLM | 276 | 23,432 B |
| [Models/README.md](<Models/README.md>) | Models | 108 | 5,546 B |
| [OpenSource/README.md](<OpenSource/README.md>) | OpenSource | 107 | 5,020 B |
| [OpenSource/mini-swe-agent/mini-swe-agent-deep-report.md](<OpenSource/mini-swe-agent/mini-swe-agent-deep-report.md>) | OpenSource | 708 | 35,748 B |
| [OpenSource/mini-swe-agent/sources/MANIFEST.md](<OpenSource/mini-swe-agent/sources/MANIFEST.md>) | OpenSource | 14 | 2,178 B |
| [README.md](<README.md>) |  | 198 | 15,497 B |
| [WorldModel/README.md](<WorldModel/README.md>) | WorldModel | 110 | 9,431 B |
| [docs/aigc-learning-path.md](<docs/aigc-learning-path.md>) | docs | 60 | 6,769 B |
| [docs/archive/verification-history-2026-10.md](<docs/archive/verification-history-2026-10.md>) | docs | 307 | 22,103 B |
| [docs/harness-feedback.md](<docs/harness-feedback.md>) | docs | 102 | 7,365 B |
| [docs/issue-index-single-pass.md](<docs/issue-index-single-pass.md>) | docs | 15 | 1,280 B |
| [docs/learning-paths.md](<docs/learning-paths.md>) | docs | 112 | 14,339 B |
| [docs/lineages.md](<docs/lineages.md>) | docs | 53 | 6,748 B |
| [docs/lineages/agents.md](<docs/lineages/agents.md>) | docs | 54 | 6,145 B |
| [docs/lineages/ai4science.md](<docs/lineages/ai4science.md>) | docs | 52 | 7,502 B |
| [docs/lineages/aigc.md](<docs/lineages/aigc.md>) | docs | 46 | 5,884 B |
| [docs/lineages/evaluation.md](<docs/lineages/evaluation.md>) | docs | 47 | 5,566 B |
| [docs/lineages/infra.md](<docs/lineages/infra.md>) | docs | 62 | 8,534 B |
| [docs/lineages/llm.md](<docs/lineages/llm.md>) | docs | 70 | 11,304 B |
| [docs/lineages/models.md](<docs/lineages/models.md>) | docs | 53 | 6,880 B |
| [docs/lineages/opensource.md](<docs/lineages/opensource.md>) | docs | 44 | 5,038 B |
| [docs/lineages/worldmodel.md](<docs/lineages/worldmodel.md>) | docs | 50 | 5,641 B |
| [docs/maintenance.md](<docs/maintenance.md>) | docs | 187 | 11,064 B |
| [docs/research-method.md](<docs/research-method.md>) | docs | 33 | 2,731 B |
| [docs/research-source-sites.md](<docs/research-source-sites.md>) | docs | 44 | 3,816 B |
| [docs/statistics.md](<docs/statistics.md>) | docs | 215 | 15,657 B |
| [docs/team.md](<docs/team.md>) | docs | 79 | 8,249 B |
| [docs/verification.md](<docs/verification.md>) | docs | 21 | 1,991 B |
| [scripts/README.md](<scripts/README.md>) | scripts | 56 | 3,852 B |


## 说明

* 本索引是**派生数据**，仓库里的条目文件才是唯一事实来源；重建索引只需重跑脚本。
* 当前 84 份条目带 front-matter；缺失的 `type` / `date` / `status` 显示为 `—`，domain / subject / topic 缺失时由路径推断。
* 可选元数据：`title` / `display_name` / `type` / `domain` / `subject` / `topic` / `upstream` / `date` / `evidence` / `status`。
* 脚本只读扫描、只写生成物；**不会删除或改写任何条目文件**。
