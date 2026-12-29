# 训练与推理系统的技术谱系

[全库发展历程](../lineages.md) · [跨领域学习路线](../learning-paths.md) · [Infra 板块](../../Infra/README.md)

模型规模扩大时，系统首先要解决参数和中间状态放在哪里。服务负载增大后，问题变成这些状态何时产生、何时迁移、何时能被另一项任务复用。投机解码与混合专家把计算改成动态选择，进一步要求执行引擎处理未被接受的候选和设备间不均匀的负载。

## 从复制模型到管理状态的生命周期

[分布式训练](../../Infra/TrainingInfra/report.md)的两条早期路线很容易混淆。2019 年前后的 Megatron-LM 把单层大矩阵的运算分到多张卡，ZeRO 则从数据并行副本中找出重复保存的优化器状态、梯度与参数，逐步将它们分片。前者改变一次计算怎样协作，后者改变哪些状态常驻。两者可以组合。

到 [PyTorch FSDP（2023）](../../Infra/TrainingInfra/papers/2304.11277-pytorch-fsdp.md)，分片还需要具体的收集与释放时机。提前收集下一层可以隐藏通信，同时会让更多完整参数短暂共存。[Zero Bubble（2024）](../../Infra/TrainingInfra/papers/2401.10241-zero-bubble.md) 把反向传播拆成有不同截止时间的工作，再用较晚才需要的参数梯度计算填补流水线空闲。[可控内存流水线](../../Infra/TrainingInfra/papers/2405.15362-controllable-memory.md)解释调度如何改变激活存活时间。比较峰值显存时须追踪同一时刻有哪些对象共存。

[量化与边缘部署](../../Infra/QuantizationEdge/report.md)改变每个状态占多少空间。[GPTQ（2022）](https://arxiv.org/abs/2210.17323) 利用校准输入估计权重量化误差并补偿，SmoothQuant 把一部分激活范围差异转移给权重，AWQ 利用激活信息保护重要通道。2024 年 [KIVI](../../Infra/QuantizationEdge/papers/2402.02750-kivi.md) 将对象扩展到动态增长的键值缓存，[QServe](../../Infra/QuantizationEdge/papers/2405.04532-qserve.md) 将低精度格式与执行内核联合考虑。模型能放进设备后，解包与数据布局仍会决定能否加速。

## 2023–2026 年，缓存从进程内部资源变成可调度对象

[PagedAttention（2023）](https://arxiv.org/abs/2309.06180) 让逻辑连续的历史可以分散存储，减少预留整段空间造成的浪费。前缀复用进一步问不同请求能否共享已算出的块。两种优化分别针对空间分配和重复计算，单看缓存命中率不能判断显存碎片是否改善。

[DistServe（2024）](../../Infra/ServingEvaluation/papers/2401.09670-distserve.md) 将预填充和解码分配到不同资源池，降低长输入对逐词生成的干扰，代价是将首阶段产生的缓存交给下一阶段。[Mooncake](../../Infra/KVCachePD/papers/mooncake-fast25.md) 与 [LMCache](../../Infra/KVCachePD/papers/lmcache-system-paper.md) 进一步将跨请求、设备或存储层级的缓存复用纳入系统设计。读[缓存与预填充／解码分离](../../Infra/KVCachePD/report.md)时，先判断取回的块能否直接用于目标模型，再比较传输与重新计算的时间。

[服务评测](../../Infra/ServingEvaluation/report.md)把上述局部代价放回用户任务。[服务目标与有效吞吐](../../Infra/ServingEvaluation/papers/2410.14257-slo-goodput.md)引入时延约束后，完成了多少个请求与按时完成了多少个请求会出现差异。2026 年 [Cardea](https://arxiv.org/html/2612.45137v1) 把单位扩大到依赖多个调用的任务。提高汇总调用的优先级无法释放其他任务占用的块，延迟整组任务进入引擎却可能减少抢占。收益取决于是否存在缓存压力。

## 投机解码的三条并行路线

[经典投机采样（2022 年预印本，2023 年会议论文）](https://arxiv.org/abs/2211.17192) 将串行生成改写为低成本起草与目标模型并行检查。额外计算的价值在于减少昂贵的串行轮数。随后研究围绕三个不同的限制展开，完整比较见[投机解码综述](../../Infra/SpeculativeDecoding/report.md)。

```mermaid
flowchart TD
    A["起草后并行验证"] --> B["草稿如何延长可靠前缀"]
    A --> C["有限预算验证哪些分支"]
    A --> D["怎样提交正确的状态"]
    B --> E["特征预测与块扩散"]
    C --> F["树拓扑、遍历与抽样"]
    D --> G["恢复递归状态与传输缓存"]
    E --> H["每轮提交量与整轮耗时"]
    F --> H
    G --> H
```

### 草稿怎样学到前缀依赖

2024 年 [Medusa](../../Infra/SpeculativeDecoding/papers/2401.10774-medusa.md) 用多个头预测后续位置，[EAGLE 系列](../../Infra/SpeculativeDecoding/papers/2401.15077-eagle-series.md) 利用目标模型特征连续起草，再发展到动态扩树与模拟多步预测训练。2026 年 [DFlash](../../Infra/SpeculativeDecoding/papers/2602.06036-dflash.md) 将块扩散用于一次提出多个候选。并行降低了起草深度，也使后面位置未必知道前面最终选中了什么。

这一缺口产生了三类可以分开比较的设计。[DFlare](../../Infra/SpeculativeDecoding/papers/2606.02091-dflare.md) 改变不同草稿层读取的目标特征，[D-PACE](../../Infra/SpeculativeDecoding/papers/2605.18810-dpace.md) 按连续接受机会改变各位置的训练权重，[DSpine](../../Infra/SpeculativeDecoding/papers/2609.36173-dspine.md) 则在层间注入前驱预测。[DSpine2](../../Infra/SpeculativeDecoding/papers/2612.42290-dspine2.md)进一步处理混合架构中的两类历史。可以用同一个反例理解差异。当前面位置经常错误时，单独提高末位准确率很难增加最终提交量。

### 树扩大覆盖，采样规则决定输出

[SpecInfer（2023）](../../Infra/SpeculativeDecoding/papers/2305.09781-specinfer.md) 让目标模型同时检查多条候选路径。[Sequoia（2024）](../../Infra/SpeculativeDecoding/papers/2402.12374-sequoia.md) 将树形与预算分配放在一起。对块扩散草稿，[DDTree](../../Infra/SpeculativeDecoding/papers/2604.12989-ddtree.md) 从位置分数建树，[PRESTO](../../Infra/SpeculativeDecoding/papers/2607.22634-presto.md) 加入前缀校正，[UBTree](../../Infra/SpeculativeDecoding/papers/2609.39972-ubtree.md) 为相邻候选关系打分。它们分别处理覆盖和路径相容性，树上分数高并不自动保证目标分布得到保留。

随机生成还需检查提案概率在重排和剪枝后是否仍然正确。[Gumbo](../../Infra/SpeculativeDecoding/papers/2612.44440-gumbo.md) 使用共享噪声，让目标模型在全词表抽样，保留的树只决定可以继续沿用多少计算。沿[验证机制](../../Infra/SpeculativeDecoding/topics/verification-acceptance.md)比较它与比值拒绝采样时，重点看两者各自必须保存哪些信息。

### 接受之后，系统还要为此付出什么

[SpecLA](../../Infra/SpeculativeDecoding/papers/2607.16673-specla.md) 处理线性注意力中的树状状态，[TurboDecode](../../Infra/SpeculativeDecoding/papers/2612.43779-turbodecode.md) 处理一条很长的候选链中如何恢复已接受前缀的矩阵状态。两者都涉及回退，但分支并存与长链截断对状态存储的要求不同。

若完整缓存放在主机内存中，[PanoSpec](../../Infra/SpeculativeDecoding/papers/2612.42594-panospec.md) 复用显卡上的量化标签来降低补传字节数。即便候选完全相同，每轮传输成本仍能改变。结合[吞吐与延迟对照](../../Infra/SpeculativeDecoding/topics/systems-throughput-latency.md)阅读时，先找出原本最慢的环节，再判断候选更长会节省还是浪费时间。

## 专家并行把选择问题带到设备之间

[MoE 模型](../../LLM/MoE/report.md)决定一个词元需要哪些专家，[专家执行](../../Infra/MoEExecution/report.md)决定这些词元在哪张卡上聚合、计算和返回。全程的平均分配可以很平衡，某一层的一次小批量仍可能集中访问同一专家。最慢设备会拖住其他参与同步的设备。

2026 年 [LLEP](../../Infra/MoEExecution/papers/2601.17111-llep.md) 尝试把部分过载计算临时交给空闲设备，[UltraEP](../../Infra/MoEExecution/papers/2606.04101-ultraep.md) 根据当层实际负载决定专家复制与重路由。增加副本缓解了计算倾斜，却要支付重排和数据移动成本。对应实现可从[开源系统谱系](opensource.md)进入 DeepInfer，跟踪一次分发与合并。
