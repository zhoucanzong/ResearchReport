# 索引与站点维护

研究正文保存在各板块的 Markdown 文件里。`library_index.py` 读取报告和 [panels.json](panels.json)，生成目录、板块 README、根 README 的标记区块、Web 首页与导航。`mkdocs_hooks.py` 把生成的目录交给阅读页模板，并处理链接、标题锚点和旧地址跳转。编辑研究内容时直接改原报告，生成区由脚本更新。

## library_index.py

### 用法

```bash
# 只看统计和待生成的文件
python3 scripts/library_index.py --repo-root . --dry-run

# 更新索引、统计和站点输入，检查链接与阅读路线
python3 scripts/library_index.py --repo-root . --out-root . --write-stats --check-links

# 使用与发布流程相同的版本验证站点
uv run --with mkdocs-material==9.7.7 mkdocs build --strict

# 检查模板生成的页面、章节锚点、资源和搜索入口
python3 scripts/check_site.py

# 离线检查题录的来源、版本和日期处理
python3 -m unittest discover -s tests
```

### Web 阅读页

[板块配置](panels.json)中的 `web_title`、`representatives` 和可选的 `home_labels` 控制首页领域名、代表专题与短标签。专题全名取自报告。首页所列学习路线来自[技术谱系总览](../docs/lineages.md)中的跨板块路径。`home` 下的 `picks`、`feature`、`related` 和 `first_links` 分别配置精读推荐、图解、相关研究与侧栏优先显示的分册。

运行生成器后，MkDocs 从 `site-docs/.library.json` 读取目录关系。主题入口在 `overrides/library.html`，页面组件在 `overrides/reading/`。首页的候选树与 Sequoia 正文图解共用论文分册中的算例。

[研究专题](../index/by-topic.md)保留 GitHub 表格与章节锚点，Web 版按领域分组。板块默认归入研究专题，`web_category` 可指定模型系列或源码项目。全量精读页 `/index/papers/` 由生成器在构建目录建立，使用与专题侧栏相同的精读顺序。两页的筛选条件都保存在网址中。专题精读链接使用相对专题路径，例如 `?topic=Infra/SpeculativeDecoding`。

`assets/directory.js` 在当前目录内筛选。全库搜索由 `assets/reading.js` 先加载标题目录，输入关键词后再读取 Material 全文索引。搜索结果以页面去重，保留命中章节。全文索引略过索引表、来源和归档，标题目录保留各个索引入口。

`reading_citations.py` 优先使用论文分册题录中的 `arxiv`、`title`、`authors`、`version`，也识别开篇引文与固定来源段。分册路径、论文编号和版本一致时可从同专题来源清单补充题名、第一作者及日期。仅按实际证据显示首发或修订信息。`date` 用于图书馆更新排序。缺少明确原文时保留正文出处，不从文件名推测。论文目录与全站搜索共用题录里的原题、作者和原文标识。检索时可输入 arXiv 编号或粘贴摘要页、HTML 和 PDF 的链接。

### 分册和导航

`child_role` 统一决定完整索引、板块目录、站点导航和 `index/stats.json` 的分册类型。`entries.children` 包含全部附属 Markdown，`entries.children_by_role` 给出分组，`entries.reading_children` 只计算学习分册。源码分析可保留历史路径。站点以主报告和学习分册为主，辅助来源与历史归档放在独立分组，工作材料只在完整索引中保留入口。后三类页面在生成站点时排除全文搜索，文件和原网址保留。

### 参数

| 参数 | 默认值 | 说明 |
| --- | --- | --- |
| `--repo-root` | `.` | 仓库根目录，只读扫描的起点 |
| `--out-root` | 同 `--repo-root` | 索引输出根目录 |
| `--dry-run` | 关 | 只打印统计，不写任何文件 |
| `--recent-limit` | `20` | `index/recent.md` 每组保留的条数 |
| `--stale-days` | `180` | `index/stale.md` 的「超期」天数阈值 |
| `--write-stats` | 关 | 写入 [统计快照](../index/stats.json) |
| `--skip-site` | 关 | 跳过站点镜像和导航生成 |
| `--today` | 运行当天 | 覆盖「今天」（`YYYY-MM-DD`），便于产出可复现 |
| `--check-links` | 关 | 校验索引和学习地图中的相对链接。按板块配置的 `topic_index` 统计地图直接链接的主报告，遗漏时提示，不替作者选路线 |

### 产出

| 文件 | 内容 |
| --- | --- |
| `INDEX.md` | 统计总览 + 分面索引入口 + 全部条目清单 |
| `index/by-domain.md` | 按领域（`domain`）分组 |
| `index/by-subject.md` | 按主题（`subject`）分组 |
| `index/by-repo.md` | 按来源仓库（`upstream`，缺省时退回本地一级目录）分组 |
| `index/by-topic.md` | 优先按报告展示名分组，并集中直达各报告下的 `topics/*.md` 子专题 |
| `index/recent.md` | 按各自的 `date` 分列近期精读与分析、主报告。分册展示名依次取 `display_name`、正文标题、`title`，缺失时保留路径或文件名 |
| `index/stale.md` | `status` 非 active 或 `date` 超期的待复核条目 |

### 为什么有的分册能从目录打开，却没有出现在最近更新里？

`report.md` 是主报告，所属目录下的独立精读和综合分析归到这份报告。分册无需单独登记在板块配置里。要让它出现在[近期精读与分析](../index/recent.md)，需在 `papers/` 或 `topics/` 下，并在文件开头标明实际更新日期 `date`。论文发表日期留在引文里。Web 首页的最近更新与近期精读和分析共用排序规则。根 README 的简表显示主报告，日期缺失时按配置决定是否使用最后提交日。

### 怎样检查学习路线

[技术谱系总览](../docs/lineages.md)连接各板块的人工撰写分册。分册按 `docs/lineages/<板块 id>.md` 命名，生成器据此建立板块页和导航链接。新增报告时，在对应分册说明它与既有方法的关系。`--check-links` 会单独报告各板块谱系未链接的主报告，缺少分册、总览入口或文件链接失效时检查失败。

`--check-links` 会检查[跨领域学习路线](../docs/learning-paths.md)和各板块配置的 `learning_map`。指向不存在文件的相对链接会让命令失败。若某个研究专题没有从这些地图直接链接，命令会列出路径，方便作者把它安排到合适的例子里。这个检查只说明入口是否存在，不能代替通读前后文。

更新统计时以 [统计说明](../docs/statistics.md) 和脚本输出为准。新文件需要纳入 Git 的文件清单才能计入受跟踪文件统计。二次生成可以让板块 README 的变化反映到统计里。
