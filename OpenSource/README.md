<div align="center" markdown="1">

# 🔧 OpenSource

**9 条** · 沿固定版本的源码追踪一项请求，读懂论文里的设计怎样落到实现。

[← 返回首页](<../README.md>) · [完整索引](<../INDEX.md>) · [发展历程与技术谱系](<../docs/lineages/opensource.md>) · [跨领域学习路线](<../docs/learning-paths.md>)

</div>

<!-- SCRIPT:panel-readme START · 由 scripts/library_index.py 生成，勿手改 -->

![Entries](https://img.shields.io/badge/Entries-9-3f51b5?style=flat-square)
![Panel](https://img.shields.io/badge/Panel-OpenSource-9e9e9e?style=flat-square)

| 条目 | 报告 | 规模 |
| :-- | :-- | --: |
| **DeepInfer** | [DeepInfer：离线推理内核、异步调度与状态契约](<DeepInfer/report.md>) | 140 行 |
| **DeepSeek Harness** | [DeepSeek Harness（DSH）仓库深读](<DeepSeekHarness/report.md>) | 351 行 |
| **Harness²** | [Harness²：把 harness 本身作为优化对象](<Harness2/report.md>) | 130 行 |
| **REA** | [REA：把逆向工程变成 agent 可核验的证据流](<REA/report.md>) | 87 行 |
| **RSIHub** | [RSIHub：把"自进化"拆成可组合阶段与不可变评测](<RSIHub/report.md>) | 146 行 |
| **Nemotron-Labs-Diffusion** | [Nemotron-Labs-Diffusion 阅读报告](<nemotron/report.md>) | 113 行 |
| **SGLang** | [SGLang 仓库代码分析报告](<sglang/report.md>) | 317 行 |
| **this-that-model** | [this-that-model 仓库深读](<this-that-model/report.md>) | 195 行 |
| **vLLM** | [vLLM 仓库代码分析报告](<vllm/report.md>) | 305 行 |

## 📎 子文档

<details markdown="1">
<summary><b>DeepInfer</b>（4 份）</summary>

**源码分析**

* [DeepInfer运行专题：ZOS、回填与借用内存](<DeepInfer/runtime-and-lifetimes.md>)
* [DeepInfer机制专题：DSpark预算、SWA状态与结构化输出](<DeepInfer/speculation-cache-and-so.md>)

**辅助来源**

* [结论与证据范围](<DeepInfer/claim-audit.md>)
* [来源与版本清单](<DeepInfer/sources/MANIFEST.md>)

</details>

<details markdown="1">
<summary><b>DeepSeek Harness</b>（5 份）</summary>

**源码分析**

* [DeepSeek Harness 深读：compaction 后端与 base 插件清单（只读）](<DeepSeekHarness/compaction-and-bundles.md>)
* [DSH api/gateway 与"事件→客户端"投影](<DeepSeekHarness/gateway-projection.md>)
* [DSH ptc 线深读：Programmatic Tool Calling 的机制与安全边界](<DeepSeekHarness/ptc.md>)
* [工具副作用与会话持久化的提交边界](<DeepSeekHarness/topics/tool-effect-durability.md>)

**辅助来源**

* [来源与版本清单](<DeepSeekHarness/sources/MANIFEST.md>)

</details>

<details markdown="1">
<summary><b>Nemotron-Labs-Diffusion</b>（3 份）</summary>

**专题分册**

* [核心概念](<nemotron/knowledge-graph.md>)

**辅助来源**

* [论文来源索引](<nemotron/sources-index.md>)
* [来源与版本清单](<nemotron/sources/MANIFEST.md>)

</details>

<details markdown="1">
<summary><b>SGLang</b>（5 份）</summary>

**源码分析**

* [SGLang 在线流式请求：入口、取消与缓存收尾](<sglang/online-request-lifecycle.md>)
* [子文档：调度器、RadixAttention / 前缀缓存与 continuous batching](<sglang/scheduler-and-prefix-cache.md>)
* [子文档：SGLang 投机解码路径与 EAGLE 官方实现对照](<sglang/speculative-decoding-path.md>)

**辅助来源**

* [结论与证据范围](<sglang/claim-audit.md>)
* [来源与版本清单](<sglang/sources/MANIFEST.md>)

</details>

<details markdown="1">
<summary><b>this-that-model</b>（1 份）</summary>

**辅助来源**

* [来源与版本清单](<this-that-model/sources/MANIFEST.md>)

</details>

<details markdown="1">
<summary><b>vLLM</b>（5 份）</summary>

**源码分析**

* [子文档：vLLM KV 缓存、块池与前缀复用](<vllm/kv-cache-and-prefix-reuse.md>)
* [vLLM 在线流式请求：从 HTTP 到取消与 KV 回收](<vllm/online-request-lifecycle.md>)
* [子文档：vLLM 调度、投机解码与语法约束的交互](<vllm/scheduling-and-spec-decode.md>)

**辅助来源**

* [结论与证据范围](<vllm/claim-audit.md>)
* [来源与版本清单](<vllm/sources/MANIFEST.md>)

</details>

<!-- SCRIPT:panel-readme END -->

---

<sub>本 README 由 `scripts/library_index.py` 自动生成（`scripts/panels.json` 驱动）；详见[完整索引](<../INDEX.md>)与[研究专题](<../index/by-topic.md>)。</sub>
