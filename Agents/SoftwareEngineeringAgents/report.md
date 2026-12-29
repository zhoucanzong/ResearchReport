---
display_name: 软件工程 Agent
type: topic-research
domain: Agents
subject: SoftwareEngineeringAgents
date: 2026-11-07
evidence: 代表性论文原文精读与评测机制综合
status: current
---

# 软件工程 Agent：从理解 issue 到验证 patch

软件工程智能体需要依据问题描述修改一个持续演化的代码仓库。问题报告通常给出用户观察到的现象，真正决定行为的实现却可能分布在参数解析、数据转换和多个调用方中。智能体既要推断故障原因，又要通过搜索、编辑与测试取得新证据。每次工具调用都消耗时间和上下文预算，有些调用还会改变后续观察到的工作区。

## 1. 仓库修复中的假设与反馈

例如，一项导出功能在输入为空时抛出异常。局部修复可以在导出函数入口增加空值判断，另一种方案则是修改上游解析器，使其始终返回约定的数据结构。前者可能掩盖其他调用方也会遇到的异常，后者可能破坏依赖原有返回值的代码。仅凭一条异常堆栈很难选择合适的修复范围。搜索调用方、检查接口约定、重现故障和运行回归测试，分别提供区分这两种解释所需的证据。

这一过程也使反馈的时机成为系统设计的一部分。若编辑后立即检查语法，智能体可以在上下文中仍保留修改意图时撤销错误。若全部候选生成以后才执行测试，系统可以并行比较多种方案，却需要预先决定生成范围。两种安排分别影响修复过程中能够恢复哪些错误。

```mermaid
flowchart LR
    A[issue 与仓库状态] --> B[搜索/定位/复现]
    B --> C[修改文件]
    C --> D[执行 lint 与测试]
    D --> E{反馈解释}
    E -->|目标未解决/有回归| B
    E -->|证据足够| F[提交 patch 与说明]
```

这条循环不同于“模型生成一次 patch 再打分”：测试输出会变成下一步观察，决定 Agent 是否修复、回滚或解释。错误恢复、状态隔离和停止条件是算法行为的一部分。

长程 coding 还引出一条与“模型窗口越大越好”不同的研究线：每轮是否都要把完整交互历史带回 prompt，还是可以把任务压成短的语义状态？[You Don’t Need Long Context](../../LLM/LongContext/papers/2611.05306-you-dont-need-long-context.md) 比较逐步累积、临近窗口上限压缩和每个动作后压缩；其结果强调上下文策略是 Agent/harness 设计变量，且不同开权重模型对紧缩预算的敏感度不一。阅读时应把状态摘要当成系统记忆机制检查：摘要遗漏后能否通过仓库、测试或工具状态重新取得证据？

## 2. 工具接口与搜索策略

### 2.1 SWE-agent 的局部反馈

[SWE-agent](papers/loop-swe-agent.md) 将搜索、文件查看和编辑组织成面向智能体的交互接口。专门的编辑命令允许模型指定行区间和替换文本，静态检查可以在出现新语法问题时阻止无效修改进入后续步骤。这样一次失败会同时产生两项信息，尝试的编辑方案存在何种错误，以及当前文件仍然处于何种状态。下一步决策由此可以在明确的起点上继续。

论文 §5.1 表 2 在 SWE-bench Lite 的 300 道任务上比较了不同接口。作者报告，带静态检查的编辑接口解决率为 18.0%，关闭检查后为 15.0%，只使用命令行编辑时为 10.3%。前两种设置较直接地隔离了即时检查的作用，后两种还改变了命令组织与错误反馈方式。同表中 100 行观察窗口优于更短和更长的变体，说明增加可见范围既可能补充相关定义，也可能挤占后续操作需要的上下文。

### 2.2 Agentless 的分阶段搜索

[Agentless](papers/loop-agentless.md) 将定位分为文件、函数或类、具体编辑位置几个层次。在选定的范围内生成多个候选补丁，利用语法检查与已有测试过滤候选，再按候选间的一致性选择结果。若正确位置已被保留而具体实现存在多种可能，增加候选数有助于覆盖不同方案。若定位阶段已排除关键文件，重复生成局部修改只能在同一个受限空间内搜索。

这解释了反馈时机的意义。交互式系统可以从一次失败的测试中获得新的堆栈线索并转向其他文件，代价是访问与推理轮数随任务变化。分阶段流程便于预先规定各阶段预算，恢复定位错误则需要显式设置回退到上游的条件。比较两种方案时，分别记录正确文件进入候选集的比例，以及定位成功后能够修复的比例，有助于判断瓶颈究竟出现在哪一层。

### 2.3 OpenHands 的执行环境与事件记录

[OpenHands](papers/loop-openhands.md) 将智能体策略、动作事件与隔离执行环境分离。操作产生的输出作为事件进入历史，后续策略从中取得文件状态和测试反馈。显式保存事件有助于区分模型没有选择正确动作、执行环境没有成功完成命令以及模型误解执行结果等不同原因。若要重放同一条轨迹，还需保留对应的初始仓库、依赖和工作区状态。

SWE-agent 关注一次交互提供怎样的信息，Agentless 研究何时收缩搜索范围，OpenHands 则提供承载多种策略的执行层。因此在比较研究中，可以固定运行环境考察交互策略，也可以保持模型与策略不变，只改变命令接口或反馈形式。

## 3. 环境和筛选如何塑造训练轨迹

仓库问题转化为训练样本要经过多次选择。依赖能否安装影响哪些仓库进入任务池，已有测试能否触发缺陷影响哪些问题得到明确反馈，教师成功率又决定哪些行为进入模仿数据。最终留下的轨迹因此更集中于能够执行、能够评分且教师已经有能力解决的任务。

| 训练路线 | 任务/轨迹怎样获得 | 更新目标 | 主要假设与边界 |
| :-- | :-- | :-- | :-- |
| [SWE-Gym](papers/train-swe-gym.md) | 在可执行仓库环境中产生修复轨迹，筛选测试成功样本 | 成功轨迹监督微调，也可训练 outcome verifier | 测试决定成功标签；轨迹 SFT 不等于在线 RL |
| [SWE-smith](papers/train-swe-smith.md) | 从真实仓库合成 bug 任务，运行测试确认 bug/修复 | 生成专家轨迹并对学生做 SFT | 合成 bug 分布由生成器、AST 变换与测试覆盖共同限定 |
| [SWE-RL](papers/train-swe-rl.md) | 从历史 issue / PR 与 patch 构造训练样本 | GRPO 奖励 patch 与唯一 oracle patch 的相似度 | patch 相似度不等于执行测试通过；正确的不同写法可能被低估 |

SWE-Gym 将运行测试所获得的结果用于筛选或训练验证器。若只保留成功轨迹，模型能学习已经验证的路径，却较少观察错误如何形成。保留失败轨迹训练结果预测器可以补充反例，但其标签仍由现有测试决定。SWE-smith 进一步从仓库主动构造任务，改变了可供学习的缺陷分布。SWE-RL 用历史补丁相似性提供另一种反馈，能够利用缺少可执行环境的记录，却可能低估与原补丁写法不同的等价方案。

一项新的交叉研究进一步改变了 drafter 的训练目标：[*Adversarial Speculative Reasoning*](../../Infra/SpeculativeDecoding/papers/2611.05345-adversarial-speculative-reasoning.md) 不只追求更多 draft token 被接受，而是训练它在特定决策点提出更易被拒绝的 token，让 target 从新验证块起点采样关键动作。作者在两种大模型系统和长程 coding benchmark 上报告正向变化，但证据受限于决策点标注、有限目标模型和具体低精度推理路径；它提出的是一个值得检验的状态精度分配假设，不是普遍提升代码能力的保证。

这一选择过程还会改变跨仓库迁移的难度。若训练中多数成功修复来自依赖简单、测试覆盖充分的仓库，学生可能习惯于每次编辑都能迅速取得判定。面对测试耗时长或需要外部服务的任务，如何根据静态证据和局部复现决定下一步，就成为独立的能力要求。

## 4. 测试覆盖度、反例与形式规格

| 基准/方法 | 任务交付物 | 验收方式 | 能支持到哪里 |
| :-- | :-- | :-- | :-- |
| [SWE-bench](papers/eval-swe-bench.md) | 针对 GitHub issue 的仓库 patch | 在固定 base commit 上应用 patch 并运行 FAIL_TO_PASS / PASS_TO_PASS 测试 | 测指定测试集上的 issue resolve，不证明所有需求和未测输入正确 |
| [Terminal-Bench 2.0](papers/eval-terminal-bench.md) | 容器中的最终系统状态 | 环境 tests 检查任务目标属性，可经多种工具路径完成 | 测 terminal 工作流终态，不等于仓库级 patch 修复 |
| [SWE-Proof](papers/eval-swe-proof.md) | 满足形式化规格的 patch | 规格检查器证明实现符合给定 specification | 增加形式保证，但规格对自然语言需求是否完整仍是上游问题 |

SWE-bench 的 resolved 表示给定 patch 通过某组测试；Terminal-Bench 的任务成功表示容器终态满足指定属性；SWE-Proof 表示实现满足形式规格。它们不是同一个“正确率”。SWE-bench harness 还要锁定 base commit、依赖版本、patch 应用方式、测试套件与 agent scaffold；该基准 Verified 子集的人工筛选降低了一部分问题/测试缺陷，但并未把 tests 变成形式证明。[SWE-bench 精读](papers/eval-swe-bench.md)

[SWE-Proof §4.2、表 2](papers/eval-swe-proof.md) 提供了一个固定候选、改变验收方式的对照。作者在 500 个 SWE-bench Verified 实例上报告，Opus 4.8 仅按测试判定的解决率为 85.0%，加入反例审查后为 58.2%。审查尝试寻找候选补丁与参考补丁输出不同的输入。这一差异说明部分行为分歧在既有测试中没有被观察到。若自然语言需求允许多种合法输出，分歧本身还需要结合规格判断。[官方复审](https://openai.com/index/why-we-no-longer-evaluate-swe-bench-verified/)也讨论了测试过度限制合理修复的情况。

训练与验收之间因而存在耦合。若测试既决定哪些轨迹进入训练，又是最终评测的唯一依据，系统可能逐渐适应该测试的覆盖范围。加入未用于选优的独立回归用例、检查不同输入上的行为或审查规格与需求的对应关系，可以分别暴露其中不同的风险。

## 5. 把模型与工程系统分开读

软件工程 Agent 的最终结果更像一个系统交付：

- 模型生成搜索、计划、编辑和测试动作；
- harness 提供文件、命令、网络、测试与环境 reset；
- Agent policy 决定何时查看、修改、重试、验证或停止；
- benchmark tests/specifications 把用户意图映射为可评分状态；
- 预算和 retry policy 决定可以探索多少候选。

因此同一模型在不同 scaffold 上的差别，可能来自观察窗口、shell 接口、patch 编辑方法、验证工具或预算；不同模型在相同基准上的分差，也依赖相同的运行条件。**benchmark 分数是模型×Agent×harness×环境×验收协议的系统结果，不是裸模型代码能力。** 读模型系列报告时看其论文对 training 和 capability 的证据；读 OpenHands、DeepSeek Harness、mini-swe-agent 等仓库深读时再追固定版本的运行时和状态契约。

## 6. 与相邻专题的边界

- [智能体系统](../AgentSystems/report.md)解释规划、工具使用、状态、记忆与长程执行；本专题把范围缩到软件仓库和可执行修复流程。
- [电脑使用 Agent](../ComputerUse/report.md)研究视觉界面中的 grounding 与交互；shell/patch Agent 可直接读文件、执行测试，观测和动作空间不同。
- [测试时学习与适应](../../LLM/TestTimeAdaptation/report.md)研究模型参数/fast weights 更新；coding Agent 执行失败后修改工作区，通常是环境状态变化，不等于更新模型权重。
- [Agent 安全](../AgentSecurity/report.md)关注工具权限、提示注入和副作用；coding Agent 的 sandbox、secret access、test execution 和写权限是其具体安全面。
- [开源仓库深读](../../OpenSource/README.md)解释具体 harness/runtime 的实现；软件工程综述讲方法和评测差异，不替代固定版本源码分析。

## 7. 推荐阅读路线与开放问题

1. 先读 [SWE-bench](papers/eval-swe-bench.md)，理解 issue、base commit、测试补丁与 resolved 判据。
2. 对读 [SWE-agent](papers/loop-swe-agent.md) 与 [Agentless](papers/loop-agentless.md)，比较交互式循环和分阶段流水线。
3. 读 [SWE-Gym](papers/train-swe-gym.md)、[SWE-smith](papers/train-swe-smith.md)、[SWE-RL](papers/train-swe-rl.md)，区分可执行测试、合成任务和 patch-similarity 奖励。
4. 再看 [Terminal-Bench](papers/eval-terminal-bench.md) 与 [SWE-Proof](papers/eval-swe-proof.md)，从最终状态验收和形式规格理解不同正确性主张。
5. 最后读 [OpenHands](papers/loop-openhands.md)，将 Agent policy 放进事件流、sandbox 和平台抽象中理解。

开放问题包括：测试套件如何覆盖隐式产品需求、依赖升级和跨文件副作用；Agent 如何在失败后保留有效状态而不是重复编辑；代码生成与执行验证如何在预算内平衡；PR 级 patch 代理奖励何时可以替代真实测试；benchmark 任务如何减少公开数据训练污染；以及通过测试的 patch 能否满足维护者、用户和安全要求。
