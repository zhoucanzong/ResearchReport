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
| 机器人视觉语言动作模型（VLA） | [动作表征与生成：从逐维分箱到整段轨迹建模](<EmbodiedVLA/topics/action-representation.md>) |
| 机器人视觉语言动作模型（VLA） | [横切专题：机器人闭环控制与 VLA](<EmbodiedVLA/topics/closed-loop-control.md>) |
| 机器人视觉语言动作模型（VLA） | [VLA 的闭环执行与失效边界](<EmbodiedVLA/topics/deployment-boundaries.md>) |
| 机器人视觉语言动作模型（VLA） | [VLA 的数据与评测：从示范覆盖到真机策略排序](<EmbodiedVLA/topics/evaluation-and-datasets.md>) |
| 机器人视觉语言动作模型（VLA） | [世界模型怎样把预测变成 VLA 的真实改进？](<EmbodiedVLA/topics/world-model-to-vla-transfer.md>) |
| 世界模型 | [横切专题：环境动力学与动作条件化](<WorldModels/topics/dynamics-and-action-conditioning.md>) |
| 世界模型 | [横切专题：不可比性清单（评测碎片化）](<WorldModels/topics/incomparability-checklist.md>) |
| 世界模型 | [交互式视频世界模型：控制接口、状态记忆与可用证据](<WorldModels/topics/interactive-world-models.md>) |
| 世界模型 | [世界模型作为训练与评测环境：预测误差如何改变动作选择](<WorldModels/topics/world-model-as-env.md>) |

[查看研究专题与分析分册](<../index/by-topic.md>)

## 主报告

| 条目 | 报告 | 规模 |
| :-- | :-- | --: |
| **具身预测规划** | [具身预测规划：候选动作的筛选、修订与在线校准](<EmbodiedPlanning/report.md>) | 103 行 |
| **机器人视觉语言动作模型（VLA）** | [视觉语言动作模型的动作表征、训练与闭环控制](<EmbodiedVLA/report.md>) | 446 行 |
| **世界模型** | [世界模型的预测目标、想象训练与交互环境](<WorldModels/report.md>) | 419 行 |

## 📎 子文档

<details markdown="1">
<summary><b>具身预测规划</b>（4 份）</summary>

**跨论文综合**

* [机器人闭环控制：局部规划、动作分段与异步干预](<EmbodiedPlanning/topics/when-to-replan.md>)

**论文精读**

* [τ₀-WM：先检查动作候选，再用预测未来修订策略](<EmbodiedPlanning/papers/2606.01027-tau0-wm.md>)
* [World-Coherent Decoding：让执行后的真实误差指导下一次候选筛选](<EmbodiedPlanning/papers/2609.02159-wcd.md>)
* [多机器人协作中的共享预测与局部动作生成](<EmbodiedPlanning/papers/2612.45387-shared-prediction.md>)

</details>

<details markdown="1">
<summary><b>机器人视觉语言动作模型（VLA）</b>（26 份）</summary>

**跨论文综合**

* [动作表征与生成：从逐维分箱到整段轨迹建模](<EmbodiedVLA/topics/action-representation.md>)
* [横切专题：机器人闭环控制与 VLA](<EmbodiedVLA/topics/closed-loop-control.md>)
* [VLA 的闭环执行与失效边界](<EmbodiedVLA/topics/deployment-boundaries.md>)
* [VLA 的数据与评测：从示范覆盖到真机策略排序](<EmbodiedVLA/topics/evaluation-and-datasets.md>)
* [世界模型怎样把预测变成 VLA 的真实改进？](<EmbodiedVLA/topics/world-model-to-vla-transfer.md>)

**论文精读**

* [Diffusion Policy：Visuomotor Policy Learning via Action Diffusion（正式分册）](<EmbodiedVLA/papers/2303.04137-diffusion-policy.md>)
* [RT-2：Vision-Language-Action Models Transfer Web Knowledge to Robotic Control（正式分册）](<EmbodiedVLA/papers/2307.15818-rt2.md>)
* [Open X-Embodiment: Robotic Learning Datasets and RT-X Models（Open X-Embodiment Collaboration, 2023–2025）](<EmbodiedVLA/papers/2310.08864-open-x-embodiment.md>)
* [DROID：A Large-Scale In-The-Wild Robot Manipulation Dataset（Khazatsky / Pertsch / Nair et al., 2024–2025）](<EmbodiedVLA/papers/2403.12945-droid.md>)
* [2405.05941 SIMPLER — Evaluating Real-World Robot Manipulation Policies in Simulation](<EmbodiedVLA/papers/2405.05941-simpler.md>)
* [OpenVLA: An Open-Source Vision-Language-Action Model（Kim, Pertsch, Karamcheti et al., 2024）](<EmbodiedVLA/papers/2406.09246-openvla.md>)
* [2410.24164 π0 — A Vision-Language-Action Flow Model for General Robot Control](<EmbodiedVLA/papers/2410.24164-pi0.md>)
* [2501.09747 FAST — Efficient Action Tokenization for Vision-Language-Action Models](<EmbodiedVLA/papers/2501.09747-fast.md>)
* [π*0.6 / RECAP：从真实部署经验中学习的 VLA](<EmbodiedVLA/papers/2511.14759-pi-star-0.6-recap.md>)
* [LingBot-VA：让视频世界模型进入动作生成闭环](<EmbodiedVLA/papers/2601.21998-lingbot-va.md>)
* [World-VLA-Loop：用近成功样本与内生奖励闭合世界模型—VLA 训练环](<EmbodiedVLA/papers/2602.06508-world-vla-loop.md>)
* [VLAW：让真实策略轨迹校准世界模型，再用想象数据改进 VLA](<EmbodiedVLA/papers/2602.12063-vlaw.md>)
* [WoVR：把世界模型变成可控的 VLA 强化学习模拟器](<EmbodiedVLA/papers/2602.13977-wovr.md>)
* [VLCP：在单个 episode 内重写失败的控制代码](<EmbodiedVLA/papers/2608.16978-vlcp.md>)
* [SimVLA：用合成监督训练移动操作 VLA，并迁移到真机](<EmbodiedVLA/papers/2610.11248-simvla.md>)
* [Grounded-Dreamer：用物理校验把视频世界模型变成机器人训练数据](<EmbodiedVLA/papers/2610.13164-grounded-dreamer.md>)
* [SparseSpec 如何区分有效的具身推理与可复用的历史文字](<EmbodiedVLA/papers/2612.32213-sparsespec.md>)
* [AsyncRUA 如何将下一步指令的预测、核对与机器人运动重叠](<EmbodiedVLA/papers/2612.35234-asyncrua.md>)
* [CR-VLA：视频压缩误差如何进入远程机器人的动作回路](<EmbodiedVLA/papers/2612.48262-cr-vla.md>)

**辅助来源**

* [选文依据与范围](<EmbodiedVLA/sources/CANDIDATES.md>)
* [来源与版本清单](<EmbodiedVLA/sources/MANIFEST.md>)

</details>

<details markdown="1">
<summary><b>世界模型</b>（21 份）</summary>

**跨论文综合**

* [横切专题：环境动力学与动作条件化](<WorldModels/topics/dynamics-and-action-conditioning.md>)
* [横切专题：不可比性清单（评测碎片化）](<WorldModels/topics/incomparability-checklist.md>)
* [交互式视频世界模型：控制接口、状态记忆与可用证据](<WorldModels/topics/interactive-world-models.md>)
* [世界模型作为训练与评测环境：预测误差如何改变动作选择](<WorldModels/topics/world-model-as-env.md>)

**论文精读**

* [World Models（Ha & Schmidhuber, 2018）](<WorldModels/papers/1803.10122-world-models.md>)
* [PlaNet: Learning Latent Dynamics for Planning from Pixels（Hafner et al., 2019）](<WorldModels/papers/1811.04551-planet.md>)
* [MuZero：学得隐动力学如何支撑搜索规划](<WorldModels/papers/1911.08265-muzero.md>)
* [Dreamer: Dream to Control, Learning Behaviors by Latent Imagination（Hafner et al., 2019）](<WorldModels/papers/1912.01603-dreamer.md>)
* [DreamerV3: Mastering Diverse Domains through World Models（Hafner et al., 2023）](<WorldModels/papers/2301.04104-dreamerv3.md>)
* [UniSim: Learning Interactive Real-World Simulators（Yang et al., 2023）](<WorldModels/papers/2310.06114-unisim.md>)
* [V-JEPA: Revisiting Feature Prediction for Learning Visual Representations from Video（Bardes et al., 2024）](<WorldModels/papers/2404.08471-vjepa.md>)
* [GameNGen: Diffusion Models Are Real-Time Game Engines（Valevski et al., 2024）](<WorldModels/papers/2408.14837-gamengen.md>)
* [Physics-IQ: Do generative video models understand physical principles?（2025）](<WorldModels/papers/2501.09038-physics-iq.md>)
* [VBench-2.0: Advancing Video Generation Benchmark Suite for Intrinsic Faithfulness（2025）](<WorldModels/papers/2503.21755-vbench-2.md>)
* [World-in-Context：把视角、动作与相机路径放进同一个交互上下文](<WorldModels/papers/2610.33169-world-in-context.md>)
* [TwoPass 如何在固定去噪预算内复用动作条件视频的预测](<WorldModels/papers/2611.25553-twopass.md>)
* [世界模型的预测残差何时能够指示环境变化](<WorldModels/papers/2612.48619-interaction-contrast.md>)
* [Dual-Sim：用机器人运动学约束视频与本体状态的联合生成](<WorldModels/papers/2612.48815-dual-sim.md>)

**辅助来源**

* [选文依据与范围](<WorldModels/sources/CANDIDATES.md>)
* [来源与版本清单](<WorldModels/sources/MANIFEST.md>)
* [Genie 4 官方发布材料：实时交互、音频与机制边界](<WorldModels/sources/genie4-official-release.md>)

</details>

<!-- SCRIPT:panel-readme END -->

---

<sub>本 README 由 `scripts/library_index.py` 自动生成（`scripts/panels.json` 驱动）；详见[完整索引](<../INDEX.md>)与[研究专题](<../index/by-topic.md>)。</sub>
