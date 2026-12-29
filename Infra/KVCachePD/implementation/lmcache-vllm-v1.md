# LMCache 与 vLLM V1 的异步缓存交接

[专题综述](../report.md) · [固定源码 ff9185d](https://github.com/LMCache/LMCache/tree/ff9185d419e1ce55c9f4f1ad84a4f4f1f06af7be) · [版本说明](../sources/MANIFEST.md)

本文分析 `LMCacheConnectorV1Dynamic` 经由 `lmcache.inprocess.v1` 使用 `PDBackendAsync` 的执行路径。[配置定义](https://github.com/LMCache/LMCache/blob/ff9185d419e1ce55c9f4f1ad84a4f4f1f06af7be/lmcache/v1/config.py#L297-L305)与[后端选择逻辑](https://github.com/LMCache/LMCache/blob/ff9185d419e1ce55c9f4f1ad84a4f4f1f06af7be/lmcache/v1/storage_backend/__init__.py#L132-L143)确定了该版本的默认异步路径。分析集中于两个时刻之间的依赖关系，即接收端何时能够定位缓存对象，以及解码器何时能够使用其中的数据。

## 1. 前缀匹配与目标页分配

vLLM 调用 `get_num_new_matched_tokens` 查询外部可加载的词元数。连接器根据本地已计算的前缀、全部命中时末尾词元的处理方式、最小读取长度和单次加载上限调整返回值。缓存引擎从起点连续查询，遇到第一个缺失块即停止（`lmcache_connector_v1.py:151–171`、`vllm_v1_adapter.py:1361–1536`、`cache_engine.py:1152–1271`）。

调度器据此分配目标页。`update_state_after_alloc` 检查外部词元数与命中范围是否匹配，`build_connector_meta` 再将加载范围和块映射传递给执行进程。若分配失败，后续加载就缺少可写的目标地址（`vllm_v1_adapter.py:1538–1685`）。

## 2. 从预填充实例发送数据

预填充侧通过 `save_kv_layer` 收集各层状态。`wait_for_save` 构造有效范围掩码，并将传输元数据交给缓存引擎（`lmcache_connector_v1.py:87–118`、`vllm_v1_adapter.py:1106–1238`）。`CacheEngine.store` 确定词元区间及对应的键，分配 `MemoryObj`，将离散的 GPU 缓存页打包后调用 `StorageManager.batched_put`（`cache_engine.py:388–580`、`storage_manager.py:386–437`）。

发送端先发出 `AllocRequest`。接收端预留容量，分配暂存对象并登记键，返回目标地址后，发送端才调用 NIXL 的 `async_batched_write`。这一顺序使得 `contains` 可能在数据尚未写完时返回真（`pd_backend_async.py:638–654,802–929,1294–1483`）。

暂存对象的物理位置由 `pd_buffer_device` 决定。配置为 `cpu` 时使用主机缓冲区，配置为 `cuda` 时直接分配显存。固定版本的单预填充、单解码实例示例在两端均选择后者（`config.py:239–243,757–765`、`pd_backend_async.py:257–283,441–513`，以及 `examples/disagg_prefill/1p1d/configs/` 下两个配置文件的第 3–10 行）。

## 3. 写入完成与解码放行

NIXL 在一批写入达到 `DONE` 时返回，遇到传输错误则抛出异常。发送端还要确认已收到最后一批，并且成功写入的块数达到该请求所需的总数，才发送 `ProxyNotif`（`nixl_channel.py:507–548`、`pd_backend_async.py:926–956,1003–1044`）。这两个条件共同处理了最后一批早于前序批次完成的情形。

示例代理收齐各张量并行进程的通知后才放行解码请求。通知采用单向通信，发送端不等待代理确认。启用 `pd_skip_proxy_notification` 后，外部调度组件需要提供等价的同步条件（`disagg_proxy_server.py:355–396,442–446,520–565`、`config.py:307–315`、`pd_backend_async.py:671–689`）。

## 4. 暂存对象与引擎缓存页之间的复制

解码侧调用 `retrieve`，存储管理器取回对象后，缓存引擎先填写内部掩码 `ret_mask`，再通过 `gpu_connector.batched_to_gpu` 写入目标页。掩码记录的是已经取得的对象范围。注意力计算的开始时间还受复制操作约束（`cache_engine.py:801–997,1775–1802`、`storage_manager.py:484–518`）。

一次性加载时，连接器发起标记为 `TransferDirection.H2D` 的操作，等待加载流同步后返回。源对象也可位于 GPU，实际传输介质取决于缓冲区配置。逐层加载时，`wait_for_layer_load` 在相应层进入注意力计算前推进和等待加载，最后一次推进完成末层同步（`gpu_connectors.py:271–335,412–416`、`vllm_v1_adapter.py:758–900,974–999`、`cache_engine.py:1001–1128`）。

## 5. 异常处理与资源回收

| 情形 | 后端行为 | 源码位置 |
| --- | --- | --- |
| 查询成功后实际读取失败 | 在缺口处截断有效范围并报告失败块，由上层决定恢复方式 | `cache_engine.py:1732–1838`、`vllm_v1_adapter.py:872–972,1340–1349` |
| 容量不足或分配失败 | 回滚已登记的键，释放预留容量，终止成功通知流程 | `pd_backend_async.py:896–913,969–987,1310–1365,1381–1483` |
| 请求取消 | 通过 `CancelNotif` 清理接收端映射和预留资源 | `vllm_v1_adapter.py:1858–1915`、`storage_manager.py:1380–1392`、`pd_backend_async.py:1107–1153,1222–1289` |
| 正常完成 | `remove_after_retrieve` 在复制后删除接收端对象或递减引用计数，清理查询跟踪记录 | `cache_engine.py:190–199,948–965,1568–1579`、`pd_backend_async.py:1520–1568,1709–1729` |

该后端的存储查询固定与解除固定操作为空实现。取消路径显示了逻辑资源的释放过程，仍需进一步确认已提交的异步写入在何时终止，以及同一地址重新分配前如何隔离迟到的数据。

## 6. 测试覆盖与源码索引

`tests/v1/storage_backend/test_pd_backend_async.py` 中的 `test_sender_chunk_ordering` 检验完成通知能否等待较慢的前序批次（331–397 行）。同文件的容量与超时测试覆盖分配回滚（603–685 行），取消测试覆盖缓存键和预留容量的回收（995–1027 行）。

`tests/inprocess/v1/test_gpu_connector.py` 中的 `test_vllm_paged_connector_v3_with_gpu_and_mla` 分别使用显存和锁页主机内存，检查分页缓存写出再读回后的内容（219–231、244–255、308–352 行）。这些断言揭示了实现预期维持的性质。本文依据静态源码分析，实际并发传输与请求取消间的竞争仍是开放问题。

| 模块 | 固定版本及主要行号 |
| :-- | :-- |
| vLLM 连接器 | [`lmcache_connector_v1.py`](https://github.com/LMCache/LMCache/blob/ff9185d419e1ce55c9f4f1ad84a4f4f1f06af7be/lmcache/inprocess/integration/vllm/lmcache_connector_v1.py#L52-L210) |
| vLLM V1 适配器 | [`vllm_v1_adapter.py`](https://github.com/LMCache/LMCache/blob/ff9185d419e1ce55c9f4f1ad84a4f4f1f06af7be/lmcache/inprocess/integration/vllm/vllm_v1_adapter.py#L758-L900) (load), [#L1106-L1238](https://github.com/LMCache/LMCache/blob/ff9185d419e1ce55c9f4f1ad84a4f4f1f06af7be/lmcache/inprocess/integration/vllm/vllm_v1_adapter.py#L1106-L1238) (save), [#L1361-L1685](https://github.com/LMCache/LMCache/blob/ff9185d419e1ce55c9f4f1ad84a4f4f1f06af7be/lmcache/inprocess/integration/vllm/vllm_v1_adapter.py#L1361-L1685) (lookup/allocation/meta), [#L1858-L1915](https://github.com/LMCache/LMCache/blob/ff9185d419e1ce55c9f4f1ad84a4f4f1f06af7be/lmcache/inprocess/integration/vllm/vllm_v1_adapter.py#L1858-L1915) (finish/abort) |
| 缓存分块与读取 | [`cache_engine.py`](https://github.com/LMCache/LMCache/blob/ff9185d419e1ce55c9f4f1ad84a4f4f1f06af7be/lmcache/inprocess/v1/cache_engine.py#L388-L580) (store), [#L801-L997](https://github.com/LMCache/LMCache/blob/ff9185d419e1ce55c9f4f1ad84a4f4f1f06af7be/lmcache/inprocess/v1/cache_engine.py#L801-L997) (retrieve), [#L1152-L1271](https://github.com/LMCache/LMCache/blob/ff9185d419e1ce55c9f4f1ad84a4f4f1f06af7be/lmcache/inprocess/v1/cache_engine.py#L1152-L1271) (prefix lookup), [#L1732-L1838](https://github.com/LMCache/LMCache/blob/ff9185d419e1ce55c9f4f1ad84a4f4f1f06af7be/lmcache/inprocess/v1/cache_engine.py#L1732-L1838) (partial retrieval failure) |
| 存储管理器 | [`storage_manager.py`](https://github.com/LMCache/LMCache/blob/ff9185d419e1ce55c9f4f1ad84a4f4f1f06af7be/lmcache/v1/storage_backend/storage_manager.py#L386-L437) (put), [#L484-L518](https://github.com/LMCache/LMCache/blob/ff9185d419e1ce55c9f4f1ad84a4f4f1f06af7be/lmcache/v1/storage_backend/storage_manager.py#L484-L518) (get), [#L1380-L1392](https://github.com/LMCache/LMCache/blob/ff9185d419e1ce55c9f4f1f06af7be/lmcache/v1/storage_backend/storage_manager.py#L1380-L1392) (cancel dispatch) |
| 异步发送与接收 | [`pd_backend_async.py`](https://github.com/LMCache/LMCache/blob/ff9185d419e1ce55c9f4f1f06af7be/lmcache/v1/storage_backend/pd_backend_async.py#L802-L929) (alloc then write), [#L926-L1044](https://github.com/LMCache/LMCache/blob/ff9185d419e1ce55c9f4f1f06af7be/lmcache/v1/storage_backend/pd_backend_async.py#L926-L1044) (completion/notification), [#L1107-L1153](https://github.com/LMCache/LMCache/blob/ff9185d419e1ce55c9f4f1f06af7be/lmcache/v1/storage_backend/pd_backend_async.py#L1107-L1153) (abort), [#L1222-L1483](https://github.com/LMCache/LMCache/blob/ff9185d419e1ce55c9f4f1f06af7be/lmcache/v1/storage_backend/pd_backend_async.py#L1222-L1483) (receiver allocation/rollback), [#L1502-L1568](https://github.com/LMCache/LMCache/blob/ff9185d419e1ce55c9f4f1f06af7be/lmcache/v1/storage_backend/pd_backend_async.py#L1502-L1568) (get/remove) |
| NIXL 完成状态与示例代理 | [`nixl_channel.py`](https://github.com/LMCache/LMCache/blob/ff9185d419e1ce55c9f4f1f06af7be/lmcache/inprocess/v1/transfer_channel/nixl_channel.py#L507-L548); [`disagg_proxy_server.py`](https://github.com/LMCache/LMCache/blob/ff9185d419e1ce55c9f4f1f06af7be/examples/disagg_prefill/disagg_proxy_server.py#L355-L396) and [#L520-L565](https://github.com/LMCache/LMCache/blob/ff9185d419e1ce55c9f4f1f06af7be/examples/disagg_prefill/disagg_proxy_server.py#L520-L565) |
