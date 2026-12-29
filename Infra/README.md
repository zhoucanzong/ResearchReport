<div align="center" markdown="1">

# ⚙️ Infra

**6 条** · 追踪训练与推理中的计算、显存和等待，理解加速在什么条件下有效。

[← 返回首页](<../README.md>) · [完整索引](<../INDEX.md>) · [发展历程与技术谱系](<../docs/lineages/infra.md>) · [跨领域学习路线](<../docs/learning-paths.md>)

</div>

<!-- SCRIPT:panel-readme START · 由 scripts/library_index.py 生成，勿手改 -->

![Entries](https://img.shields.io/badge/Entries-6-3f51b5?style=flat-square)
![Panel](https://img.shields.io/badge/Panel-Infra-9e9e9e?style=flat-square)

## 专题内分析

| 所属报告 | 分册入口 |
| --- | --- |
| 模型量化与边缘部署 | [量化感知适配与原生低精度训练：模型从哪里开始量化？](<QuantizationEdge/topics/low-precision-training.md>) |
| 投机解码 | [横切专题①：投机解码的算法家族谱系](<SpeculativeDecoding/topics/algorithm-families.md>) |
| 投机解码 | [扩散语言模型与投机解码：草稿、验证和生成目标](<SpeculativeDecoding/topics/diffusion-drafters.md>) |
| 投机解码 | [草稿器跨模型复用与验证分布的选择](<SpeculativeDecoding/topics/draft-reuse-and-verification.md>) |
| 投机解码 | [横切专题：草稿从哪里来，怎样训练到会被接受](<SpeculativeDecoding/topics/draft-side-and-training.md>) |
| 投机解码 | [草稿位置与验证上下文为何需要不同预算](<SpeculativeDecoding/topics/heterogeneous-budget-allocation.md>) |
| 投机解码 | [长上下文投机解码：稀疏检索、注意力头复用与递推状态](<SpeculativeDecoding/topics/long-context-drafting.md>) |
| 投机解码 | [横切专题③：系统实现与吞吐—延迟权衡](<SpeculativeDecoding/topics/systems-throughput-latency.md>) |
| 投机解码 | [横切专题②：验证、接受率与无损性的适用条件](<SpeculativeDecoding/topics/verification-acceptance.md>) |

[查看研究专题与分析分册](<../index/by-topic.md>)

## 主报告

| 条目 | 报告 | 规模 |
| :-- | :-- | --: |
| **KV Cache 与预填充／解码分离** | [大语言模型推理中的键值缓存复用与预填充、解码分离](<KVCachePD/report.md>) | 138 行 |
| **MoE 执行与专家通信** | [MoE 执行：从专家路由到跨设备回收](<MoEExecution/report.md>) | 97 行 |
| **模型量化与边缘部署** | [模型量化与边缘部署研究报告](<QuantizationEdge/report.md>) | 251 行 |
| **在线推理服务与评测** | [在线 LLM Serving：SLO、Goodput 与请求完整性](<ServingEvaluation/report.md>) | 101 行 |
| **投机解码** | [投机解码：草稿生成、目标验证与系统加速](<SpeculativeDecoding/report.md>) | 425 行 |
| **分布式训练基础设施** | [大模型训练基础设施与分布式训练研究报告](<TrainingInfra/report.md>) | 291 行 |

## 📎 子文档

<details markdown="1">
<summary><b>KV Cache 与预填充／解码分离</b>（5 份）</summary>

**论文精读**

* [LMCache 的分层存储与跨实例传输](<KVCachePD/papers/lmcache-system-paper.md>)
* [Mooncake 的缓存放置与预填充调度](<KVCachePD/papers/mooncake-fast25.md>)

**源码分析**

* [LMCache 与 vLLM V1 的异步缓存交接](<KVCachePD/implementation/lmcache-vllm-v1.md>)

**辅助来源**

* [选文依据与范围](<KVCachePD/sources/CANDIDATES.md>)
* [来源与版本清单](<KVCachePD/sources/MANIFEST.md>)

</details>

<details markdown="1">
<summary><b>MoE 执行与专家通信</b>（3 份）</summary>

**论文精读**

* [LLEP：把过载专家的部分计算临时搬到空闲 GPU](<MoEExecution/papers/2601.17111-llep.md>)
* [UltraEP：精确负载下的逐层专家复制与重路由](<MoEExecution/papers/2606.04101-ultraep.md>)

**源码分析**

* [DeepEP V2：一次 dispatch 怎样变成一次 combine](<MoEExecution/implementation/deepep-v2-dispatch-compute-combine.md>)

</details>

<details markdown="1">
<summary><b>模型量化与边缘部署</b>（9 份）</summary>

**跨论文综合**

* [量化感知适配与原生低精度训练：模型从哪里开始量化？](<QuantizationEdge/topics/low-precision-training.md>)

**论文精读**

* [AQLM：用多个学得的码本压缩权重向量](<QuantizationEdge/papers/2401.06118-aqlm.md>)
* [KIVI：Key 和 Value 为什么不沿同一维度量化](<QuantizationEdge/papers/2402.02750-kivi.md>)
* [QuaRot：让同一个 Transformer 在旋转坐标中更容易量化](<QuantizationEdge/papers/2404.00456-quarot.md>)
* [QServe：W4A8KV4 为什么需要协同设计](<QuantizationEdge/papers/2405.04532-qserve.md>)
* [SpinQuant：学习量化友好的旋转，而非接受随机种子](<QuantizationEdge/papers/2405.16406-spinquant.md>)
* [VecInfer：把 KV 向量码本和 Attention kernel 放在一起设计](<QuantizationEdge/papers/2510.06175-vecinfer.md>)
* [LC-QAT：把 2-bit 向量码本改写成可微的线性结构](<QuantizationEdge/papers/2606.10531-lc-qat.md>)
* [QATFactory：让训练期量化数值对齐部署格式](<QuantizationEdge/papers/2609.39223-qatfactory.md>)

</details>

<details markdown="1">
<summary><b>在线推理服务与评测</b>（3 份）</summary>

**论文精读**

* [DistServe: Disaggregating Prefill and Decoding for Goodput-optimized Large Language Model Serving](<ServingEvaluation/papers/2401.09670-distserve.md>)
* [Revisiting Service Level Objectives and System Level Metrics in Large Language Model Serving](<ServingEvaluation/papers/2410.14257-slo-goodput.md>)

**辅助来源**

* [来源与版本清单](<ServingEvaluation/sources/MANIFEST.md>)

</details>

<details markdown="1">
<summary><b>投机解码</b>（83 份）</summary>

**跨论文综合**

* [横切专题①：投机解码的算法家族谱系](<SpeculativeDecoding/topics/algorithm-families.md>)
* [扩散语言模型与投机解码：草稿、验证和生成目标](<SpeculativeDecoding/topics/diffusion-drafters.md>)
* [草稿器跨模型复用与验证分布的选择](<SpeculativeDecoding/topics/draft-reuse-and-verification.md>)
* [横切专题：草稿从哪里来，怎样训练到会被接受](<SpeculativeDecoding/topics/draft-side-and-training.md>)
* [草稿位置与验证上下文为何需要不同预算](<SpeculativeDecoding/topics/heterogeneous-budget-allocation.md>)
* [长上下文投机解码：稀疏检索、注意力头复用与递推状态](<SpeculativeDecoding/topics/long-context-drafting.md>)
* [横切专题③：系统实现与吞吐—延迟权衡](<SpeculativeDecoding/topics/systems-throughput-latency.md>)
* [横切专题②：验证、接受率与无损性的适用条件](<SpeculativeDecoding/topics/verification-acceptance.md>)

**论文精读**

* [HCSpec：草稿越往后，是否应该越轻？](<SpeculativeDecoding/papers/2026.acl-long.353-hcspec.md>)
* [HeteroSpec：把验证预算投向更可能延长接受前缀的上下文](<SpeculativeDecoding/papers/2026.acl-long.589-heterospec.md>)
* [PV-Decoding：让扩散解码按置信度逐级验证](<SpeculativeDecoding/papers/2026.findings-emnlp.2228-pv-decoding.md>)
* [SpecInfer：token tree 验证与多步投机采样（Miao et al., 2023–2024）](<SpeculativeDecoding/papers/2305.09781-specinfer.md>)
* [Medusa：并行解码头与树注意验证（Cai et al., ICML 2024）](<SpeculativeDecoding/papers/2401.10774-medusa.md>)
* [EAGLE / EAGLE-2 / EAGLE-3：特征级草稿、动态树与训练目标演进（2024–2025）](<SpeculativeDecoding/papers/2401.15077-eagle-series.md>)
* [Lookahead Decoding：用 Jacobi 轨迹换解码步数（Fu et al., 2024）](<SpeculativeDecoding/papers/2402.02057-lookahead.md>)
* [Sequoia：把树形草稿、采样鲁棒性和硬件预算放进同一个优化问题](<SpeculativeDecoding/papers/2402.12374-sequoia.md>)
* [MagicDec：长上下文、大 batch 下投机解码的临界条件（Sadhukhan et al., 2024–2025）](<SpeculativeDecoding/papers/2408.11049-magicdec.md>)
* [Traversal Verification：先比较整条候选路径，再决定接受哪一段](<SpeculativeDecoding/papers/2505.12398-traversal-verification.md>)
* [Spiffy：让扩散语言模型为自己草拟后续去噪状态](<SpeculativeDecoding/papers/2509.18085-spiffy.md>)
* [AdaSPEC：用参考模型挑选草稿蒸馏信号](<SpeculativeDecoding/papers/2510.19779-adaspec.md>)
* [TLT：把 drafter 更新藏进 reasoning RL 的长尾空档](<SpeculativeDecoding/papers/2511.16665-tlt-adaptive-drafter.md>)
* [HSD：在可访问分支间分层平衡概率质量](<SpeculativeDecoding/papers/2601.05724-hsd.md>)
* [VSD：把草稿训练从单 token 拟合改成路径接受](<SpeculativeDecoding/papers/2602.05774-vsd.md>)
* [DFlash：让块扩散只负责草稿](<SpeculativeDecoding/papers/2602.06036-dflash.md>)
* [Dynamic Delayed Tree Expansion：把随机分支推迟到更有价值的深度](<SpeculativeDecoding/papers/2602.16994-delayed-tree.md>)
* [DDTree：用扩散草稿的位置分布搭候选树](<SpeculativeDecoding/papers/2604.12989-ddtree.md>)
* [Component-Aware Self-Speculation：混合架构能否把内部子网络当草稿器？](<SpeculativeDecoding/papers/2605.01106-component-aware-self-spec.md>)
* [Test-Time Speculation：把每轮 target 验证变成草稿器的在线学习信号](<SpeculativeDecoding/papers/2605.09329-test-time-speculation.md>)
* [Attention Drift：草稿链越长，内部注意力为何逐步离开 target 表征？](<SpeculativeDecoding/papers/2605.09992-attention-drift.md>)
* [D-PACE：按连续接受机会动态分配 draft 训练权重](<SpeculativeDecoding/papers/2605.18810-dpace.md>)
* [CaDDTree：让扩散草稿树按吞吐而不是接受长度定预算](<SpeculativeDecoding/papers/2606.01813-caddtree.md>)
* [DFlare 的逐层特征融合与渐进式草稿训练](<SpeculativeDecoding/papers/2606.02091-dflare.md>)
* [PoE-Bridge：用中间分布缓和 diffusion 与 AR 的差异](<SpeculativeDecoding/papers/2606.08048-poe-bridge.md>)
* [When Is a Draft Accepted?：给贪心与树形局部接受条件建立 KL 证书](<SpeculativeDecoding/papers/2606.30265-when-is-draft-accepted.md>)
* [DSpark：并行草稿补上块内依赖，再按负载决定验证多长](<SpeculativeDecoding/papers/2607.05147-dspark.md>)
* [SpecLA：当 target 的历史是递归状态，树验证怎样并行？](<SpeculativeDecoding/papers/2607.16673-specla.md>)
* [PRESTO：把 diffusion 边际分数校准到 AR 前缀](<SpeculativeDecoding/papers/2607.22634-presto.md>)
* [Approximate Speculative Decoding：给 greedy 验证一个可累计的偏离预算](<SpeculativeDecoding/papers/2608.03447-approximate-sd.md>)
* [DARTree：让扩散草稿保留每条树枝的因果校正](<SpeculativeDecoding/papers/2608.13524-dartree.md>)
* [DFlow：让被拒绝后缀的 verifier 表示跨轮流向草稿器](<SpeculativeDecoding/papers/2609.06498-dflow.md>)
* [RheoSampling：随机动态树的 one-hot 困境与双身份解耦（Hu et al., 2026）](<SpeculativeDecoding/papers/2609.21827-rheosampling.md>)
* [Acceptance-Aware Training：让草稿损失看见“前面拒绝会作废后缀”](<SpeculativeDecoding/papers/2609.24150-acceptance-aware-training.md>)
* [H-Spec：用目标 KV 与末位摘要，去掉独立草稿 KV 缓存](<SpeculativeDecoding/papers/2609.24197-hspec.md>)
* [SpecStream：长上下文下把 KV 等待变成可计算窗口](<SpeculativeDecoding/papers/2609.33184-specstream.md>)
* [DSpine：在并行草稿的每一层，把前驱预测传给后继位置](<SpeculativeDecoding/papers/2609.36173-dspine.md>)
* [UBTree：用并行 bigram 边评分，把块草稿扩成多条可验证路径](<SpeculativeDecoding/papers/2609.39972-ubtree.md>)
* [TLAR：让模型在长推理中检索自己的已生成轨迹](<SpeculativeDecoding/papers/2610.07350-tlar.md>)
* [Secure Speculative Decoding for Large Language Models](<SpeculativeDecoding/papers/2610.08678-secure-sd.md>)
* [EDR：把草稿目标从窗口接受长度推进到全序列解码轮次](<SpeculativeDecoding/papers/2610.10411-expected-decoding-rounds.md>)
* [Exit-Guided Speculative Decoding：固定树的接受上限、直接验证与草稿反馈](<SpeculativeDecoding/papers/2610.11750-exit-guided-tree-verification.md>)
* [Adaptive DHiSparse：稀疏 KV 层级怎样与投机验证共用内存](<SpeculativeDecoding/papers/2610.13708-adaptive-dhisparse.md>)
* [SPOT：预测扩散语言模型下一步提交哪个位置](<SpeculativeDecoding/papers/2610.22543-spot.md>)
* [DLite：面向 Agent 的无历史草稿器](<SpeculativeDecoding/papers/2610.23787-dlite.md>)
* [D-PAL：让接受权重看见完整 target 分布](<SpeculativeDecoding/papers/2610.28355-dpal.md>)
* [长 CoT 中的投机接受会随生成位置衰减吗？](<SpeculativeDecoding/papers/2610.30644-long-position-acceptance.md>)
* [ValuSpec：在 target 验证前筛掉低价值候选分支](<SpeculativeDecoding/papers/2610.31338-valuspec.md>)
* [Speculative Diffusion：联合调节扩散努力与接受宽松度](<SpeculativeDecoding/papers/2610.31819-speculative-diffusion.md>)
* [Soft-MTP：让多 token 预测头学习“模型自己的未来分布”](<SpeculativeDecoding/papers/2610.38331-soft-mtp.md>)
* [Adversarial Speculative Reasoning：把草稿器变成“精度调度器”](<SpeculativeDecoding/papers/2611.05345-adversarial-speculative-reasoning.md>)
* [Hybrid Spark：让内容为每个请求选择草稿器](<SpeculativeDecoding/papers/2611.05611-hybrid-spark.md>)
* [DSpine2：混合架构的双路记忆与块内前驱预测](<SpeculativeDecoding/papers/2612.42290-dspine2.md>)
* [PanoSpec 如何利用量化草稿减少验证时的 KV 传输](<SpeculativeDecoding/papers/2612.42594-panospec.md>)
* [TurboDecode 如何恢复超长投机验证后的递归状态](<SpeculativeDecoding/papers/2612.43779-turbodecode.md>)
* [Gumbo 如何让动态草稿树支持高温采样](<SpeculativeDecoding/papers/2612.44440-gumbo.md>)
* [LEND：长上下文草稿中的目标模型检索头复用](<SpeculativeDecoding/papers/2612.45079-lend.md>)
* [DSparse：基于历史续写片段的稀疏草稿注意力](<SpeculativeDecoding/papers/2612.45354-dsparse.md>)
* [EAGLE-4 精读：把「这轮草稿多深、多宽」交给实测成本](<SpeculativeDecoding/papers/eagle4-one-flexible-drafter.md>)

**源码分析**

* [SGLang 的 EAGLE 草稿与拒绝采样](<SpeculativeDecoding/papers/sglang-implementation.md>)
* [vLLM 的草稿采样与验证路径](<SpeculativeDecoding/papers/vllm-implementation.md>)

**辅助来源**

* [选文依据与范围](<SpeculativeDecoding/sources/CANDIDATES.md>)
* [源码审读范围](<SpeculativeDecoding/sources/CODE-AUDIT.md>)
* [来源与版本清单](<SpeculativeDecoding/sources/MANIFEST.md>)

**历史归档**

* [投机解码：块扩散与检索式方法](<SpeculativeDecoding/legacy/speculative-block-diffusion.md>)
* [HCSpec 与 HeteroSpec：旧稿已由正式论文精读替代](<SpeculativeDecoding/legacy/speculative-cascade-heterogeneous.md>)
* [投机解码：经典方法与自投机](<SpeculativeDecoding/legacy/speculative-classical-and-self.md>)
* [投机解码：领域与语种特化](<SpeculativeDecoding/legacy/speculative-domain-language.md>)
* [投机解码：草稿模型训练新法（2026）](<SpeculativeDecoding/legacy/speculative-draft-training-2026.md>)
* [投机解码中的 EAGLE 系列](<SpeculativeDecoding/legacy/speculative-eagle-series.md>)
* [投机解码：端侧、边缘与硬件](<SpeculativeDecoding/legacy/speculative-edge-cloud-hardware.md>)
* [投机解码：多模态投机解码](<SpeculativeDecoding/legacy/speculative-multimodal.md>)
* [投机解码：随机采样与验证正确性（T>0 下的无损性边界）](<SpeculativeDecoding/legacy/speculative-stochastic-verification.md>)
* [投机解码：系统级优化与框架生态](<SpeculativeDecoding/legacy/speculative-systems-and-frameworks.md>)
* [投机解码：训练目标优化](<SpeculativeDecoding/legacy/speculative-training-optimization.md>)

</details>

<details markdown="1">
<summary><b>分布式训练基础设施</b>（3 份）</summary>

**论文精读**

* [PyTorch FSDP：参数分片如何变成可执行的训练流程](<TrainingInfra/papers/2304.11277-pytorch-fsdp.md>)
* [Zero Bubble Pipeline Parallelism：把参数梯度移出关键路径](<TrainingInfra/papers/2401.10241-zero-bubble.md>)
* [Pipeline Parallelism with Controllable Memory：从 building block 看激活生命周期](<TrainingInfra/papers/2405.15362-controllable-memory.md>)

</details>

<!-- SCRIPT:panel-readme END -->

---

<sub>本 README 由 `scripts/library_index.py` 自动生成（`scripts/panels.json` 驱动）；详见[完整索引](<../INDEX.md>)与[研究专题](<../index/by-topic.md>)。</sub>
