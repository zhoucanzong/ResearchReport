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

[查看研究专题与分析分册](<../index/by-topic.md>)

## 主报告

| 条目 | 报告 | 规模 |
| :-- | :-- | --: |
| **智能体系统** | [Agent 系统综述：从工具调用到可验证的长程闭环](<AgentSystems/report.md>) | 343 行 |
| **软件工程 Agent** | [软件工程 Agent：从理解 issue 到验证 patch](<SoftwareEngineeringAgents/report.md>) | 108 行 |
| **电脑使用 Agent** | [电脑使用 Agent：从看见界面到交付完整工作流](<ComputerUse/report.md>) | 100 行 |
| **工具 Agent 安全** | [工具 Agent 安全：提示注入、权限与动作证据](<AgentSecurity/report.md>) | 67 行 |

## 📎 子文档

<details>
<summary><b>智能体系统</b>（17 份）</summary>

* [ToolScope：工具太多时，Agent 先要整理候选集](<AgentSystems/papers/2026-acl-long-1573-toolscope.md>) — 19 行 / 2,073 B
* [Fission-GRPO：把在线工具错误变成恢复训练信号](<AgentSystems/papers/2026-acl-long-1880-fission-grpo.md>) — 19 行 / 2,332 B
* [Mem2ActBench：从记得信息到用记忆完成动作](<AgentSystems/papers/2026-acl-long-370-mem2actbench.md>) — 21 行 / 2,530 B
* [AgeMem：让策略本身管理长短期记忆](<AgentSystems/papers/2026-acl-long-981-agemem.md>) — 28 行 / 3,553 B
* [AgentRx：把“Agent 失败了”拆成可定位的关键步骤](<AgentSystems/papers/2602.02475-agentrx.md>) — 19 行 / 2,009 B
* [Argus：让长程研究运行跨任务保留经过审查的状态](<AgentSystems/papers/2608.05144-argus.md>) — 31 行 / 4,346 B
* [TEPA：让长期记忆能够撤销过时证据](<AgentSystems/papers/2608.07429-tepa.md>) — 54 行 / 8,095 B
* [AgentRewind：在受控工作区里回到错误发生前](<AgentSystems/papers/2608.14380-agentrewind.md>) — 23 行 / 2,791 B
* [CivBench：把“主动看状态”与“兑现计划”变成可观察行为](<AgentSystems/papers/2609.02459-civbench.md>) — 28 行 / 3,450 B
* [JAM：把长期记忆检索变成一次运行时研究](<AgentSystems/papers/2609.34385-jam.md>) — 28 行 / 3,638 B
* [Multi-CaMeL：多 Agent 之间，数据不能因转发而变成指令](<AgentSystems/papers/2610.05640-multicamel.md>) — 35 行 / 7,660 B
* [Agent 评测的 oracle 也需要被测试](<AgentSystems/papers/2610.16067-oracle-integrity.md>) — 41 行 / 7,459 B
* [TriggerDSL 如何在智能体暂停后保留正确的恢复时机](<AgentSystems/papers/2612.45175-triggerdsl.md>) — 50 行 / 5,119 B
* [sources/MANIFEST.md](<AgentSystems/sources/MANIFEST.md>) — 16 行 / 2,047 B
* [长程 Agent 的执行恢复：诊断、回滚与学习修正](<AgentSystems/topics/long-horizon-execution-recovery.md>) — 17 行 / 2,935 B
* [长程 Agent 可靠性：从看见状态到保留经过验证的进展](<AgentSystems/topics/long-horizon-reliability.md>) — 53 行 / 7,454 B
* [智能体长期记忆：授权状态、派生记录与删除后的信息残留](<AgentSystems/topics/memory-consent-and-deletion.md>) — 44 行 / 3,870 B

</details>

<details>
<summary><b>软件工程 Agent</b>（9 份）</summary>

* [SWE-bench：把 GitHub issue 变成 patch 与测试通过任务](<SoftwareEngineeringAgents/papers/eval-swe-bench.md>) — 38 行 / 5,707 B
* [SWE-Proof：测试全通过，离实现真正正确还有多远？](<SoftwareEngineeringAgents/papers/eval-swe-proof.md>) — 39 行 / 4,869 B
* [Terminal-Bench 2.0：命令行任务的最终状态怎样验收？](<SoftwareEngineeringAgents/papers/eval-terminal-bench.md>) — 36 行 / 4,711 B
* [Agentless：用分阶段生成与验证替代自由行动循环](<SoftwareEngineeringAgents/papers/loop-agentless.md>) — 33 行 / 3,580 B
* [OpenHands：把代码 Agent、事件状态与沙箱运行时拆成平台接口](<SoftwareEngineeringAgents/papers/loop-openhands.md>) — 27 行 / 3,279 B
* [SWE-agent：把代码 Agent 的工作台设计成接口](<SoftwareEngineeringAgents/papers/loop-swe-agent.md>) — 36 行 / 3,820 B
* [SWE-Gym：把可执行仓库环境变成 Agent 的训练反馈](<SoftwareEngineeringAgents/papers/train-swe-gym.md>) — 32 行 / 4,453 B
* [SWE-RL：从软件演化记录学习修复策略，奖励却不执行代码](<SoftwareEngineeringAgents/papers/train-swe-rl.md>) — 27 行 / 4,037 B
* [SWE-smith：先造可执行的仓库任务，再扩展训练轨迹](<SoftwareEngineeringAgents/papers/train-swe-smith.md>) — 39 行 / 4,635 B

</details>

<details>
<summary><b>电脑使用 Agent</b>（2 份）</summary>

* [WeaveBench：测量 Agent 在 GUI 与 CLI/code 之间编织长任务的能力](<ComputerUse/papers/2606.09426-weavebench.md>) — 60 行 / 11,573 B
* [OSWorld 2.0：把电脑使用评测从单步操作推向完整工作流](<ComputerUse/papers/2606.29537-osworld2.md>) — 61 行 / 12,141 B

</details>

<details>
<summary><b>工具 Agent 安全</b>（4 份）</summary>

* [AgentDojo：把间接提示注入放进有状态工具环境评测](<AgentSecurity/papers/2406.13352-agentdojo.md>) — 61 行 / 11,393 B
* [CaMeL：把提示注入防御做成执行边界](<AgentSecurity/papers/2503.18813-camel.md>) — 53 行 / 10,560 B
* [ARGUS：审计动作背后的因果证据](<AgentSecurity/papers/2605.03378-argus.md>) — 37 行 / 8,214 B
* [sources/MANIFEST.md](<AgentSecurity/sources/MANIFEST.md>) — 8 行 / 1,119 B

</details>

<!-- SCRIPT:panel-readme END -->

---

<sub>本 README 由 `scripts/library_index.py` 自动生成（`scripts/panels.json` 驱动）；完整索引见 [INDEX.md](<../INDEX.md>) 与 [index/](<../index/>)。</sub>
