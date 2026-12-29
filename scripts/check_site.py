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
        self.feed(path.read_text(encoding="utf-8"))
        self.close()

    def handle_starttag(self, tag, attrs):
        self.tags[tag] += 1
        attrs = dict(attrs)
        anchor = attrs.get("id")
        if anchor:
            if anchor in self.ids:
                self.duplicates.add(anchor)
            self.ids.add(anchor)
        if tag in {"a", "link", "script", "img", "source", "video"}:
            url = attrs.get("href" if tag in {"a", "link"} else "src")
            if url and not urlsplit(url).scheme and not url.startswith("//"):
                self.links.append(url)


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
        for url in page.links:
            links += 1
            address = urlsplit(urljoin(path.as_uri(), url))
            target = Path(unquote(address.path)).resolve()
            if target.is_dir():
                target /= "index.html"
            if not target.is_relative_to(site) or not target.is_file():
                problems.append(f"{label}: 无法定位 {url}")
            elif address.fragment and target in pages:
                if unquote(address.fragment) not in pages[target].ids:
                    problems.append(f"{label}: 找不到章节 {url}")
    catalog = json.loads((site / "assets/catalog.json").read_text(encoding="utf-8"))
    for route, (kind, _, _) in catalog.items():
        if site / unquote(route) / "index.html" not in pages:
            problems.append(f"搜索目录缺少页面 {route}")
        if kind in {"辅助来源", "历史归档", "工作材料"}:
            problems.append(f"搜索目录混入 {kind} {route}")
    for name in (".library.json", ".paper-cache", "overrides"):
        if (site / name).exists():
            problems.append(f"站点包含构建或缓存目录 {name}")
    print(f"已查 {len(pages)} 个页面与跳转，{links} 个站内引用，{len(catalog)} 个搜索入口。")
    if problems:
        raise SystemExit("\n".join(problems))


if __name__ == "__main__":
    check_site(Path(sys.argv[1] if len(sys.argv) > 1 else "site").resolve())
