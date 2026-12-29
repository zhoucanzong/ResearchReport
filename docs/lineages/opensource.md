# 从论文机制到开源系统的实现谱系

[全库发展历程](../lineages.md) · [跨领域学习路线](../learning-paths.md) · [OpenSource 板块](../../OpenSource/README.md)

同一个研究方法落在不同系统中，通常要重新决定状态归谁管理、何时更新、失败后如何恢复。这里按系统承担的职责追踪发展。各报告对应固定版本的代码或公开材料，分支之间的连线表示共同设计问题，不代表代码派生关系。

## 从单步前向到并发请求管理

2023 年 [PagedAttention](https://arxiv.org/abs/2309.06180) 将逻辑序列与物理缓存块分开，使同一个引擎可以管理长度不断变化的多条序列。随着多轮对话、长前缀和结构化生成需求增加，系统还需识别不同请求可共享哪些历史。读下面三个实现，可以始终跟踪同一件事，某个已经计算的词元在什么时候成为后续步骤可以安全读取的状态。

| 固定版本入口 | 建议沿着哪条路径读 | 设计问题 |
| --- | --- | --- |
| [vLLM](../../OpenSource/vllm/report.md) | [请求生命周期](../../OpenSource/vllm/online-request-lifecycle.md) → [缓存与前缀复用](../../OpenSource/vllm/kv-cache-and-prefix-reuse.md) | 请求结束与物理块可再次分配是否发生在同一时刻 |
| [SGLang](../../OpenSource/sglang/report.md) | [调度与前缀缓存](../../OpenSource/sglang/scheduler-and-prefix-cache.md) → [投机执行](../../OpenSource/sglang/speculative-decoding-path.md) | 前缀树中的共享路径怎样与未确认的候选位置区分 |
| [DeepInfer](../../OpenSource/DeepInfer/report.md) | [运行时与对象生命周期](../../OpenSource/DeepInfer/runtime-and-lifetimes.md) → [投机与缓存](../../OpenSource/DeepInfer/speculation-cache-and-so.md) | 调度、模型执行与候选提交如何跨越模块边界 |

[投机解码](infra.md)使传统的“先算完再追加”变得不够精确。一次前向可以提前计算多个位置，但目标模型只接受其中一部分。调度器分配的是可能使用的容量，验证器给出可提交的前缀，缓存管理器还要清理剩余状态。配置中出现投机选项，只能说明存在一个入口，实际支持哪些验证规则仍要沿调用路径追踪。

[开源 Nemotron 扩散研究](../../OpenSource/nemotron/report.md)提供另一种对照。模型自身迭代更新多个位置时，需要解释去噪轮次和提交顺序。给自回归模型起草时，则要回到目标模型的验证方式。该条目对公开实现的核对以入口与模式为限，性能结果应回到论文的实验配置。

## 从一次工具调用到可恢复的执行记录

2022 年 [ReAct](https://arxiv.org/abs/2210.03629) 把观察写回推理过程。实际系统需要在模型与环境之间增加一层执行管理，负责授权、保存结果、处理异常和决定哪些记录进入下一轮上下文。

```mermaid
flowchart LR
    A["模型提出动作"] --> B["执行环境检查与调用"]
    B --> C["外部状态可能改变"]
    C --> D["持久化操作结果"]
    D --> E["选择后续上下文"]
    E --> A
```

[DeepSeek Harness](../../OpenSource/DeepSeekHarness/report.md) 中的[上下文压缩](../../OpenSource/DeepSeekHarness/compaction-and-bundles.md)与[工具结果持久化](../../OpenSource/DeepSeekHarness/topics/tool-effect-durability.md)分别处理两类历史。模型下一轮所需的摘要可以很短，恢复过程却可能需要完整的操作记录。若工具已完成写入而调用方尚未收到确认，重复执行的代价取决于外部系统能否识别同一次操作。

[REA](../../OpenSource/REA/report.md) 从证据表示角度提供对照。结构化记录可以明确哪些字段来自工具、哪些内容可检查一致性，仍需要独立判断记录能否支持上层解释。和[智能体谱系](agents.md)一起读，可分清记录留存、任务恢复与事实核验。

## 2026 年，决策接口和执行框架成为优化对象

[this-that-model](../../OpenSource/this-that-model/report.md) 把模型输出约束为选项和概率。由此可以单独比较合法性、校准与升级阈值。它提供了研究类型化决策的一种开放实现，不能替代其他闭源模型的架构披露。

[Harness²](../../OpenSource/Harness2/report.md) 把执行框架本身交给搜索过程，研究如何提出、试验并组合候选改动。[RSIHub](../../OpenSource/RSIHub/report.md) 则将候选生成、运行和评价组织为可替换阶段。这里有一个与模型后训练相似的风险。若候选程序能够改变自己的验收条件，观察到的高分可能来自评价条件变化。沿[评测谱系](evaluation.md)回查选择与最终测试是否隔离，才能把流程改进和反复适应同一批任务区分开。

从源码能够确认的是特定版本的入口、状态变化和分支条件。判断一次优化能否改善真实服务吞吐，还需要论文或系统测量给出相同负载下的对照。
