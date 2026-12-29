# 语言模型的技术谱系

[全库发展历程](../lineages.md) · [跨领域学习路线](../learning-paths.md) · [LLM 板块](../../LLM/README.md)

语言模型研究有两条相互影响的主线。一条改变模型可以学习和使用的信息，另一条改变系统取得答案的过程。一次复杂任务可能同时受两条路线限制。模型能容纳整本书，也可能找不到决定答案的那一段。验证器能发现答案错误，也可能无法为模型提供更好的候选。

## 先定位变化发生在哪里

[Transformer（2017）](https://arxiv.org/abs/1706.03762) 让不同位置通过注意力直接交换信息。[BERT（2018）](https://arxiv.org/abs/1810.04805) 用双向上下文学习被遮盖的词，[GPT-3（2020）](https://arxiv.org/abs/2005.14165) 展示了自回归模型利用上下文示例适应任务的能力。两条路线都依赖预训练，却在训练时能看到哪些位置、推理时怎样构造输出上作了不同选择。后来出现的掩码扩散模型又回到双向可见性问题，并增加了从噪声逐步生成完整回答的过程。

```mermaid
flowchart TD
    A["预训练得到的模型"] --> B["改变训练分布与监督"]
    A --> C["改变推理时可用的信息"]
    A --> D["改变输出形成过程"]
    B --> E["语料配比、合成数据、偏好与奖励"]
    C --> F["检索、长上下文、视觉与语音"]
    D --> G["搜索、验证、并行去噪"]
    E --> H["输出与行动是否可靠"]
    F --> H
    G --> H
    H --> I["校准、机制干预、行为评测"]
```

## 训练数据怎样转化为能力

**从减少重复到分配训练预算。** [数据去重研究（2021）](../../LLM/TrainingData/papers/2107.06499-deduplicating-training-data.md) 把重复暴露和逐字记忆联系起来。即便完全去重，各领域仍然争用总词元预算。[DoReMi 与 RegMix](../../LLM/TrainingData/topics/data-mixture.md) 将问题推进到领域比例如何影响目标能力。2024 年的 [FineWeb](../../LLM/TrainingData/papers/2406.17557-fineweb.md) 与 [DataComp-LM](../../LLM/TrainingData/papers/2406.11794-datacomp-lm.md) 分别提供大规模处理实例和受控比较框架。读[训练数据策展](../../LLM/TrainingData/report.md)时，注意分离语料质量、处理方法和训练预算。

**从选择已有样本到创造监督。** [STaR](../../LLM/SyntheticData/papers/reasoning-star.md) 和 [Self-Instruct](../../LLM/SyntheticData/papers/instruction-self-instruct.md) 在 2022 年分别探索生成推理过程和扩充指令分布。前者可以利用已知答案选择轨迹，后者还要检查新任务是否有效、是否重复。后续[合成数据与自训练](../../LLM/SyntheticData/report.md)把生成、筛选和再训练连成循环。若筛选持续排除低频但正确的解法，平均质量提高与解法多样性下降完全可能同时发生。

**从增加总参数到选择激活参数。** [混合专家模型](../../LLM/MoE/report.md)延续条件计算思路。GShard、Switch 在 2020–2021 年分别探索每个位置选两个或一个专家，Expert Choice（2022）反过来让专家挑选词元，DeepSeekMoE（2024）再把专家拆细并保留共享路径。它们改变了三个不同的量，分别是每次激活多少、由谁分配容量，以及哪些表示可以共享。等激活参数量的模型仍可能有完全不同的[跨设备通信成本](infra.md)。

## 从偏好学习到推理时的计算分配

[InstructGPT（2022）](https://arxiv.org/abs/2203.02155) 先用示范调整输出，再从偏好训练奖励模型并优化策略。[DPO（2023）](https://arxiv.org/abs/2305.18290) 在特定偏好模型与正则化假设下，把优化改写为成对回答的直接训练。它简化了训练环节，却仍受偏好对来自什么分布的限制。[模型对齐](../../LLM/Alignment/report.md)解释两种目标的关系，[强化学习](../../LLM/ReinforcementLearning/report.md)继续讨论策略自己采集新轨迹后，奖励怎样影响实际参数更新。

在数学和代码任务中，答案或测试有时能自动判定，研究重点随之移向探索与验证。[过程监督（2023）](../../LLM/ReinforcementLearning/papers/2305.20050-prm800k.md) 尝试识别最早的错误步骤，[DeepSeek-R1（2025）](https://arxiv.org/abs/2501.12948) 展示可验证结果奖励下的策略学习。中间步骤监督更细，标注成本和评判歧义也更大。结果奖励更易扩展，却可能奖励错误推理偶然产生的正确答案。2026 年的[验证器误差分析](../../LLM/ReinforcementLearning/papers/2609.35677-verifier-errors-selective-control.md)和[检查点审计](https://arxiv.org/html/2612.45376v1)分别追查评分与实际更新。

推理阶段还有三种不同的计算投入。

| 方向 | 发展的关键转折 | 比较时固定什么 |
| --- | --- | --- |
| [推理与测试时计算](../../LLM/ReasoningModels/report.md) | 2022 年思维链显式生成步骤，自洽性采样汇总多条路径，2023 年[思维树](https://arxiv.org/abs/2305.10601)在中间状态分支与回溯 | 模型、总采样量、验证器调用以及失败路径的消耗 |
| [测试时学习](../../LLM/TestTimeAdaptation/report.md) | [TTT-NN（2023）](../../LLM/TestTimeAdaptation/papers/2305.18466-test-time-training-nearest-neighbors.md)在邻近样本上更新模型，后续研究探索如何在当前任务内构造学习信号 | 是否允许梯度更新、跨样本保留状态或访问目标标签 |
| [扩散语言模型](../../LLM/DiffusionLM/report.md) | [LLaDA（2025）](../../LLM/DiffusionLM/papers/2502.09992-llada.md)从遮盖恢复出发，[块扩散](../../LLM/DiffusionLM/papers/2503.09573-block-diffusion.md)以块间顺序换取可复用前缀，随后研究哪些位置能提前提交 | 去噪步数、每次前向覆盖的位置、缓存刷新和相同质量下的耗时 |

这三条路线可以组合。例如[扩散策略的强化学习与蒸馏](../../LLM/DiffusionLM/topics/agentic-rl-and-gibbs-alignment.md)同时改变动作奖励和动作内部的去噪次数。把两项改动拆开，才能解释任务成功率和速度分别因何变化。

## 知识写在哪里，错误就如何传播

[检索增强生成](../../LLM/RAG/report.md)在 2020 年已把可更新的文档索引接入生成模型。后来 Self-RAG、CRAG 和 Search-R1 分别把检索触发、低质量证据纠正和搜索动作学习纳入系统。2026 年的[证据稳定性研究](../../LLM/RAG/papers/2612.44877-evidence-fragility.md)进一步问，追加搜索会纠正原结论，还是引入新的错误。多页同源转载仍可能只提供一份证据。

[长上下文](../../LLM/LongContext/report.md)处理的是材料进入模型以后的可用性。RoPE（2021）把相对位置关系引入注意力打分，位置插值和 YaRN（2023）改变长距离时的频率使用。[RoPE-Filter](../../LLM/LongContext/papers/2612.45342-rope-filter.md) 又把低频分量当成诊断工具，寻找预测确实依赖远处线索的文档。扩大窗口与检索可以共同使用，但检索漏掉的文档无法由更长的窗口补回。

如果问题出在模型长期保留的知识，[知识编辑与机器遗忘](../../LLM/KnowledgeEditing/report.md)提供两种不同目标。[ROME](../../LLM/KnowledgeEditing/papers/edit-rome-local-weight.md) 研究局部事实改写，[MEMIT](../../LLM/KnowledgeEditing/papers/edit-memit-mass.md) 扩展到批量关联。到 [TOFU](../../LLM/KnowledgeEditing/papers/unlearning-tofu.md) 和 [MUSE](../../LLM/KnowledgeEditing/papers/unlearning-muse.md)，评价还要考察指定内容是否可恢复以及其他能力是否保留。一次正确回答无法区分内部知识改变、上下文覆盖与表面拒答。

## 从图文对应到连续交互

[视觉语言模型](../../LLM/VLM/report.md)从 [CLIP（2021）](https://arxiv.org/abs/2103.00020) 的图文匹配，发展到 Flamingo 的跨注意力、BLIP-2 的查询压缩与 LLaVA 的视觉指令学习。前两类连接方式决定视觉信息如何进入语言模型，指令学习决定模型如何响应任务。一个连接器能保留大致场景，也可能丢掉表格中的小字。

这一矛盾在[文档解析](../../LLM/DocumentParsing/report.md)中更容易定位。[OmniDocBench（2024）](../../LLM/DocumentParsing/papers/2412.07626-omnidocbench.md) 把版面、文本、表格等质量拆开。[Dolphin（2025）](../../LLM/DocumentParsing/papers/2505.14059-bytedance-dolphin.md) 先定位再并行读取区域，[DeepSeek-OCR](../../LLM/DocumentParsing/papers/2510.18234-deepseek-ocr.md) 研究视觉压缩，[后续工作](../../LLM/DocumentParsing/topics/ocr-errors-that-look-right.md)则追问外观合理的错字如何改变含义。区域漏检、读序错误和数字误读需要不同的修正。

[实时多模态](../../LLM/RealtimeMultimodal/report.md)还要判断何时输出。[Moshi（2024）](../../LLM/RealtimeMultimodal/papers/duplex-moshi.md) 允许用户和系统语音流同时推进，[轮次控制研究](../../LLM/RealtimeMultimodal/papers/duplex-turnfsm.md)关注插话和让话，[LLaDA3.0-Live](../../LLM/RealtimeMultimodal/papers/2612.44721-llada-live.md)尝试将快速交互与较慢的推理委派分开。语音词元生成提速并不能独自解决错误打断。

## 模型如何解释、决策和承担约束

- [机制可解释性](../../LLM/MechanisticInterpretability/report.md)从 2022 年的[归纳头](../../LLM/MechanisticInterpretability/papers/2209.11895-induction-heads.md)和[间接宾语识别回路](../../LLM/MechanisticInterpretability/papers/2211.00593-ioi-circuit.md)追踪具体任务中的信息流，随后用[稀疏特征](../../LLM/MechanisticInterpretability/papers/2024-scaling-monosemanticity.md)与[归因图](../../LLM/MechanisticInterpretability/papers/2025-attribution-graphs.md)描述跨层组合。解释一个特征在何时激活，还需要干预才能判断它在行为中承担什么作用。
- [模型安全](../../LLM/ModelSafety/report.md)从观察单一提示下的失败，走向同时测量危险请求上的防护与正常请求上的过度拒绝。对照 [StrongREJECT](../../LLM/ModelSafety/papers/eval-strongreject.md) 与 [XSTest](../../LLM/ModelSafety/papers/eval-xstest.md)，再进入[工具授权](agents.md)，看失效后果怎样从文本扩展到环境状态。
- [决策模型](../../LLM/DecisionModels/report.md)从合法选项输出推进到概率校准、选择性执行和[按风险升级模型](../../LLM/DecisionModels/papers/2610.09683-system-switch.md)。2026 年的[选项措辞研究](../../LLM/DecisionModels/papers/2609.26758-option-name-vs-definition.md)提示，精确输出概率仍可能对命名敏感。将概率转化为操作之前，需要明确误判代价和拒绝决策的成本。
- [运筹建模与求解](../../LLM/OperationsResearch/report.md)从 [NL4Opt（2022）](../../LLM/OperationsResearch/papers/2022-nl4opt.md) 的结构抽取，走向 [OptiMUS（2024）](../../LLM/OperationsResearch/papers/2402.10172-optimus.md) 的生成与求解器反馈。另一条路线让模型提出启发式程序，再由外部评价器筛选。一个最优解只对应输入给求解器的数学问题，约束是否忠实于业务仍须另行检验。
