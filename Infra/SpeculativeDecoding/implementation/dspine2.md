---
date: 2026-12-31
---

# DSpine2 的 SGLang 插件如何提交已验证的状态

[论文中的双路记忆](../papers/2612.42290-dspine2.md)允许草稿器读取目标模型的稀疏注意力键值和递推状态。两份历史表示指向同一个前缀，才能保证下一轮提议有明确的起点。假如验证时只修正输出词元，递推矩阵里仍包含被拒绝的候选，即使下一轮的注意力读到了正确前缀，两条路径使用的条件也已经分歧。

本文依据腾讯 [DSpine 的固定版本 `da98bf53`](https://github.com/Tencent/DSpine/tree/da98bf5396d4305a3b2c456ae23630db2edabd47)，沿 Qwen4 分支追踪一次提议、验证和提交。插件在 [pyproject.toml 第 13–21 行](https://github.com/Tencent/DSpine/blob/da98bf5396d4305a3b2c456ae23630db2edabd47/pyproject.toml#L13-L21) 声明了 SGLang 1.0.0 依赖和入口。[工作器工厂](https://github.com/Tencent/DSpine/blob/da98bf5396d4305a3b2c456ae23630db2edabd47/sglang_dspine/spec.py#L102-L116)为不同目标模型选择不同实现。下文的状态组织方式限于这个版本的 Qwen4 分支。

## 一个词元为何同时属于两轮

令 $P$ 表示目标模型已经处理过的前缀。上一轮结束时，模型已经选出了下一个词元 $z$，但还没有将它作为输入处理。$z$ 是本轮锚点。草稿器在它之后提出七个候选，验证器一次接收八个输入位置。下表只列出前三个候选，假设贪心验证在第三个候选处发生分歧。

| 验证行 | 进入本行的词元 | 本行处理后的条件 | 目标模型选择 | 处理结果 |
|---|---|---|---|---|
| 0 | `z` | `P z` | `a` | 接受第一个候选 |
| 1 | `a` | `P z a` | `b` | 接受第二个候选 |
| 2 | `b` | `P z a b` | `x` | 拒绝 `c`，用 `x` 结束本轮 |
| 3 | `c` | `P z a b c` | 依赖错误前缀 | 丢弃本行及后续行 |

本轮可输出 `a b x`，目标状态却应当取自处理完 `z a b` 的第 2 行。下一个锚点 `x` 将在下一轮作为输入。如果把最后一个接受的候选序号直接用作状态行号，模型可能停在 `P z a`。如果把刚确定的 `x` 当作已经处理过的输入，下一轮又会跳过它。这里有三种需要分别记录的量，接受草稿数为 2，提交长度为 3，按零起点编号的最后有效行为 2。

```mermaid
flowchart TD
    A["已处理前缀 P 与已选锚点 z"] --> B["读取请求槽位、稀疏位置和递推初态"]
    B --> C["并行提议 a b c …"]
    C --> D["目标模型验证 z a b c …"]
    D --> E["接受 a b，补出 x<br/>提交长度为 3"]
    E --> F["第 2 行<br/>目标递推状态与草稿边界"]
    E --> G["新锚点 x"]
    F --> H["下一轮从处理完 P z a b 的状态开始"]
    G --> H
```

这也解释了为何第一个草稿就遭到拒绝时，提交长度仍可为一。目标模型已经处理锚点，并为它给出一个合法后继。所有候选均通过时，最后一行还能再给出一个后继。实际请求仍受终止词和生成长度约束。[拼接候选与补出词元的内核](https://github.com/Tencent/DSpine/blob/da98bf5396d4305a3b2c456ae23630db2edabd47/sglang_dspine/qwen4/tail_and_commit.py#L1885-L1920)将通过的草稿数加一，用这个长度更新序列。

## 草稿阶段怎样找到正确的历史

同一请求在相邻轮次中的批内行号可能变化。工作器按请求索引寻找上轮的隐藏表示、多个中间层特征、卷积边界及稀疏注意力位置。递推状态另有自己的槽位映射，遇到虚拟槽位还需按目标后端的约定翻译。最后，草稿网络才能用同一请求的历史同时读取两条路径。[目标层捕获逻辑](https://github.com/Tencent/DSpine/blob/da98bf5396d4305a3b2c456ae23630db2edabd47/sglang_dspine/qwen4/worker.py#L804-L876)和[草稿输入准备](https://github.com/Tencent/DSpine/blob/da98bf5396d4305a3b2c456ae23630db2edabd47/sglang_dspine/qwen4/worker.py#L979-L1063)分别说明了信息从哪里产生、又如何在下一轮重新配对。

共享目标缓存节省了按前缀长度增长的另一套草稿键值。其代价是草稿器需要知道目标模型暴露哪些层、稀疏位置如何解释、递推状态如何寻址。卷积使用的最近几个输入和请求级索引也仍然占用空间。这些依赖决定了跨引擎迁移时要重新实现的接口。

## 验证与状态更新如何保持一致

符合图执行条件的批次可以回放捕获的草稿计算，其他批次按普通路径执行。得到候选后，[工作器准备验证批次并调用目标模型](https://github.com/Tencent/DSpine/blob/da98bf5396d4305a3b2c456ae23630db2edabd47/sglang_dspine/qwen4/worker.py#L1684-L1708)。此时目标模型可能已经并行计算了错误分支上的中间量，正确性取决于随后选择了哪一行。

[采样与贪心分支](https://github.com/Tencent/DSpine/blob/da98bf5396d4305a3b2c456ae23630db2edabd47/sglang_dspine/qwen4/worker.py#L1799-L1898)各自产生输出、提交长度和补出的词元。上表只展示贪心情形。随机采样下的候选接受规则另有概率条件，需结合[验证原理](../topics/verification-acceptance.md)分析。两条执行路径都需要完成以下状态更新。

1. **目标递推状态。** [验证后更新函数](https://github.com/Tencent/DSpine/blob/da98bf5396d4305a3b2c456ae23630db2edabd47/sglang_dspine/qwen4/worker.py#L1338-L1402)根据每条请求的提交长度选择中间状态。显式计算路径使用 `commit_lens - 1` 作为最后正确位置。只缩短注意力的可见长度，无法撤销递推矩阵中已经发生的写入。
2. **草稿的下一轮输入。** [提交内核](https://github.com/Tencent/DSpine/blob/da98bf5396d4305a3b2c456ae23630db2edabd47/sglang_dspine/qwen4/tail_and_commit.py#L889-L955)按同一长度选择末行，保存最终隐藏表示、中间层特征，并更新卷积左边界。若只提交了一个输入，构造三个历史位置仍要保留上轮的一部分边界。[稀疏位置整理](https://github.com/Tencent/DSpine/blob/da98bf5396d4305a3b2c456ae23630db2edabd47/sglang_dspine/qwen4/worker.py#L1262-L1308)把验证产生的选择结果重新关联到请求。
3. **交给下一轮的锚点。** [返回路径](https://github.com/Tencent/DSpine/blob/da98bf5396d4305a3b2c456ae23630db2edabd47/sglang_dspine/qwen4/worker.py#L1919-L1959)把补出的词元和新长度封装成下轮草稿输入，将本轮输出和接受长度交给上层。调用者需要按这里的定义解释长度，才能同时恢复词元流和状态流。

## 从插件到引擎的适用条件

[Qwen4 配置检查](https://github.com/Tencent/DSpine/blob/da98bf5396d4305a3b2c456ae23630db2edabd47/sglang_dspine/spec.py#L205-L235)规定了八位置验证块、标准中间 GDN 状态和单流水线分区等条件，并拒绝预填充与解码分离配置。[DeepSeek 分支](https://github.com/Tencent/DSpine/blob/da98bf5396d4305a3b2c456ae23630db2edabd47/sglang_dspine/spec.py#L131-L158)另用模型配置中的 $\gamma+1$ 确定验证窗口。论文的提议数、权重名称中的块长以及引擎参数分别有自己的定义，跨实现比较应先明确是否包含锚点。

[预填充与解码分离](../../KVCachePD/report.md)若要复用这种设计，接收端除了拿到注意力缓存，还要恢复相同的请求边界、递推状态、稀疏位置映射及下一锚点。上述实现说明了这些依赖所在。要估计额外传输成本，需要进一步知道两端的状态布局和调度策略。论文表 5 的静态图计时仅覆盖其指定的执行条件。
