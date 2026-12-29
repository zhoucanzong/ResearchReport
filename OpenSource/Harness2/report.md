---
display_name: Harness²
type: repo-research
domain: Repo-Research
subject: Harness2
upstream: https://github.com/google-research/harness2@1cfe254e8d25b15f37048c3730134686abe60335
date: 2026-10-28
evidence: 精读原文
status: completed

---

# Harness²：把 harness 本身作为优化对象

论文：[*Harness²: Recursive Agent Harnessing for an Open World*](https://arxiv.org/abs/2610.14224v1)（arXiv v1，2026-10-09）。代码：[google-research/harness2](https://github.com/google-research/harness2/tree/1cfe254e8d25b15f37048c3730134686abe60335) 固定到 `1cfe254`（2026-10-13）。

## 1. 执行框架如何成为优化对象

在智能体系统中，模型可见的上下文、可调用的工具以及失败后的恢复策略都由执行框架（harness）决定。同一个模型可能因为工具描述含混而重复试错，也可能因为任务特有的验收条件没有进入上下文而提交不完整的结果。两类故障在最终评分中都表现为失败，改进位置却相差很远。Harness² 将框架拆成可编辑组件，利用同一任务上的行为差异选择改动，并把有证据支持的经验带到后续任务。

### 当前任务中的提出、试验与合成

论文 §2.2 先在原始框架下执行一次任务，保留轨迹与交付物。参照执行的作用是记录模型实际遇到的困难。若模型多次调用同一个工具，原因可能是缺少通用的进度检查，也可能是不了解某个领域特有的返回格式。系统分别提出针对通用行为的 INV 候选与针对领域知识的 DOM 候选。固定执行模型、任务与环境后，比较两类改动对后续行为的影响。

合成阶段可以采纳单个候选、组合相容的修改，或保留初始框架。两套改动若分别改变了工具的调用条件和结果解释，合并后可能产生新的冲突，因此组合后的框架也要重新执行。末轮选择器只在已有交付物间选择，使得改进过程与最后一次内容生成可以分开分析。运行路径见 `core/recursion.py:343,452` 与 `core/selection.py:268`。

### 搜索宽度与经验迁移

在并行模式下，增加 $k$ 会拓宽候选和合成会话的搜索范围。顺序模式则允许后续步骤利用前一步结果。两种安排即使消耗相同次数的执行，也会形成不同的依赖关系。并行搜索更有机会覆盖多种初始解释，顺序搜索能够追踪修改后才暴露的故障，也可能持续放大第一步的误判。

第二层改进发生在任务结束后。系统从执行记录提取有行为对照支持的经验，写入 `EXPERIENCE.md`。新任务仍从共同的初始执行框架出发，在提出候选时选择性调用旧组件。这样，跨任务传递的内容是可以重新评估的经验，而当前任务的整套配置仍独立形成。研究迁移收益时，需要关注经验库的可见范围、任务顺序以及历史任务与当前任务的相似程度。

```mermaid
flowchart TB
    subgraph TASK["任务级递归：改执行 harness（论文 §2.2）"]
        direction TB
        REF["① 参照执行 e0"]
        PROP["② Propose 两个候选"]
        INV["INV：跨域复发的 agent 缺陷"]
        DOM["DOM：当前领域的知识/流程/约束"]
        PROBE["③ Probe：同模型同环境，与参照做行为对照"]
        COMP["④ Compose：选择性合成，每个决策绑一个观察"]
        FIN["⑤ k 个 final"]
        SEL["⑥ Selector：只挑现有交付物，不重写"]
        REF --> PROP
        PROP --> INV
        PROP --> DOM
        INV --> PROBE
        DOM --> PROBE
        PROBE --> COMP
        COMP --> FIN
        FIN --> SEL
    end
    subgraph HARN["harness 级递归：改「改进 harness」本身（论文 §2.3）"]
        direction TB
        RF["⑦ 反思：只保留被执行对照支撑的经验"]
        EXP["⑧ EXPERIENCE.md + 索引库"]
        NEXT["⑨ 下一任务的 Propose"]
        RF --> EXP
        EXP --> NEXT
    end
    SEL -->|"任务交付后回看完整改进记录"| RF
    NEXT -.->|"选择性复用，非自动继承；仍从公共初始 harness 起步"| PROP
    K["约束·k 是宽度不是深度：k 候选 + k 合成，实现只做一次 population update"] -.-> PROBE
    BUD["约束·R = 4k / P = 3k：k base + 2k 候选 + k final = 4k 次执行；k INV + k DOM + k 合成 = 3k 个会话"] -.-> COMP
    SCP["约束·库按 run + mode + domain 分层；每个 sweep 默认从空开始，跨 sweep 需显式 tag"] -.-> EXP
```

**读图**（节点 → 论文/代码）：

- **①–⑥**：论文 §2.2.1–§2.2.2、Figure 3/4；`core/recursion.py:343`（`run_parallel`）/ `:452`（`run_sequential`），会话标签 `base`、`inv{t}`/`dom{t}`、`agg{i}`/`c{t}`（`:408`、`:479-483`、`:534`），末轮 `finals = c1…ck`（`:564`）；合成提示 `core/prompts.py:894`（并行）/ `:964`（顺序）；选择器 `core/selection.py:268`（`run_selection`）。
- **⑦–⑨**：反思 `core/selection.py:402`（`reflect_adoption`）→ 提炼 `:454`（`_distil`）；库结构与写入 `core/library.py:19`、`:106-152`（`EXPERIENCE.md` 落盘在 `:150`）；"证据不足则不加新条目"见 §2.3 正文。
- **三条约束**：`core/ledger.py:26-33`（`expected_rollouts` = 4k、`expected_sessions` = 3k）与 `:89-113`（`assert_identity`，重复 label 也算失败）；库作用域 `core/library.py:215-222`（`root_for`：`<benchmark>/k<k>[-variant]`，只有显式 `tag` 才跨 run 共享）。

**八类组件都能作为可编辑面被记录和比较**；实际载体可能是单个文件、目录或一组配置，并不都是“一个文件”（论文 Table 5 / §D.3；代码 `substrate/opencode.py:42-88`）：

| 编号 | 组件 | 示例路径 | 何时进入上下文 |
|---|---|---|---|
| C1 | System prompt | `systemprompt.md` | 每次调用 |
| C2 | Guardrails | `guardrails.md` | 每次调用 |
| C3 | Memory | `LongTermMEMORY.md` | 每次调用 |
| C4 | Tool guidance | `tool_descriptions/tool_guidance.md` | 每次调用 |
| C5 | Subagents | `sub_agents/<n>/AGENT.md` | task 工具调用时（唯一新增推理上下文） |
| C6 | Skills | `skills/<n>/SKILL.md`（+`scripts/`） | 被 skill 工具按需加载 |
| C7 | Scripts | `scripts/<n>.py` | 经 bash 执行 |
| C8 | Plugin | `plugin/<n>.ts`（Codex 下为 `.codex/hooks.json`） | 工具循环内 |

## 2. 结果与口径

论文固定执行模型，分别将 Gemini 3.5 Flash 与 GLM-5 置于 OpenCode 和 Codex 中，形成四种配置。框架编辑器采用运行于 OpenCode 的 Claude Opus 4.8。主表报告单步搜索（$k=1$），递归配置采用并行搜索（$k=5$）。每个基准的经验库从空库开始，随任务推进更新。作者对任务顺序进行打乱，报告三次运行的均值和标准差。

这些条件关系到增益的解释。与基础执行相比，搜索版本还引入编辑模型和多次试验，同一求解模型的成绩上升可以来自更合适的接口，也可以来自更多次独立尝试。若要区分二者，需要在相同执行预算下比较框架搜索与固定框架的重复运行。若要估计经验迁移的贡献，还应固定当前任务的搜索方式，仅改变历史记录是否可见。

| 执行器 / 外壳 | WorkBuddy-Bench Avg（base → 单步） | JobBench Score | LAB Partial |
|---|---|---|---|
| Gemini 3.5 Flash / OpenCode | 72.4 → **77.5**（+5.1） | 31.5 → **36.0**（+4.5） | 79.9 → **81.9** |
| Gemini 3.5 Flash / Codex | 74.5 → **77.5**（+3.0） | 33.9 → **35.3** | 71.6 → **75.6** |
| GLM-5 / OpenCode | 64.2 → **75.7**（+11.5） | 20.6 → **24.2** | 59.6 → **71.4**（+11.8pp） |
| GLM-5 / Codex | 64.4 → **75.3**（+10.9） | 23.6 → **24.8** | 58.1 → **65.9** |

（论文 Table 1/2；`+ Recursion`（k=5）在 WorkBuddy-Bench 再加 1.6–4.8，JobBench 再加 3.0–4.2，LAB 再加 2.6–6.7。）

**读这张表要注意三件事**：

1. **"最高 +11.5 / +11.8pp" 来自最弱的 base**（GLM-5/OpenCode 的 64.2 与 59.6）。同一个方法对强 base（Gemini/OpenCode 72.4）只有 +5.1，LAB 上只有 +2.0。**增益与 base 起点强相关**，不能当"通用提升幅度"引用。
2. **有一格没赢**：LAB Partial 上 Gemini 3.5 Flash / Codex 配置，离线搜参的 Meta-Harness 为 76.5，高于 Harness² 单步 75.6。**离线（用训练任务搜一次再部署）与在线递推不是同一资源约束**，跨类比较须注明。
3. **消融说明增益来自结构而非运气**（Gemini/OpenCode，k=1）：去掉经验库 −3.1 / −1.8，去掉 INV-DOM 分工 −2.9 / −3.7，去掉合成（改回"二选一"）−1.6 / −1.9（WorkBuddy / JobBench）。

**失效边界（论文自述）**：额外算力（propose/probe/compose 都是真执行，并行只降时延不降成本）；行为对照受**执行随机性**与**共享模型偏差**影响，**不保证正确性、也不保证迁移**；"恒定"类收益有前提——在 Harness² 里对应的是**递归预算与库作用域**，论文只刻画有限预算区间，没有普适最优。

## 3. 论文与代码的九条差异

编辑器的身份决定由谁提出修改，经验库的作用域决定跨任务可用的信息，初始配置决定比较起点。下表将直接影响实验解释的差异列在前面。

| # | 论文/文档说法 | 代码实际 | 定位 | 性质 |
|---|---|---|---|---|
| **D7** | §3.1：默认 editor = Claude Opus 4.8（OpenCode） | **默认 editor = solver 同一模型**：`IMPROVER_MODEL = env("HARNESS2_IMPROVER_MODEL", SOLVER_MODEL_OC)`，通道默认 opencode | `config.py:99-101,174-175` | **默认值不同**：不显式设环境变量，复现出的是"自己改自己"，不是"Opus 改 GLM" |
| **D8** | 称 continual / persistent improvement harness | 库根按 **run + mode** 分作用域（`<base>/<bench>/k<k>[-variant]`），**每个 sweep 每个域从空开始**；跨 sweep 共享须显式 `tag` | `core/library.py:21-23,215-222` | **语义差**：默认只是"单次 sweep 内持续"，不是跨任务长期累积 |
| **D9** | 只提 OpenCode / Codex 两个 substrate | `install_mode` 三种投递通道（JB / WB / LAB）**不可互换**，docstring 明写"换一条就把该基准的基线挪了"；`home_dir_jinja` 还要求恰好一个末尾 `{{ instruction }}` | `substrate/opencode.py:17-24,93,99-110` | 论文未述，但**直接动基线** |
| D3 | 全文 0 次提及 `hooks.json` | C8 在两种 substrate 是**两种机制**：OpenCode 用 `plugin/<n>.ts`（插件目录），Codex 用 `.codex/hooks.json`（10 个生命周期事件、Claude-Code hook schema） | `opencode.py:62,77-80`；`codex.py:57-72`；`prompts.py:431` vs `:480` | 论文未述（仓库实现） |
| D4 | "on-demand 组件相同"（暗示可迁移） | 技能命名规则**相反**：OpenCode `must_match`（frontmatter `name:` 必须等于目录名），Codex `overrides_dir`（`name:` **覆盖**目录名）。同一棵树换 substrate 会**静默失效**，两种规则报错文案都不同 | `opencode.py:53`；`codex.py:48`；`core/tree.py:277-291` | 论文未述，属**能力差异**（最危险） |
| D5 | 未提校验强度差异 | 技能自带脚本：OpenCode **不**做 `py_compile`（默认 False），Codex 做（True） | `core/tree.py:57,364-370`；`codex.py:73` | 论文未述（仓库实现） |
| D6 | 预算以 R=4k 表述 | 并行模式下 k 个 finals **在合成之后仍各跑一次**（`_roll_many`），顺序模式每轮合成后同样再跑一次 → **R 里含"合成后再验证"的 rollout**；论文未说明是否计入 | `core/recursion.py:303`（定义）、`:393/:436/:519`（调用） | **口径差异**（论文措辞与实现不同，读"预算-增益"曲线时须核对） |
| D2 | §D.1「Codex 下 always-on 文本住在 `AGENTS.md`，on-demand 组件相同」 | 八个逻辑组件在 Codex **塌缩成 5 个物理落点**：`AGENTS.md` / `.agents/skills/` / `sub_agents/` / `scripts/` / `.codex/hooks.json` | `substrate/codex.py:39-74` | 论文未述；"5 个落点"为**推断**（数 surface 字段得出，论文无对应句） |
| D1 | Table 5：C2 = Guardrails `guardrails.md` | 注释把 `guardrails.md` 标成 **c6**，全仓再无 c2 | `core/prompts.py:425` | **仓库笔误**（不影响行为） |

## 4. 影响实验可比性的实现约束

- **跨 substrate 迁移会静默失效（D4）**：技能 `name:` 规则相反，迁过去不报错、只在加载期丢技能。改 substrate 前先跑一遍技能加载并核对数量。
- **`install_mode` 不是"打包方式"（D9）**：它决定 always-on 文本**投到哪个通道**，换一条就把基准的 base 分数挪了——想做纵向对比必须锁定同一个 mode。
- **别把评测口径写进上下文**：`GRADER_VERDICT_MARKERS` 含 `"pass_rate"` / `"test_pass_rate"` / `"passed_count"` 等字面量，`assert_no_grader_verdicts` 在 harness 树、`EXPERIENCE.md`、合成与选择阶段都会检查（`core/context.py:419-427,454,493`；调用点 `core/library.py:122-123`、`core/selection.py:504`、`core/recursion.py:129`）。往上下文里塞分数会**直接抛 `ValueError`**，这是防"评委结论泄进方法侧"的绊线。
- **复现论文配置要显式设置 `HARNESS2_IMPROVER_MODEL`（D7）**，否则 editor 与 solver 同模型，得到的增益含义不同。
- **跨 sweep 的"持续改进"不是默认行为（D8）**：要长期库，必须显式走 `tag`，且注意库按 bench 分作用域。

## 5. 组件与许可范围

- **论文**：arXiv 元数据标 **CC BY 4.0**（abs 页许可图标；正文 PDF 无许可声明）。
- **仓库**：**Apache-2.0**（`LICENSE`、`pyproject.toml`；仓内无 CC BY 提及）。
- **第三方 runner**（`dependencies/`）：Job-Bench **Apache-2.0**、harvey-labs **MIT**、opencode **MIT**；**WorkBuddy-Bench 为腾讯自定义许可，含欧盟地区使用限制**——这是**可用性风险**，与开源许可证不是一回事，落地前要单独核。

**未确证**：论文未说明 D6 的 R 是否含"合成后再验证"的 rollout（只能从代码读出实现包含）；Codex 的"5 个物理落点"是从 surface 字段数出的推断；`third_party/` 与 `docs/` 未逐节读。
