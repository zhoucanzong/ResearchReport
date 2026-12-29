# 智能体的技术谱系

[全库发展历程](../lineages.md) · [跨领域学习路线](../learning-paths.md) · [Agents 板块](../../Agents/README.md)

智能体研究的一个重要变化是评判对象逐渐扩大。早期工作检验模型能否在合适的位置选择动作，后续研究需要追踪动作如何改变环境、结果是否满足目标，以及一次失败会不会留下不可逆的影响。这也解释了为什么工具使用、长程记忆、执行框架与安全不能用同一个成功率概括。

## 2022–2023 年，动作怎样进入语言模型

[SayCan](https://arxiv.org/abs/2204.01691) 用语言模型判断一项技能是否有助于任务，再用技能价值估计判断机器人在当前状态下能否做成。这里有两个评分来源，一项动作在语义上完全合理，也可能因物体位置而无法执行。

[ReAct](https://arxiv.org/abs/2210.03629) 把环境观察写回上下文，让后续推理能够修订原先的行动计划。[Toolformer](https://arxiv.org/abs/2302.04761) 则用工具返回值能否改善后续文本预测来筛选训练样本。两篇可在[智能体系统主报告](../../Agents/AgentSystems/report.md)中对读。工具能帮助预测下文，是学习调用时机的一种监督。任务是否完成还要检查环境中的状态变化。

```mermaid
flowchart TD
    A["选择下一步动作"] --> B["如何表示环境"]
    A --> C["执行后怎样修订"]
    A --> D["是否有权执行"]
    B --> E["网页、桌面与代码仓库"]
    C --> F["轨迹记忆、技能、恢复与等待"]
    D --> G["数据来源、授权与副作用"]
    E --> H["检查任务终态与关键中间事件"]
    F --> H
    G --> H
```

## 两类工作环境带来不同的验证困难

[电脑使用](../../Agents/ComputerUse/report.md)从 Mind2Web（2023）的网页动作选择，走向 [WebArena（2023）](../../Evaluation/EvaluationScience/papers/2307.13854-webarena.md) 的可执行网站和 [OSWorld（2024）](../../Evaluation/EvaluationScience/papers/2404.07972-osworld.md) 的桌面任务。这里改变了错误传播方式。离线预测下一次点击，通常可以继续使用正确的历史。真实操作点错以后，模型看到的下一屏已经改变。

2026 年，[OSWorld 2.0](../../Agents/ComputerUse/papers/2606.29537-osworld2.md)进一步考察完整工作流，[WeaveBench](../../Agents/ComputerUse/papers/2606.09426-weavebench.md)研究图形界面与命令行、代码之间的切换。允许代码直接处理文件可以缩短动作序列，也改变了被测能力。比较前要确认两套系统是否都能访问底层文件与相同工具。

[软件工程智能体](../../Agents/SoftwareEngineeringAgents/report.md)有另一种优势，环境可执行测试。[SWE-bench](../../Agents/SoftwareEngineeringAgents/papers/eval-swe-bench.md) 将真实仓库问题与测试结合。2024 年的 [SWE-agent](../../Agents/SoftwareEngineeringAgents/papers/loop-swe-agent.md) 强调模型与仓库交互的界面，[Agentless](../../Agents/SoftwareEngineeringAgents/papers/loop-agentless.md)则把定位、修补和筛选分阶段约束。前者允许根据意外情况改变计划，后者减少无效探索。

测试同时也限定了证据强度。[SWE-Gym](../../Agents/SoftwareEngineeringAgents/papers/train-swe-gym.md) 等工作把可执行环境用作经验来源，[SWE-Proof（2026）](../../Agents/SoftwareEngineeringAgents/papers/eval-swe-proof.md)进一步要求机器检查证明。测试通过说明检查过的行为符合预期，形式证明扩大了可覆盖的输入范围，结论仍由规格决定。遗漏需求不会因证明通过自行补全。

## 从记住过去到中断后继续

[Generative Agents（2023）](https://arxiv.org/abs/2304.03442) 从经历中检索记忆并形成反思，Voyager 将成功经验保存成可复用技能。前者保存与当前决策相关的材料，后者让已有动作过程可以再次执行。把一段经历写进长期记忆，还要考虑[授权和删除](../../Agents/AgentSystems/topics/memory-consent-and-deletion.md)。

到 2026 年，[长程可靠性](../../Agents/AgentSystems/topics/long-horizon-reliability.md)逐渐把“记得任务”拆成几个可分别观察的条件。

| 故障位置 | 代表工作 | 能保留什么 |
| --- | --- | --- |
| 错误已经发生，最终失败原因不明 | [AgentRx](../../Agents/AgentSystems/papers/2602.02475-agentrx.md) | 从轨迹定位关键错误，为修复提供依据 |
| 推理状态和文件状态已经分离 | [AgentRewind](../../Agents/AgentSystems/papers/2608.14380-agentrewind.md) | 同步恢复上下文与受控工作区，外部操作另行处理 |
| 任务需要等待尚未到来的事件 | [TriggerDSL](../../Agents/AgentSystems/papers/2612.45175-triggerdsl.md) | 保留唤醒条件与未交付事件，分辨重复投递和真实的多次变化 |

恢复点只能覆盖被记录的状态。若外部操作已生效，回到先前上下文可能让模型再次发出相同请求。此时应转读 [DeepSeek Harness 的工具结果持久化](../../OpenSource/DeepSeekHarness/topics/tool-effect-durability.md)，区分工具实际执行、结果被记录和模型读到结果三个时刻。

## 从结果验收到动作授权

[工具 Agent 安全](../../Agents/AgentSecurity/report.md)是上述闭环的并行约束。2024 年 [AgentDojo](../../Agents/AgentSecurity/papers/2406.13352-agentdojo.md) 把正常任务效用和恶意内容对执行的影响放入同一环境。2025 年 [CaMeL](../../Agents/AgentSecurity/papers/2503.18813-camel.md) 通过分离控制与不可信数据来约束执行。2026 年 [ARGUS](../../Agents/AgentSecurity/papers/2605.03378-argus.md)则审查具体动作的参数来源及其与任务的关系。

规则越早固定，越容易检查哪些动作可能发生，但对临时出现的新信息适应较差。执行时根据新证据判断，更依赖检查器能否理解参数含义。读完这条线，再看[评测谱系](evaluation.md)中的重复成功与过程证据。一个系统可能完成指定任务，同时执行了额外的未授权动作。
