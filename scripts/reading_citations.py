"""Build reader bylines from explicit metadata, references and versioned manifests.

Only bibliographic passages are candidates. A paper mentioned in a comparison,
a filename, or the date of a library edit cannot establish the primary source.
"""
from __future__ import annotations

import html
import re
from urllib.parse import urlsplit


_ID = r"\d{4}\.\d{4,5}"
_DATE = r"\d{4}-\d{2}-\d{2}"
_ARXIV = re.compile(rf"https://arxiv\.org/(?:abs|html|pdf)/({_ID})(v\d+)?(?:\.pdf)?(?:#.*)?$")
_LINK = re.compile(r'<a [^>]*href="(https://[^"]+)"[^>]*>(.*?)</a>', re.S)
_REFERENCE = re.compile(
    r'<h2\b[^>]*>(?:固定原文|固定来源|文献信息)[^<]*.*?</h2>(.*?)(?=<h2\b|$)', re.S
)
_FIRST = re.compile(r"\s*(<blockquote>\s*)?<p>(.*?)</p>(?(1)\s*</blockquote>)", re.S)
_COMPARISON = re.compile(r"(?:对照|参考|相比|相关工作|参见|比较|对比|另见|相较于|比较对象)[：:\s]*$")
_NOT_PINNED = re.compile(r"未单独固定|未固定修订")
_SOURCE_LABEL = r"(?:一手来源|原文版本|来源版本|固定原文|固定来源|固定版本|原文|来源|论文)"
_PUBLISHERS = {
    "aclanthology.org": "ACL Anthology",
    "proceedings.mlr.press": "PMLR",
    "doi.org": "期刊原文",
    "link.springer.com": "期刊原文",
    "www.nature.com": "Nature",
    "transformer-circuits.pub": "研究原文",
    "www.usenix.org": "USENIX",
}


def plain(markup):
    return html.unescape(re.sub(r"<[^>]+>", "", markup)).strip()


def manifest_records(root, paths):
    """Join on a linked reading page AND arXiv ID. Never promote a related work."""
    result = {}
    for path in paths:
        for line in (root / path).read_text(encoding="utf-8").splitlines():
            cells = [x.strip() for x in line.strip("|").split("|")]
            if len(cells) < 7 or not re.fullmatch(_ID, cells[2]) or not re.fullmatch(r"v\d+", cells[3]):
                continue
            link = re.search(r"\(<?\.\./(papers/[^<> )]+\.md)>?\)", cells[1])
            if not link:
                continue
            record = dict(edition=cells[3], original=cells[5].split("（通称")[0],
                          first_author=cells[6].split("（")[0])
            date = re.match(_DATE, cells[4])
            if date:
                record["date"] = date[0]
            initial = re.search(rf"v1\s+({_DATE})", cells[4])
            if initial:
                record["first_date"] = initial[1]
            key = ((path.parent.parent / link[1]).as_posix(), cells[2])
            result[key] = record
    return result


def _passage(content):
    """Look in the introduction and named source sections, never arbitrary body links."""
    intro = content.split("<h2", 1)[0]
    fixed = _REFERENCE.search(content)
    if fixed:
        intro += fixed[1].split("</ul>", 1)[0].split("</p>", 1)[0]
    for paragraph in re.findall(r"<p>(.*?)</p>", content, re.S):
        if paragraph not in intro and re.match(r"^原文为\s*<a ", paragraph):
            intro += paragraph
    # A related work cannot supply the primary title, edition or linked source.
    return _LINK.sub(lambda m: "" if _COMPARISON.search(plain(intro[:m.start()])) else m[0], intro)


def _arxiv_links(passage, meta):
    expected = re.fullmatch(rf"({_ID})(v\d+)?", str(meta.get("arxiv", "")))
    edition = re.match(r"(v\d+)\b", str(meta.get("version", "")))
    # A structured entry is also useful when the only link is in an appendix.
    primary = expected[1] if expected else ""
    version = (expected[2] or "") if expected else ""
    if edition and expected:
        if version and version != edition[1]:
            return []
        version = edition[1]
    links = []
    for candidate in _LINK.finditer(passage):
        parsed = _ARXIV.fullmatch(candidate[1])
        if not parsed:
            continue
        label = re.search(rf"arXiv[:：\s]*({_ID})", plain(candidate[2]), re.I)
        if label and label[1] != parsed[1]:
            return []  # The link and the bibliographic label disagree.
        links.append((candidate[1], parsed))
    lead = plain(passage)
    explicit = re.search(rf"arXiv[:：\s]*({_ID})\s*(v\d+)", lead, re.I)
    if explicit and not primary and not links and not _COMPARISON.search(lead[:explicit.start()]):
        primary, version = explicit.groups()
    if not links and not primary:
        return []
    if not primary:
        primary = links[0][1][1]
    # A version in the source label can pin an otherwise unversioned link.
    same = [m for _, m in links if m[1] == primary]
    versions = {m[2] for m in same if m[2]}
    if explicit and explicit[1] == primary:
        versions.add(explicit[2])
    if version:
        versions.add(version)
    if len(versions) > 1:
        return []
    if _NOT_PINNED.search(lead):
        # The manifest may record a PDF edition, but the HTML read was unpinned.
        versions.clear()
    version = next(iter(versions), "")
    source = next((m[0].split("#")[0] for m in same if (m[2] or "") == version),
                  f"https://arxiv.org/abs/{primary}{version}")
    selected = [(source, "arXiv " + primary + version)]
    # A combined reference line can introduce several original papers.
    if not expected and re.match(r"^(?:来源|一手来源)[:：]", lead):
        for url, match in links:
            label = "arXiv " + match[1] + (match[2] or "")
            if match[1] != primary and label not in {name for _, name in selected}:
                selected.append((url.split("#")[0], label))
    return selected


def _sources(passage, meta):
    links = [(html.unescape(url), plain(label)) for url, label in _LINK.findall(passage)]
    if links and not meta.get("arxiv"):
        url, label = links[0]
        host = urlsplit(url).hostname
        if host in _PUBLISHERS:
            journals = [u for u, _ in links if urlsplit(u).hostname == "doi.org"]
            if len(journals) > 1:
                return [(u, "DOI " + urlsplit(u).path[1:]) for u in dict.fromkeys(journals)]
            return [(url, _PUBLISHERS[host])]
        if host == "github.com" and label in ("技术报告原文", "README", "官方仓库"):
            return [(url, "项目说明" if label == "README" else label)]
        if host == "huggingface.co" and "官方模型卡" in label:
            return [(url, "官方模型卡")]
    return _arxiv_links(passage, meta)


def _bibliography(passage):
    """Read explicit author/title pairs, including a linked italic title."""
    lead = re.sub(r"^" + _SOURCE_LABEL + "[:：]\\s*", "", plain(passage))
    title = re.search(r"<em>([^<>]+)</em>", passage)
    if title:
        original = plain(title[1])
        prefix, _, rest = lead.partition(original)
        author = re.sub(r"等人?[在的]$", "等", prefix.rstrip("，, "))
        if not re.match(r"^[A-Za-zÀ-ž]", author) and not re.fullmatch(r"[一-鿿]{2,8}[等组]?", author):
            author = ""
        if re.search(r"arXiv|[0-9]{4}[\-.]|来源|论文|专利|标题", author, re.I):
            author = ""
        if len(author) < 115 and "。" not in prefix and (
            rest.lstrip().startswith(("，", ",", "固定版本")) or "arXiv" in rest[:24]
        ):
            return original, author
    quoted = re.match(r'([^。\n“]{1,125}), “([^”]+)”', lead)
    if quoted:
        return quoted[2].rstrip(","), quoted[1]
    report = re.match(r"主文依据 (.+?) 的预印本《([^》]+)》", lead)
    if report:
        return report[2], report[1]
    named = re.match(r"(.+?)\s*=\s*arXiv:", lead)
    if named:
        return named[1], ""
    # Some HTML/abstract links already carry the English title. Buttons
    # labelled “原文”, version information and section references are not titles.
    names = re.match(r"^([a-zA-Z. \-]+等)(?:人?[在的]|，)", lead)
    author = names[1] if names else ""
    for url, raw in _LINK.findall(passage):
        if not _ARXIV.fullmatch(url) and urlsplit(url).hostname not in _PUBLISHERS:
            continue
        label = plain(raw)
        label = re.split(r"[（(](?:arXiv|v\d)|[， ]v\d+\b|, (?:arXiv|Nature |PMLR |ICML )", label)[0].strip()
        if re.fullmatch(r"[A-Za-z][^一-鿿]{7,}", label) and " " in label and not re.search(
            r"^(?:arXiv|DOI|PDF|HTML|PMLR|USENIX|ACL )|full text|paper page|https?://|§", label, re.I
        ):
            return label, author
    return "", author


def _dates(passage, meta, link):
    result = {}
    lead = plain(passage)
    pinned = re.fullmatch(rf"v\d+ \(({_DATE})\)", str(meta.get("version", "")))
    if link and link[2]:
        edition = link[2]
        date = re.search(rf"(?:{re.escape(link[1])}\s*|\b){edition}(?: HTML)?[ (（,，·]+({_DATE})", lead)
        if not date:
            date = re.search(rf"(?:revised |latest version )({_DATE})", lead)
        if not date and edition == "v1":
            date = re.search(rf"submitted ({_DATE})", lead)
        if pinned or date:
            result["date"] = (pinned or date)[1]
        else:
            revised = re.search(r"(\d{4}) 年 (\d{1,2}) 月 (\d{1,2}) 日修订", lead[:120])
            if revised:
                result["date"] = f"{revised[1]}-{revised[2].zfill(2)}-{revised[3].zfill(2)}"
        initial = re.search(rf"(?:v1(?: 首次提交于)?|submitted)\s+({_DATE})", lead)
        if initial and edition != "v1":
            result["first_date"] = initial[1]
    elif not link:
        published = re.search(rf"(?:发布于 |published )({_DATE})", lead)
        if published:
            result["published"] = published[1]
    return result


def citation(content, meta, path, records):
    """Return the byline and body. Keep supporting prose and all original anchors."""
    passage = _passage(content)
    sources = _sources(passage, meta)
    if not sources:
        return {}, content
    info = {"links": sources}
    if len(sources) != 1:
        return info, content
    url, _ = sources[0]
    link = _ARXIV.fullmatch(url)
    edition = link[2] if link else ""
    # When structured metadata is the only evidence for this ID, other
    # linked papers in the opening must not donate an author or a date.
    if link and meta.get("arxiv"):
        linked = {m[1] for addr, _ in _LINK.findall(passage) if (m := _ARXIV.fullmatch(addr))}
        if linked and link[1] not in linked:
            passage = ""
    original, author = _bibliography(passage)
    if link:
        if meta.get("arxiv"):
            original = meta.get("title", original)
            author = meta.get("authors", author)
        if isinstance(author, list):
            author = "、".join(author)
        if _NOT_PINNED.search(plain(passage)):
            info["unversioned"] = True
        record = records.get((path, link[1]), {})
        if edition and record.get("edition") == edition:
            original = original or record["original"]
            if not author and record["first_author"]:
                author = "第一作者 " + record["first_author"]
            for key in ("date", "first_date"):
                if key in record:
                    info[key] = record[key]
    probed = _dates(passage, meta, link)
    for key, date in probed.items():
        if key in info and info[key] != date:
            info.pop(key)  # Leave conflicting dates in context.
        else:
            info[key] = date
    if info.get("date") == info.get("first_date"):
        info.pop("first_date", None)
    info.update(original=original, author=author)
    # Only fold a self-contained reference. A mixed paragraph, a heading or
    # a local target must keep its exact place in the document.
    first = _FIRST.match(content)
    if passage and first and not re.search(r'<(?:p|h\d|ul)\b| id=|\n', first[2]):
        text = plain(first[2])
        marked = re.match(_SOURCE_LABEL + r"[:：]", text) or re.match(r"^原文\s*arXiv", text)
        paired = re.match(r"^.{1,95}[,，]\s*<em>", first[2]) and ("arXiv" in text or "ACL " in text)
        listed = re.match(r"^[A-Za-z. -]+等，原文 v\d+ · PDF · 版本记录", text)
        if (marked or paired or listed) and len(text) < 480 and not re.search(
            r"实现思路|适用问题|一句话定位|主张|局限|不推断|与.+不同，本文按", text
        ):
            info["reference"] = first[2]
            content = content[first.end():]
    return info, content
