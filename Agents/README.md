<div align="center" markdown="1">

# 🤖 Agents

**4 条** · 从一次工具调用读到长程任务，追踪助手记住了什么、做了什么、能否恢复。

[← 返回首页](<../README.md>) · [完整索引](<../INDEX.md>) · [发展历程与技术谱系](<../docs/lineages/agents.md>) · [跨领域学习路线](<../docs/learning-paths.md>)

</div>

<!-- SCRIPT:panel-readme START · 由 scripts/library_index.py 生成，勿手改 -->

![Entries](https://img.shields.io/badge/Entries-4-3f51b5?style=flat-square)
![Panel](https://img.shields.io/badge/Panel-Agents-9e9e9e?style=flat-square)

## 专题内分析

| 所属报告 | 分册入口 |
| --- | --- |
| 智能体系统 | [长程 Agent 的执行恢复：诊断、回滚与学习修正](<AgentSystems/topics/long-horizon-execution-recovery.md>) |
| 智能体系统 | [长程 Agent 可靠性：从看见状态到保留经过验证的进展](<AgentSystems/topics/long-horizon-reliability.md>) |
| 智能体系统 | [智能体长期记忆：授权状态、派生记录与删除后的信息残留](<AgentSystems/topics/memory-consent-and-deletion.md>) |
| 智能体系统 | [长期记忆的写入、检索与事件归属](<AgentSystems/topics/memory-write-retrieval-events.md>) |
| 智能体系统 | [智能体的投机执行：从候选动作到外部状态提交](<AgentSystems/topics/speculative-action-commit.md>) |
| 电脑使用 Agent | [电脑智能体的实时交互：观测时效、动作决策与计算复用](<ComputerUse/topics/realtime-control.md>) |

[查看研究专题与分析分册](<../index/by-topic.md>)

## 主报告

| 条目 | 报告 | 规模 |
| :-- | :-- | --: |
| **智能体系统** | [Agent 系统综述：从工具调用到可验证的长程闭环](<AgentSystems/report.md>) | 375 行 |
| **软件工程 Agent** | [软件工程 Agent：从理解 issue 到验证 patch](<SoftwareEngineeringAgents/report.md>) | 114 行 |
| **电脑使用 Agent** | [电脑使用 Agent：从看见界面到交付完整工作流](<ComputerUse/report.md>) | 114 行 |
| **工具 Agent 安全** | [工具 Agent 安全：提示注入、权限与动作证据](<AgentSecurity/report.md>) | 77 行 |

## 📎 子文档

<details markdown="1">
<summary><b>智能体系统</b>（24 份）</summary>

**跨论文综合**

* [长程 Agent 的执行恢复：诊断、回滚与学习修正](<AgentSystems/topics/long-horizon-execution-recovery.md>)
* [长程 Agent 可靠性：从看见状态到保留经过验证的进展](<AgentSystems/topics/long-horizon-reliability.md>)
* [智能体长期记忆：授权状态、派生记录与删除后的信息残留](<AgentSystems/topics/memory-consent-and-deletion.md>)
* [长期记忆的写入、检索与事件归属](<AgentSystems/topics/memory-write-retrieval-events.md>)
* [智能体的投机执行：从候选动作到外部状态提交](<AgentSystems/topics/speculative-action-commit.md>)

**论文精读**

* [ToolScope：工具太多时，Agent 先要整理候选集](<AgentSystems/papers/2026-acl-long-1573-toolscope.md>)
* [Fission-GRPO：把在线工具错误变成恢复训练信号](<AgentSystems/papers/2026-acl-long-1880-fission-grpo.md>)
* [Mem2ActBench：从记得信息到用记忆完成动作](<AgentSystems/papers/2026-acl-long-370-mem2actbench.md>)
* [AgeMem：让策略本身管理长短期记忆](<AgentSystems/papers/2026-acl-long-981-agemem.md>)
* [AgentRx：把“Agent 失败了”拆成可定位的关键步骤](<AgentSystems/papers/2602.02475-agentrx.md>)
* [Argus：让长程研究运行跨任务保留经过审查的状态](<AgentSystems/papers/2608.05144-argus.md>)
* [TEPA：让长期记忆能够撤销过时证据](<AgentSystems/papers/2608.07429-tepa.md>)
* [AgentRewind：在受控工作区里回到错误发生前](<AgentSystems/papers/2608.14380-agentrewind.md>)
* [CivBench：把“主动看状态”与“兑现计划”变成可观察行为](<AgentSystems/papers/2609.02459-civbench.md>)
* [JAM：把长期记忆检索变成一次运行时研究](<AgentSystems/papers/2609.34385-jam.md>)
* [Multi-CaMeL：多 Agent 之间，数据不能因转发而变成指令](<AgentSystems/papers/2610.05640-multicamel.md>)
* [Agent 评测的 oracle 也需要被测试](<AgentSystems/papers/2610.16067-oracle-integrity.md>)
* [ToolVisor：在真实服务上推演工具调用，何时能还原写入后的视图](<AgentSystems/papers/2612.17637-toolvisor.md>)
* [TriggerDSL 如何在智能体暂停后保留正确的恢复时机](<AgentSystems/papers/2612.45175-triggerdsl.md>)
* [Vayl 的记忆写入规则：名称归并、过期值与多值字段](<AgentSystems/papers/2612.46553-incomplete-schemas.md>)
* [MnemBound：引用片段各有出处，整件事为何仍可能记错](<AgentSystems/papers/2612.46914-mnembound.md>)
* [RASC：智能体的动作置信度与错误后果怎样共同决定分工](<AgentSystems/papers/2612.47899-rasc.md>)
* [SparseMem：从稀疏语义检索到间接证据召回](<AgentSystems/papers/2612.47959-sparsemem.md>)

**辅助来源**

* [来源与版本清单](<AgentSystems/sources/MANIFEST.md>)

</details>

<details markdown="1">
<summary><b>软件工程 Agent</b>（10 份）</summary>

**论文精读**

* [编程智能体的重复运行：中途重启、候选覆盖与补丁选择](<SoftwareEngineeringAgents/papers/2612.47484-harness-retries.md>)
* [SWE-bench：把 GitHub issue 变成 patch 与测试通过任务](<SoftwareEngineeringAgents/papers/eval-swe-bench.md>)
* [SWE-Proof：测试全通过，离实现真正正确还有多远？](<SoftwareEngineeringAgents/papers/eval-swe-proof.md>)
* [Terminal-Bench 2.0：命令行任务的最终状态怎样验收？](<SoftwareEngineeringAgents/papers/eval-terminal-bench.md>)
* [Agentless：用分阶段生成与验证替代自由行动循环](<SoftwareEngineeringAgents/papers/loop-agentless.md>)
* [OpenHands：把代码 Agent、事件状态与沙箱运行时拆成平台接口](<SoftwareEngineeringAgents/papers/loop-openhands.md>)
* [SWE-agent：把代码 Agent 的工作台设计成接口](<SoftwareEngineeringAgents/papers/loop-swe-agent.md>)
* [SWE-Gym：把可执行仓库环境变成 Agent 的训练反馈](<SoftwareEngineeringAgents/papers/train-swe-gym.md>)
* [SWE-RL：从软件演化记录学习修复策略，奖励却不执行代码](<SoftwareEngineeringAgents/papers/train-swe-rl.md>)
* [SWE-smith：先造可执行的仓库任务，再扩展训练轨迹](<SoftwareEngineeringAgents/papers/train-swe-smith.md>)

</details>

<details markdown="1">
<summary><b>电脑使用 Agent</b>（6 份）</summary>

**跨论文综合**

* [电脑智能体的实时交互：观测时效、动作决策与计算复用](<ComputerUse/topics/realtime-control.md>)

**论文精读**

* [WeaveBench：测量 Agent 在 GUI 与 CLI/code 之间编织长任务的能力](<ComputerUse/papers/2606.09426-weavebench.md>)
* [OSWorld 2.0：把电脑使用评测从单步操作推向完整工作流](<ComputerUse/papers/2606.29537-osworld2.md>)
* [Eidolon：在策略推理期间预演桌面动作](<ComputerUse/papers/2612.21689-eidolon.md>)
* [EchoCUA：界面更新期间的提前推理与双来源投机解码](<ComputerUse/papers/2612.47105-echocua.md>)
* [SkyCUA：用动作前状态蒸馏和按需推理缩短界面响应时间](<ComputerUse/papers/2612.48821-skycua.md>)

</details>

<details markdown="1">
<summary><b>工具 Agent 安全</b>（4 份）</summary>

**论文精读**

* [AgentDojo：把间接提示注入放进有状态工具环境评测](<AgentSecurity/papers/2406.13352-agentdojo.md>)
* [CaMeL：把提示注入防御做成执行边界](<AgentSecurity/papers/2503.18813-camel.md>)
* [ARGUS：审计动作背后的因果证据](<AgentSecurity/papers/2605.03378-argus.md>)

**辅助来源**

* [来源与版本清单](<AgentSecurity/sources/MANIFEST.md>)

</details>

<!-- SCRIPT:panel-readme END -->

---

<sub>本 README 由 `scripts/library_index.py` 自动生成（`scripts/panels.json` 驱动）；详见[完整索引](<../INDEX.md>)与[研究专题](<../index/by-topic.md>)。</sub>
