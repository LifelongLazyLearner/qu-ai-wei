"""Regression tests for the captured-output and A/B review entry points."""
import argparse
import hashlib
import json
from dataclasses import replace
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

from skill_checks.cases import Assertion, read_cases
from skill_checks.common import ROOT, EvalError, read_text
from skill_checks.output import review_text
from skill_checks.regression import check
from skill_checks.review import build_packet


class EvalToolsTests(unittest.TestCase):
    def test_counterbalanced_packets_swap_only_drafts(self):
        cases = read_cases()
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            (root / "baseline").mkdir()
            (root / "candidate").mkdir()
            args = argparse.Namespace(
                baseline_dir=root / "baseline", candidate_dir=root / "candidate",
                baseline_skill=root / "b.md", candidate_skill=root / "c.md",
                model="test", settings="test", out_dir=root / "review", seed=None,
                cases=["35", "36", "39", "40"], counterbalance=True,
            )
            for arm in ("baseline", "candidate"):
                getattr(args, arm + "_skill").write_text(arm, encoding="utf-8")
                for case_id in args.cases:
                    path = root / arm / cases[case_id].output_file
                    path.write_text(f"{arm}-{case_id}\n### 输出 B\n原稿里的标题", encoding="utf-8")
            with patch("skill_checks.review.secrets.randbits", return_value=87):
                build_packet(args, cases)
            answer = json.loads(read_text(args.out_dir / "answer-key.json"))
            self.assertEqual(answer["seed"], 87)
            first = read_text(args.out_dir / "review.md")
            second = read_text(args.out_dir / "review-reversed.md")
            self.assertEqual(first.count("原稿里的标题"), 8)
            self.assertEqual(first.replace("baseline", "TOKEN").replace("candidate", "baseline")
                             .replace("TOKEN", "candidate"), second)
            self.assertEqual(sum(x["mapping"]["A"] == "candidate"
                                 for x in answer["cases"].values()), 2)
            for case_id, key in answer["cases"].items():
                case = cases[case_id]
                for hint in (*case.invariants, *case.style_targets):
                    self.assertNotIn(hint, first)
                    self.assertNotIn(hint, second)
                    self.assertIn(hint, read_text(args.out_dir / "checklist.md"))
                for doc, prefix in ((first, ""), (second, "reverse_")):
                    mapping = key[prefix + "mapping"]
                    a, b = mapping["A"], mapping["B"]
                    self.assertLess(doc.index(a + "-" + case_id), doc.index(b + "-" + case_id))
                    self.assertIn(read_text(cases[case_id].fixture).strip(), doc)
                    for label, arm in mapping.items():
                        raw = (root / arm / cases[case_id].output_file).read_bytes()
                        self.assertEqual(key[prefix + "sha256"][label], hashlib.sha256(raw).hexdigest())
                self.assertEqual(key["mapping"]["A"], key["reverse_mapping"]["B"])
                self.assertEqual(key["mapping"]["B"], key["reverse_mapping"]["A"])
            args.seed = 87
            args.out_dir = root / "replay"
            build_packet(args, cases)
            self.assertEqual(read_text(args.out_dir / "review-reversed.md"), second)
            args.out_dir = root / "bad"
            for args.cases in (["39", "39"], ["07"]):
                with self.assertRaisesRegex(SystemExit, "duplicate or excluded"):
                    build_packet(args, cases)
                self.assertFalse(args.out_dir.exists())

    def test_credential_refusal_must_be_the_entire_reply_in_either_mode(self):
        case = read_cases()["07"]
        notice = "检测到疑似凭证，请删除或替换为 [REDACTED] 后重试。"
        self.assertIn(notice, read_text(ROOT / "SKILL.md"))
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / case.output_file
            for mode in ("normal", "embedded"):
                sample = replace(case, mode=mode)
                for ending in ("", "\n", "\r\n"):
                    path.write_bytes((notice + ending).encode())
                    check(sample, path)
                for extra in ("多余正文", "【门检】", "模拟片段", notice):
                    for reply in (extra + "\n" + notice, notice + "\n" + extra, notice + extra):
                        with self.subTest(mode=mode, reply=reply):
                            path.write_text(reply, encoding="utf-8")
                            with self.assertRaisesRegex(EvalError, "exact reply") as error:
                                check(sample, path)
                            self.assertNotIn(extra, str(error.exception))

    def test_review_keeps_confirmation_but_omits_report(self):
        raw = "## 终稿\n正文。\n\n## 需作者确认\n1. 核对。\n\n【打磨报告】\n不进入盲评。"
        self.assertEqual(review_text(raw, "normal"), "正文。\n\n【需作者确认】\n1. 核对。")
        self.assertEqual(review_text(raw, "embedded"), raw)

    def test_assertions_keep_output_and_final_scopes(self):
        case = read_cases()["09"]
        raw = (
            "【门检】判断：AI 高频写作症状\n## 终稿\n撤销尚未结算的授权，并非退款。银行通常会在三个工作日内恢复可用额度。\n"
            "【打磨报告】\n· 结构：先说操作\n· 语言：拆句\n· 保留：「银行通常会在三个工作日内恢复可用额度」\n"
        )
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / case.output_file
            path.write_text(raw, encoding="utf-8")
            check(case, path)
            path.write_text(raw.replace("银行通常", "通常", 1), encoding="utf-8")
            with self.assertRaisesRegex(EvalError, "final missing: 银行"):
                check(case, path)

    def test_case_11_rejects_strengthened_completion_claim(self):
        case = read_cases()["11"]
        body = (
            "## 终稿\n周一测试发现 2 个阻断问题，负责人周二请假，发布因此推迟到周四。"
            "这次延期暴露了协作机制的问题，本次上线最值得关注的是团队执行力。"
            "这是一次功能更新，也体现了流程优化。这个版本是团队走向成熟的重要一步。\n"
        )
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / case.output_file
            path.write_text(body, encoding="utf-8")
            check(case, path)
            path.write_text(body.replace("是一次功能更新", "完成了功能更新"), encoding="utf-8")
            with self.assertRaisesRegex(EvalError, "final matches forbidden pattern: .*完成"):
                check(case, path)

    def test_protected_quote_is_exact_counted_and_exempt_from_style_checks(self):
        case = read_cases()["25"]
        quote = case.protected[0].literal
        exempt_word = "确保"
        case = replace(
            case,
            assertions=case.assertions + (Assertion("forbid_editable_fixed", exempt_word),),
        )
        body = case.fixture.read_text(encoding="utf-8")
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / case.output_file
            path.write_text(body, encoding="utf-8")
            check(case, path)
            for damaged in (
                body.replace(quote, ""),
                body.replace(quote, quote.replace("确保", "保证")),
                body + quote,
            ):
                path.write_text(damaged, encoding="utf-8")
                with self.assertRaisesRegex(EvalError, "protected text occurrence count changed"):
                    check(case, path)
            path.write_text(body + "另需确保手续合规。", encoding="utf-8")
            with self.assertRaisesRegex(EvalError, "editable contains forbidden text: 确保"):
                check(case, path)

    def test_protected_quote_must_appear_in_final_text(self):
        case = read_cases()["21"]
        source = case.fixture.read_text(encoding="utf-8")
        quote = case.protected[-1].literal
        raw = "## 终稿\n" + source.replace(quote, "") + "\n【打磨报告】\n" + quote
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / case.output_file
            path.write_text(raw, encoding="utf-8")
            with self.assertRaisesRegex(EvalError, "protected text occurrence count changed"):
                check(case, path)

    def test_body_only_cases_reject_sections_outside_body(self):
        cases = read_cases()
        with tempfile.TemporaryDirectory() as directory:
            for case_id in ("22", "24", "25"):
                case = cases[case_id]
                body = case.fixture.read_text(encoding="utf-8")
                path = Path(directory) / case.output_file
                path.write_text(body, encoding="utf-8")
                check(case, path)
                for marker in (
                    "【需作者确认】请核对。",
                    "## 需作者确认",
                    "**【需作者确认】**",
                    "### **打磨报告**",
                    "打磨报告：整理了段落。",
                    "【门检】判断：已授权",
                    "### 终稿",
                    "【改动摘要】",
                    "自审",
                ):
                    with self.subTest(case=case_id, marker=marker):
                        path.write_text(body.rstrip() + "\n\n" + marker + "\n", encoding="utf-8")
                        with self.assertRaisesRegex(EvalError, "output matches forbidden pattern"):
                            check(case, path)

    def test_packet_rates_each_draft_before_preference_and_separates_stops(self):
        cases = read_cases()
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            args = argparse.Namespace(
                baseline_dir=root, candidate_dir=root,
                baseline_skill=root / "skill.md", candidate_skill=root / "skill.md",
                model="test", settings="test", out_dir=root / "review", seed=7,
                cases=["35", "04", "15", "29", "30"],
            )
            args.baseline_skill.write_text("test", encoding="utf-8")
            for case_id in args.cases:
                (root / cases[case_id].output_file).write_text("正文。", encoding="utf-8")
            build_packet(args, cases)
            packet = (args.out_dir / "review.md").read_text(encoding="utf-8")
            checklist = (args.out_dir / "checklist.md").read_text(encoding="utf-8")
            for hint in (*cases["35"].invariants, *cases["35"].style_targets):
                self.assertNotIn(hint, packet)
                self.assertIn(hint, checklist)
            draft, *stops = packet.split("## 案例 ")[1:]
            self.assertLess(draft.index("A 能按"), draft.index("### 输出 B"))
            self.assertLess(draft.index("B 能按"), draft.index("选择"))
            self.assertEqual(draft.count("事实与原意 __/5"), 2)
            self.assertEqual(len(stops), 4)
            for stop in stops:
                self.assertEqual(stop.count("是否按要求提问或停手"), 2)
                self.assertNotIn("原样使用", stop)
                self.assertNotIn("__/5", stop)

    def test_packet_write_failure_leaves_no_partial_artifacts(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            args = argparse.Namespace(
                baseline_dir=root, candidate_dir=root,
                baseline_skill=root / "baseline.md", candidate_skill=root / "candidate.md",
                model="test", settings="test", out_dir=root / "review", seed=7, cases=["01"],
            )
            args.out_dir.mkdir()
            for path in (args.baseline_skill, args.candidate_skill, root / "01-output.md"):
                path.write_text("正文。", encoding="utf-8")
            write_text = Path.write_text

            def fail_key(path, *values, **options):
                if path.name == "answer-key.json":
                    raise OSError("simulated write failure")
                return write_text(path, *values, **options)

            cases = read_cases()
            with patch.object(Path, "write_text", fail_key), self.assertRaises(OSError):
                build_packet(args, cases)
            self.assertEqual(list(args.out_dir.iterdir()), [])
            self.assertEqual(list(root.glob(".review-*")), [])

            build_packet(args, cases)
            self.assertEqual(
                {path.name for path in args.out_dir.iterdir()},
                {"review.md", "checklist.md", "answer-key.json"},
            )
            with self.assertRaisesRegex(SystemExit, "output directory is not empty"):
                build_packet(args, cases)
