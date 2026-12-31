# KV 缓存的论文与实现依据

| 来源 | 版本与定位 | 主要依据 |
| --- | --- | --- |
| S1 · [Mooncake](https://www.usenix.org/conference/fast25/presentation/qin) | FAST ’25，第 155–170 页，§3.1–3.2、图 2–4，§4.1–4.2、算法 1，§5.1–5.4、表 2 | 分层缓存、集群调度、传输与服务容量。扩展预印本 [v5](https://arxiv.org/abs/2407.00079v5)包含额外模拟实验 |
| S2 · [LMCache](https://arxiv.org/html/2510.09665v2) | arXiv v2，§4–6，§8.1–8.7 | 分块传输、连接器与存储管理。论文实验使用 v0.3.6 |
| S3 · [LMCache 源码](https://github.com/LMCache/LMCache/tree/ff9185d419e1ce55c9f4f1ad84a4f4f1f06af7be) | 2026-10-23 固定版本，`LMCacheConnectorV1Dynamic`、`lmcache.inprocess.v1`、`PDBackendAsync` | [异步状态与源码行号](../implementation/lmcache-vllm-v1.md)，包括分配、传输、加载与取消。采用静态源码分析 |
| S4 · LMCache 多进程文档 | 2026-10-23 访问的[配置说明](https://docs.lmcache.ai/mp/configuration.html)、[二级存储](https://docs.lmcache.ai/mp/l2_storage.html)、[指标说明](https://docs.lmcache.ai/mp/observability/metrics.html) | 配置与指标的含义。请求标签和有效期用于元数据管理，租户隔离还依赖独立的访问控制 |
| S5 · [KVBits](https://arxiv.org/html/2612.40502v2) | v2，图 1、§2、§6 | 跨层压缩表示、计算顺序与固定开销 |
| S6 · [PanoSpec](https://arxiv.org/html/2612.42594v1) | v1，§3–5、图 2 与图 4 | 量化标签辅助的无损传输与固定草稿对照 |
| S7 · [Coda](https://arxiv.org/html/2612.22688v1) | v1，§3、图 7–11、图 14 与图 17 | [分层取回与自投机](../papers/2612.22688-coda.md)，小页与传输段、混合调度、逐层双缓冲 |
| S8 · [HiDraft](https://arxiv.org/pdf/2612.14420v1) 与 [InvariKV](https://arxiv.org/html/2612.48839v1) | 前者 §3–4，后者 §3 与表 2 | 草稿器历史的分层管理与压缩目标的状态更新边界 |
| S9 · [ORAS](https://arxiv.org/html/2612.31797v1) | v1，§4、§6.1、图 10–14 | [跨工具调用的缓存与恢复](../papers/2612.31797-oras.md)，语义段留存、周期取回与固定轨迹回放 |
| S10 · [CacheSplice](https://arxiv.org/html/2612.45583v1) | v1，§3、图 7–8、表 2 | [按需补回低位信息](../papers/2612.45583-cachesplice.md) |
| S11 · [SSP](https://arxiv.org/html/2612.33266v1) | v1，§3，重算边界与误差分配 | [预填充时选择重算位置](../papers/2612.33266-self-speculative-prefill.md) |

## 相关系统

[vLLM](../../../OpenSource/vllm/report.md) 与 [SGLang](../../../OpenSource/sglang/report.md) 分别提供分页与前缀树的引擎内复用实例。[DeepInfer](../../../OpenSource/DeepInfer/report.md) 的固定版本主要用于解释推理运行时，完整跨实例缓存服务的分析以表中 S1–S4 为依据。
