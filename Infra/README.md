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
| **KV Cache 与预填充／解码分离** | [KV Cache 服务与 Prefill/Decode 分离：什么时候复用，什么时候传输](<KVCachePD/report.md>) | 112 行 |
| **MoE 执行与专家通信** | [MoE 执行：从专家路由到跨设备回收](<MoEExecution/report.md>) | 95 行 |
| **模型量化与边缘部署** | [模型量化与边缘部署研究报告](<QuantizationEdge/report.md>) | 259 行 |
| **在线推理服务与评测** | [在线 LLM Serving：SLO、Goodput 与请求完整性](<ServingEvaluation/report.md>) | 93 行 |
| **投机解码** | [投机解码：草稿生成、目标验证与系统加速](<SpeculativeDecoding/report.md>) | 584 行 |
| **分布式训练基础设施** | [大模型训练基础设施与分布式训练研究报告](<TrainingInfra/report.md>) | 295 行 |

## 📎 子文档

<details>
<summary><b>KV Cache 与预填充／解码分离</b>（5 份）</summary>

* [implementation/lmcache-vllm-v1.md](<KVCachePD/implementation/lmcache-vllm-v1.md>) — 67 行 / 14,287 B
* [LMCache：把 KV 搬运做成引擎外的分层存储](<KVCachePD/papers/lmcache-system-paper.md>) — 26 行 / 3,198 B
* [Mooncake：KVCache-centric 服务与 P/D 分离](<KVCachePD/papers/mooncake-fast25.md>) — 21 行 / 3,051 B
* [sources/CANDIDATES.md](<KVCachePD/sources/CANDIDATES.md>) — 13 行 / 1,614 B
* [sources/MANIFEST.md](<KVCachePD/sources/MANIFEST.md>) — 22 行 / 4,882 B

</details>

<details>
<summary><b>MoE 执行与专家通信</b>（3 份）</summary>

* [implementation/deepep-v2-dispatch-compute-combine.md](<MoEExecution/implementation/deepep-v2-dispatch-compute-combine.md>) — 78 行 / 15,317 B
* [LLEP：把过载专家的部分计算临时搬到空闲 GPU](<MoEExecution/papers/2601.17111-llep.md>) — 45 行 / 5,234 B
* [UltraEP：精确负载下的逐层专家复制与重路由](<MoEExecution/papers/2606.04101-ultraep.md>) — 49 行 / 6,061 B

</details>

<details>
<summary><b>模型量化与边缘部署</b>（9 份）</summary>

* [AQLM：用多个学得的码本压缩权重向量](<QuantizationEdge/papers/2401.06118-aqlm.md>) — 23 行 / 2,849 B
* [KIVI：Key 和 Value 为什么不沿同一维度量化](<QuantizationEdge/papers/2402.02750-kivi.md>) — 21 行 / 2,720 B
* [QuaRot：让同一个 Transformer 在旋转坐标中更容易量化](<QuantizationEdge/papers/2404.00456-quarot.md>) — 29 行 / 3,981 B
* [QServe：W4A8KV4 为什么需要协同设计](<QuantizationEdge/papers/2405.04532-qserve.md>) — 21 行 / 2,761 B
* [SpinQuant：学习量化友好的旋转，而非接受随机种子](<QuantizationEdge/papers/2405.16406-spinquant.md>) — 29 行 / 3,770 B
* [VecInfer：把 KV 向量码本和 Attention kernel 放在一起设计](<QuantizationEdge/papers/2510.06175-vecinfer.md>) — 25 行 / 3,279 B
* [LC-QAT：把 2-bit 向量码本改写成可微的线性结构](<QuantizationEdge/papers/2606.10531-lc-qat.md>) — 27 行 / 3,718 B
* [QATFactory：让训练期量化数值对齐部署格式](<QuantizationEdge/papers/2609.39223-qatfactory.md>) — 32 行 / 4,461 B
* [量化感知适配与原生低精度训练：模型从哪里开始量化？](<QuantizationEdge/topics/low-precision-training.md>) — 46 行 / 7,033 B

</details>

<details>
<summary><b>在线推理服务与评测</b>（3 份）</summary>

* [DistServe: Disaggregating Prefill and Decoding for Goodput-optimized Large Language Model Serving](<ServingEvaluation/papers/2401.09670-distserve.md>) — 23 行 / 3,276 B
* [Revisiting Service Level Objectives and System Level Metrics in Large Language Model Serving](<ServingEvaluation/papers/2410.14257-slo-goodput.md>) — 33 行 / 4,110 B
* [sources/MANIFEST.md](<ServingEvaluation/sources/MANIFEST.md>) — 9 行 / 1,815 B

</details>

<details>
<summary><b>投机解码</b>（83 份）</summary>

* [legacy/speculative-block-diffusion.md](<SpeculativeDecoding/legacy/speculative-block-diffusion.md>) — 230 行 / 18,837 B
* [legacy/speculative-cascade-heterogeneous.md](<SpeculativeDecoding/legacy/speculative-cascade-heterogeneous.md>) — 12 行 / 1,084 B
* [legacy/speculative-classical-and-self.md](<SpeculativeDecoding/legacy/speculative-classical-and-self.md>) — 157 行 / 12,113 B
* [legacy/speculative-domain-language.md](<SpeculativeDecoding/legacy/speculative-domain-language.md>) — 182 行 / 14,598 B
* [legacy/speculative-draft-training-2026.md](<SpeculativeDecoding/legacy/speculative-draft-training-2026.md>) — 199 行 / 15,847 B
* [legacy/speculative-eagle-series.md](<SpeculativeDecoding/legacy/speculative-eagle-series.md>) — 113 行 / 11,905 B
* [legacy/speculative-edge-cloud-hardware.md](<SpeculativeDecoding/legacy/speculative-edge-cloud-hardware.md>) — 182 行 / 18,130 B
* [legacy/speculative-multimodal.md](<SpeculativeDecoding/legacy/speculative-multimodal.md>) — 152 行 / 15,666 B
* [legacy/speculative-stochastic-verification.md](<SpeculativeDecoding/legacy/speculative-stochastic-verification.md>) — 234 行 / 28,412 B
* [legacy/speculative-systems-and-frameworks.md](<SpeculativeDecoding/legacy/speculative-systems-and-frameworks.md>) — 206 行 / 18,540 B
* [legacy/speculative-training-optimization.md](<SpeculativeDecoding/legacy/speculative-training-optimization.md>) — 128 行 / 14,089 B
* [HCSpec：草稿越往后，是否应该越轻？](<SpeculativeDecoding/papers/2026.acl-long.353-hcspec.md>) — 32 行 / 5,022 B
* [HeteroSpec：把验证预算投向更可能延长接受前缀的上下文](<SpeculativeDecoding/papers/2026.acl-long.589-heterospec.md>) — 42 行 / 5,874 B
* [PV-Decoding：让扩散解码按置信度逐级验证](<SpeculativeDecoding/papers/2026.findings-emnlp.2228-pv-decoding.md>) — 49 行 / 7,790 B
* [SpecInfer：token tree 验证与多步投机采样（Miao et al., 2023–2024）](<SpeculativeDecoding/papers/2305.09781-specinfer.md>) — 201 行 / 15,667 B
* [Medusa：并行解码头与树注意验证（Cai et al., ICML 2024）](<SpeculativeDecoding/papers/2401.10774-medusa.md>) — 204 行 / 15,815 B
* [EAGLE / EAGLE-2 / EAGLE-3：特征级草稿、动态树与训练目标演进（2024–2025）](<SpeculativeDecoding/papers/2401.15077-eagle-series.md>) — 244 行 / 19,850 B
* [Lookahead Decoding：用 Jacobi 轨迹换解码步数（Fu et al., 2024）](<SpeculativeDecoding/papers/2402.02057-lookahead.md>) — 202 行 / 15,270 B
* [Sequoia：把树形草稿、采样鲁棒性和硬件预算放进同一个优化问题](<SpeculativeDecoding/papers/2402.12374-sequoia.md>) — 76 行 / 9,166 B
* [MagicDec：长上下文、大 batch 下投机解码的临界条件（Sadhukhan et al., 2024–2025）](<SpeculativeDecoding/papers/2408.11049-magicdec.md>) — 200 行 / 14,379 B
* [Traversal Verification：先比较整条候选路径，再决定接受哪一段](<SpeculativeDecoding/papers/2505.12398-traversal-verification.md>) — 61 行 / 7,601 B
* [Spiffy：让扩散语言模型为自己草拟后续去噪状态](<SpeculativeDecoding/papers/2509.18085-spiffy.md>) — 19 行 / 2,586 B
* [AdaSPEC：用参考模型挑选草稿蒸馏信号](<SpeculativeDecoding/papers/2510.19779-adaspec.md>) — 49 行 / 5,391 B
* [TLT：把 drafter 更新藏进 reasoning RL 的长尾空档](<SpeculativeDecoding/papers/2511.16665-tlt-adaptive-drafter.md>) — 58 行 / 7,214 B
* [HSD：在可访问分支间分层平衡概率质量](<SpeculativeDecoding/papers/2601.05724-hsd.md>) — 84 行 / 8,788 B
* [VSD：把草稿训练从单 token 拟合改成路径接受](<SpeculativeDecoding/papers/2602.05774-vsd.md>) — 66 行 / 7,379 B
* [DFlash：让块扩散只负责草稿](<SpeculativeDecoding/papers/2602.06036-dflash.md>) — 21 行 / 2,771 B
* [Dynamic Delayed Tree Expansion：把随机分支推迟到更有价值的深度](<SpeculativeDecoding/papers/2602.16994-delayed-tree.md>) — 83 行 / 9,007 B
* [DDTree：用扩散草稿的位置分布搭候选树](<SpeculativeDecoding/papers/2604.12989-ddtree.md>) — 21 行 / 2,490 B
* [Component-Aware Self-Speculation：混合架构能否把内部子网络当草稿器？](<SpeculativeDecoding/papers/2605.01106-component-aware-self-spec.md>) — 51 行 / 7,035 B
* [Test-Time Speculation：把每轮 target 验证变成草稿器的在线学习信号](<SpeculativeDecoding/papers/2605.09329-test-time-speculation.md>) — 49 行 / 6,904 B
* [Attention Drift：草稿链越长，内部注意力为何逐步离开 target 表征？](<SpeculativeDecoding/papers/2605.09992-attention-drift.md>) — 52 行 / 6,283 B
* [D-PACE：按连续接受机会动态分配 draft 训练权重](<SpeculativeDecoding/papers/2605.18810-dpace.md>) — 56 行 / 6,035 B
* [CaDDTree：让扩散草稿树按吞吐而不是接受长度定预算](<SpeculativeDecoding/papers/2606.01813-caddtree.md>) — 53 行 / 8,309 B
* [DFlare：让每层 draft 学会看不同的 target 层](<SpeculativeDecoding/papers/2606.02091-dflare.md>) — 23 行 / 2,424 B
* [PoE-Bridge：用中间分布缓和 diffusion 与 AR 的差异](<SpeculativeDecoding/papers/2606.08048-poe-bridge.md>) — 17 行 / 2,114 B
* [When Is a Draft Accepted?：给贪心与树形局部接受条件建立 KL 证书](<SpeculativeDecoding/papers/2606.30265-when-is-draft-accepted.md>) — 32 行 / 3,833 B
* [DSpark：并行草稿补上块内依赖，再按负载决定验证多长](<SpeculativeDecoding/papers/2607.05147-dspark.md>) — 50 行 / 7,524 B
* [SpecLA：当 target 的历史是递归状态，树验证怎样并行？](<SpeculativeDecoding/papers/2607.16673-specla.md>) — 85 行 / 10,809 B
* [PRESTO：把 diffusion 边际分数校准到 AR 前缀](<SpeculativeDecoding/papers/2607.22634-presto.md>) — 19 行 / 2,452 B
* [Approximate Speculative Decoding：给 greedy 验证一个可累计的偏离预算](<SpeculativeDecoding/papers/2608.03447-approximate-sd.md>) — 70 行 / 8,066 B
* [DARTree：让扩散草稿保留每条树枝的因果校正](<SpeculativeDecoding/papers/2608.13524-dartree.md>) — 31 行 / 3,850 B
* [DFlow：让被拒绝后缀的 verifier 表示跨轮流向草稿器](<SpeculativeDecoding/papers/2609.06498-dflow.md>) — 56 行 / 8,514 B
* [RheoSampling：随机动态树的 one-hot 困境与双身份解耦（Hu et al., 2026）](<SpeculativeDecoding/papers/2609.21827-rheosampling.md>) — 216 行 / 15,804 B
* [Acceptance-Aware Training：让草稿损失看见“前面拒绝会作废后缀”](<SpeculativeDecoding/papers/2609.24150-acceptance-aware-training.md>) — 74 行 / 8,060 B
* [H-Spec：用目标 KV 与末位摘要，去掉独立草稿 KV 缓存](<SpeculativeDecoding/papers/2609.24197-hspec.md>) — 47 行 / 6,070 B
* [SpecStream：长上下文下把 KV 等待变成可计算窗口](<SpeculativeDecoding/papers/2609.33184-specstream.md>) — 44 行 / 5,416 B
* [DSpine：在并行草稿的每一层，把前驱预测传给后继位置](<SpeculativeDecoding/papers/2609.36173-dspine.md>) — 51 行 / 8,483 B
* [UBTree：用并行 bigram 边评分，把块草稿扩成多条可验证路径](<SpeculativeDecoding/papers/2609.39972-ubtree.md>) — 42 行 / 6,945 B
* [TLAR：让模型在长推理中检索自己的已生成轨迹](<SpeculativeDecoding/papers/2610.07350-tlar.md>) — 54 行 / 9,515 B
* [Secure Speculative Decoding for Large Language Models](<SpeculativeDecoding/papers/2610.08678-secure-sd.md>) — 55 行 / 6,108 B
* [EDR：把草稿目标从窗口接受长度推进到全序列解码轮次](<SpeculativeDecoding/papers/2610.10411-expected-decoding-rounds.md>) — 56 行 / 7,869 B
* [Exit-Guided Speculative Decoding：固定树的接受上限、直接验证与草稿反馈](<SpeculativeDecoding/papers/2610.11750-exit-guided-tree-verification.md>) — 56 行 / 7,463 B
* [Adaptive DHiSparse：稀疏 KV 层级怎样与投机验证共用内存](<SpeculativeDecoding/papers/2610.13708-adaptive-dhisparse.md>) — 52 行 / 8,113 B
* [SPOT：预测扩散语言模型下一步提交哪个位置](<SpeculativeDecoding/papers/2610.22543-spot.md>) — 52 行 / 5,969 B
* [DLite：面向 Agent 的无历史草稿器](<SpeculativeDecoding/papers/2610.23787-dlite.md>) — 48 行 / 6,161 B
* [D-PAL：让接受权重看见完整 target 分布](<SpeculativeDecoding/papers/2610.28355-dpal.md>) — 46 行 / 6,551 B
* [长 CoT 中的投机接受会随生成位置衰减吗？](<SpeculativeDecoding/papers/2610.30644-long-position-acceptance.md>) — 51 行 / 6,724 B
* [ValuSpec：在 target 验证前筛掉低价值候选分支](<SpeculativeDecoding/papers/2610.31338-valuspec.md>) — 33 行 / 4,165 B
* [Speculative Diffusion：联合调节扩散努力与接受宽松度](<SpeculativeDecoding/papers/2610.31819-speculative-diffusion.md>) — 53 行 / 5,262 B
* [Soft-MTP：让多 token 预测头学习“模型自己的未来分布”](<SpeculativeDecoding/papers/2610.38331-soft-mtp.md>) — 37 行 / 4,662 B
* [Adversarial Speculative Reasoning：把草稿器变成“精度调度器”](<SpeculativeDecoding/papers/2611.05345-adversarial-speculative-reasoning.md>) — 46 行 / 6,059 B
* [Hybrid Spark：让内容为每个请求选择草稿器](<SpeculativeDecoding/papers/2611.05611-hybrid-spark.md>) — 53 行 / 6,050 B
* [DSpine2：混合架构的双路记忆与块内前驱预测](<SpeculativeDecoding/papers/2612.42290-dspine2.md>) — 47 行 / 5,187 B
* [PanoSpec 如何利用量化草稿减少验证时的 KV 传输](<SpeculativeDecoding/papers/2612.42594-panospec.md>) — 32 行 / 3,662 B
* [TurboDecode 如何恢复超长投机验证后的递归状态](<SpeculativeDecoding/papers/2612.43779-turbodecode.md>) — 46 行 / 4,705 B
* [Gumbo 如何让动态草稿树支持高温采样](<SpeculativeDecoding/papers/2612.44440-gumbo.md>) — 43 行 / 4,328 B
* [LEND：长上下文草稿中的目标模型检索头复用](<SpeculativeDecoding/papers/2612.45079-lend.md>) — 47 行 / 4,478 B
* [DSparse：基于历史续写片段的稀疏草稿注意力](<SpeculativeDecoding/papers/2612.45354-dsparse.md>) — 50 行 / 4,472 B
* [EAGLE-4 精读：把「这轮草稿多深、多宽」交给实测成本](<SpeculativeDecoding/papers/eagle4-one-flexible-drafter.md>) — 211 行 / 19,192 B
* [SGLang 实现核验：EAGLE 草稿链与 topk=1 的拒绝采样（仓库 @ 2a08e261）](<SpeculativeDecoding/papers/sglang-implementation.md>) — 220 行 / 15,358 B
* [vLLM 实现核验：投机解码的 draft/verify 两条路径（仓库 @ 2b85d9cb）](<SpeculativeDecoding/papers/vllm-implementation.md>) — 227 行 / 18,077 B
* [sources/CANDIDATES.md](<SpeculativeDecoding/sources/CANDIDATES.md>) — 123 行 / 17,266 B
* [sources/CODE-AUDIT.md](<SpeculativeDecoding/sources/CODE-AUDIT.md>) — 99 行 / 12,828 B
* [sources/MANIFEST.md](<SpeculativeDecoding/sources/MANIFEST.md>) — 121 行 / 22,135 B
* [横切专题①：投机解码的算法家族谱系](<SpeculativeDecoding/topics/algorithm-families.md>) — 166 行 / 12,962 B
* [扩散语言模型与投机解码：草稿、验证和生成目标](<SpeculativeDecoding/topics/diffusion-drafters.md>) — 141 行 / 23,985 B
* [草稿器跨模型复用与验证分布的选择](<SpeculativeDecoding/topics/draft-reuse-and-verification.md>) — 44 行 / 5,157 B
* [横切专题：草稿从哪里来，怎样训练到会被接受](<SpeculativeDecoding/topics/draft-side-and-training.md>) — 115 行 / 19,634 B
* [草稿位置与验证上下文为何需要不同预算](<SpeculativeDecoding/topics/heterogeneous-budget-allocation.md>) — 34 行 / 3,978 B
* [长上下文投机解码：稀疏检索、注意力头复用与递推状态](<SpeculativeDecoding/topics/long-context-drafting.md>) — 54 行 / 5,360 B
* [横切专题③：系统实现与吞吐—延迟权衡](<SpeculativeDecoding/topics/systems-throughput-latency.md>) — 232 行 / 20,155 B
* [横切专题②：验证、接受率与无损性的适用条件](<SpeculativeDecoding/topics/verification-acceptance.md>) — 201 行 / 17,444 B

</details>

<details>
<summary><b>分布式训练基础设施</b>（3 份）</summary>

* [PyTorch FSDP：参数分片如何变成可执行的训练流程](<TrainingInfra/papers/2304.11277-pytorch-fsdp.md>) — 52 行 / 8,091 B
* [Zero Bubble Pipeline Parallelism：把参数梯度移出关键路径](<TrainingInfra/papers/2401.10241-zero-bubble.md>) — 35 行 / 3,802 B
* [Pipeline Parallelism with Controllable Memory：从 building block 看激活生命周期](<TrainingInfra/papers/2405.15362-controllable-memory.md>) — 29 行 / 3,941 B

</details>

<!-- SCRIPT:panel-readme END -->

---

<sub>本 README 由 `scripts/library_index.py` 自动生成（`scripts/panels.json` 驱动）；完整索引见 [INDEX.md](<../INDEX.md>) 与 [index/](<../index/>)。</sub>
