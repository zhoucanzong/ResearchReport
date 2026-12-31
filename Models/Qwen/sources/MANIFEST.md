# Qwen 研究来源

## 混合注意力与草稿复用

2026-12-31 采用 `researcher deep` 与 `paper-fetcher` 阅读下列原文。结构比较使用各模型卡的 Model Overview，消融结果对应论文中指明的实验模型。

| 一手来源 | 适用范围 |
|---|---|
| [Qwen3.5-35B-A3B](https://huggingface.co/Qwen/Qwen3.5-35B-A3B/blob/2508b2437e382c605eb0fc52b83f5545960f6b4a/README.md)、[Qwen3.8-Flash-Next](https://huggingface.co/Qwen/Qwen3.8-Flash-Next/blob/812d96e10a0dd82b69d749e68693698cf6c36daa/README.md)、[Qwen4-35B-A3B](https://huggingface.co/Qwen/Qwen4-35B-A3B/blob/c93e56b88723044caa5fb44d752795e41f7a0cc8/README.md) | 固定版语言主干层数、检索预算、专家和独立嵌入参数 |
| [Qiu 等，2608.30320v1](https://arxiv.org/html/2608.30320v1) | [精读](../papers/2608.30320-qwen38-next.md)对应 §2.1 式（1）至（20）、表 1–4、图 5–6，§§2.2–2.3 和 §3.3 图 12 |
| [Gu 等，2612.38694v2](https://arxiv.org/html/2612.38694v2#A5.SS6) | 附录 E.6 表 13 的四头线性近似，使用 Qwen3.8-Flash-Next |
| [Zhang 等，2612.42290v1](https://arxiv.org/html/2612.42290v1#S2.SS2) | DSpine2 对 Qwen4-35B-A3B 做的干预，图 3、附录 A.1 |

## 音频时间定位与独立部署分析

- [Qwen-Audio-3.1-Captioner v1](https://arxiv.org/html/2612.14740v1)，§3.1–3.3、§4.3、表 3。分窗记录、共享时间轴、重叠召回和精确率对照见[精读](../papers/2612.14740-qwen-audio-31-captioner.md)。
- [Qwen4 单卡部署分析 v1](https://arxiv.org/html/2612.17856v1)，§4、表 3–4。独立作者在 H100 NVL 上的同引擎开关对照，限于所测负载与配置。

## Omni 后训练的定向研究

2026-10-23 的研究以 Qwen2.5-Omni 为主要实验对象，[候选记录](CANDIDATES.md)与[论文精读](../papers/2610.02819-text-centric-omni.md)保留该研究的来源范围。

### 固定原文与读取范围

| 来源 | 固定身份 / 许可 | 全文锚点 |
|---|---|---|
| Cheng et al., [Text-Centric Post-Training for Omni-Modal Reasoning](https://arxiv.org/abs/2610.02819v1) | arXiv `2610.02819v1`，2026-10-02 05:08:25 UTC 提交；版本页提供 arXiv non-exclusive distribution license；预印本 | 官方 v1 PDF 全文 28 页；重点核对 §3.1–3.2/Fig. 2，§4.1–4.2，§5.1–5.5/Tables 2–6，§6。摘要、版本历史与许可以固定版本页/PDF首页为准。 |

原文由 `paper-fetcher` 定位，按 arXiv v1 全文阅读。

### 原文关键对照

- Table 2：Qwen2.5-Omni-7B 推理 Macro Avg. 39.80→49.39，几何均值相对改进 +25.83%；文本 SFT→GRPO 预算为 0.505B input tokens、284.17 GPU-hours，完整音视频 SFT→GRPO 为 1.306B、654.52 GPU-hours（节省 61.3% tokens、56.6% GPU-hours）。
- Table 5：文本 SFT→GRPO 后感知 Macro Avg. 77.37→76.41（下降 0.96）；论文报告几何均值变化 −1.25%。
- Table 6：减少数据音视频 GRPO 的共享输入预算 0.122B tokens、82.7 GPU-hours；相对完整音视频 GRPO 输入 token 减少约 90%。文本 SFT→GRPO 后接该步骤，推理几何均值提升 +24.15%，为 25.83% 的 93.5%；感知 Macro Avg. 为 78.50。
- Table 3：Qwen2.5-Omni-3B、Qwen3-Omni-30B-A3B 与 Gemma-4 结果支持跨设置的方向性观察，但训练对照不同；没有把这些结果合并成统一效果量。

### 解释边界

以上均为作者实验；没有独立复跑训练或评测。主要分阶段结果来自 Qwen2.5-Omni-7B 和有限基准，宏平均/几何平均不代表真实任务全覆盖。梯度投影是局部诊断而非能力模块分离证明。作者报告的训练预算不等于生产硬件成本。不得将结果写成 Qwen3.5-Omni 等后续型号的训练配方或内部训练事实。
