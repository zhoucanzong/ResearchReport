# 研究发展历程与技术谱系

同一方向的工作常常同时沿几条路线发展。以语言模型为例，检索系统让模型拿到外部资料，长上下文让模型在一次计算中读取更多内容，知识编辑则改变参数对某个事实的响应。三者都可能改善同一道知识题，错误来源和更新代价却不同。

这组分册从库内代表工作追踪研究问题怎样改变。年份优先标示预印本首次公开时间，明确提到会议、期刊或产品时采用对应事件时间。具体阅读版本、消融和原文位置见链接中的报告。并列的技术路线表示可以比较的问题，图中箭头表示正文所述的信息流或问题分解。只有原文明确说明时才把后来的工作视为直接继承。

## 按研究方向进入

| 方向 | 值得追踪的转折 | 建议先读的对照 |
| --- | --- | --- |
| [模型系列](lineages/models.md) | 同一系列怎样分化出基座、推理与生成分支 | 架构变化、训练变化和推理预算各解释什么 |
| [语言模型](lineages/llm.md) | 从学习文本分布到检索、搜索、验证和决策 | 偏好优化与结果奖励，长窗口与外部记忆 |
| [智能体](lineages/agents.md) | 工具调用扩展为能恢复、能验收的长程任务 | 动作选择、执行状态与授权边界 |
| [内容生成](lineages/aigc.md) | 生成目标、压缩表示、骨干和控制接口逐步分离 | 图像编辑的保真度与视频事件的时序 |
| [世界模型与具身控制](lineages/worldmodel.md) | 从预测未来到利用预测选择和调整动作 | 在线规划、想象训练与多机协调 |
| [AI for Science](lineages/ai4science.md) | 从拟合历史和筛选候选到获取新证据 | 分布外预测、前瞻性实验与形式验证 |
| [评测科学](lineages/evaluation.md) | 从单次得分到交互、稳定性与真实发现 | 单次通过、重复成功和未参与选优的独立证据 |
| [训练与推理系统](lineages/infra.md) | 从模型放得下到并发任务能按时完成 | 训练分片、缓存迁移、投机验证与专家通信 |
| [开源实现](lineages/opensource.md) | 论文中的算法如何落实为运行时状态与接口 | 分配、验证、提交、释放与异常恢复 |

## 同一时期，研究者在解决哪些不同问题

### 2017–2020 年，表示与决策逐渐分离

[Transformer](https://arxiv.org/abs/1706.03762) 让序列中的位置通过注意力交换信息。随后 [BERT](https://arxiv.org/abs/1810.04805) 与 [GPT-3](https://arxiv.org/abs/2005.14165) 分别展示了双向表征与自回归上下文学习的不同用途。同期，[世界模型](../WorldModel/WorldModels/report.md)开始系统研究如何压缩观测，再用潜在状态预测后果或学习策略。

两条路线都要选择保留什么信息。语言理解任务可能需要同时读取前后文，控制任务则更关心某种差异是否会改变应当采取的动作。由此可以理解为什么像素重建误差小与动作选择正确有时会分离。

### 2020–2022 年，生成、条件和反馈成为独立的设计选择

[RAG](https://arxiv.org/abs/2005.11401) 把外部文档引入生成，[CLIP](https://arxiv.org/abs/2103.00020) 用图文对应提供共享表示，[潜空间扩散](https://arxiv.org/abs/2112.10752) 将高分辨率生成与压缩表征结合。[InstructGPT](https://arxiv.org/abs/2203.02155) 与 [ReAct](https://arxiv.org/abs/2210.03629) 又分别将人的偏好引入训练、将环境观察引入推理过程。

这里有一个重要分界。训练反馈改变以后面对类似问题时的响应，推理时加入的文档或工具观察可以只影响当前任务。若一次回答纠正了错误，需要先辨认新信息出现在哪一环，才能判断下一次是否还会正确。

### 2023–2024 年，评价单位从模型扩展到系统

[WebArena](../Evaluation/EvaluationScience/papers/2307.13854-webarena.md) 和 [OSWorld](../Evaluation/EvaluationScience/papers/2404.07972-osworld.md) 让模型在可执行环境中改变状态。[机器人 VLA](../WorldModel/EmbodiedVLA/report.md) 研究怎样把视觉语言表示转换为连续控制。与此同时，[分页缓存与阶段分离](lineages/infra.md)把推理成本拆到一次请求的不同环节。

这几条路线汇合时，单次模型调用已经不足以刻画一次完整任务。模型可以每一步都较快，整项任务却因反复观察、等待工具或重算被抢占的历史而超时。模型分数、执行协议和服务目标需要分开报告。

### 2025–2026 年，计算投入能否转化为可信的改进

[推理模型](../LLM/ReasoningModels/report.md)增加候选与验证，[扩散语言模型](../LLM/DiffusionLM/report.md)尝试并行确定多个位置，[投机解码](../Infra/SpeculativeDecoding/report.md)让目标模型批量验收草稿。三者都改变了得到答案所需的计算，却分别面对策略质量、并行依赖和目标分布保持问题。

类似的变化出现在[自主实验室](../AI4Science/AutonomousLabs/report.md)和[科学发现评测](../Evaluation/ScientificDiscovery/report.md)。可以生成更多候选以后，稀缺资源可能变成可靠反馈。只有当新证据能够区分原有的竞争解释，才有理由把优化成绩进一步解释为知识进展。

## 三条跨板块的连续阅读路径

1. **外部知识怎样成为可靠答案。** 从[文档解析](../LLM/DocumentParsing/report.md)的读序与数字错误进入[检索证据稳定性](../LLM/RAG/papers/2612.44877-evidence-fragility.md)，再用[决策模型](../LLM/DecisionModels/report.md)判断证据不足时应继续搜索还是暂缓行动。上游同源错误无法靠增加引用数量消除。
2. **为什么模型生成更快，任务仍然更慢。** 先看[扩散草稿](../Infra/SpeculativeDecoding/papers/2602.06036-dflash.md)，再看[递归状态恢复](../Infra/SpeculativeDecoding/papers/2612.43779-turbodecode.md)与[多调用任务的排队](../Infra/ServingEvaluation/report.md)。对照一次前向、一轮验证和整项任务三个计时单位。
3. **预测何时真正有助于决策。** 从[视频事件保留](../AIGC/VideoGen/topics/code-guided-video.md)进入[多机共享预测](../WorldModel/EmbodiedPlanning/papers/2612.45387-shared-prediction.md)，再读[执行误差怎样用于下一轮](../WorldModel/EmbodiedPlanning/papers/2609.02159-wcd.md)。分别检查能否看见事件、预测能否改善动作，以及真实反馈能否纠正错误。

若已有具体任务，可从[跨领域学习路线](learning-paths.md)按问题查找。需要定位单篇报告可查[研究专题索引](../index/by-topic.md)或[最近更新](../index/recent.md)。
