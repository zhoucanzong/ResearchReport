# 科学发现的技术谱系

[全库发展历程](../lineages.md) · [跨领域学习路线](../learning-paths.md) · [AI4Science 板块](../../AI4Science/README.md)

科学问题中的模型输出可以是天气状态、候选结构、实验建议或形式证明。它们能获得的反馈差别很大。天气预报可以用历史观测回测，实验候选往往只能验证一小部分，形式证明则有精确定义的检查器。理解这组研究，先判断反馈来自哪里，再判断模型究竟学会了预测、选择还是解释。

```mermaid
flowchart TD
    A["可获得什么反馈"] --> B["历史观测"]
    A --> C["有限的新实验"]
    A --> D["可执行或形式化检查"]
    B --> E["外推、校准与观测偏差"]
    C --> F["候选筛选、实验闭环与独立验证"]
    D --> G["搜索效率与评价器覆盖范围"]
    E --> H["哪些结论还能迁移到新条件"]
    F --> H
    G --> H
```

## 观测科学如何从拟合历史走向分布外检验

**天气与气候。** [GraphCast](../../AI4Science/WeatherClimate/papers/graphcast.md) 的预印本在 2022 年公开，2023 年发表于 Science。它根据近期天气状态滚动预测后续天气场。单个预测场适合检验平均误差，却不能给出不同路径的可能性。[GenCast](../../AI4Science/WeatherClimate/papers/gencast.md) 用生成模型构造集合预报，评价随之扩展到概率校准、空间相关和极端事件。

同期的 [NeuralGCM](../../AI4Science/WeatherClimate/papers/neuralgcm.md) 保留动力学求解并学习部分物理过程，重点延伸到长时间积分的稳定性。[Aurora](../../AI4Science/WeatherClimate/papers/aurora.md) 则研究预训练表示能否迁移到多种地球系统任务。读[天气与气候预测](../../AI4Science/WeatherClimate/report.md)时，先分开短期初值预报、概率分布与长期气候统计。较小的逐日误差无法独自确立气候模拟的可信度。

**天文异常。** 在[天文图像异常发现](../../AI4Science/Astronomy/report.md)中，稀少目标往往没有充足标注。异常检测先按特征空间中的罕见程度排序，再由专家反馈改变候选顺序。[Astronomaly（2023）](../../AI4Science/Astronomy/papers/2309.08660.md)将这一思路扩展到大规模巡天。后续跨巡天问题揭示了它的限制。新的成像条件也能使普通对象显得罕见。候选排序有助于分配专家时间，确认新天体仍需要独立观测。

**神经活动。** [神经活动表征与解码](../../AI4Science/Neuroscience/report.md)中，NDT2（2023）研究跨记录预训练与新会话校准，NDT3 将行为变量和神经信号放在同一序列中建模，TWS（2026）转向以行为事件划分的群体几何。三者保留了不同的跨会话信息。若目标事件的时间已经进入表示，离线解码难度也随之改变。在线控制还引入使用者根据模型输出主动适应的反馈。

**单细胞响应。** [单细胞扰动预测](../../AI4Science/SingleCellPerturbation/report.md)的困难在于观测通常不能给出同一细胞变化前后的配对记录。2026 年 [P2P](../../AI4Science/SingleCellPerturbation/papers/2609.34391-p2p.md) 以跨视图监督处理群体响应，[scEGFlow](../../AI4Science/SingleCellPerturbation/papers/2610.02232-scegflow.md) 以群体分布输运和条件适配描述变化。预测平均表达、亚群构成和单个细胞的反事实命运是不同主张。群体指标改善不能唯一确定个体变化路径。

## 从候选库到生成模型，瓶颈为何移向验证

| 专题 | 研究转折 | 仍需独立回答的问题 |
| --- | --- | --- |
| [材料设计](../../AI4Science/MaterialsDiscovery/report.md) | 2023 年 GNoME 扩大计算筛选范围，[MatterGen](../../AI4Science/MaterialsDiscovery/papers/2312.03687-mattergen.md) 从目标性质出发生成候选，[2026 年实验跟进](../../AI4Science/MaterialsDiscovery/papers/2603.22748-gnome-experiment.md)追踪具体候选 | 计算稳定、实验出现目标相与获得目标性能之间，分别有哪些证据 |
| [抗生素发现](../../AI4Science/AntibioticDiscovery/report.md) | 从[现有候选的筛选与后续解释](../../AI4Science/AntibioticDiscovery/papers/abaucin-screen-to-mechanism.md)到 2024–2026 年的生成研究，候选集合从既有库扩展到模型提出的新对象 | 报告的比例覆盖全部生成结果、入选对象，还是仅覆盖得到测量的样本 |
| [蛋白质与肽结合体设计](../../AI4Science/ProteinDesign/report.md) | [APM（2025）](../../AI4Science/ProteinDesign/papers/2504.13075-apm.md)与 [PepEDiff（2026）](../../AI4Science/ProteinDesign/papers/2601.13327-pepediff.md)选择不同表示，[候选短名单研究](../../AI4Science/ProteinDesign/papers/2608.20755-shortlisting.md)把排序能力单独提出 | 预测结构可信度、实际观测和功能结论处于哪些不同层次 |

这三条线有共同的统计陷阱。若两个生成器分别给出一万和一百万个对象，却都只公布最终入选的一百个，读者看到的结果同时受生成分布、筛选强度与测量覆盖影响。除非保留中间各阶段的分母，不能将末端差异全部归于生成模型。[跨团队验证材料](../../AI4Science/ProteinDesign/papers/2026-bits-to-binders.md)适合从这一角度阅读。

## 自动化何时产生可检验的知识

[化学反应条件优化](../../AI4Science/Chemistry/report.md)从单一任务内利用观测改进下一次选择，扩展到 Taylor 等人（2023）研究的跨任务信息迁移。历史任务可能提供有用先验，也可能在条件变化后产生负迁移。已有文献上的回放与新对象上的前瞻性结果，所能支持的推广范围不同。

[自主实验室](../../AI4Science/AutonomousLabs/report.md)把视角扩展到多轮决策。实验自动执行、算法根据反馈改变选择、系统提出解释并检验替代解释，是三项可独立发展的能力。对读 2024 年的 [Closed-loop Transfer](../../Evaluation/ScientificDiscovery/papers/2024-nature-closed-loop-transfer.md) 与 [AutoSciLab](../../Evaluation/ScientificDiscovery/papers/2412.12347-autoscilab.md)，重点观察作者何时从改进目标数值转向检验可读关系。关于实验延迟、资源预算与结论强度，见[科学评测谱系](evaluation.md)。

## 数学研究为什么能更快获得反馈

[数学与算法发现](../../AI4Science/MathematicalDiscovery/report.md)中，[AI Feynman](../../AI4Science/MathematicalDiscovery/papers/ai-feynman.md) 利用结构先验缩小表达式空间，[FunSearch（2023 年在线发表，2024 年卷期）](../../AI4Science/MathematicalDiscovery/papers/funsearch.md) 则把历史高分程序作为提示的一部分，通过种群保留和外部执行评价积累解法。跨轮改进来自程序选择与复用，不能据此推断语言模型本身经历了参数更新。

[独立实现与跨尺寸检验](../../AI4Science/MathematicalDiscovery/papers/funsearch-reproducibility.md)追问搜索结果能否超出原评价器覆盖的实例。[AlphaProof](../../AI4Science/MathematicalDiscovery/papers/alphaproof.md) 换用形式证明检查器，验收对象变成给定形式命题的证明。检查器对形式对象提供更严格的结论，将自然语言题意正确转成形式命题仍是另一项工作。这与[运筹建模](../../LLM/OperationsResearch/report.md)中求解器只能保证所给模型内的结论相通。
