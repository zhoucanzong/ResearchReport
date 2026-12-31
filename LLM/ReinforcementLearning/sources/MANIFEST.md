# Sources Manifest — LLM Reinforcement Learning

S1–S18 为 2026 年 10 月的专题材料。后续研究按固定原文版本和使用范围列出。

| ID | 固定版本 / 日期 | 许可 | 来源与定位 | 使用范围 / 缓存 |
|---|---|---|---|---|
| S1 | arXiv:2403.08635v1 / 2024-03-13 | arXiv HTML 标示 CC BY 4.0 | [HTML](https://arxiv.org/html/2403.08635v1), §3–6, Table 1–2, Appendix B.1 | 深读在线偏好机制及摘要结果；PDF `2403.08635.pdf`, SHA256 `09fb1dda73b459930af5a88efdc1c8ce965b51465f2e4d23f731e32069ae9f7c` |
| S2 | arXiv:2502.01456v2 / 2025-09-26 | CC BY-NC-ND 4.0 | [HTML](https://arxiv.org/html/2502.01456v2), §2–5, Table 1, Algorithm 1, Appendix A | 深读 PRIME 机制、七基准实验和 limitation；PDF `2502.01456.pdf`, SHA256 `b9b0d4ee041d5f21dec9489a67582e3775c3900a61bad979814522ab8b3faef6` |
| S3 | arXiv:2502.01600v3 / 2025-03-08 | CC BY-NC-ND 4.0 | [HTML](https://arxiv.org/html/2502.01600v3), §4–5, Table 1–2, Appendix E | 深读 LOOP 长时序 agent 更新；PDF `2502.01600.pdf`, SHA256 `632efe95b1d8c4ea09b66734e3fc5088ed994cbe8da021fc4d17f749f5be59dd` |
| S4 | arXiv:2411.02337v3 / 2025-01-27 | CC BY-NC-SA 4.0 | [HTML](https://arxiv.org/html/2411.02337v3), §2–3, Table 1, Figure 5 | 原文选读 WebRL 课程、ORM、KL 与回放；PDF `2411.02337.pdf`, SHA256 `79a93b02cca5586d9e3e2742c5af53f683c632dc0eaed3b7bf87f53daaa2d462` |
| S5 | arXiv:2505.16421v2 / 2025-10-08 | arXiv HTML 标示 arXiv.org perpetual non-exclusive license | [HTML](https://arxiv.org/html/2505.16421v2), §2–3, Table 2, Figure 4 | 原文选读多轮 GRPO、BC 消融和 WebArena-Lite 评测；PDF `2505.16421.pdf`, SHA256 `d71d94da517b6b024e95ee53e5f56a09ed26fc5e56d2dfc9b87a794086001447` |
| S6 | arXiv:2604.15149v1 / 2026-04-16 | CC BY 4.0 | [HTML](https://arxiv.org/html/2604.15149v1), §1、§4、Appendix C | verifier gaming / 同构扰动测试及 extensional/isomorphic reward 对照；用于失败模式选读，不做全面精读 |
| S7 | arXiv:2608.00220v2 / 2026-09-29 | arXiv abs 页面 | [Abstract](https://arxiv.org/abs/2608.00220v2) | support reshaping 及 Qwen3-8B-Base / IFEval 数字仅按 v2 摘要核对，正文数值未逐项复算 |
| S8 | arXiv:2506.14245v2 / 2025-10-02; ICLR 2026 | CC BY 4.0 (arXiv) | [HTML v2](https://arxiv.org/html/2506.14245v2), §§3–6, Figures 2–6, Appendix A.3–A.7; ICLR [proceedings](https://proceedings.iclr.cc/paper_files/paper/2026/hash/517f9b9c227b9dd51dba4560f37165ed-Abstract-Conference.html) | **本轮深读**：Theorem 1 条件 `α>β`、CoT-Pass@K 与 Pass@K 区别、Qwen/DAPO 数学结果及数据集/judge反例。PDF SHA256 `e4bac6e2e35f5f436f74370d33c16fd8b2923be8c2ba2bfc80f95c3f5589faa1`，仓库外 `/tmp`；paper-cache 无匹配 |
| S9 | arXiv:2509.08755v1 / 2025-09-10 | arXiv 页面 | [HTML](https://arxiv.org/html/2509.08755v1) | AgentGym-RL 多环境、逐步扩展交互长度候选；主文未复核数表 |
| S10 | arXiv:2606.02031v2 / 2026-06-04 | arXiv.org perpetual non-exclusive license | [HTML](https://arxiv.org/html/2606.02031v2), §4–5, Table 2–4 | 原文选读真实网页视觉 agent 在线 RL、judge 设计与 reward hacking ablation；未缓存 PDF |
| S11 | arXiv:2412.16145v2 / 2024-12-25 | arXiv 页面 | [OREO](https://arxiv.org/abs/2412.16145v2) | 离线多步推理 RL 候选；摘要确认，正文未读 |
| S12 | arXiv:2402.03300v3 / 2024-02-06 | arXiv 页面 | [DeepSeekMath](https://arxiv.org/html/2402.03300v3), §4.1 | GRPO 来源论文；报告避免重述已在 Alignment 涵盖的算法推导 |
| S13 | arXiv:2503.14476v1 / 2025-03-18 | arXiv 页面 | [DAPO](https://arxiv.org/html/2503.14476v1), §3–4 | Alignment 已有 DAPO 四项设计、原文核对和消融，不再重复 |
| S14 | arXiv:2504.05118v1 / 2025-04-07 | arXiv 页面 | [VAPO](https://arxiv.org/html/2504.05118v1), §4–5 | Alignment 已有长链 critic/GAE 和长度异质奖励阅读，不再重复 |
| S15 | arXiv:2609.35677v1 / 2026-09-28 | CC BY 4.0 | [PDF v1](https://arxiv.org/pdf/2609.35677v1), §§2–6, Appendix A.1–A.2, D.3; Figures 1–7, Tables 1–6 | 固定 verifier 下的 reward/correctness 动力学、训练日志不可辨识性与 projected audit correction；Qwen2-0.5B 结果仅来自 12 位规则替换任务。缓存 `2609.35677v1.pdf`，SHA-256 `a3269d4b386b4c12268e861a91af7901a1f97cfddd4fb9e22825f993b9beef3b` |
| S16 | arXiv:2609.01354v1 / 2026-09-01 | arXiv.org perpetual non-exclusive distribution license | [HTML v1](https://arxiv.org/html/2609.01354v1), §§2–5, Tables 1–8, Figures 1–3 | 四种开源答案 verifier、43 类变换、14 strata、307,420 verdicts；验证器实现审计，不包含 downstream RLVR training。缓存 `2609.01354v1.pdf`，SHA-256 `bec99c27b3efd0f88a4ee57ada0492370984cf6efe2afc27fd87910178657ce7` |
| S17 | Lightman et al., *Let's Verify Step by Step*, arXiv 2305.20050v1 / 2023-05-31; ICLR 2024 | arXiv v1 | [HTML v1](https://arxiv.org/html/2305.20050v1), §§2.3–2.4（固定生成器、step labels）；Appendix B/D（PRM800K 收集和标注）；§3 Figure 3（Best-of-1860）；§4.1 Figure 4（同轨迹小规模监督比较）；§5 Table 1（224 个 OOD STEM 问题）；§6.3（污染边界） | **本轮精读**并修订 `LLM/ReasoningModels/report.md` 中“PRM 通常用 MCTS 生成轨迹”的错误概括。固定生成 + 人工步标注；PRM 主动筛高分错答而非树搜索。Best-of-N 评终局答案选择，不等于直接步骤定位准确率。PDF SHA256 `9188e20a6ad06576068e18a3000a6e8ec85255a9ce2f34e4d496f4d07151c639`，仓库外 `/tmp`；paper-cache 无匹配 |
| S18 | Wang et al., *The Lessons of Developing Process Reward Models in Mathematical Reasoning*, arXiv 2501.07301v2 / 2025-06-05 | arXiv v2 | [HTML v2](https://arxiv.org/html/2501.07301v2), §§2.1, 3.1.2, 3.2, Tables 3–5; §4.2, §5.6, Limitations; v2 includes explicit CE/MSE objectives and updated table numbering | **本轮精读**：MC continuation labels estimate future solvability, not step truth. On same policy, BoN-8 answer accuracy (MC/judge/human) and ProcessBench step-localization F1 have different rankings. No calibration metric; authors say best use of PRM in RL remains open. PDF SHA256 `07c71a7f12b7b15ad012624d755b7b9c053b0ff77c1c9b4c5cb44032034a13b3`, `/tmp/prm-lessons`; paper-cache 无匹配 |

## 参考解与验证器的适用条件

2027 年 1 月 1 日使用 `researcher deep` 与 `paper-fetcher` 研读以下固定版本。训练机制、消融与限制见关联精读。

- [FS-OPSD v1](https://arxiv.org/html/2612.42611v1) 第 3 节、表 1、3、5 与附录 E。[参考解的使用位置](../papers/2612.42611-fs-opsd.md)。
- [Cui 与 Wang v1](https://arxiv.org/html/2612.20932v1) 表 1、实验 E1–E2。比较策略正确率与错误答案获准的概率。
- [Steinbrecher 等 v1](https://arxiv.org/html/2612.24033v1) 命题 1、第 5–7 节、附录 E。[初始混淆矩阵与梯度几何](../../Alignment/papers/2612.24033-gradient-geometry.md)。

## 审计与限制

- 2026-10-23 使用本机 canonical `claim_audit.py` 检查主报告及精读分册；本批新增 S8/S17/S18 的逐篇 audit 文件位于本地 `.rehearsal/audit/`。主报告的全篇强主张仍未全部回源；mechanical missing-nearby-path flags 是导航提示，不等于事实错误或事实通过。脚本不识别外部 URL、论文表格定位或论据语义；各新增数字仍以 MANIFEST 固定版本的人工原文核对为依据，未独立复现。
- 本轮运行 canonical claim audit：RL 主报告 16 条高影响声明/2 条机械缺邻近路径提示；S17 精读 1/1（唯一提示是标题行）、S18 0/0、S8 1/0。ReasoningModels 全文审计 43/40，说明此次仅修订其 PRM 小节，不代表该大报告其他段落已完成逐项审查。上述计数不是事实通过率。

## 获取与版本记录

- `paper-fetcher` 搜索用于发现偏好学习、PRIME、agent RL、process reward 与 RLVR 机制候选；元数据和 PDF 下载后，结论回到固定版 HTML/PDF 核对。
- PaperFetcher 将 S1–S5、S15–S16 写入仓库外共享 cache；本批 S8、S17、S18 的 PDFs 暂存于各自 `/tmp` 研究目录，paper-cache 未命中且未写入。网页 HTML/PDF 为主要核查入口，摘要字段不替代全文定位。
- 本轮未训练/复现算法。所有结果数字都是论文作者报告；开放可下载代码不等于本轮运行过作者代码。
- 早期材料使用 `researcher deep` 与 `paper-fetcher` 阅读。候选范围见 [CANDIDATES](CANDIDATES.md)。

### 2026-10-23 Process-reward and implicit-RLVR reading batch

- Used `researcher` / `paper-fetcher` for fixed-version reading of S8, S17 and S18. S8 v2 PDF SHA-256 `e4bac6e2e35f5f436f74370d33c16fd8b2923be8c2ba2bfc80f95c3f5589faa1`; S17 v1 PDF SHA-256 `9188e20a6ad06576068e18a3000a6e8ec85255a9ce2f34e4d496f4d07151c639`; S18 v2 PDF SHA-256 `07c71a7f12b7b15ad012624d755b7b9c053b0ff77c1c9b4c5cb44032034a13b3`. All are temporary `/tmp` files; shared paper-cache had no match and was not modified.
- Cross-checked S18 v1→v2 only for label protocol, main tables and limitations. Core values were stable; v2 adds explicit hard/soft label losses and states PRM-in-RL best practice is unresolved. Use v2 table numbering and counts.
- Corrected the ReasoningModels MCTS statement: the cited PRM800K study samples from a fixed generator and uses current-PRM active selection of high-scoring wrong-answer traces; it does not use MCTS to generate training traces.
- No model training, inference, API call or benchmark rerun. All source results remain author-reported.
