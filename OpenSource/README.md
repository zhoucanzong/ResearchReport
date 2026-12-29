<div align="center" markdown="1">

# 🔧 OpenSource

**9 条** · 沿固定版本的源码追踪一项请求，读懂论文里的设计怎样落到实现。

[← 返回首页](<../README.md>) · [完整索引](<../INDEX.md>) · [发展历程与技术谱系](<../docs/lineages/opensource.md>) · [跨领域学习路线](<../docs/learning-paths.md>)

</div>

<!-- SCRIPT:panel-readme START · 由 scripts/library_index.py 生成，勿手改 -->

![Entries](https://img.shields.io/badge/Entries-9-3f51b5?style=flat-square)
![Panel](https://img.shields.io/badge/Panel-OpenSource-9e9e9e?style=flat-square)

## 专题内分析

| 所属报告 | 分册入口 |
| --- | --- |
| DeepSeek Harness | [工具副作用与会话持久化：记录“要做”不等于记录“做成了”](<DeepSeekHarness/topics/tool-effect-durability.md>) |

[查看研究专题与分析分册](<../index/by-topic.md>)

## 主报告

| 条目 | 报告 | 规模 |
| :-- | :-- | --: |
| **DeepInfer** | [DeepInfer：离线推理内核、异步调度与状态契约](<DeepInfer/report.md>) | 138 行 |
| **DeepSeek Harness** | [DeepSeek Harness（DSH）仓库深读](<DeepSeekHarness/report.md>) | 349 行 |
| **Harness²** | [Harness²：把 harness 本身作为优化对象](<Harness2/report.md>) | 119 行 |
| **REA** | [REA：把逆向工程变成 agent 可核验的证据流](<REA/report.md>) | 87 行 |
| **RSIHub** | [RSIHub：把"自进化"拆成可组合阶段与不可变评测](<RSIHub/report.md>) | 144 行 |
| **Nemotron-Labs-Diffusion** | [Nemotron-Labs-Diffusion 阅读报告](<nemotron/report.md>) | 214 行 |
| **SGLang** | [SGLang 仓库代码分析报告](<sglang/report.md>) | 311 行 |
| **this-that-model** | [this-that-model 仓库深读](<this-that-model/report.md>) | 190 行 |
| **vLLM** | [vLLM 仓库代码分析报告](<vllm/report.md>) | 294 行 |

## 📎 子文档

<details>
<summary><b>DeepInfer</b>（4 份）</summary>

* [claim-audit.md](<DeepInfer/claim-audit.md>) — 40 行 / 7,404 B
* [runtime-and-lifetimes.md](<DeepInfer/runtime-and-lifetimes.md>) — 95 行 / 13,293 B
* [sources/MANIFEST.md](<DeepInfer/sources/MANIFEST.md>) — 41 行 / 6,400 B
* [speculation-cache-and-so.md](<DeepInfer/speculation-cache-and-so.md>) — 104 行 / 19,862 B

</details>

<details>
<summary><b>DeepSeek Harness</b>（5 份）</summary>

* [compaction-and-bundles.md](<DeepSeekHarness/compaction-and-bundles.md>) — 382 行 / 45,773 B
* [gateway-projection.md](<DeepSeekHarness/gateway-projection.md>) — 125 行 / 10,354 B
* [ptc.md](<DeepSeekHarness/ptc.md>) — 251 行 / 35,465 B
* [sources/MANIFEST.md](<DeepSeekHarness/sources/MANIFEST.md>) — 18 行 / 2,823 B
* [工具副作用与会话持久化：记录“要做”不等于记录“做成了”](<DeepSeekHarness/topics/tool-effect-durability.md>) — 69 行 / 13,042 B

</details>

<details>
<summary><b>Nemotron-Labs-Diffusion</b>（7 份）</summary>

* [knowledge-graph.md](<nemotron/knowledge-graph.md>) — 136 行 / 10,193 B
* [notes/structured-reading.md](<nemotron/notes/structured-reading.md>) — 169 行 / 10,647 B
* [plan.md](<nemotron/plan.md>) — 28 行 / 2,561 B
* [raw-extracts/nemotron-tri-mode-fulltext.md](<nemotron/raw-extracts/nemotron-tri-mode-fulltext.md>) — 2,430 行 / 98,525 B
* [raw-extracts/pdf-fu_等__nemotronlabsdiffusion_a_trimode_language_model_unifying_autoregressive_dif.md](<nemotron/raw-extracts/pdf-fu_等__nemotronlabsdiffusion_a_trimode_language_model_unifying_autoregressive_dif.md>) — 28 行 / 1,141 B
* [sources-index.md](<nemotron/sources-index.md>) — 41 行 / 2,547 B
* [sources/MANIFEST.md](<nemotron/sources/MANIFEST.md>) — 15 行 / 2,335 B

</details>

<details>
<summary><b>SGLang</b>（5 份）</summary>

* [claim-audit.md](<sglang/claim-audit.md>) — 164 行 / 12,992 B
* [online-request-lifecycle.md](<sglang/online-request-lifecycle.md>) — 29 行 / 7,686 B
* [scheduler-and-prefix-cache.md](<sglang/scheduler-and-prefix-cache.md>) — 178 行 / 21,680 B
* [sources/MANIFEST.md](<sglang/sources/MANIFEST.md>) — 19 行 / 2,705 B
* [speculative-decoding-path.md](<sglang/speculative-decoding-path.md>) — 230 行 / 25,401 B

</details>

<details>
<summary><b>this-that-model</b>（1 份）</summary>

* [sources/MANIFEST.md](<this-that-model/sources/MANIFEST.md>) — 14 行 / 2,135 B

</details>

<details>
<summary><b>vLLM</b>（5 份）</summary>

* [claim-audit.md](<vllm/claim-audit.md>) — 437 行 / 53,917 B
* [kv-cache-and-prefix-reuse.md](<vllm/kv-cache-and-prefix-reuse.md>) — 203 行 / 19,007 B
* [online-request-lifecycle.md](<vllm/online-request-lifecycle.md>) — 50 行 / 11,501 B
* [scheduling-and-spec-decode.md](<vllm/scheduling-and-spec-decode.md>) — 246 行 / 24,286 B
* [sources/MANIFEST.md](<vllm/sources/MANIFEST.md>) — 20 行 / 3,351 B

</details>

<!-- SCRIPT:panel-readme END -->

---

<sub>本 README 由 `scripts/library_index.py` 自动生成（`scripts/panels.json` 驱动）；完整索引见 [INDEX.md](<../INDEX.md>) 与 [index/](<../index/>)。</sub>
