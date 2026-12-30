"""Offline regression cases for paper headers. No network access or paper cache."""
import unittest

from scripts.reading_citations import citation


class PaperHeaderTest(unittest.TestCase):
    def read(self, body, metadata=None, records=None):
        return citation(body, metadata or {}, "papers/example.md", records or {})

    def test_structured_metadata_and_version_date(self):
        info, _ = self.read("<p>正文</p>", dict(
            arxiv="2402.12374", version="v3 (2025-07-05)", authors=["Chen et al."],
            title="Sequoia", date="2026-10-29"))
        self.assertEqual(info["original"], "Sequoia")
        self.assertEqual(info["author"], "Chen et al.")
        self.assertEqual(info["date"], "2025-07-05")
        self.assertNotIn("first_date", info)
        self.assertEqual(info["links"][0][0], "https://arxiv.org/abs/2402.12374v3")

    def test_source_label_pins_the_link_and_manifest_requires_matching_edition(self):
        body = '<p>原文：<a href="https://arxiv.org/html/2606.02091">arXiv 2606.02091v2</a></p>'
        key = ("papers/example.md", "2606.02091")
        row = dict(edition="v2", first_author="Zhang, Jiebin", original="DFlare")
        info, _ = self.read(body, records={key: row})
        self.assertEqual(info["links"][0][1], "arXiv 2606.02091v2")
        self.assertEqual(info["author"], "第一作者 Zhang, Jiebin")
        self.assertEqual(info["original"], "DFlare")
        old, _ = self.read(body, records={key: dict(row, edition="v1")})
        self.assertFalse(old["author"])

    def test_mixed_intro_remains_in_place(self):
        body = ('<p>报告 <a href="https://arxiv.org/html/2603.10910v2">'
                'GLM-OCR Technical Report（v2）</a> 把页面解析分为两个阶段。</p>')
        info, rest = self.read(body)
        self.assertEqual(rest, body)
        self.assertEqual(info["original"], "GLM-OCR Technical Report")
        self.assertNotIn("reference", info)

    def test_acl_reference_and_anchors(self):
        first = ('Yu et al., <em>Agentic Memory</em>, ACL 2026. '
                 '<a href="https://aclanthology.org/2026.acl-long.981/">论文页</a>')
        second = '<h2 id="method">方法</h2>'
        info, rest = self.read("<blockquote><p>" + first + "</p></blockquote>" + second)
        self.assertEqual(info["links"][0][1], "ACL Anthology")
        self.assertEqual(info["reference"], first)
        self.assertEqual(info["author"], "Yu et al.")
        self.assertEqual(rest, second)

    def test_comparison_does_not_supply_a_source(self):
        for url in ("https://arxiv.org/html/2606.02091v2", "https://aclanthology.org/example/"):
            body = f'<p>对照：<a href="{url}">Other Work</a></p>'
            self.assertEqual(self.read(body), ({}, body))
            self.assertEqual(self.read("<h2>讨论</h2>" + body)[0], {})

    def test_disagreeing_ids_and_editions_stay_in_context(self):
        for label in ("arXiv 2606.02091v1", "arXiv 2402.12374v3"):
            body = f'<p>原文：<a href="https://arxiv.org/html/2606.02091v2">{label}</a></p>'
            self.assertEqual(self.read(body), ({}, body))

    def test_structured_id_does_not_inherit_another_papers_date(self):
        body = ('<p>Li et al., <em>Other Work</em>, '
                '<a href="https://arxiv.org/html/2606.02091v2">arXiv 2606.02091v2</a>, revised 2026-06-02.</p>')
        info, rest = self.read(body, dict(arxiv="2402.12374v3", title="Sequoia"))
        self.assertEqual(info["original"], "Sequoia")
        self.assertFalse(info["author"])
        self.assertNotIn("date", info)
        self.assertEqual(rest, body)

    def test_no_inference_from_library_edit_date_or_filename(self):
        body = "<p>仅有正文</p>"
        self.assertEqual(citation(body, {"date": "2026-12-30"}, "papers/2402.12374.md", {}), ({}, body))

    def test_manifest_pdf_and_actual_html_are_distinct(self):
        body = ('<p><a href="https://arxiv.org/abs/2408.14837">论文主页</a> · '
                '<a href="https://arxiv.org/pdf/2408.14837v2">清单所列 v2</a>。'
                '阅读记录未单独固定 HTML 修订号。</p>')
        info, _ = self.read(body)
        self.assertTrue(info["unversioned"])
        self.assertEqual(info["links"][0][0], "https://arxiv.org/abs/2408.14837")

    def test_first_submission_and_revision(self):
        body = ('<p><a href="https://arxiv.org/html/2402.12374v3">原文</a>, '
                'submitted 2024-02-19, revised 2025-07-05</p>')
        info, _ = self.read(body)
        self.assertEqual(info["first_date"], "2024-02-19")
        self.assertEqual(info["date"], "2025-07-05")

    def test_joint_reading_keeps_both_sources_without_a_shared_author(self):
        body = ('<p>来源：<a href="https://arxiv.org/abs/2401.15077v3">EAGLE</a>、'
                '<a href="https://arxiv.org/abs/2406.16858v2">EAGLE-2</a></p>')
        info, rest = self.read(body)
        self.assertEqual(len(info["links"]), 2)
        self.assertNotIn("author", info)
        self.assertEqual(rest, body)
