# -*- coding: utf-8 -*-
"""mkdocs_hooks.py —— 站点构建钩子：让 MkDocs 渲染与 GitHub 口径完全一致。

站点通过模板渲染报告，在构建期处理阅读导航、锚点、目录链接与旧地址跳转。

1. **锚点 slugify**：`report.md` 的页内目录按 GitHub slugger 写死
   （小写、去标点、空格转连字符、CJK 保留），Python-Markdown 默认会把中文
   剥光导致锚点 404。`on_config` 把 toc 扩展的 slugify 换成 GitHub 口径。

2. **链接改写**（`on_page_markdown`，只改构建期的内存副本）：
   指向**目录**的链接（GitHub 上打开目录页）→ 该目录的 hub 索引页
   `index.md`（hub 由 library_index.py 的 staging 器生成）。
   指向根 `README.md` 的链接无需改写：门户首页正好占用 staging 根的
   `README.md` 槽位（仓库的 README.md 不镜像，避免与门户首页抢 `/`）。
"""

from __future__ import annotations

import os
import re
import urllib.parse
import hashlib
import html
import json
from pathlib import Path

from reading_citations import citation as _citation, manifest_records

# GitHub slugger 保留：Unicode 字母/数字（\w 含 CJK）、下划线、连字符、空格；
# 其余（标点、符号、箭头 →、全角括号等）一律删除。
_GH_STRIP = re.compile(r"[^\w\- ]+", re.UNICODE)

# ](<path>) 与 ](path) 两种写法
_LINK = re.compile(r"\]\(<([^>]+)>\)|\]\(([^)\s]+)\)")


def github_slugify(value, separator="-"):
    """对齐 GitHub slugger：小写 → 去标点符号 → 空格转连字符。

    与 GitHub 的差异仅在极端 case（组合字符 Mn、重复标题去重后缀
    `_1` vs `-1`），本仓库语料不涉及。
    """
    slug = _GH_STRIP.sub("", str(value).lower())
    return slug.replace(" ", separator)


def on_config(config):
    """把 GitHub 口径的 slugify 注入 toc 扩展配置。"""
    mdx_configs = config.setdefault("mdx_configs", {})
    toc = mdx_configs.setdefault("toc", {})
    toc["slugify"] = github_slugify
    # 给静态样式与交互脚本加内容指纹，便于在同一地址更新。
    versions = {}
    for asset in ("site.css", "reading.js", "directory.js", "vendor/renderers-init.js"):
        with open(os.path.join(config["docs_dir"], "assets", asset), "rb") as source:
            versions[asset] = hashlib.sha256(source.read()).hexdigest()[:12]
    config.extra["asset_versions"] = versions
    return config


def _rewrite_target(target: str, page_dir: str, docs_dir: str) -> str:
    """计算链接目标的改写结果；不需要改写时返回原样字符串。"""
    if "://" in target or target.startswith("#") or target.startswith("mailto:"):
        return target
    anchor = ""
    core = target
    if "#" in core:
        core, anchor = core.split("#", 1)
        anchor = "#" + anchor
    decoded = urllib.parse.unquote(core)
    if not decoded:
        return target
    resolved = os.path.normpath(os.path.join(page_dir, decoded))

    if resolved == os.path.join(docs_dir, "AGENTS.md") and not os.path.isfile(resolved):
        return core.removesuffix("AGENTS.md") + "agent-guide.md" + anchor

    # 目录链接 → hub 索引页（staging 器已为被链接目录生成 index.md）
    if os.path.isdir(resolved) and os.path.isfile(os.path.join(resolved, "index.md")):
        sep = "" if core.endswith("/") else "/"
        return f"{core}{sep}index.md{anchor}"

    return target


def on_page_markdown(markdown, page, config, files):
    """构建期改写本页 Markdown 里的链接（源文件不动）。"""
    page.meta["template"] = "library.html"
    docs_dir = config["docs_dir"]
    page_dir = os.path.dirname(os.path.join(docs_dir, page.file.src_path))

    def _sub(match):
        angle, plain = match.group(1), match.group(2)
        target = angle if angle is not None else plain
        new = _rewrite_target(target, page_dir, docs_dir)
        if new == target:
            return match.group(0)
        return f"](<{new}>)" if angle is not None else f"]({new})"

    return _LINK.sub(_sub, markdown)


def _page_html_path(source: str, directory_urls: bool) -> str:
    """Markdown 页面对应的构建文件，相对 site_dir。"""
    stem, _extension = os.path.splitext(source)
    directory, name = os.path.split(stem)
    if name.lower() in ("index", "readme"):
        return os.path.join(directory, "index.html")
    return os.path.join(stem, "index.html") if directory_urls else stem + ".html"


def on_post_build(config):
    """为迁移页面生成旧地址跳转，避免创建重复的研究文档。"""
    redirects = config.get("extra", {}).get("page_redirects", {})
    directory_urls = config.get("use_directory_urls", True)
    for old, new in redirects.items():
        source = os.path.join(config["site_dir"], _page_html_path(old, directory_urls))
        target = os.path.join(config["site_dir"], _page_html_path(new, directory_urls))
        if source == target:
            continue
        if not os.path.isfile(target):
            raise ValueError(f"页面跳转目标没有构建：{new}")
        if os.path.exists(source):
            raise ValueError(f"页面跳转不能覆盖现有页面：{old}")
        relative = os.path.relpath(target, os.path.dirname(source)).replace(os.sep, "/")
        canonical = urllib.parse.urljoin(
            config["site_url"], _page_html_path(new, directory_urls).replace(os.sep, "/")
        )
        if directory_urls:
            relative = relative.removesuffix("index.html")
            canonical = canonical.removesuffix("index.html")
        os.makedirs(os.path.dirname(source), exist_ok=True)
        with open(source, "w", encoding="utf-8") as output:
            output.write(
                '<!doctype html><html lang="zh"><meta charset="utf-8">'
                '<title>页面已迁移</title>'
                f'<link rel="canonical" href="{html.escape(canonical, quote=True)}">'
                f'<meta http-equiv="refresh" content="0; url={html.escape(relative, quote=True)}">'
                f'<script>location.replace({json.dumps(relative)}+location.search+location.hash)</script>'
                f'<p>页面已迁移，<a href="{html.escape(relative, quote=True)}">前往新地址</a>。</p>'
                '</html>\n'
            )


def on_files(files, config):
    """Expose the generator's links with MkDocs URLs, including directory indexes."""
    with open(os.path.join(config["docs_dir"], ".library.json"), encoding="utf-8") as source:
        library = json.load(source)
    paths = {f.src_uri: f.url for f in files if f.is_documentation_page()}
    fields = {f["icon"]: f for f in library["fields"]}
    pages = library["pages"]
    root = Path(config["docs_dir"])
    config.extra["reading_records"] = manifest_records(
        root, (Path(path) for path in pages if path.endswith("/sources/MANIFEST.md"))
    )
    config.extra["paper_bodies"] = {}
    config.extra["library"] = library
    config.extra["library_paths"] = paths
    config.extra["library_fields"] = fields
    return files


def on_env(env, config, files, **kwargs):
    """Build both search views from the same metadata after every Markdown page is read."""
    from mkdocs.structure.files import File

    pages = config.extra["library"]["pages"]
    fields = config.extra["library_fields"]
    paths = config.extra["library_paths"]
    references = {}
    for path, body in config.extra["paper_bodies"].items():
        cite = body["citation"]
        references[path] = " ".join(filter(None, (
            cite.get("original"), cite.get("author"),
            *(label for _, label in cite.get("links", [])),
        )))
    config.extra["paper_references"] = references
    catalog = {}
    for path, (kind, title, field, report) in pages.items():
        if kind in ("辅助来源", "历史归档") or path == "INDEX.md":
            continue
        context = (pages[report][1] if report and report != path
                   else fields[field]["name"] if field else "全库")
        catalog[paths[path]] = [kind, title, context]
        if references.get(path):
            catalog[paths[path]].append(references[path])
    data = json.dumps(catalog, ensure_ascii=False, separators=(",", ":"))
    files.append(File.generated(config, "assets/catalog.json", content=data))
    config.extra["reading_version"] = hashlib.sha256(data.encode()).hexdigest()[:12]
    return env


def _plain(html_text):
    return html.unescape(re.sub(r"<[^>]+>", "", html_text)).strip()


def on_page_content(html, page, config, **kwargs):
    """Resolve citations before rendering the directory, regardless of nav order."""
    library = config.extra["library"]
    path = page.file.src_uri
    role = library["pages"].get(path, ("",))[0]
    if role == "论文精读":
        config.extra["paper_bodies"][path] = _reading_body(
            html, page, role, path == library["feature"]["path"], library["probabilities"],
            config.extra["reading_records"]
        )
    return html


def _reading_body(body, page, role, featured=False, diagram=False, records=None):
    # Keep Markdown's IDs, inline formatting and native heading links.
    h1 = re.search(r'<h1\b[^>]*>.*?</h1>', body, re.S)
    title = h1[0] if h1 else ""
    if h1:
        body = body[:h1.start()] + body[h1.end():]
    if role == "研究领域":
        # Badges in the GitHub README repeat the entry count and load a third-party image.
        body = re.sub(r'<p>\s*(?:<img [^>]*src="https://img\.shields\.io/[^>]+>\s*)+</p>', '', body)
    if role == "索引" or page.file.src_uri == "INDEX.md":
        note = re.match(r'\s*<blockquote>\s*<p>本文件由 scripts/library_index\.py[^<]*'
                        r'.*?</blockquote>\s*<hr\s*/?>', body, re.S)
        if note:
            body = body[note.end():] + (
                '<details class="index-note"><summary>索引生成说明</summary>'
                + note[0].split("<hr")[0] + '</details>'
            )
    citation = {}
    if role == "论文精读":
        citation, body = _citation(body, page.meta, page.file.src_uri, records or {})
        # An explicit title already present in the heading or the opening
        # sentence remains searchable, without a second line in the header.
        def clean(text):
            return re.sub(r"\W+", "", _plain(text)).casefold()

        if citation.get("original"):
            original = clean(citation["original"])
            opening = clean(body.split("<h2", 1)[0])
            citation["intro_has_title"] = original in clean(title) or 0 <= opening.find(original) < 80
    if featured and diagram:
        body = body.replace("<table>", '<p class="fig-label">表 1　不同实验设置下的性能比较</p>\n<table>', 1)
    body = body.replace("<table>", '<div class="table-scroll" tabindex="0" role="region" aria-label="数据表"><table>')
    body = body.replace("</table>", "</table></div>")
    n = 0

    def wrap_equation(match):
        nonlocal n
        n += 1
        expression = match[1]
        # Keep definitions together. The maximum and its objective can also
        # wrap at the original line break before the opening brace.
        terms = [[expression]]
        if featured and diagram and r"\qquad" in expression:
            raw = expression.strip().removeprefix(r"\[").removesuffix(r"\]")
            terms = [
                [r"\[" + chunk + r"\]" for chunk in re.split(r"\n\s*(?=\\\{)", term)]
                for term in raw.split(r"\qquad")
            ]
        parts = ""
        for chunks in terms:
            content = "".join(f'<div class="arithmatex" tabindex="0">{item}</div>' for item in chunks)
            parts += f'<div class="equation-piece">{content}</div>'
        return (f'<div class="equation" id="rr-eq-{n}"><div class="equation-terms">{parts}</div>'
                f'<span class="eq-num">({n})</span></div>')

    body = re.sub(r'<div class="arithmatex">(.*?)</div>', wrap_equation, body, flags=re.S)
    before, after = body, ""
    if featured and diagram:
        chart = re.search(r'<pre class="mermaid"><code>flowchart TD.*?</code></pre>', body, re.S)
        if chart:
            before, after = body[:chart.start()], body[chart.end():]
    return {"title": title, "citation": citation, "first": before, "last": after,
            "math": 'class="arithmatex"' in body,
            "mermaid": 'class="mermaid"' in before + after}


def _sections(toc):
    def walk(items):
        for item in items:
            if item.level in (2, 3):
                yield (item.level, item.title, item.id)
            yield from walk(item.children)
    return list(walk(toc))


def _directory(page, library):
    """Render browse views from the same groups as the article sidebar.

    Use actual heading IDs from the generated Markdown, including MkDocs slug
    collisions. A link saved in the previous table view still targets its row.
    """
    papers = page.file.src_uri == "index/papers.md"
    anchors, analyses = {}, ""
    for level, title, anchor in _sections(page.toc):
        if level != 2:
            continue
        if title.startswith("专题内分析分册"):
            analyses = anchor
        else:
            anchors[re.sub(r" \(\d+\)$", "", _plain(title))] = anchor
    fields = []
    for field in sorted(library["fields"], key=lambda f: f["category"] != "研究专题"):
        rows = []
        for name, path in field["entries"]:
            groups = {role: links for role, links in library["groups"][path]
                      if role in library["reading_roles"]}
            notes = groups.get("论文精读", [])
            if papers and not notes:
                continue
            subtitle = library["headings"][path].partition("：")[2]
            rows.append(dict(name=name, path=path, key=path.removesuffix("/report.md"),
                             subtitle=subtitle, anchor=anchors.pop(name, ""),
                             groups=groups, notes=notes))
        count = sum(len(row["notes"]) for row in rows) if papers else len(rows)
        if count:
            fields.append(dict(**field, rows=rows, count=count))
    if anchors:
        raise ValueError(f"未找到专题锚点对应的报告：{anchors}")
    return dict(fields=fields, papers=papers, analyses=analyses,
                categories=list(dict.fromkeys(f["category"] for f in fields)),
                total=sum(f["count"] for f in fields))


def on_page_context(context, page, config, **kwargs):
    """Use one reading shell, with topical navigation based on the source document."""
    library = config.extra["library"]
    pages, fields = library["pages"], config.extra["library_fields"]
    path = page.file.src_uri
    role, label, field_id, report = pages.get(path, ("资料", page.title, "", ""))
    if page.is_homepage:
        role = "首页"
    field = fields.get(field_id)
    related = library["related"].get(path, [])
    context.update(link=config.extra["library_paths"].__getitem__, library=library,
                   is_home=page.is_homepage, path=path, role=role, field=field, report=report,
                   groups=library["groups"].get(report, []), related=related, label=label,
                   subject=pages[report][1] if report else "", sections=_sections(page.toc),
                   probabilities=library["probabilities"])
    if path in ("index/by-topic.md", "index/papers.md"):
        context.update(directory=_directory(page, library), document_title=label,
                       references=config.extra["paper_references"])
    elif not page.is_homepage:
        notes = dict(context["groups"]).get("论文精读", [])
        context.update(note_count=len(notes), topic_key=report.removesuffix("/report.md"))
        if role == "论文精读":
            position = next(i for i, item in enumerate(notes) if item[1] == path)
            context.update(previous_note=notes[position - 1] if position else None,
                           next_note=notes[position + 1] if position + 1 < len(notes) else None)
        context["paper"] = config.extra["paper_bodies"].get(path) or _reading_body(page.content, page, role)
        heading = _plain(context["paper"]["title"]).removesuffix("¶").strip()
        context["document_title"] = field["name"] if role == "研究领域" else heading or label or page.title
        context["numbered"] = role == "论文精读" and not any(
            re.match(r"^(第|[0-9一二三四五六七八九十]+[、.． ）)])", title)
            for level, title, _ in context["sections"] if level == 2)

    return context
