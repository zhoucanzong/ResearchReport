# 世界模型与具身控制的技术谱系

[全库发展历程](../lineages.md) · [跨领域学习路线](../learning-paths.md) · [WorldModel 板块](../../WorldModel/README.md)

世界模型研究中的“预测未来”可以服务于三种目的。预测可以用来在线比较动作，也可以在训练期间提供经验，还可以作为策略内部的表征监督。三种用途要求保留的信息不同。能够生成逼真的画面，仍不足以判断两个动作中哪一个更好。

## 2018–2023 年，模型与规划如何分工

[World Models（2018）](../../WorldModel/WorldModels/papers/1803.10122-world-models.md) 把视觉压缩、潜在状态演化和控制器分开，使策略可以利用低维历史信息。[PlaNet](../../WorldModel/WorldModels/papers/1811.04551-planet.md) 在潜在空间展开多个候选动作序列，比较预测回报，只执行前面的动作，再根据真实观察重新规划。这种滚动规划能修正一部分预测误差，但每次决策都要支付搜索成本。

同在 2019 年公开的两条路线把计算放到了不同位置。[Dreamer](../../WorldModel/WorldModels/papers/1912.01603-dreamer.md) 通过想象轨迹学习策略和价值，将一部分决策成本提前到训练阶段。[MuZero](../../WorldModel/WorldModels/papers/1911.08265-muzero.md) 则保留在线树搜索，要求潜在动力学能预测支持搜索所需的奖励、价值与策略。潜在表示无需重建每个像素，也就不能单凭这些任务结果推断它适合任意视觉预测。

```mermaid
flowchart TD
    A["学习状态如何变化"] --> B["在线比较候选动作"]
    A --> C["训练期想象轨迹"]
    A --> D["预测场景或视觉特征"]
    B --> E["PlaNet 滚动规划与 MuZero 搜索"]
    C --> F["Dreamer 系列策略学习"]
    D --> G["可交互模拟与协作表征"]
    E --> H["用真实执行检验动作排序"]
    F --> H
    G --> H
```

[DreamerV3](../../WorldModel/WorldModels/papers/2301.04104-dreamerv3.md)把研究推进到多类环境中能否使用一套相对稳定的训练设置。与之并行，[UniSim](../../WorldModel/WorldModels/papers/2310.06114-unisim.md) 探索根据不同形式的动作生成后果。[世界模型主报告](../../WorldModel/WorldModels/report.md)解释了从特定决策任务到可交互模拟时，为什么必须增加对不同动作输入的检验。

## 2023–2025 年，机器人先要有可执行的动作表示

[Diffusion Policy](../../WorldModel/EmbodiedVLA/papers/2303.04137-diffusion-policy.md) 用条件去噪表示多种可能的连续动作序列，适合处理演示中存在多条合理路径的情形。[RT-2](../../WorldModel/EmbodiedVLA/papers/2307.15818-rt2.md) 则将动作表示接入视觉语言模型，重点研究语义迁移。两者的核心差异在于一条关注具体现象怎样形成连续轨迹，另一条关注语义知识怎样参与动作选择。

[Open X-Embodiment](../../WorldModel/EmbodiedVLA/papers/2310.08864-open-x-embodiment.md) 与 [DROID](../../WorldModel/EmbodiedVLA/papers/2403.12945-droid.md) 扩大跨设备或跨环境的数据覆盖。数据多样性让迁移成为可能，也引入相机、动作坐标与控制频率的差异。进入[机器人 VLA 主报告](../../WorldModel/EmbodiedVLA/report.md)后，可以沿三种接口对读。

| 代表方法 | 设计变化 | 留下的约束 |
| --- | --- | --- |
| [OpenVLA（2024）](../../WorldModel/EmbodiedVLA/papers/2406.09246-openvla.md) | 把离散动作接到开放视觉语言模型上 | 动作精度、序列长度与控制速率相互牵制 |
| [π₀（2024）](../../WorldModel/EmbodiedVLA/papers/2410.24164-pi0.md) | 用流匹配动作模块生成连续动作段 | 动作段内的协调性与新观测到达后的响应速度需要权衡 |
| [FAST（2025）](../../WorldModel/EmbodiedVLA/papers/2501.09747-fast.md) | 压缩动作信号后再编码为离散序列 | 需要检查短暂接触和快速变化是否在压缩中丢失 |

## 2025–2026 年，怎样证明预测真的改善控制

[Physics-IQ](../../WorldModel/WorldModels/papers/2501.09038-physics-iq.md) 把物理后续变化置于可比较条件下。[SIMPLER](../../WorldModel/EmbodiedVLA/papers/2405.05941-simpler.md) 追问模拟环境中的策略排序与真实设备表现是否对应。前者检验预测，后者检验评价环境，两者都无法取代执行候选动作后的真实反馈。

进入[具身预测规划](../../WorldModel/EmbodiedPlanning/report.md)，三篇工作呈现了世界模型进入控制回路的不同位置。

1. [τ₀-WM](../../WorldModel/EmbodiedPlanning/papers/2606.01027-tau0-wm.md) 先用低成本信号筛选动作，再按需模拟并修订。其收益取决于便宜的筛选器会不会提前淘汰正确动作。
2. [World-Coherent Decoding](../../WorldModel/EmbodiedPlanning/papers/2609.02159-wcd.md) 利用执行后预测与现实的偏差，更新对后续候选的判断。可预测的动作也可能没有推进任务，因此仍要检查进展。
3. [共享预测与局部控制](../../WorldModel/EmbodiedPlanning/papers/2612.45387-shared-prediction.md) 将未来特征用作多机协调监督。执行时共享预测，让各自的策略生成动作，避免对所有联合动作逐一展开。仿真消融支持这一分工，真实异步设备上的有效性仍有限定。

最后读[闭环控制与重规划](../../WorldModel/EmbodiedPlanning/topics/when-to-replan.md)。预测跨度、一次生成的动作段长度与重新读取传感器的间隔是三个不同的时间量。系统可以预测很远，却因连续执行过多动作而无法及时修正。
