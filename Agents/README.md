<div align="center" markdown="1">

# 🤖 Agents

**11 条** · 从规划、工具使用和记忆理解决策过程，比较训练、协作与真实任务中的执行和验收。

[← 返回首页](<../README.md>) · [完整索引](<../INDEX.md>) · [发展历程与技术谱系](<../docs/lineages/agents.md>) · [跨领域学习路线](<../docs/learning-paths.md>)

</div>

<!-- SCRIPT:panel-readme START · 由 scripts/library_index.py 生成，勿手改 -->

![Entries](https://img.shields.io/badge/Entries-11-3f51b5?style=flat-square)
![Panel](https://img.shields.io/badge/Panel-Agents-9e9e9e?style=flat-square)

## 专题内分析

| 所属报告 | 分册入口 |
| --- | --- |
| 智能体记忆 | [从找对材料到恢复执行，长期记忆的三种成功标准](<AgentMemory/topics/retrieval-and-continuation.md>) |
| 智能体系统 | [长程 Agent 的执行恢复：诊断、回滚与学习修正](<AgentSystems/topics/long-horizon-execution-recovery.md>) |
| 智能体系统 | [长程 Agent 可靠性：从看见状态到保留经过验证的进展](<AgentSystems/topics/long-horizon-reliability.md>) |
| 智能体系统 | [智能体长期记忆：授权状态、派生记录与删除后的信息残留](<AgentSystems/topics/memory-consent-and-deletion.md>) |
| 智能体系统 | [长期记忆的写入、检索与事件归属](<AgentSystems/topics/memory-write-retrieval-events.md>) |
| 智能体系统 | [智能体的投机执行：从候选动作到外部状态提交](<AgentSystems/topics/speculative-action-commit.md>) |
| 智能体训练与信用分配 | [同一条失败轨迹能说明哪个动作需要修改吗](<AgentTraining/topics/credit-and-intervention.md>) |
| 电脑使用 Agent | [电脑智能体的实时交互：观测时效、动作决策与计算复用](<ComputerUse/topics/realtime-control.md>) |
| 深度研究智能体 | [研究报告的证据覆盖：引用准确、结论可信与问题完整性](<DeepResearch/topics/claim-evidence-coverage.md>) |
| 人机协作与需求澄清 | [何时查询工具、向用户澄清或暂停执行](<HumanAgentCollaboration/topics/clarify-or-verify.md>) |
| 多智能体协作 | [协作判断的独立性：从多数意见到可复查的证据](<MultiAgent/topics/coordination-and-evidence.md>) |

[查看研究专题与分析分册](<../index/by-topic.md>)

## 主报告

| 条目 | 报告 | 规模 |
| :-- | :-- | --: |
| **智能体系统** | [Agent 系统综述：从工具调用到可验证的长程闭环](<AgentSystems/report.md>) | 284 行 |
| **智能体规划与搜索** | [智能体规划与搜索：从单步反馈到分支选择与在线修正](<AgentPlanning/report.md>) | 107 行 |
| **工具使用与技能学习** | [工具使用与技能学习：从推断一次调用到维护可复用的行为](<ToolLearning/report.md>) | 107 行 |
| **智能体记忆** | [智能体记忆：从上下文调度到可更新、可追溯的任务状态](<AgentMemory/report.md>) | 96 行 |
| **智能体训练与信用分配** | [智能体训练与信用分配：从完整轨迹到关键决策](<AgentTraining/report.md>) | 120 行 |
| **多智能体协作** | [多智能体协作：分工、通信与共同决策的条件](<MultiAgent/report.md>) | 90 行 |
| **人机协作与需求澄清** | [人机协作与需求澄清：意图、控制权和任务状态怎样保持一致](<HumanAgentCollaboration/report.md>) | 105 行 |
| **深度研究智能体** | [深度研究智能体：从多轮搜索到有证据的长篇综合](<DeepResearch/report.md>) | 109 行 |
| **软件工程 Agent** | [软件工程 Agent：从理解 issue 到验证 patch](<SoftwareEngineeringAgents/report.md>) | 120 行 |
| **电脑使用 Agent** | [电脑使用 Agent：从看见界面到交付完整工作流](<ComputerUse/report.md>) | 122 行 |
| **工具 Agent 安全** | [工具 Agent 安全：提示注入、权限与动作证据](<AgentSecurity/report.md>) | 83 行 |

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
<summary><b>智能体规划与搜索</b>（8 份）</summary>

**论文精读**

* [ReAct 如何让环境观测改变语言模型的后续决策](<AgentPlanning/papers/2210.03629-react.md>)
* [Reflexion 把失败转化为下一次尝试可用的反馈](<AgentPlanning/papers/2303.11366-reflexion.md>)
* [RAP 如何用语言模型预测行动后果并搜索可行计划](<AgentPlanning/papers/2305.14992-rap.md>)
* [ReWOO 为什么能在看到工具结果之前安排多步任务](<AgentPlanning/papers/2305.18323-rewoo.md>)
* [LATS 如何利用环境反馈分配语言智能体的搜索预算](<AgentPlanning/papers/2310.04406-lats.md>)
* [LLMCompiler 如何从语言计划中提取可以并行执行的工作](<AgentPlanning/papers/2312.04511-llmcompiler.md>)
* [怎样区分模型想到了后果与后果实际改变了选择](<AgentPlanning/papers/2612.24075-plan-signals.md>)
* [DECAF 如何为探索、执行和计划修复分配同一份预算](<AgentPlanning/papers/2612.47551-decaf.md>)

</details>

<details markdown="1">
<summary><b>工具使用与技能学习</b>（9 份）</summary>

**论文精读**

* [Toolformer：从普通文本中学习何时调用工具](<ToolLearning/papers/2302.04761-toolformer.md>)
* [Voyager：从环境反馈中积累可组合的程序技能](<ToolLearning/papers/2305.16291-voyager.md>)
* [ToolLLM：从接口检索到多步调用路径的监督](<ToolLearning/papers/2307.16789-toolllm.md>)
* [LifecycleSkillBench：技能更新后怎样检查旧任务是否仍然成立](<ToolLearning/papers/2611.39662-lifecycle.md>)
* [S1Skills：把程序技能的召回、适用性与执行效果分开](<ToolLearning/papers/2612.33864-s1skills.md>)
* [TBS：哪些执行记录足以支持一次技能修改](<ToolLearning/papers/2612.38377-tbs.md>)
* [SMARTool：用检索结果衡量哪一段历史值得保留](<ToolLearning/papers/2612.42692-smartool.md>)
* [VERSA：相同工具接口下如何处理未知的执行规则](<ToolLearning/papers/2612.45800-versa.md>)
* [工具调用前的复查：定位错误和提供纠错信息](<ToolLearning/papers/2612.48948-second-look.md>)

</details>

<details markdown="1">
<summary><b>智能体记忆</b>（11 份）</summary>

**跨论文综合**

* [从找对材料到恢复执行，长期记忆的三种成功标准](<AgentMemory/topics/retrieval-and-continuation.md>)

**论文精读**

* [Generative Agents 如何从日常观察形成可检索的经验与计划](<AgentMemory/papers/2304.03442-generative-agents.md>)
* [MemGPT 如何在固定上下文中调度可增长的历史](<AgentMemory/papers/2310.08560-memgpt.md>)
* [LongMemEval 如何把长期记忆拆成索引、检索与阅读](<AgentMemory/papers/2410.10813-longmemeval.md>)
* [A-Mem 让新证据重新组织旧记忆](<AgentMemory/papers/2502.12110-a-mem.md>)
* [Mem0 把长期对话中的事实提取和更新放到写入阶段](<AgentMemory/papers/2504.19413-mem0.md>)
* [CompAct-Bench 用继续执行检验上下文压缩保留了什么](<AgentMemory/papers/2611.25673-compact-bench.md>)
* [WorkMem 如何从持续变化的工作记录中恢复项目状态](<AgentMemory/papers/2612.20547-workmem.md>)
* [T-MEM 怎样从多条相近记录中找回当前有效的事实](<AgentMemory/papers/2612.34037-t-mem.md>)
* [局部规则变化为什么会使过去有效的智能体经验失效](<AgentMemory/papers/2612.38409-local-drift.md>)
* [ProvGauge 怎样判断长期记忆的收益来自组织方式还是额外计算](<AgentMemory/papers/2612.43880-provgauge.md>)

</details>

<details markdown="1">
<summary><b>智能体训练与信用分配</b>（12 份）</summary>

**跨论文综合**

* [同一条失败轨迹能说明哪个动作需要修改吗](<AgentTraining/topics/credit-and-intervention.md>)

**论文精读**

* [AgentTuning：从多环境示范中学习交互规则](<AgentTraining/papers/2310.12823-agenttuning.md>)
* [Search-R1：检索结果参与推理时，策略究竟学习哪些词元](<AgentTraining/papers/2503.09516-search-r1.md>)
* [WebAgent-R1：怎样让终局奖励在网页交互中产生有效信号](<AgentTraining/papers/2505.16421-webagent-r1.md>)
* [Agent Lightning：如何把智能体的多次模型调用转成训练样本](<AgentTraining/papers/2508.03680-agent-lightning.md>)
* [Agent Lightning v1.0：重分词与样本拆分怎样改变策略更新](<AgentTraining/papers/2608.17528-harnessed-rl.md>)
* [PACT：图形界面操作出错后，怎样保留正确的局部计划](<AgentTraining/papers/2611.22591-pact.md>)
* [FocalRL：从关键失误之前重新采样局部轨迹](<AgentTraining/papers/2612.37570-focalrl.md>)
* [RICA：借助后续结果解释早期动作的贡献](<AgentTraining/papers/2612.42666-rica.md>)
* [稀有成功与长尾知识：策略更新的稳定化会舍弃哪些经验](<AgentTraining/papers/2612.45716-rare-successes.md>)
* [特权价值网络：训练时怎样利用评分规则判断任务进展](<AgentTraining/papers/2612.46772-privileged-critics.md>)
* [动作覆盖与学习权重：稀有的停止动作怎样进入训练](<AgentTraining/papers/2612.48111-coverage-credit.md>)

</details>

<details markdown="1">
<summary><b>多智能体协作</b>（9 份）</summary>

**跨论文综合**

* [协作判断的独立性：从多数意见到可复查的证据](<MultiAgent/topics/coordination-and-evidence.md>)

**论文精读**

* [AutoGen：把多智能体对话写成可执行的控制流程](<MultiAgent/papers/2308.08155-autogen.md>)
* [Magentic-One：怎样区分局部停滞与全局计划失效](<MultiAgent/papers/2411.04468-magentic-one.md>)
* [MAST：从一条失败轨迹定位多智能体系统的失误](<MultiAgent/papers/2503.13657-mast.md>)
* [多智能体系统的扩展规律：任务分解和通信开销怎样共同影响结果](<MultiAgent/papers/2512.08296-scaling-agents.md>)
* [增加智能体带来了什么：固定工作流之后比较独立上下文](<MultiAgent/papers/2612.28759-additional-agents.md>)
* [同事的结论为何让智能体提前结束取证](<MultiAgent/papers/2612.43858-noted-not-checked.md>)
* [执行声明与外部状态：回执丢失后如何恢复协作](<MultiAgent/papers/2612.45840-claim-vs-state.md>)
* [MAS-World：共享环境中的协作速度与建造质量](<MultiAgent/papers/2612.46738-mas-world.md>)

</details>

<details markdown="1">
<summary><b>人机协作与需求澄清</b>（9 份）</summary>

**跨论文综合**

* [何时查询工具、向用户澄清或暂停执行](<HumanAgentCollaboration/topics/clarify-or-verify.md>)

**论文精读**

* [Collaborative Gym：把等待、沟通和共同编辑纳入智能体评测](<HumanAgentCollaboration/papers/2412.15701-collaborative-gym.md>)
* [τ²-Bench：当用户也能改变环境时，怎样测量协调能力](<HumanAgentCollaboration/papers/2506.07982-tau2-bench.md>)
* [错误的完成声明：为什么用户听到的结果可能与外部状态不一致](<HumanAgentCollaboration/papers/2606.09863-false-success.md>)
* [ReSHAPE：如何发现用户愿意接受、却被原始条件排除的方案](<HumanAgentCollaboration/papers/2611.16466-reshape.md>)
* [协作体验与任务表现：同一个助手在不同身份说明下怎样被评价](<HumanAgentCollaboration/papers/2612.26126-partner-identity.md>)
* [Parallax：把专业工具中的人工操作带回共同理解](<HumanAgentCollaboration/papers/2612.33706-parallax.md>)
* [ClarifyVA：用分析结果可能发生的变化决定是否追问](<HumanAgentCollaboration/papers/2612.34785-clarifyva.md>)
* [对话结束之后：用户模拟遗漏了哪些任务行为](<HumanAgentCollaboration/papers/2612.45938-beyond-chat.md>)

</details>

<details markdown="1">
<summary><b>深度研究智能体</b>（13 份）</summary>

**跨论文综合**

* [研究报告的证据覆盖：引用准确、结论可信与问题完整性](<DeepResearch/topics/claim-evidence-coverage.md>)

**论文精读**

* [WebGPT：让网页取证成为可以学习和评价的行动](<DeepResearch/papers/2112.09332-webgpt.md>)
* [BrowseComp：为什么已知答案后容易核实，反向搜索却很困难](<DeepResearch/papers/2504.12516-browsecomp.md>)
* [WebThinker：让报告写作暴露新的检索需求](<DeepResearch/papers/2504.21776-webthinker.md>)
* [WebDancer：从合成问题到真实网页交互轨迹](<DeepResearch/papers/2505.22648-webdancer.md>)
* [DeepResearch Bench：报告质量和引文支持怎样分别评价](<DeepResearch/papers/2506.11763-deepresearch-bench.md>)
* [WebSailor：用交织的实体关系构造高不确定性搜索任务](<DeepResearch/papers/2507.02592-websailor.md>)
* [BrowseComp-Plus：固定语料之后，怎样区分检索和推理失误](<DeepResearch/papers/2508.06600-browsecomp-plus.md>)
* [Tongyi DeepResearch：持续预训练、在线搜索与多路径综合](<DeepResearch/papers/2510.24701-tongyi-deepresearch.md>)
* [搜索智能体能否纠正先前的错误：从命中网页到交付答案](<DeepResearch/papers/2611.30243-correcting-search.md>)
* [A Good Hunch：查询中预先写入的数字如何影响搜索证据](<DeepResearch/papers/2612.40000-good-hunch.md>)
* [EvolvingResearch：用户改变范围后，研究报告该保留哪些内容](<DeepResearch/papers/2612.41016-evolvingresearch.md>)
* [TETHER：当上下文淘汰旧材料时，怎样恢复原文并清除过期判断](<DeepResearch/papers/2612.44278-tether.md>)

</details>

<details markdown="1">
<summary><b>软件工程 Agent</b>（12 份）</summary>

**论文精读**

* [编程智能体应在何时使用历史修复记录](<SoftwareEngineeringAgents/papers/2612.41406-memory-last-place.md>)
* [编程工具调用中断之后，智能体依据哪些记录恢复执行](<SoftwareEngineeringAgents/papers/2612.46686-interrupted-tools.md>)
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
