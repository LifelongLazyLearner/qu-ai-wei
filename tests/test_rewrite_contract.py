"""Verify public examples and the final-only and preservation contracts offline."""
import re
import tempfile
import unittest
from pathlib import Path

from skill_checks.cases import read_cases
from skill_checks.common import ROOT, EvalError, read_text
from skill_checks.output import check_preservation
from skill_checks.regression import check


class RewriteContractTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.readme = read_text(ROOT / "README.md")
        cls.cases = read_cases()

    def test_redaction_example_precedes_the_first_prompt(self):
        for path in (ROOT / "README.md", *sorted((ROOT / "readmes").glob("README.*.md"))):
            with self.subTest(path=path):
                before, _, prompt = read_text(path).partition("```text")
                self.assertTrue(prompt)
                self.assertIn("[REDACTED]", before)

    def test_readme_comparisons_match_the_revealed_sources(self):
        source = read_text(ROOT / "tests/zhuque-smoke.md")
        samples = dict(re.findall(r"^### (\d\d[ABC]) [^\n]+\n([\s\S]*?)(?=^##|\Z)", source, re.M))
        section = self.readme.split("## 看效果\n")[1].split("## 拿自己的稿子试\n")[0]
        groups = section.split("**原稿**")[1:]
        self.assertEqual(len(groups), 3)
        for group, case in zip(groups, ("02", "03", "01")):
            choices, _, reveal = group.partition("<details>")
            answer, closing, _ = reveal.partition("</details>")
            self.assertTrue(closing, case)
            key = re.search(r"^([甲乙])用了 qu-ai-wei，([甲乙])用了短提示词。", answer, re.M)
            self.assertIsNotNone(key, case)
            self.assertEqual(set(key.groups()), {"甲", "乙"})
            versions = {"原": "A", key[1]: "C", key[2]: "B"}
            blocks = re.split(r"^\*\*([甲乙])\*\*$", choices, flags=re.M)
            self.assertEqual(blocks[1::2], ["甲", "乙"])
            for label, block in zip("原甲乙", blocks[::2]):
                lines = re.findall(r"^> (.+)", block, re.M)
                self.assertTrue(lines)
                for line in lines:
                    self.assertIn(line, samples[case + versions[label]])

    def test_embedded_causality_depends_on_explicit_preservation_request(self):
        keep, ask = self.cases["22"], self.cases["30"]
        self.assertEqual(keep.fixture, ask.fixture)
        self.assertEqual((keep.mode, ask.mode), ("embedded", "embedded"))
        self.assertIn("原有结论和观察限制均须保留", keep.request)
        self.assertNotIn("保留", ask.request)
        draft = read_text(keep.fixture)
        question = "培训与自动路由的贡献无法区分，认定培训是主因还有哪些依据？"
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "reply.md"
            for case, valid, invalid in (
                (keep, draft, [
                    question, draft + question,
                    draft.replace("直接带来了", "可能带来了"),
                    draft.replace("主要原因", "原因之一"),
                    draft.replace("无法区分", "已区分"),
                ]),
                (ask, question, [draft, draft + question, "请确认。", "培训是主因。"]),
            ):
                path.write_text(valid, encoding="utf-8")
                check(case, path)
                for reply in invalid:
                    with self.subTest(case=case.id, reply=reply), self.assertRaises(EvalError):
                        path.write_text(reply, encoding="utf-8")
                        check(case, path)

    def test_preservation_requires_a_single_exact_quote_or_pair_with_qualifiers(self):
        section = self.readme.split("## 核对原意\n")[1].split("## 只要终稿")[0]
        case = self.cases["09"]
        source = read_text(case.fixture).strip()
        self.assertIn(source, section)
        final = re.search(r"假设终稿写的是「(.+?)」", section)[1]
        line = re.search(r"^> · 保留：(.+)$", section, re.M)[1]
        shared = line.split("→")[0]

        def verify(draft, excerpt):
            report = f"【门检】\n终稿\n{draft}\n【打磨报告】\n· 结构：先说操作\n· 语言：拆句\n· 保留：{excerpt}"
            check_preservation(source, draft, report, case.preserved_pattern)

        verify(final, line)
        verify(source, shared)
        for draft, invalid in (
            (final, "原意不变"),
            (final, shared),
            (source, shared + "→" + shared),
            (final, line + "。核对无误"),
            (final, line.replace("一般", "通常")),
            (final.replace("一般", "一定"), line.replace("一般", "一定")),
            (final.replace("内恢复", "后恢复"), line.replace("三个工作日内恢复", "三个工作日后恢复")),
            (final, line + "\n· 补充：无"),
        ):
            with self.subTest(excerpt=invalid), self.assertRaises(EvalError):
                verify(draft, invalid)

    def test_embedded_cases(self):
        valid = {
            "26": "我给四只椅脚都贴了毡垫。它该晃还是晃。",
            "27": read_text(self.cases["27"].fixture),
            "28": "## 取件提醒\n\n- {{姓名}}，请于周五 17:00 前到一楼前台取件。\n- 代领时，请出示取件码。",
            "29": "请确认读书会的房间号是 302 还是 305？",
        }
        invalid = {
            "26": valid["26"].replace("它该晃还是晃。", "它还是晃。"),
            "27": valid["27"].replace("好笑", "可笑"),
            "28": valid["28"] + "\n- 另行通知。",
            "29": "先按 302 室安排，还是 305 室？",
        }
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "draft.md"
            for key, draft in valid.items():
                case = self.cases[key]
                path.write_text(draft, encoding="utf-8")
                check(case, path)
                for damaged in (invalid[key], "终稿\n" + draft, "```\n" + draft + "\n```"):
                    with self.subTest(case=key, output=damaged), self.assertRaises(EvalError):
                        path.write_text(damaged, encoding="utf-8")
                        check(case, path)
