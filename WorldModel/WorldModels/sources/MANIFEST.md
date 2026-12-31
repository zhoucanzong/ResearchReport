# 原文清单 · WorldModels

> 本仓库**只存清单与我们的精读分册**（`papers/*.md`），**不存论文全文**（PDF 或转出的 markdown 都不入库）。
> 需要回看原文时：按下面的 arXiv 链接现取；本地缓存可选（`.paper-cache/<id>@<版本>/`），缓存同样不入库。

| # | 分册（我们的精读） | arXiv ID | 版本 | 日期 | 标题（arXiv 元数据，逐条核实） | 第一作者（核实） | license | 去哪找原文 |
| --: | :-- | :-- | :-- | :-- | :-- | :-- | :-- | :-- |
| 1 | [`papers/1803.10122-world-models.md`](<../papers/1803.10122-world-models.md>) | 1803.10122 | v1 | 2018-03-27 | World Models（通称 World Models） | Ha, David | 未核实 | https://arxiv.org/abs/1803.10122 |
| 2 | [`papers/1811.04551-planet.md`](<../papers/1811.04551-planet.md>) | 1811.04551 | v1 | 2018-11-12 | Learning Latent Dynamics for Planning from Pixels（通称 PlaNet） | Hafner, Danijar | 未核实 | https://arxiv.org/abs/1811.04551 |
| 3 | [`papers/1911.08265-muzero.md`](<../papers/1911.08265-muzero.md>) | 1911.08265 | v2 | 2020-02-21（v1 2019-11-19） | Mastering Atari, Go, Chess and Shogi by Planning with a Learned Model（通称 MuZero） | Schrittwieser, Julian | 未核实 | https://arxiv.org/html/1911.08265v2 |
| 4 | [`papers/1912.01603-dreamer.md`](<../papers/1912.01603-dreamer.md>) | 1912.01603 | v1 | 2019-12-03 | Dream to Control: Learning Behaviors by Latent Imagination（通称 Dreamer） | Hafner, Danijar | 未核实 | https://arxiv.org/abs/1912.01603 |
| 5 | [`papers/2301.04104-dreamerv3.md`](<../papers/2301.04104-dreamerv3.md>) | 2301.04104 | v1 | 2023-01-10 | Mastering Diverse Domains through World Models（通称 DreamerV3） | Hafner, Danijar | 未核实 | https://arxiv.org/abs/2301.04104 |
| 6 | [`papers/2310.06114-unisim.md`](<../papers/2310.06114-unisim.md>) | 2310.06114 | v1 | 2023-10-09 | Learning Interactive Real-World Simulators（通称 UniSim） | Yang, Sherry | 未核实 | https://arxiv.org/abs/2310.06114 |
| 7 | [`papers/2404.08471-vjepa.md`](<../papers/2404.08471-vjepa.md>) | 2404.08471 | v1 | 2024-02-15 | Revisiting Feature Prediction for Learning Visual Representations from Video（通称 V-JEPA） | Bardes, Adrien | 未核实 | https://arxiv.org/abs/2404.08471 |
| 8 | [`papers/2408.14837-gamengen.md`](<../papers/2408.14837-gamengen.md>) | 2408.14837 | v2 | 2025-04-24（v1 2024-08-27） | Diffusion Models Are Real-Time Game Engines（通称 GameNGen） | Valevski, Dani | 未核实 | https://arxiv.org/abs/2408.14837 |
| 9 | [`papers/2501.09038-physics-iq.md`](<../papers/2501.09038-physics-iq.md>) | 2501.09038 | v1 | 2025-01-14 | Do generative video models understand physical principles?（通称 Physics-IQ） | Motamed, Saman | 未核实 | https://arxiv.org/abs/2501.09038 |
| 10 | [`papers/2503.21755-vbench-2.md`](<../papers/2503.21755-vbench-2.md>) | 2503.21755 | v1 | 2025-03-27 | VBench-2.0: Advancing Video Generation Benchmark Suite for Intrinsic Faithfulness | Zheng, Dian | 未核实 | https://arxiv.org/abs/2503.21755 |
| 11 | [World-in-Context](../papers/2610.33169-world-in-context.md) | 2610.33169 | v1 | 2026-10-23 | World-in-Context: Interactive Video World Modeling with In-Context Conditioning | Chen, Harold Haodong | CC BY 4.0 | [§§3–6、表 1 与表 2](https://arxiv.org/html/2610.33169v1) |
| 12 | [交互对比与环境记忆](../papers/2612.48619-interaction-contrast.md) | 2612.48619 | v1 | 2026-12-30 | Prediction Error Is Not Change: What Teaches a World Model to Notice That the World Changed | Garg, Shubh | arXiv 非独占分发许可 | [§§3–9、表 2 和表 6](https://arxiv.org/html/2612.48619v1) |
| 13 | [Dual-Sim](../papers/2612.48815-dual-sim.md) | 2612.48815 | v1 | 2026-12-30 | Dual-Sim: Interlocked Physical-Generative World Simulator for Robotic Manipulation | Gao, Chen | arXiv 非独占分发许可 | [§§3–4、附录 A.8](https://arxiv.org/html/2612.48815v1) |

## 说明

1. **版本与日期**以本轮抓取的正文（arXiv HTML 版）为准；同一论文的后续版本可能修改结论，引用具体数字时请以本表版本为准。
2. **标题与第一作者**已于本轮**逐条回查 arXiv 元数据**（`arxiv.org/abs/<id>` 的 `citation_author`）；括号内为社区通称，便于检索。**完整作者列表**未逐字核对，正式引用请回查原文。
3. **license 一栏默认"未核实"**：arXiv 上多为「永久非独占许可」，**不授予再分发权**；因此本仓库不存全文。若将来要入库某篇正文，须先逐篇核清许可并单独标注。
4. **本地缓存（可选、不入库）**：`.paper-cache/<arXiv-ID>@<版本>/`，内含 `meta.json`（标题/作者/版本/日期/license/SHA256/抓取命令）。**本清单不依赖缓存存在**。

## 官方发布材料（非论文）

| 来源 | 日期 / 类型 | 阅读笔记 | 证据边界 |
|---|---|---|---|
| [Genie 4: A new generation of world simulation](https://deepmind.google/blog/genie-4-a-new-generation-of-world-simulation/) | Google DeepMind 官方博客，2026-10-27 | [Genie 4 官方发布材料读法](genie4-official-release.md) | 官方能力主张与失效说明；无技术报告、权重或量化评测 |
