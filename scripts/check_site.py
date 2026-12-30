"""Check the rendered library, including template links outside MkDocs' Markdown checks."""

from collections import Counter
from html.parser import HTMLParser
import json
from pathlib import Path
import sys
from urllib.parse import unquote, urljoin, urlsplit


class Page(HTMLParser):
    def __init__(self, path):
        super().__init__()
        self.ids = set()
        self.links = []
        self.duplicates = set()
        self.tags = Counter()
        self.noindex = False
        self.byline = False
        self.adjacent = {}
        self.targets = set()
        self.feed(path.read_text(encoding="utf-8"))
        self.close()

    def handle_starttag(self, tag, attrs):
        self.tags[tag] += 1
        attrs = dict(attrs)
        if tag == "meta" and attrs.get("name") == "robots":
            self.noindex |= "noindex" in attrs.get("content", "").lower()
        if tag == "div" and "byline" in attrs.get("class", "").split():
            self.byline = True
        if tag == "a" and attrs.get("rel") in {"next", "prev"}:
            self.adjacent[attrs["rel"]] = attrs["href"]
        anchor = attrs.get("id")
        if anchor:
            if anchor in self.ids:
                self.duplicates.add(anchor)
            self.ids.add(anchor)
        if tag in {"a", "link", "script", "img", "source", "video"}:
            url = attrs.get("href" if tag in {"a", "link"} else "src")
            if url and not urlsplit(url).scheme and not url.startswith("//"):
                self.links.append(url)


def check_directories(site, pages, catalog, problems):
    """Both lists must remain complete and accessible without JavaScript."""
    topics = site / "index/by-topic/index.html"
    papers = site / "index/papers/index.html"
    for path in (site / "index.html", topics, papers):
        if path not in pages or pages[path].noindex:
            problems.append(f"{path.relative_to(site)} 缺失或禁止公开索引")
    if topics not in pages or papers not in pages:
        return

    reading = {site / unquote(route) / "index.html": kind for route, (kind, *_) in catalog.items()}
    for path, kind in reading.items():
        listing = papers if kind == "论文精读" else topics
        if kind in {"论文精读", "主报告", "跨论文综合", "源码分析", "专题分册"}:
            if path not in pages[listing].targets:
                problems.append(f"{listing.relative_to(site)} 未收录 {path.relative_to(site)}")
        if kind != "论文精读" or path not in pages:
            continue
        for which, ref in pages[path].adjacent.items():
            dest = (path.parent / unquote(ref) / "index.html").resolve()
            reverse = "prev" if which == "next" else "next"
            if (reading.get(dest) != kind or path.parents[2] != dest.parents[2] or
                    dest not in pages or reverse not in pages[dest].adjacent or
                    (dest.parent / unquote(pages[dest].adjacent[reverse]) / "index.html").resolve() != path):
                problems.append(f"{path.relative_to(site)} 相邻精读未配对 {ref}")
    count = sum(page.byline for path, page in pages.items() if reading.get(path) == "论文精读")
    kinds = Counter(reading.values())
    print(f"目录覆盖 {kinds['主报告']} 份主报告，{kinds['论文精读']} 份精读，其中 {count} 份展示来源栏。")


def check_site(site):
    pages = {path: Page(path) for path in site.rglob("index.html")}
    problems = []
    links = 0
    for path, page in pages.items():
        label = path.relative_to(site)
        if page.duplicates:
            problems.append(f"{label}: 重复锚点 {sorted(page.duplicates)}")
        if "main" in page.ids and page.tags["h1"] != 1:
            problems.append(f"{label}: 应有一个一级标题")
        if {"legacy", "sources"} & set(label.parts) and "main" in page.ids and not page.noindex:
            problems.append(f"{label} 未保留来源或归档的 noindex 策略")
        for url in page.links:
            links += 1
            address = urlsplit(urljoin(path.as_uri(), url))
            target = Path(unquote(address.path)).resolve()
            if target.is_dir():
                target /= "index.html"
            page.targets.add(target)
            if not target.is_relative_to(site) or not target.is_file():
                problems.append(f"{label}: 无法定位 {url}")
            elif address.fragment and target in pages:
                if unquote(address.fragment) not in pages[target].ids:
                    problems.append(f"{label}: 找不到章节 {url}")
    catalog = json.loads((site / "assets/catalog.json").read_text(encoding="utf-8"))
    for route, (kind, *_) in catalog.items():
        if site / unquote(route) / "index.html" not in pages:
            problems.append(f"搜索目录缺少页面 {route}")
        if kind in {"辅助来源", "历史归档", "工作材料"}:
            problems.append(f"搜索目录混入 {kind} {route}")
    check_directories(site, pages, catalog, problems)
    search = json.loads((site / "search/search_index.json").read_text(encoding="utf-8"))
    for route in {item["location"].split("#")[0] for item in search["docs"]}:
        if route in ("index/by-topic/", "index/papers/") or "/legacy/" in route or "/sources/" in route:
            problems.append(f"全文索引混入目录、来源或历史稿 {route}")
    for name in (".library.json", ".paper-cache", "overrides"):
        if (site / name).exists():
            problems.append(f"站点包含构建或缓存目录 {name}")
    print(f"已查 {len(pages)} 个页面与跳转，{links} 个站内引用，{len(catalog)} 个搜索入口。")
    if problems:
        raise SystemExit("\n".join(problems))


if __name__ == "__main__":
    check_site(Path(sys.argv[1] if len(sys.argv) > 1 else "site").resolve())
