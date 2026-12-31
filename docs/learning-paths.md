# 跨领域学习路线

如果想先了解一个方向经历了哪些转折，可读[研究发展历程与技术谱系](lineages.md)。其中按时期和板块区分方法继承、同期分支与实验边界。

各条路线按研究问题组织，连接主报告、代表论文和开源实现。适合先从一个方向了解基本方法，再沿相邻专题比较它们的假设、评测条件和失效方式。

- **模型与系统**涵盖训练、智能体、生成与推理效率（路线 1–5）。
- **能力与机制**涵盖内容生成、科学发现、模型解释、实时交互与知识更新（路线 6–10）。
- **决策与验证**涵盖机器人控制、评测可靠性、观测偏差与运筹优化（路线 11–14）。

## 跨领域案例：长文档分析中的误差传播

扫描文档的版本比对涉及四个可以分别评测的环节。一个付款日期错误，可能源于字符识别、表格行列错位或条款归属判断。仅根据生成结果很难区分这些原因。

| 环节 | 研究问题 | 建议阅读 |
|---|---|---|
| 视觉表示与解析 | 如何保留字符、表格结构和原始位置？ | [视觉语言模型](../LLM/VLM/report.md)、[文档解析](../LLM/DocumentParsing/report.md)、[OCR 错误分级与检测](../LLM/DocumentParsing/topics/ocr-errors-that-look-right.md) |
| 证据检索与阅读 | 附件是否被召回，日期能否正确关联到对应条款？ | [检索增强生成](../LLM/RAG/report.md)、[长上下文](../LLM/LongContext/report.md) |
| 生成效率 | 复用已有计算后，仍需验证或刷新哪些状态？ | [长上下文投机解码](../Infra/SpeculativeDecoding/topics/long-context-drafting.md)、[扩散模型的词元提交与缓存刷新](../LLM/DiffusionLM/topics/when-to-commit-and-refresh.md) |
| 操作与留存 | 如何区分生成草稿、授权发送和删除留存资料？ | [智能体系统](../Agents/AgentSystems/report.md)、[记忆授权与删除](../Agents/AgentSystems/topics/memory-consent-and-deletion.md) |

检验生成加速时，目标通常是保持给定模型的输出行为。检验文档分析时，参照是原始文件及其语义。两项实验即使使用相同输入，也不能共用一个正确性结论。

## 1. 能力形成：预训练、后训练与测试时计算

- [训练数据策展](../LLM/TrainingData/report.md)和[语料配比](../LLM/TrainingData/topics/data-mixture.md)比较样本筛选、去重与分组方式。[合成数据与自训练](../LLM/SyntheticData/report.md)进一步讨论如何扩展任务来源。实际模型可对照 [DeepSeek](../Models/DeepSeek/report.md) 和 [MiMo](../Models/MiMo/report.md) 披露的训练方法。
- [模型对齐](../LLM/Alignment/report.md)讨论偏好如何进入目标函数。[强化学习](../LLM/ReinforcementLearning/report.md)讨论策略根据哪些轨迹更新。Rubrics as Selectors 展示了奖励函数保持不变时，样本选择仍能改变学习方向。
- [推理模型与测试时计算](../LLM/ReasoningModels/report.md)讨论固定权重下的采样与搜索。[测试时学习与适应](../LLM/TestTimeAdaptation/report.md)则考察推理期间的参数或状态更新。比较时要说明更新发生在哪里、何时重置。

以长上下文为例，[RoPE-Filter](../LLM/LongContext/papers/2612.45342-rope-filter.md) 将位置编码与训练样本选择联系起来。比较同一文档在远距离信息受到削弱前后的预测难度，可以筛出模型已经学会利用的跨段依赖。

## 2. 智能体：任务执行、恢复与权限管理

[智能体技术谱系](lineages/agents.md)梳理了取证、规划、学习与协作的演进。[智能体系统](../Agents/AgentSystems/report.md)将这些机制放回同一次任务，讨论执行前可见的信息、动作产生的环境变化，以及验收时需要的证据。

**从一次行动到连续决策**　[规划与搜索](../Agents/AgentPlanning/report.md)比较取得新观测后再决策、预先安排依赖关系和试验多条路径的条件。[工具使用与技能学习](../Agents/ToolLearning/report.md)追踪动作怎样从单个接口扩展为可复用程序，再由[智能体记忆](../Agents/AgentMemory/report.md)解释跨步骤、跨会话的信息怎样影响下一次选择。

**从一次成败到策略更新**　[智能体训练与信用分配](../Agents/AgentTraining/report.md)研究只有最终奖励时怎样判断哪些早期动作值得保留。与[多智能体协作](../Agents/MultiAgent/report.md)对读，可以区分模型学到了新的选择方式，还是运行时通过分工和额外观测取得了更好的结果。[人机协作与需求澄清](../Agents/HumanAgentCollaboration/report.md)把观察范围扩展到用户一侧，分析需求的变化和双方持有的操作权限。

**用真实任务理解验收**　[深度研究智能体](../Agents/DeepResearch/report.md)需要核对报告中的每项关键论断与来源，[软件工程 Agent](../Agents/SoftwareEngineeringAgents/report.md)通过补丁、测试与反例检查代码行为，[电脑使用 Agent](../Agents/ComputerUse/report.md)还要辨认界面提示与真实任务状态的差别。三者都可能遇到部分完成的工作，恢复前先要确认早期动作究竟改变了什么。

**执行恢复与权限管理**　[长程任务可靠性](../Agents/AgentSystems/topics/long-horizon-reliability.md)讨论工具结果不确定时怎样恢复。[TriggerDSL](../Agents/AgentSystems/papers/2612.45175-triggerdsl.md)区分业务事件发生两次与同一事件投递两次，二者对重放和去重有相反的要求。[模型安全](../LLM/ModelSafety/report.md)讨论模型对输入的响应，[工具 Agent 安全](../Agents/AgentSecurity/report.md)讨论哪些外部动作可以被授权执行。

**开源实现**　从 [DeepSeek Harness](../OpenSource/DeepSeekHarness/report.md) 进入[上下文压缩](../OpenSource/DeepSeekHarness/compaction-and-bundles.md)和[工具执行结果的持久化](../OpenSource/DeepSeekHarness/topics/tool-effect-durability.md)。对照 [Harness²](../OpenSource/Harness2/report.md) 与 [RSIHub](../OpenSource/RSIHub/report.md)，分析允许系统优化自身时如何保持评测独立。

## 3. 扩散生成与投机解码的正确性条件

[扩散语言模型](../LLM/DiffusionLM/report.md)可以并行预测多个位置，部分方法允许先确定句尾。[投机解码](../Infra/SpeculativeDecoding/report.md)若由自回归模型负责验收，就必须考虑前缀依赖。某个位置被拒绝后，其余候选原先依赖的前缀已经改变。

[扩散草稿与目标模型](../Infra/SpeculativeDecoding/topics/diffusion-drafters.md)比较这两种机制的组合方式。实现案例有 [Nemotron](../OpenSource/nemotron/report.md) 和 [LLaDA3.0-Live](../LLM/RealtimeMultimodal/papers/2612.44721-llada-live.md)。进一步阅读[跨模型草稿复用](../Infra/SpeculativeDecoding/topics/draft-reuse-and-verification.md)，区分词元边界对齐、表示迁移和输出分布保持。

进一步比较正确性的含义。[扩散语言模型的奖励与蒸馏](../LLM/DiffusionLM/topics/agentic-rl-and-gibbs-alignment.md)中，d3LLM-v2 研究减少去噪步骤后能否维持任务表现。[Gumbo](../Infra/SpeculativeDecoding/papers/2612.44440-gumbo.md) 要求即使树被剪枝，输出仍服从给定的目标分布。前者由实验比较，后者需要抽样机制的证明。

## 4. 推理系统：专家路由、缓存与多请求调度

1. [混合专家模型](../LLM/MoE/report.md)决定每个词元由哪些专家处理。[MoE 执行](../Infra/MoEExecution/report.md)解释路由如何影响通信和负载均衡，具体实现见 [DeepInfer](../OpenSource/DeepInfer/report.md)。
2. [KV 缓存与预填充、解码分离](../Infra/KVCachePD/report.md)讨论已计算状态的复用与传输。对照 [vLLM](../OpenSource/vllm/report.md) 的[调度与抢占](../OpenSource/vllm/scheduling-and-spec-decode.md)和 [SGLang](../OpenSource/sglang/report.md) 的[投机执行路径](../OpenSource/sglang/speculative-decoding-path.md)，追踪未采纳候选占用的资源何时释放。
3. [在线服务与评测](../Infra/ServingEvaluation/report.md)将单次调用扩展到完整任务。Cardea 的实验说明，汇总请求必须等待并行分支结束，在缓存压力下，排队位置也会影响任务能否按时完成。

沿投机验证继续追踪状态的去向。[TurboDecode](../Infra/SpeculativeDecoding/papers/2612.43779-turbodecode.md) 解释只接受候选前缀时怎样恢复递归矩阵。[PanoSpec](../Infra/SpeculativeDecoding/papers/2612.42594-panospec.md) 解释显卡已有近似缓存时，还需从主机补传哪些信息。

## 5. 训练状态分片与低精度表示

[训练基础设施](../Infra/TrainingInfra/report.md)区分参数、梯度、优化器状态与中间激活。结合 [FSDP 原论文](../Infra/TrainingInfra/papers/2304.11277-pytorch-fsdp.md)理解分片状态何时聚合，再对照 FSDP2、GPipe 和 1F1B，分析峰值显存为何取决于多个对象同时驻留的时间。

[量化](../Infra/QuantizationEdge/report.md)则从数值表示减少存储和访存。比较 GPTQ、AWQ 与低精度训练时，需要分别检查权重、激活和随上下文增长的 KV 缓存，以及实际执行内核能否利用压缩后的格式。

## 6. 内容生成：表示、条件控制与编辑保真度

[图像生成](../AIGC/ImageGeneration/report.md)给出整体框架，[扩散模型](../AIGC/DiffusionModels/report.md)解释训练目标与采样，[DiT](../AIGC/DiT/report.md)解释去噪网络的结构。随后比较[条件控制](../AIGC/ControllableGen/report.md)与[图像编辑](../AIGC/ImageEditing/report.md)。后者除了满足新条件，还须保留输入中没有要求改变的内容。

[AIGC 学习地图](aigc-learning-path.md)将同一问题扩展到视频时序、音画同步和三维几何。对照 [OpenAI](../Models/OpenAI-Gen/report.md) 与 [Google](../Models/Google-Gen/report.md) 的系列报告时，注意区分论文披露的机制与产品演示呈现的行为。

[代码引导的视频生成](../AIGC/VideoGen/topics/code-guided-video.md)把条件遵循拆成三个可以分别检查的问题。程序是否执行了指定事件，相机是否拍到了关键时刻，生成视频是否保留了正确顺序？

## 7. 科学发现：候选生成、实验反馈与机制检验

[材料发现](../AI4Science/MaterialsDiscovery/report.md)区分计算筛选、样品鉴定和性质测量。[化学反应优化](../AI4Science/Chemistry/report.md)与[自主实验室](../AI4Science/AutonomousLabs/report.md)讨论上一轮实验如何影响下一轮选择。

延伸到[蛋白质与肽结合体设计](../AI4Science/ProteinDesign/report.md)、[抗生素发现](../AI4Science/AntibioticDiscovery/report.md)和[单细胞扰动预测](../AI4Science/SingleCellPerturbation/report.md)时，重点比较各领域采用的验证对象与证据标准。最后读[科学发现的评测](../Evaluation/ScientificDiscovery/report.md)与[科学 Agent 评测](../Evaluation/ScientificDiscovery/topics/scientific-agent-evidence.md)，理解代理查询、真实测量和反馈延迟对实验结论的影响。

## 8. 机制可解释性：上下文学习与因果干预

[上下文学习电路](../LLM/MechanisticInterpretability/papers/2611.05344-in-context-learning-circuit.md)使用临时指定的分类标签，研究模型如何写入并读出示例中的映射关系。回到[机制可解释性](../LLM/MechanisticInterpretability/report.md)，区分与任务相关的内部特征、干预后影响预测的计算路径和足以解释完整行为的机制。可对照 [Claude 的研究案例](../Models/Claude/report.md)分析多条计算路径可能带来的解释歧义。

## 9. 实时多模态：全双工语音与轮次控制

[实时多模态交互](../LLM/RealtimeMultimodal/report.md)中，[Moshi](../LLM/RealtimeMultimodal/papers/duplex-moshi.md)研究并行语音流，[TurnFSM](../LLM/RealtimeMultimodal/papers/duplex-turnfsm.md)处理轮次边界。[Live 与 Tango](../LLM/RealtimeMultimodal/papers/2612.44721-llada-live.md)进一步区分已生成、已提交和已播放的内容。

对照 [Qwen Omni](../Models/Qwen/report.md) 与[音频生成](../AIGC/AudioGen/report.md)，理解语言决策与语音合成的分工。[全双工评测](../LLM/RealtimeMultimodal/papers/eval-full-duplex-bench.md)分别记录用户打断后的停播延迟和用户说完后的重新响应延迟。

## 10. 知识更新：参数编辑、外部记忆与机器遗忘

[知识编辑与机器遗忘](../LLM/KnowledgeEditing/report.md)从局部参数写入延伸到多步推理，比较 ROME、MEMIT、MEND 与 WISE，再讨论 TOFU、MUSE 如何构造删除评测的参照。[智能体长期记忆](../Agents/AgentSystems/topics/memory-consent-and-deletion.md)补充另一层问题，原文删除后，摘要、索引及其他获准保留的信息仍可能影响回答。

## 11. 具身智能：状态预测、动作选择与闭环控制

[世界模型](../WorldModel/WorldModels/report.md)讨论如何预测环境演化，[具身预测规划](../WorldModel/EmbodiedPlanning/report.md)比较候选动作的评分与修订，[视觉语言动作模型](../WorldModel/EmbodiedVLA/report.md)将观测和指令转为可执行动作。

沿[局部规划、动作分段与异步干预](../WorldModel/EmbodiedPlanning/topics/when-to-replan.md)比较三个不同的失效来源，局部调整方向错误、反馈时机不合适，以及过期的语义建议干扰当前动作。[仿真到真机的迁移](../WorldModel/EmbodiedVLA/topics/world-model-to-vla-transfer.md)进一步讨论验证这些判断需要什么样的环境。

## 12. 评测可靠性：决策概率、比较预算与评分偏差

[决策模型](../LLM/DecisionModels/report.md)解释如何给有限选项分配概率，[this-that-model](../OpenSource/this-that-model/report.md)展示一种具体实现。[检索预算与评分偏差](../Evaluation/EvaluationScience/topics/when-the-winner-changes.md)讨论两类对照。固定评委、改变证据预算，可以分析比较条件是否公平。固定回答、改变展示顺序，可以检查评分是否稳定。再读[评测科学](../Evaluation/EvaluationScience/report.md)，考察基准污染与结果的外推范围。

## 13. 观测偏差与跨条件泛化

[天气与气候预测](../AI4Science/WeatherClimate/report.md)分析再分析资料如何低估台风内核的极端风速。[天文图像异常发现](../AI4Science/Astronomy/report.md)比较相同天体在不同滤镜和巡天条件下的表征。两项工作都需要分离观测差异与研究对象本身的变化。

[神经活动表征与解码](../AI4Science/Neuroscience/report.md)进一步讨论，即使信号足以预测刺激类别，要解释它在神经系统中承担的功能还需要哪些证据。

## 14. 运筹优化：建模忠实度与算法发现

[运筹建模与求解](../LLM/OperationsResearch/report.md)通过排班约束说明不同模型为何可能在单个实例上得到相同的最优值。对照[建模与求解评测](../LLM/OperationsResearch/topics/evaluation-protocols.md)，分别定位语义遗漏、实现错误和搜索不充分。

[数学与算法发现](../AI4Science/MathematicalDiscovery/report.md)把评价对象从一个可行解扩展到一套算法。检验搜索得到的策略能否推广，需要保留未参与搜索的独立实例，并匹配不同方法的运行预算。
