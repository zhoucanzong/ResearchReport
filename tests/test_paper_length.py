import tempfile
import unittest
from pathlib import Path

from scripts.check_paper_length import body_length, readings


class ReadingLengthTest(unittest.TestCase):
    def test_body_and_caption_without_front_matter_and_logs(self):
        sample = """---
title: Test
---
# 论文
**固定原文**：论文题录。
> 原文摘录
## 原理
[机制](https://example.org) KV 2.5
![示意图](diagram.svg)
<!-- hidden -->
```mermaid
A --> B
```
$$
y=x
$$
## 原文定位
实验记录
### 细节
细节文字
## 边界
假设
"""
        self.assertEqual(body_length(sample), 6)

    def test_excludes_work_notes_and_keeps_subsequent_section(self):
        self.assertEqual(body_length("""## 概括
示例
### 本轮核验记录
`.paper-cache/path/test`
### 比较
偏好对齐
"""), 6)

    def test_roles_match_the_reader_catalog(self):
        with tempfile.TemporaryDirectory() as folder:
            root = Path(folder)
            paper = "Infra/Topic/papers/method.md"
            for rel in [paper, "Infra/Topic/papers/vllm-implementation.md",
                        ".paper-cache/Topic/papers/raw.md", "Infra/Topic/report.md",
                        "Infra/Topic/legacy/papers/method.md", "site/Topic/papers/raw.md"]:
                path = root / rel
                path.parent.mkdir(parents=True, exist_ok=True)
                path.touch()
            self.assertEqual(list(readings(root)), [paper])
