# Astronomy source manifest

DECaLS 星系图像中的主动异常排序、跨巡天迁移与模拟观测设计。Astronomaly 的原始记录截至 2026-10-23，2027-01-01 补入 Digital Tycho。

| Source | 固定身份 / 版本 / 许可证 | 阅读锚点 | 本文使用及边界 |
| :-- | :-- | :-- | :-- |
| [Digital Tycho](https://arxiv.org/html/2612.40894v1) | Chen 等，2612.40894v1（2026-12-22） | §2.1，图 1、3–4，式（4），§§4–5.1 与表 1 | [精读](../papers/2612.40894-digital-tycho.md)。模拟望远镜中的主动观测、周期混叠与作用规律判别。固定案例与随机评测的反馈方式不同，均基于合成系统。 |
| [Astronomaly at scale: searching for anomalies amongst 4 million galaxies](https://doi.org/10.1093/mnras/stae496) | Verlon Etsebeth et al., *MNRAS* 529(1), 732–747 (2024); online 2024-02-22; DOI `10.1093/mnras/stae496`; 期刊全文标示 **CC BY 4.0**。与固定版本相配的 arXiv `2309.08660v2`，修订日期 2024-03-29；该 arXiv 页面记录 arXiv non-exclusive distribution license（这与期刊许可分别记录）。 | 期刊正文 §§2.1–2.3、3.1–3.3、4.1–4.3、5；Figs. 2–9；Tables 1–4；Appendix A–B。arXiv abs 页确认 v2 日期及期刊版本。 | 主证据。近 390 万 DECaLS 图像排序和候选输出；评估集对比主动学习与 iForest。8 个强透镜候选中仅 3 个此前未发现，且未由本论文独立确认；目录切割已漏掉大量已知透镜。逐篇证据见 [papers/2309.08660.md](../papers/2309.08660.md)。 |
| [Astronomaly: Personalised Active Anomaly Detection in Astronomical Data](https://doi.org/10.1016/j.ascom.2021.100481) | Michelle Lochner & Bruce A. Bassett, *Astronomy and Computing* 36 (2021), 100481; arXiv `2010.11202v2`, revised 2021-10-06; arXiv license 为 non-exclusive distribution grant。本文记录的是 arXiv 权限，未在本轮核验出版社版本许可。 | arXiv v2 abstract 与 journal reference；论文 §§3–5、Galaxy Zoo / simulated-data results。 | 框架前史：把人类兴趣标签整合进异常排序，并在首 100 个浏览对象中报告约两倍有趣异常。只作方法背景，未将其玩具/较小数据测试与 DECaLS 规模结果合并。 |
| [A Hitchhiker's Guide to Anomaly Detection with Astronomaly](https://arxiv.org/abs/2201.10189) | Michelle Lochner & Bruce A. Bassett, arXiv `2201.10189v1`, submitted 2022-01-25；arXiv non-exclusive distribution license；未核实期刊发表记录。 | arXiv abstract 与正文框架说明。 | PaperFetcher 返回的相关指南候选。保留在候选池，未作实证证据；其教程定位与 2021 原始框架论文有重叠。 |

## 研究依据

采用 researcher deep 和 paper-fetcher 定位原始工作。DECaLS 案例以 MNRAS 正文及对应 arXiv v2 为依据，Digital Tycho 采用固定 v1 全文。模拟系统的真实参数可由评测方读取，真实星系目录的候选状态则沿用原作者的文献核对结果。
