<div align="center" markdown="1">

# 🌍 WorldModel

**3 条** · 模型怎样预想下一步，机器人怎样根据新画面修正动作。

[← 返回首页](<../README.md>) · [完整索引](<../INDEX.md>) · [发展历程与技术谱系](<../docs/lineages/worldmodel.md>) · [跨领域学习路线](<../docs/learning-paths.md>)

</div>

<!-- SCRIPT:panel-readme START · 由 scripts/library_index.py 生成，勿手改 -->

![Entries](https://img.shields.io/badge/Entries-3-3f51b5?style=flat-square)
![Panel](https://img.shields.io/badge/Panel-WorldModel-9e9e9e?style=flat-square)

## 专题内分析

| 所属报告 | 分册入口 |
| --- | --- |
| 具身预测规划 | [机器人闭环控制：局部规划、动作分段与异步干预](<EmbodiedPlanning/topics/when-to-replan.md>) |
| 机器人视觉语言动作模型（VLA） | [横切专题：动作表征三路线（token / flow matching / diffusion head）](<EmbodiedVLA/topics/action-representation.md>) |
| 机器人视觉语言动作模型（VLA） | [横切专题：机器人闭环控制与 VLA](<EmbodiedVLA/topics/closed-loop-control.md>) |
| 机器人视觉语言动作模型（VLA） | [横切专题：失效边界与部署条件](<EmbodiedVLA/topics/deployment-boundaries.md>) |
| 机器人视觉语言动作模型（VLA） | [横切专题：评测与数据集（真机 vs 仿真、协议、规模与许可）](<EmbodiedVLA/topics/evaluation-and-datasets.md>) |
| 机器人视觉语言动作模型（VLA） | [世界模型怎样把预测变成 VLA 的真实改进？](<EmbodiedVLA/topics/world-model-to-vla-transfer.md>) |
| 世界模型 | [横切专题：环境动力学与动作条件化](<WorldModels/topics/dynamics-and-action-conditioning.md>) |
| 世界模型 | [横切专题：不可比性清单（评测碎片化）](<WorldModels/topics/incomparability-checklist.md>) |
| 世界模型 | [交互式视频世界模型：控制接口、状态记忆与可用证据](<WorldModels/topics/interactive-world-models.md>) |
| 世界模型 | [横切专题：世界模型作训练 / 评测环境](<WorldModels/topics/world-model-as-env.md>) |

[查看研究专题与分析分册](<../index/by-topic.md>)

## 主报告

| 条目 | 报告 | 规模 |
| :-- | :-- | --: |
| **具身预测规划** | [具身预测规划：候选动作的筛选、修订与在线校准](<EmbodiedPlanning/report.md>) | 85 行 |
| **机器人视觉语言动作模型（VLA）** | [EmbodiedVLA 技术专题调研](<EmbodiedVLA/report.md>) | 587 行 |
| **世界模型** | [WorldModels 技术专题调研](<WorldModels/report.md>) | 544 行 |

## 📎 子文档

<details>
<summary><b>具身预测规划</b>（4 份）</summary>

* [τ₀-WM：先检查动作候选，再用预测未来修订策略](<EmbodiedPlanning/papers/2606.01027-tau0-wm.md>) — 56 行 / 6,965 B
* [World-Coherent Decoding：让执行后的真实误差指导下一次候选筛选](<EmbodiedPlanning/papers/2609.02159-wcd.md>) — 58 行 / 7,237 B
* [多机器人协作中的共享预测与局部动作生成](<EmbodiedPlanning/papers/2612.45387-shared-prediction.md>) — 39 行 / 4,032 B
* [机器人闭环控制：局部规划、动作分段与异步干预](<EmbodiedPlanning/topics/when-to-replan.md>) — 54 行 / 5,684 B

</details>

<details>
<summary><b>机器人视觉语言动作模型（VLA）</b>（23 份）</summary>

* [Diffusion Policy：Visuomotor Policy Learning via Action Diffusion（正式分册）](<EmbodiedVLA/papers/2303.04137-diffusion-policy.md>) — 246 行 / 38,592 B
* [RT-2：Vision-Language-Action Models Transfer Web Knowledge to Robotic Control（正式分册）](<EmbodiedVLA/papers/2307.15818-rt2.md>) — 222 行 / 29,179 B
* [Open X-Embodiment: Robotic Learning Datasets and RT-X Models（Open X-Embodiment Collaboration, 2023–2025）](<EmbodiedVLA/papers/2310.08864-open-x-embodiment.md>) — 243 行 / 26,574 B
* [DROID：A Large-Scale In-The-Wild Robot Manipulation Dataset（Khazatsky / Pertsch / Nair et al., 2024–2025）](<EmbodiedVLA/papers/2403.12945-droid.md>) — 229 行 / 22,951 B
* [2405.05941 SIMPLER — Evaluating Real-World Robot Manipulation Policies in Simulation](<EmbodiedVLA/papers/2405.05941-simpler.md>) — 289 行 / 37,844 B
* [OpenVLA: An Open-Source Vision-Language-Action Model（Kim, Pertsch, Karamcheti et al., 2024）](<EmbodiedVLA/papers/2406.09246-openvla.md>) — 252 行 / 28,969 B
* [2410.24164 π0 — A Vision-Language-Action Flow Model for General Robot Control](<EmbodiedVLA/papers/2410.24164-pi0.md>) — 234 行 / 24,313 B
* [2501.09747 FAST — Efficient Action Tokenization for Vision-Language-Action Models](<EmbodiedVLA/papers/2501.09747-fast.md>) — 246 行 / 23,964 B
* [π*0.6 / RECAP：从真实部署经验中学习的 VLA](<EmbodiedVLA/papers/2511.14759-pi-star-0.6-recap.md>) — 68 行 / 8,820 B
* [LingBot-VA：让视频世界模型进入动作生成闭环](<EmbodiedVLA/papers/2601.21998-lingbot-va.md>) — 68 行 / 7,620 B
* [World-VLA-Loop：用近成功样本与内生奖励闭合世界模型—VLA 训练环](<EmbodiedVLA/papers/2602.06508-world-vla-loop.md>) — 74 行 / 10,169 B
* [VLAW：让真实策略轨迹校准世界模型，再用想象数据改进 VLA](<EmbodiedVLA/papers/2602.12063-vlaw.md>) — 69 行 / 9,444 B
* [WoVR：把世界模型变成可控的 VLA 强化学习模拟器](<EmbodiedVLA/papers/2602.13977-wovr.md>) — 75 行 / 14,446 B
* [VLCP：在单个 episode 内重写失败的控制代码](<EmbodiedVLA/papers/2608.16978-vlcp.md>) — 69 行 / 7,029 B
* [SimVLA：用合成监督训练移动操作 VLA，并迁移到真机](<EmbodiedVLA/papers/2610.11248-simvla.md>) — 82 行 / 13,582 B
* [Grounded-Dreamer：用物理校验把视频世界模型变成机器人训练数据](<EmbodiedVLA/papers/2610.13164-grounded-dreamer.md>) — 45 行 / 5,945 B
* [sources/CANDIDATES.md](<EmbodiedVLA/sources/CANDIDATES.md>) — 182 行 / 22,830 B
* [sources/MANIFEST.md](<EmbodiedVLA/sources/MANIFEST.md>) — 108 行 / 19,934 B
* [横切专题：动作表征三路线（token / flow matching / diffusion head）](<EmbodiedVLA/topics/action-representation.md>) — 175 行 / 14,305 B
* [横切专题：机器人闭环控制与 VLA](<EmbodiedVLA/topics/closed-loop-control.md>) — 110 行 / 16,751 B
* [横切专题：失效边界与部署条件](<EmbodiedVLA/topics/deployment-boundaries.md>) — 154 行 / 12,115 B
* [横切专题：评测与数据集（真机 vs 仿真、协议、规模与许可）](<EmbodiedVLA/topics/evaluation-and-datasets.md>) — 166 行 / 15,913 B
* [世界模型怎样把预测变成 VLA 的真实改进？](<EmbodiedVLA/topics/world-model-to-vla-transfer.md>) — 50 行 / 10,098 B

</details>

<details>
<summary><b>世界模型</b>（18 份）</summary>

* [World Models（Ha & Schmidhuber, 2018）](<WorldModels/papers/1803.10122-world-models.md>) — 206 行 / 15,578 B
* [PlaNet: Learning Latent Dynamics for Planning from Pixels（Hafner et al., 2019）](<WorldModels/papers/1811.04551-planet.md>) — 204 行 / 13,762 B
* [MuZero：学得隐动力学如何支撑搜索规划](<WorldModels/papers/1911.08265-muzero.md>) — 100 行 / 7,780 B
* [Dreamer: Dream to Control, Learning Behaviors by Latent Imagination（Hafner et al., 2019）](<WorldModels/papers/1912.01603-dreamer.md>) — 208 行 / 12,686 B
* [DreamerV3: Mastering Diverse Domains through World Models（Hafner et al., 2023）](<WorldModels/papers/2301.04104-dreamerv3.md>) — 214 行 / 13,148 B
* [UniSim: Learning Interactive Real-World Simulators（Yang et al., 2023）](<WorldModels/papers/2310.06114-unisim.md>) — 206 行 / 13,348 B
* [V-JEPA: Revisiting Feature Prediction for Learning Visual Representations from Video（Bardes et al., 2024）](<WorldModels/papers/2404.08471-vjepa.md>) — 206 行 / 11,471 B
* [GameNGen: Diffusion Models Are Real-Time Game Engines（Valevski et al., 2024）](<WorldModels/papers/2408.14837-gamengen.md>) — 204 行 / 11,946 B
* [Physics-IQ: Do generative video models understand physical principles?（2025）](<WorldModels/papers/2501.09038-physics-iq.md>) — 206 行 / 12,991 B
* [VBench-2.0: Advancing Video Generation Benchmark Suite for Intrinsic Faithfulness（2025）](<WorldModels/papers/2503.21755-vbench-2.md>) — 206 行 / 11,671 B
* [World-in-Context：把视角、动作与相机路径放进同一个交互上下文](<WorldModels/papers/2610.33169-world-in-context.md>) — 49 行 / 6,018 B
* [sources/CANDIDATES.md](<WorldModels/sources/CANDIDATES.md>) — 63 行 / 6,676 B
* [sources/MANIFEST.md](<WorldModels/sources/MANIFEST.md>) — 30 行 / 4,329 B
* [sources/genie4-official-release.md](<WorldModels/sources/genie4-official-release.md>) — 30 行 / 4,232 B
* [横切专题：环境动力学与动作条件化](<WorldModels/topics/dynamics-and-action-conditioning.md>) — 175 行 / 14,079 B
* [横切专题：不可比性清单（评测碎片化）](<WorldModels/topics/incomparability-checklist.md>) — 174 行 / 13,264 B
* [交互式视频世界模型：控制接口、状态记忆与可用证据](<WorldModels/topics/interactive-world-models.md>) — 99 行 / 10,808 B
* [横切专题：世界模型作训练 / 评测环境](<WorldModels/topics/world-model-as-env.md>) — 153 行 / 13,254 B

</details>

<!-- SCRIPT:panel-readme END -->

---

<sub>本 README 由 `scripts/library_index.py` 自动生成（`scripts/panels.json` 驱动）；完整索引见 [INDEX.md](<../INDEX.md>) 与 [index/](<../index/>)。</sub>
