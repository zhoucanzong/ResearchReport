---
display_name: MoE 执行与专家通信
type: repo-research
domain: Infra
subject: MoEExecution
upstream: https://github.com/deepseek-ai/DeepInfer@9bd9cf243fc53ef9afbf8f04d391d989117d6ab9
date: 2027-01-01
evidence: fixed-version-source-study
status: current
---

# MoE 执行：从专家路由到跨设备回收

混合专家模型（Mixture of Experts，MoE）为每个词元选择少数前馈网络参与计算。路由器输出专家编号和组合权重，执行器需要将按请求排列的隐藏向量重组为按专家排列的矩阵，送往持有相应参数的设备，再把结果还原到原来位置。每个词元参与的计算量可以保持相近，各设备收到的工作量却会随输入变化。MoE 的系统问题正是如何在这种变化下维持高效的矩阵运算与跨设备通信。

本文结合 [DeepSeek-V3 技术报告 §2–3](https://arxiv.org/html/2412.19437v2) 和 [DeepInfer 固定版本树](https://github.com/deepseek-ai/DeepInfer/tree/9bd9cf243fc53ef9afbf8f04d391d989117d6ab9) 分析这一过程。实现部分采用该版本记录的 DeepEP 与 DeepGEMM 依赖，分别追踪数据交换与分组矩阵乘法。

## 条件计算如何转化为通信负载

以四个词元、四个专家、每个词元选择两个不同专家为例。一轮共有八项词元与专家的对应关系。若设备甲上的两个专家各收到三项、设备乙上的两个专家各收到一项，分配总数与完全均衡时相同，甲承担的专家输入行数却是乙的三倍。同步执行中，乙提前结束也要等待甲完成，才能合并所有词元的输出。算例只比较行数，实际执行时间还受矩阵尺寸和内核利用率影响。

即使两台设备各处理四项，通信量也可能不同。若词元所选专家都在源设备，本地重排即可完成分发。若同一词元的两个专家都在另一设备，实现可以先将隐藏向量发送一次，再在目的设备展开为两行。由此可见，专家负载、设备负载与跨设备传输量分别取决于选择频率、参数放置和词元的目的设备集合。DeepSeek-V3 对节点范围的约束与通信重叠设计正是针对后两项成本。

## 一次专家路由在执行器里要经历什么

```mermaid
flowchart LR
    A[hidden states] --> B[router: top-k 索引与权重]
    B --> C[按目标专家分组]
    C --> D[dispatch: 发往专家所在 rank]
    D --> E[本地 grouped GEMM 与激活]
    E --> F[combine: 逆路由并加权求和]
    F --> G[恢复源 token 顺序]
```

显式 EP（Expert Parallelism）路径至少有四个相互耦合的对象：路由索引/权重、按专家分组的 token 缓冲区、记录通信和布局信息的 handle、以及两次交换之间执行的专家矩阵乘法。若只看到“all-to-all + FFN”，就会漏掉最重要的实现契约：dispatch 的输出布局必须与 grouped GEMM 读取的行边界一致；combine 又必须拿同一条路由计划还原结果。

### dispatch 产生布局，也产生逆路由凭证

在 DeepInfer 固定版本中，`DeepseekMoE.forward` 根据路径条件分流：一类进入显式 gate → EPBuffer dispatch → routed experts → combine；满足相应设备域与数据类型条件时，另一类进入 DeepGEMM Mega MoE 调用。[DeepInfer `mlp.py:184–201`](https://github.com/deepseek-ai/DeepInfer/blob/9bd9cf243fc53ef9afbf8f04d391d989117d6ab9/deepinfer/model_executor/models/v4_modules/mlp.py#L184-L201) [显式路径 `mlp.py:565–610`](https://github.com/deepseek-ai/DeepInfer/blob/9bd9cf243fc53ef9afbf8f04d391d989117d6ab9/deepinfer/model_executor/models/v4_modules/mlp.py#L565-L610)

显式路径把 `topk_idx`、`topk_weights`、本地专家接收计数、token cap 和 expert alignment 传给 `EPBuffer.dispatch`。设置 `do_expand=True` 后，逻辑上的散列路由被展开成每个专家的连续 token 区间。实际有效 token 数和为了 kernel 对齐保留的行间隙不是同一概念；DeepEP 返回的 prefix sums 描述这层分组布局，`EPHandle` 还保存源 token 元数据、目标 buffer slot、拓扑和原始索引，供后续 GEMM 与 combine 使用。[DeepInfer `mlp.py:461–490`](https://github.com/deepseek-ai/DeepInfer/blob/9bd9cf243fc53ef9afbf8f04d391d989117d6ab9/deepinfer/model_executor/models/v4_modules/mlp.py#L461-L490) [DeepEP `EPHandle`](https://github.com/deepseek-ai/DeepEP/blob/f6aa38fe06cd4a0489e7730365d4e0114970a2f3/deep_ep/buffers/ep.py#L27-L111)

这意味着 handle 不是可随意重建的“辅助信息”：dispatch 到 combine 期间，路由索引必须与其保持一致。DeepInfer 当前调用设置 `do_handle_copy=False`，所以张量生命周期和调用顺序就是接口契约的一部分。布局对齐值也从 DeepGEMM 查询后传给 DeepEP；只改一端的对齐或 prefix-sum 解释，可能让 grouped GEMM 读错专家行段。[DeepInfer `userbuffer.py:55–95`](https://github.com/deepseek-ai/DeepInfer/blob/9bd9cf243fc53ef9afbf8f04d391d989117d6ab9/deepinfer/model_executor/parallel_utils/userbuffer.py#L55-L95) [DeepInfer grouped GEMM `mlp.py:109–138`](https://github.com/deepseek-ai/DeepInfer/blob/9bd9cf243fc53ef9afbf8f04d391d989117d6ab9/deepinfer/model_executor/models/v4_modules/mlp.py#L109-L138) [DeepGEMM PSUM layout](https://github.com/deepseek-ai/DeepGEMM/blob/1fc9c66975ee322d628b3288534ca0e9ce12a64d/csrc/apis/gemm.hpp#L181-L233)

### 分组 GEMM 不等于普通 batch GEMM

收到本 rank 的专家 token 后，DeepInfer 对同一套 expert prefix sum 做 gate/up grouped GEMM，再做 SwiGLU 和路由加权，最后执行 down grouped GEMM。BF16 与 FP8 activation 走不同 DeepGEMM API；FP8/FP4 权重、scale factor 布局和 SM90/SM100 kernel 分支也影响实际计算形态。所谓“分组”不是把变长专家 batch pad 成等长后即可忽略边界，DeepGEMM 的 PSUM layout 会显式消费每组前缀和，并在 scale-factor packing 时跳过对齐 gap。[DeepInfer `mlp.py:406–459`](https://github.com/deepseek-ai/DeepInfer/blob/9bd9cf243fc53ef9afbf8f04d391d989117d6ab9/deepinfer/model_executor/models/v4_modules/mlp.py#L406-L459) [DeepGEMM grouped API](https://github.com/deepseek-ai/DeepGEMM/blob/1fc9c66975ee322d628b3288534ca0e9ce12a64d/csrc/apis/gemm.hpp#L181-L248)

专家接收 token 数差异很大时，一批 grouped GEMM 的可用工作量就不均匀；如果有少数专家 token 过多，忙 rank 可能成为本层临界路径。对齐间隙换来 kernel 可执行的连续布局，但会产生 padding/空隙开销；小 batch 时，通信和分组调度占总工作量的比例也可能上升。这些是从布局和执行序列得到的系统性后果，源码本身没有提供跨 batch、dtype 或设备的性能对比，不能把它们写成已经测出的延迟数字。

### combine 恢复顺序，异步事件只提供交叠机会

Combine 使用 dispatch 的 handle 和路由元数据，把专家输出映射回原 token，并按 gate 权重求和。DeepInfer 将 shared expert 的输出作为 combine bias；代码在 routed GEMM 后捕获 CUDA event，再执行 shared expert，并把事件交给延迟 combine epilogue。这样安排给 shared expert 计算与 combine 通信提供了重叠机会。

但 dispatch 返回异步 event 后，DeepInfer 立即在当前流等待，再开始 routed-expert GEMM；所以至少在这条代码路径中，不能声称 dispatch 通信与该 GEMM 已经重叠。`async_with_compute_stream=True` 也不等于所有后续算子自动并行：实际 overlap、等待位置和收益要在目标设备上用 profiler 或测量确认。[DeepInfer `mlp.py:574–610`](https://github.com/deepseek-ai/DeepInfer/blob/9bd9cf243fc53ef9afbf8f04d391d989117d6ab9/deepinfer/model_executor/models/v4_modules/mlp.py#L574-L610) [DeepEP `EventOverlap`](https://github.com/deepseek-ai/DeepEP/blob/f6aa38fe06cd4a0489e7730365d4e0114970a2f3/deep_ep/utils/event.py#L39-L60) [DeepEP combine](https://github.com/deepseek-ai/DeepEP/blob/f6aa38fe06cd4a0489e7730365d4e0114970a2f3/deep_ep/buffers/ep.py#L770-L843)

## 显式分发与融合执行的接口取舍

固定源码显示，`DeepseekMoE.forward` 先按设备域与输入类型分流。显式 EPBuffer 路径把 dispatch、routed-expert grouped GEMM 和 combine 分成可见调用；调用方因此能安排 shared expert、量化转换与异步 epilogue，但必须维护 handle、专家布局、事件顺序和 buffer 所有权的一致性。[DeepInfer `mlp.py:184–201, 461–511`](https://github.com/deepseek-ai/DeepInfer/blob/9bd9cf243fc53ef9afbf8f04d391d989117d6ab9/deepinfer/model_executor/models/v4_modules/mlp.py#L184-L201) [DeepInfer `mlp.py:406–459`](https://github.com/deepseek-ai/DeepInfer/blob/9bd9cf243fc53ef9afbf8f04d391d989117d6ab9/deepinfer/model_executor/models/v4_modules/mlp.py#L406-L459) [DeepInfer `mlp.py:493–511`](https://github.com/deepseek-ai/DeepInfer/blob/9bd9cf243fc53ef9afbf8f04d391d989117d6ab9/deepinfer/model_executor/models/v4_modules/mlp.py#L493-L511)

满足其 NVLink domain 与数据类型条件时，另一分支将 MoE 路径交给 DeepGEMM Mega MoE API；它把 gate/top-k、缓冲布局和 MoE 计算收进专用入口，减少调用侧显式管理的中间契约，但也受该路径支持的硬件条件约束，内部阶段更难独立安排和观测。[DeepInfer `mlp.py:184–201`](https://github.com/deepseek-ai/DeepInfer/blob/9bd9cf243fc53ef9afbf8f04d391d989117d6ab9/deepinfer/model_executor/models/v4_modules/mlp.py#L184-L201) [DeepGEMM Mega MoE API](https://github.com/deepseek-ai/DeepGEMM/blob/1fc9c66975ee322d628b3288534ca0e9ce12a64d/deep_gemm/mega/__init__.py#L18-L76)

这两种接口不能简单概括为“通用版”和“快速版”：一条强调显式的通信与计算编排，另一条优先融合特定设备域内的执行。这个比较是对固定调用结构的设计解读；源码支持分流条件和入口差异，不证明任一路径在任意拓扑、dtype、batch 或模型上更快。[DeepInfer `mlp.py:184–201, 461–511`](https://github.com/deepseek-ai/DeepInfer/blob/9bd9cf243fc53ef9afbf8f04d391d989117d6ab9/deepinfer/model_executor/models/v4_modules/mlp.py#L184-L201) [DeepGEMM Mega MoE API](https://github.com/deepseek-ai/DeepGEMM/blob/1fc9c66975ee322d628b3288534ca0e9ce12a64d/deep_gemm/mega/__init__.py#L18-L76)

## 从训练均衡到运行时的负载偏斜

MoE 训练会约束每个 expert 收到的 token 数，以减少 token dropping 或明显过载；DeepSeek-V3 的 batch-level bias 更新与轻量 sequence-level balance loss，是把跨 batch 和单序列热点分别处理的例子。[DeepSeek-V3 技术报告 §2.1.2–2.1.3](https://arxiv.org/html/2412.19437v2)

执行系统还要关心另一层：负载落在哪个 rank、节点间发送多少字节、每组 token 是否足以摊薄 GEMM 开销，以及哪张设备最后完成。专家 token 数相同，不代表字节数、计算量或链路距离相同；训练时全局均匀，也不保证在线请求里每个 batch 都均匀。node-limited routing 可以控制一个 token 跨越的节点数，却可能把路由选择限制在较小设备集合。它体现了“路由质量—通信局部性—负载平衡”的联合取舍，不只是路由器超参数。[DeepSeek-V3 技术报告 §2.1.3、§3](https://arxiv.org/html/2412.19437v2)

因此，研究或报告 MoE 执行性能时，至少要把模型/总专家数、每 token 激活专家数、EP/TP/DP 拓扑、每设备 token 分布、dtype、batch、prefill/decode 阶段、节点互联、buffer/对齐策略和计时边界放在一起。单报“激活参数量”不能解释通信，单报“all-to-all 带宽”也不能解释端到端 token 延迟。

## 从负载均衡训练到负载均衡执行

**训练时让专家长期被合理使用**，与**执行时让当前这一批在设备间及时完成**，是两种不同目标。辅助负载损失或路由偏置影响 router 学到的分配规律；运行时均衡器通常保持逻辑 gate 输出不变，改 token 去哪个物理专家实例、是否临时复制权重。后者能处理一批 prompt 的领域集中，但要额外付出规划、传输和存储成本。

代表方法解决的是不规则性的不同部分：

| 路线 | 它改变什么 | 主要收益 | 主要代价与边界 |
|---|---|---|---|
| 容量上限、丢弃或 padding | 限制每个 expert token batch 的大小 | 形状规则，设备和 kernel 容易安排 | 丢弃会改变参与计算的 token；padding 浪费计算和内存 |
| MegaBlocks 的 block-sparse dropless 计算 | 以 block-sparse 矩阵表达每轮变化的专家连接 | 保留全部路由 token，避免固定专家容量造成的语义性丢弃 | 它解决专家 MLP 内部动态稀疏计算，不负责跨 rank 负载迁移；v1 的 token 组仍 pad 到 128 的块边界（§5.2） |
| 历史负载驱动的专家放置/复制（EPLB 类） | 根据过去窗口移动或复制热点专家 | 把权重搬运摊到多批，决策可提前完成 | 负载变化快时计划会过期；按最近平均统计不一定能均衡当前 microbatch |
| LLEP 的当前批次 spill | 依据 gate 后实际负载，把过载专家的一部分 token 和权重交给最空闲 rank | 保留逻辑路由，按当前负载均衡设备上的工作和接收内存 | planner、token 重排和权重传输进入热路径；小批次、碎片化 GEMM、慢互联会吃掉收益 |
| UltraEP 的逐层 quota + replication + reroute | 当前 layer/microbatch 联合决定副本、负载配额和每个 token 的物理目的地 | 对快速变化负载作精确响应，并把复制、重路由和通信一起优化 | 论文以 rack-scale 快速 scale-up 互联为关键前提；planner 与权重复制仍在前向关键路径 |

MegaBlocks 说明“**不丢 token**”不是“没有不规则开销”：论文将专家 MLP 写成 block-sparse 计算，定制动态稀疏 kernel 和路由排列；其原文 §5.2 说明 token group 仍需补到 128 的块边界。论文在 A100/CUDA 11.5、CUTLASS 2.5 的训练条件下报告了相对 Tutel 的端到端速度结果（§6）；这里引用它是为了说明 block 粒度如何把动态负载变成 GPU 能处理的结构，不把旧硬件上的速度数字外推到当前 serving 系统。[MegaBlocks §4–6](https://arxiv.org/html/2211.15841)

LLEP 与 UltraEP 进一步把“本批由谁执行”移到系统运行时来决定。LLEP 的论文在 8 张 H200、受控失衡的 MoE 层实验中报告：95% token 集中至一个 expert 时最高约 6.11 倍于标准 EP（§5.1）；完整 gpt-oss-120B 前向场景则报告约 1.88 倍，评测使用论文的 Megatron-Math 请求样本（§5.2）。两者差距提醒读者：单层热点压力测试不等于全模型 serving 收益。方法机制、参数约束和实验条件见 [LLEP 精读](papers/2601.17111-llep.md)。

UltraEP 把动态复制扩展到 rack-scale 大 EP：每个 expert layer 的真实负载都可形成新计划，quota solver 一起决定复制槽和 token reroute；通过优先使用本 rank 的 quota 保持流量局部性。论文在每 rack 64 GPU、最多 256 GPU 的公开云集群和 bf16 模型设置中，报告 serving prefill 达到理想强制均衡吞吐的约 90%–97%（§8.1–8.2）。这不是对普通 RDMA 多机或 decode 阶段的保证；rack 级 scale-up 连接让逐层复制与重路由有可行的物理成本基础。方法与边界见 [UltraEP 精读](papers/2606.04101-ultraep.md)。

DeepEP 位于这些 planner 的**数据面**：固定提交 `f6aa38fe06cd4a0489e7730365d4e0114970a2f3` 提供 `EPBuffer.lb_prefetch_weights` 与 `lb_reduce_grads`，用于跨 NVLink 域复制专家权重、将副本 FP32 梯度累回主专家；但 `redundancy_mapping`、token 重路由计划和专家 GEMM 由调用方提供。因此应把“快速通信原语”“选择如何均衡的规划器”和“实际处理 token 的模型执行器”视为三个接口层。[DeepEP 固定版本 README §Expert load balancing](https://github.com/deepseek-ai/DeepEP/blob/f6aa38fe06cd4a0489e7730365d4e0114970a2f3/README.md#expert-load-balancing) [EPBuffer API `ep.py:854–905`](https://github.com/deepseek-ai/DeepEP/blob/f6aa38fe06cd4a0489e7730365d4e0114970a2f3/deep_ep/buffers/ep.py#L854-L905) [weight prefetch kernel](https://github.com/deepseek-ai/DeepEP/blob/f6aa38fe06cd4a0489e7730365d4e0114970a2f3/deep_ep/include/deep_ep/impls/ep/prefetch_weights.cuh#L25-L92) [gradient reduction kernel](https://github.com/deepseek-ai/DeepEP/blob/f6aa38fe06cd4a0489e7730365d4e0114970a2f3/deep_ep/include/deep_ep/impls/ep/reduce_grads.cuh#L24-L92)

这形成一条由算法到系统的阅读主线：router 负责逻辑专家选择；planner 决定物理放置/份额；dispatch 把 token 搬至实例；grouped GEMM 以专家分组计算；combine 恢复逻辑路由输出；训练反向还需同步副本梯度。负载平衡应问“这一轮瓶颈是 token 计数、GEMM 粒度、接收内存还是链路热点”，而不是笼统问“专家是否均匀”。

## 同一层的专家并集如何改变投机验证

一轮投机验证可以在一次目标调用里处理多个位置。稠密模型往往能让它们共享同一套前馈权重，MoE 则要加载所有位置选中专家的并集。假设每个词元选择两个专家，四个位置始终需要处理八个词元与专家的配对。若各自选择相同的一对，只需两套权重。若彼此没有重叠，最多需要八套。配对数相同，权重访问与潜在的跨卡目的地却不同。已经被拒绝的候选同样消耗过本轮的执行预算。

[MoE 投机加速上限研究](../SpeculativeDecoding/papers/2612.47734-moe-verification-cost.md) 在 Qwen3.6-35B-A3B 和稠密的 Qwen3.6-27B 上比较四位置与八位置的 MTP 验证。作者在单序列、权重全部驻留 GPU 的对照中发现，两者都多提交约一个词元，稠密模型的速度提高，MoE 的每轮开销却增长得更快。把所有路由专家移到主机之后，另外访问的专家对理想加速与实际结果之间差距的贡献进一步上升。验证窗口应当由预计产出与输入相关的真实成本共同决定。

[专家路由与验证预算](../SpeculativeDecoding/topics/moe-routing-and-verification.md) 对比了三个可干预的阶段。草稿器减少专家只影响候选及生成成本，缓存策略提前调入专家改变的是等待时间，验证端删除专家则可能改变最终目标分布。多卡情况下还要把并集映射到每张设备，观察是否出现少数分区迟迟不能完成的情形。

### 专家权重驻留在哪里

当专家无法全部驻留时，路由的代价还包括缺页。[CCAMoE §3.3–3.5](https://arxiv.org/html/2611.28550v1#S3.SS3) 让起草阶段在当前缓存中选择可用专家，并利用原始路由提示提前调入后续可能需要的权重。草稿阶段不必同步等待每次缺页，起草路径偏离原始路由的程度却会影响接受概率。控制器因而同时参考路由扰动、词分布的不确定性与实际执行时间。

[MoE-Suika](papers/2612.32217-moe-suika.md) 研究另一种资源条件。若设备上已经有用于预测的四位专家权重，主机可以只发送配合量化码与组尺度便能恢复原始权重的信息。压得越紧，一次缺页传输的数据越少，同等显存还能保留更多专家，但每次调用都要重新恢复权重。论文在同一张 GPU 上限制 PCIe 带宽，说明布局选择会随传输与恢复成本的相对大小改变。前一种工作的关键变量是预取能否赶在需要之前完成，后一种工作则改变每次缺页的代价。

## 注意力与前馈网络分离后怎样比较资源

[FastAFD](papers/2611.07149-fastafd.md) 将注意力和专家放入两个设备池，交错运行不同微批次。权重移出让注意力设备容纳更多历史，又把部分专家计算隐藏到另一组请求的注意力时间里。收益需要支付专用专家设备的成本。若注意力节点与前馈节点的数量比为 $r$，按全部设备计算时，每张注意力卡的吞吐优势还要乘上 $r/(r+1)$。同机部署扩大专家并行宽度也能释放显存，论文因此在相同机架中为每种上下文选择同机基线的宽度。

推理引擎观测到的通信时间还包含等待其他节点的时间。[互连时间分解 §4–6](https://arxiv.org/html/2612.24012v1#S4) 通过追踪路由的离散事件模拟，把实际发送时间、链路固有延迟和各节点到达同步点的时间差分开。复制所有词都需要的共享专家可能减少最慢节点上的排队，多播可以减少分发路径上重复发送的字节。若某层主要等待负载最重的节点，单纯提高链路带宽能消除的时间就很有限。这项研究用公开测量校准和检验模型，模拟中的归因与 FastAFD 在具体机架上的实测互为补充。

## 延伸阅读

1. 先读[MoE 总览](../../LLM/MoE/report.md)中路由、负载均衡和专家并行部分，建立 token-choice / expert-choice、路由权重、辅助损失与通信的概念框架。
2. 读 [MegaBlocks](https://arxiv.org/html/2211.15841) §4–5，先理解为什么动态 token 分布要求 block-sparse 专家计算。
3. 读 [LLEP](papers/2601.17111-llep.md) 再读 [UltraEP](papers/2606.04101-ultraep.md)，比较逐批 token spill 与 rack-scale quota/副本规划。
4. 再读 DeepInfer 的[主报告](../../OpenSource/DeepInfer/report.md)，理解一次请求的调度、状态和模型执行边界；本专题只放大其中的 MoE 专家通信路径。
5. 逐段读[DeepEP V2 dispatch–compute–combine 实现追踪](implementation/deepep-v2-dispatch-compute-combine.md)，关注 `EPHandle`、prefix sums、grouped GEMM 与 event 顺序如何形成跨库契约。
6. 最后回到 DeepInfer 固定版本 `mlp.py` 的显式 EP 和 Mega MoE 分支，判断具体硬件、dtype、并行组落在哪条路径。

本专题的研究范围是 DeepInfer 一个固定版本调用 DeepEP/DeepGEMM 的源码行为。它不证明所有 MoE 框架使用相同 buffer 协议、拓扑或 overlap；没有运行多 rank 通信、kernel、模型和性能测试，也没有从静态调用关系推断真实集群的速度、扩展效率或故障恢复。
