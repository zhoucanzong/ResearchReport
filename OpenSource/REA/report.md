---
display_name: REA
type: repo-research
domain: Repo-Research
subject: REA
upstream: https://github.com/morluto/rea@0cd7ef456bf960da265e04b341e82a24b1e377d5
date: 2026-10-28
evidence: 精读原文
status: completed

---

# REA：把逆向工程变成 agent 可核验的证据流

`rea-agents` 6.8.0（MIT，Node `^22.23.4 || ^24.22.1 || >=26.12.1`），一条 MCP 工具链加同名 CLI。它不实现反汇编与解包，而是**编排已有的引擎与命令行工具**，再把结果规约成一种统一记录交给 agent。以下行为结论对应固定提交的代码和文档；未覆盖的 provider 内部实现不作推断。

## 1. 外部工具与证据记录的分工

REA 面对的工程问题是如何保存一次外部观察所依据的对象、工具、配置和范围，使不同会话能够判断两份记录是否具有可比性。不同数据类型由相应的外部工具处理（`README.md:192,212,219,224`）。即使两次返回结果具有相同的文本形式，只要输入对象、版本或观察范围不同，后续分析就需要保留这些差异。统一记录把这些条件与原始结果放在一起。

两条入口共用一套契约：MCP server，与 CLI `rea`。CLI 每次调用是独立进程、结果需自行落盘，文档明写它与 MCP server 使用同一套工作流与证据契约（`docs/cli.md:4-6`）。

在智能体系统中，这一层位于执行器和后续推理之间。执行器决定何时发起观察，记录层保存可复查的结果，后续推理则依据记录形成判断。将观察与解释分开，可以避免一个推导结论在多次传递以后失去原有条件。

## 2. 记录的生成、校验与后续引用

一条 Evidence 是严格 schema（`strict()`）记录：`evidence_id`、`subject`、`provider`、`analysis_profile`、`predicate_type`、`operation`、`parameters`、`caller_input_path`、`raw_result`、`normalized_result`、`confidence`（`observed` / `derived` / `inferred`）、`authority`、`limitations[]`、`relationship_coverage`、`locations[]`、`evidence_links[]`（`src/domain/evidence.ts:82-107`）。工具输出本身即一条 Evidence（`src/contracts/toolOutputSchemaPrimitives.ts:30`）。

记录在生命周期中经历三次用途变化。生成时需要将观察结果和来源绑定，归档或转交时需要识别内容是否一致，作为后续判断依据时则需要知道哪些信息被省略。较大的结果可以先返回摘要，后续操作通过父记录标识定位完整内容。摘要一旦脱离保存完整记录的会话，后续观察便可能失去可追溯性。这是摘要模式需要额外存储能力的原因。

1. **id 是内容摘要，不是签名。** `authenticatedEvidenceSchema` 去掉 `evidence_id` 后，对规范化后的语义字段重算 SHA-256 并比对；不匹配即拒收（`src/domain/evidence.ts:124-138,212-234`）。`analysis_profile` 里的 provider 还必须与 Evidence 的 provider 三项一致（`:103-123`）。这能检测“内容变了但 id 没同步更新”的不一致；由于没有密钥签名，能同时改写记录并重算 id 的写入者仍可生成一条内部一致的新记录。它不证明记录由谁产生、provider 观察是否真实，来源信任仍取决于执行环境和存储权限。
2. **覆盖由 producer 声明，消费者拒收。** inventory 必须带 `coverage.scope`（`root` / `container-entries`）与 `coverage.status`（`complete` / `unknown`），缺字段的记录被拒，消费者不许自行推断（`docs/mcp-contracts.md:120-125`）。`relationship_coverage` 只描述 provider 观测到的直接关系集，`complete` **不**声称覆盖全部运行时边（`docs/tool-design.md:73-77`）。
3. **尺寸被显式建模。** `detail: complete|summary`：summary 把完整记录留在会话里，只回摘要，用 `normalized_result.parent_evidence_id` 翻页取回；无会话保留的 server 以 `capability_unavailable` 拒绝（`docs/mcp-contracts.md:401-418`）。CLI 侧等价物是 `evidence-file` 投影——读取后按 Evidence schema 与内容摘要校验，再像保留证据一样投影（`docs/cli.md:27-40`）。

错误分两档，语义不同：内容摘要与记录不一致时为 `evidence_integrity_mismatch`；摘要校验通过但工作流角色或选择器不支持时为 `invalid_request`（`docs/mcp-contracts.md:47-58`）；错误对象带 `recovery` / `remediation` 字段（`docs/error-contract.schema.json`）。

### Evidence 的生命周期：为什么它能被核验

```mermaid
flowchart TD
  T["工具调用 MCP tools/call"] --> H["契约处理器<br/>contractToolHandler.ts:133"]
  H --> AD["准入 + 取消信号下发<br/>contractToolHandler.ts:155"]
  AD --> EX["provider 执行<br/>AnalysisProvider.ts:135"]
  EX --> SP["spawn 外部工具（副作用）<br/>ProviderProcess.ts:312"]
  SP --> RAW["原始结果 raw_result"]
  RAW --> NRM["归一化 normalized_result<br/>evidence.ts:369"]
  NRM --> SEM["摘要面 evidenceSemanticContent<br/>evidence.ts:229"]
  SEM --> ID["evidence_id = ev_ + digest<br/>evidence.ts:250"]
  ID --> AUTH{"重算内容摘要并比对<br/>evidence.ts:128-138"}
  AUTH -- 不相等 --> FAIL["evidence_integrity_mismatch ✗"]
  AUTH -- 相等 --> LED["EvidenceLedger.record<br/>:62 幂等 / 冲突拒"]
  LED --> DEL["交付 deliverEvidenceResult<br/>:42"]
  DEL --> SUM{"detail = summary ?"}
  SUM -- 否 --> OUT["返回完整 Evidence"]
  SUM -- 是 --> RET["会话保留 + 分页取回<br/>:113 无保留即拒"]
  SP -. 起不来或清理未确认 .-> BAD["本试次作废，不重放"]
  RET -. 分页读不到完整 peer 集 .-> PEER["跨页关系断言失效"]
```

三条读图要点：

1. **身份由语义内容确定，可跨路径复算。** `evidenceSemanticContent`（`src/domain/evidence.ts:212-234`）只纳入 subject 的 digest/format/architecture、provider、`analysis_profile`、`predicate_type`、`operation`、`parameters`、`raw_result`、`normalized_result`、`confidence`、`authority`、`environment`、`limitations`、`relationship_coverage`、`locations`、`evidence_links`；`caller_input_path`、请求 id 等本地展示元数据不在摘要里。因此同一语义记录换本地显示路径后仍可得到同一 `evidence_id`。回读时重算比对只能确认“记录内容与摘要一致”，不是鉴别来源的数字签名或对观察真值的证明。
2. **失败分三处，位置不同、后果不同。** 外部进程起不来或清理未确认（`src/process/ProviderProcess.ts:312`，`shell:false`；非 Windows 用独立进程组，内存上限只有 Windows Job Object 能真实施加，`:296-299` 直接报错）会让本试次作废而不重放；认证不相等才是 `evidence_integrity_mismatch`；`detail=summary` 在无会话保留时直接被拒（`src/server/contractToolHandler.ts:113-116`）。
3. **分页是刻意的取舍。** summary 只回指针（`normalized_result.parent_evidence_id`），完整记录留在会话；一旦按页取片段，"callers/callees 是完整集合"这个断言就不再成立，所以比较类工具要保留原始记录而不是摘要（`docs/mcp-contracts.md:33-44`）。

## 3. 能力边界：17 - 12 - 7 - 0

按 `README.md:189-228` 目标表的 **36 行**数据逐行归类（口径：第三列"需要什么"）：

| 类别 | 行数 | 含义 |
|---|---|---|
| 内置静态 | **17** | 第三列以 `Built-in …` 开头（13 行），或明确写 `None (static only)` / `None (static APK parsing)`（4 行）——不装任何引擎就能用 |
| 需外部工具/引擎 | **12** | 原生二进制要 Hopper/Ghidra/IDA（1 行）；JEB 项目要自备 JEB 客户端（1 行）；其余 10 行要 pwntools、WABT、JADX、Apktool、adb、tshark/capinfos、sigrok、Binwalk 等 |
| 需运行环境 | **7** | Node.js/npm、Chrome 系浏览器、原生 PTY、数据库快照、EVM 本地载体等 |
| 表内明确不支持 | **0** | 目标表没有"不支持"一类；限制写在"需要什么"里，而不是被隐藏 |

**开箱即用的分水岭不是"能不能跑"，而是"要不要自备引擎或工具"。** 12 行里有两行属于商业引擎（Hopper / IDA / JEB），许可必须自备；17 行内置项是它相较"纯 agent 读反汇编"最实在的增量。

## 4. 合规：MIT 的代码，带条件的用法

代码是 MIT（`LICENSE:1`，`package.json` 的 `license: MIT`）。用法受 `DISCLAIMER.md` 约束：

- **允许**：安全研究、恶意样本与事件分析、漏洞研究与协同披露、CTF 与教学、互操作性、软件保存，以及自有或获授权软件的调试审计（`DISCLAIMER.md:5-8`）。
- **明确不做**：绕过 DRM、许可校验、反作弊等技术保护；开发游戏作弊或篡改在线服务；绕过未授权系统的认证与访问控制；复制专有软件；规避模型提供商的使用政策；转售或共享 AI 账号（`:10-19`）。
- **责任归属**：授权、法域与许可协议由使用者承担；违规请求会被关闭并可能被移出社区（`:21-27`）。
- **商业工具**：Hopper、Ghidra、IDA 用你自己已安装的实例（`README.md:65,344-348`）。

"本地分析"要精确表述。FAQ 原文是：REA 在本地分析目标，**agent 收到工具结果，而模型提供商有自己的数据政策**（`README.md:382-385`）。也就是说，REA 自身不上传目标，但**结果会进入模型上下文**——不能写成"分析不出本机"。另外，进程行为、浏览器、设备等运行时能力会真的执行或交互目标，文档要求按你的用户权限使用（`README.md:230-231`）。第三方组件另有 `THIRD_PARTY_NOTICES.md` 与 `licenses/` 目录。

## 5. 观测覆盖与版本迁移

`complete` 表示提供者在声明的观察范围内未报告已知读取上限（`docs/tool-design.md:73–77`）。即使记录没有被截断，外部工具本身也可能只观察到对象的一部分属性。对记录的解释因此需要同时保留覆盖范围、来源及工具所声明的限制。

**旧版 Evidence 摘要需要迁移约定。** 6.6 之前的记录若在 digest 里省略了 `relationship_coverage: null`，就会与现行身份计算不一致；当前版本识别这一历史情况并拒绝把旧 id 当新身份使用，重新导出旧 bundle 也不会自动修复（`docs/mcp-contracts.md:39-45`，诊断见 `src/domain/evidence.ts:128-138,235-246`）。归档系统应按版本保留旧身份或重新采集，而不能静默改写来源证据。

## 6. 证据范围

本文的执行路径和 Evidence 契约对应 front matter 固定提交中的 `README.md`、MCP/CLI 文档、`src/domain/evidence.ts`、工具结果 schema 与处理器。provider 专用目录未逐个分析；未运行 provider 或处理真实样本，因此报告解释的是代码路径和声明契约，不是实测逆向结果。尤其要分清：哈希校验提供内容一致性检查，**不**替代签名、可信执行证明或事实核验。
