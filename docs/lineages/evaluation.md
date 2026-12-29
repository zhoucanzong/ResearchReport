# 评测方法的技术谱系

[全库发展历程](../lineages.md) · [跨领域学习路线](../learning-paths.md) · [Evaluation 板块](../../Evaluation/README.md)

评测史上反复出现一个问题。研究者希望判断的能力变了，原有分数却仍然很容易计算。固定题库适合比较指定分布上的回答，开放生成需要评价多种合理答案，交互系统又要检查动作在外部世界留下了什么。每次扩展都增加了证据，同时引入新的误差来源。

## 从固定答案到开放回答

固定答案或可执行测试提供了清晰的判据，难点在于测试样本能否代表目标能力。题目进入训练语料会造成直接污染。即使没有重复样本，团队长期依据同一排行榜修改模型，也会逐渐适应这套测试。后来出现的动态更新基准试图减轻这类风险，但不同月份的题目难度也可能变化。对读[评测科学](../../Evaluation/EvaluationScience/report.md)中的 HELM 与 LiveBench，前者强调多个场景与指标，后者更关注题目更新与可判定性。

[MT-Bench 与 Chatbot Arena（2023）](https://arxiv.org/abs/2306.05685) 将研究扩展到开放回答。成对偏好允许多个答案同时合理，评价却会随答案位置、长度、风格和评判者变化。若一个方法在自动裁判下取胜，交换答案顺序、按任务分层并对照人工偏好，能帮助判断优势来自内容还是评分协议。

[评测结论的敏感性](../../Evaluation/EvaluationScience/topics/when-the-winner-changes.md)进一步比较检索预算与参考答案。限制两边看到相同长度的材料，控制的是读取量。限制两边同样多次检索，控制的是获取证据的机会。两项对照可能产生相反的排序，因为它们检验不同的资源约束。

## 从单次回答到可恢复的交互环境

```mermaid
flowchart TD
    Q["回答是否正确"] --> S["环境终态是否符合需求"]
    S --> P["执行过程是否满足约束"]
    S --> R["重新开始能否稳定完成"]
    P --> T["可否迁移到新的真实条件"]
    R --> T
```

| 代表转折 | 新增的证据 | 仍可能漏掉什么 |
| --- | --- | --- |
| [WebArena（2023）](../../Evaluation/EvaluationScience/papers/2307.13854-webarena.md) | 检查真实网站式环境的状态或回答，允许多条操作路径 | 检查器是否覆盖等价终态和任务变体 |
| [OSWorld（2024）](../../Evaluation/EvaluationScience/papers/2404.07972-osworld.md) | 恢复桌面环境，核查跨应用操作结果 | 界面版本、权限与初始文件差异 |
| [τ-bench（2024）](../../Evaluation/EvaluationScience/papers/2406.12045-tau-bench.md) | 加入多轮用户交互，考察独立重复尝试能否都成功 | 用户模拟是否代表真实沟通，最终数据库是否暴露所有违规操作 |
| [OSWorld 2.0（2026）](../../Agents/ComputerUse/papers/2606.29537-osworld2.md) | 扩展到更完整的工作流 | 工具权限与可用接口变化可能带来额外优势 |

重复试验有两个常被混读的目标。允许若干次尝试、至少有一次成功，适用于存在可靠筛选器的候选生成。要求多次独立尝试都成功，更接近无人值守下的稳定性。对同一批结果，两种口径会给出截然不同的判断。应先说明失败后能否重试、谁识别成功，以及操作是否可逆。

## 评价器进入训练以后

同一个评分器可以充当训练奖励、候选选择器和最终裁判。重复使用使模型有机会学到评分器的偏差。2023 年的[过程监督](../../LLM/ReinforcementLearning/papers/2305.20050-prm800k.md)让错误更容易定位，2025 年的[推理验证研究](../../LLM/ReinforcementLearning/papers/2506.14245-rlvr-correct-reasoning.md)则追问结果正确时推理是否也正确。2026 年的[训练奖励审计](../../LLM/ReinforcementLearning/report.md)进一步将日志中的评分与实际参数更新分开。

检索任务也有类似的证据依赖。多条看似独立的引用可能都来自同一份文档。[证据稳定性研究](../../LLM/RAG/papers/2612.44877-evidence-fragility.md)将同源材料合并，再观察补充不同来源后答案是否改变。这里评价的是声明过的追加搜索路径。它不能代替对客观事实的独立核查。

## 科学发现为何需要另一套验收

[科学发现评测](../../Evaluation/ScientificDiscovery/report.md)将研究对象分为回顾性解释、代理目标优化、前瞻性预测与干预验证。DiscoveryBench 一类数据集可以检查模型能否从给定数据提出假说，无法直接说明它能否在现实资源约束下选择并完成下一项实验。

2024 年的 [AutoSciLab](../../Evaluation/ScientificDiscovery/papers/2412.12347-autoscilab.md) 研究从优化过程中提取可读关系，[Closed-loop Transfer](../../Evaluation/ScientificDiscovery/papers/2024-nature-closed-loop-transfer.md)进一步展示如何提出解释并用新的证据检验。后续[科学智能体评测](../../Evaluation/ScientificDiscovery/topics/scientific-agent-evidence.md)又将等待、失败和实验预算纳入判断。一个能快速处理已有数据的系统，在新证据需要长时间等待时，决策优劣可能完全不同。

贯穿这些工作的判断原则是先找出结论依赖的最弱环节。若声称能力可以迁移，应查看未参与调参的任务。若声称过程可靠，应检查重复执行与中间行为。若声称发现了机制，则应寻找能够区分竞争解释的新证据。
