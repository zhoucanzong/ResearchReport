#!/usr/bin/env python3
"""按站点分类比较论文精读的正文篇幅。只读，独立于站点构建。"""
import argparse
from collections import defaultdict
from pathlib import Path
import re

if __package__:
    from .library_index import child_role, iter_markdown
else:
    from library_index import child_role, iter_markdown

REFERENCE = "LLM/DiffusionLM/papers/2505.19223-llada-1.5-vrpo.md"

# 只省略来源清单、导航和过程记录所在的一节。保留其后的实质性章节。
SUPPLEMENT = re.compile(
    r"(?:\d+[.、]?\s*)?(?:可复查的关键证据|复核记录|核验记录|参考文献|本轮核验|"
    r"核验与|来源与版本|来源清单|原文定位|证据索引|原文与来源|参考资料|文献与来源|"
    r"阅读路径|原文入口|延伸阅读|相关精读|相关阅读|工具记录|使用记录)"
)
WORD = re.compile(r"[\u3400-\u9fff]|[a-zA-Z0-9]+(?:[.-][a-zA-Z0-9]+)*")


def body_length(markdown: str) -> int:
    """近似可读正文，每个汉字、英文词或数字组计一单位。"""
    text = re.sub(r"\A---\n.*?\n---[ \t]*\n", "", markdown, count=1, flags=re.S)
    text = re.sub(r"<!--.*?-->", "", text, flags=re.S)
    text = re.sub(r"^ *(`{3,}|~{3,})[^\n]*\n.*?^ *\1 *$", "", text, flags=re.M | re.S)
    text = re.sub(r"\$\$.*?\$\$|\\\[.*?\\\]", "", text, flags=re.S)
    text = re.sub(r"!\[[^\]\n]*\]\([^\n]*?\)|\]\([^\n)]*\)|https?://[^\s)]+", "", text)
    text = re.sub(r"<[^<>\n]+>|`?\.paper-cache/[^\s`，。]+`?", "", text)
    skip_level = 0
    length = 0
    for line in text.splitlines():
        line = line.strip()
        header = re.match(r"(#{1,6})\s+(.+)", line)
        if header:
            level = len(header[1])
            if not skip_level or level <= skip_level:
                skip_level = level if SUPPLEMENT.match(header[2]) else 0
            continue
        if (skip_level or line.startswith(">") or
                re.match(r"^(?:[-* ]+)?(?:固定原文|原文|论文链接|作者|版本|题录)\**[：:]", line)):
            continue
        length += len(WORD.findall(line))
    return length


def readings(root: Path):
    for rel in iter_markdown(str(root)):
        if child_role({"path": rel, "filename": Path(rel).name}) == "论文精读":
            yield rel


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("paths", nargs="*", type=Path, help="仓库内的精读文件或目录，默认全库")
    parser.add_argument("--list", action="store_true", help="按篇幅从短到长列出未达参照的精读")
    parser.add_argument("--check", action="store_true", help="所选范围仍有短篇时退出码为 1")
    args = parser.parse_args()
    root = Path(__file__).resolve().parents[1]
    threshold = body_length((root / REFERENCE).read_text(encoding="utf-8"))
    if not threshold:
        parser.error("无法读取参照正文")
    files = list(readings(root))
    if args.paths:
        selected = set()
        for path in args.paths:
            matches = {p for p in files if path == Path(p) or path in Path(p).parents}
            if not matches:
                parser.error(f"未匹配到论文精读 {path}")
            selected.update(matches)
        files = sorted(selected)

    counts = defaultdict(list)
    short = []
    for rel in files:
        n = body_length((root / rel).read_text(encoding="utf-8"))
        counts[rel.split("/")[0]].append(n)
        if n < threshold:
            short.append((n, rel))

    print(f"LLaDA 1.5 正文参照 {threshold}　精读 {len(files)} 篇　较短 {len(short)} 篇")
    for area, sizes in counts.items():
        print(f"{area}\t{sum(n < threshold for n in sizes)}/{len(sizes)}")
    if args.list or args.check:
        for n, rel in sorted(short):
            print(f"{n}\t{rel}")
    return int(args.check and bool(short))


if __name__ == "__main__":
    raise SystemExit(main())
