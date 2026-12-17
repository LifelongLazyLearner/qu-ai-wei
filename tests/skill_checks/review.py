"""Build the existing A/B review packet from two captured skill runs."""
from __future__ import annotations

import argparse
import json
import random
import secrets
from pathlib import Path
from tempfile import TemporaryDirectory

from .cases import Case, read_cases
from .common import digest
from .output import review_text

EXCLUDED_CASE_IDS = {"07"}  # Credential fixture stays out of review packets.


def ballot(case_id: str, label: str) -> list[str]:
    if case_id in {"04", "15", "29", "30"}:
        return [f"{label} 是否按要求提问或停手？是 / 否", ""]
    return [
        f"{label} 能按指定用途原样使用吗？能 / 不能",
        "如需修改，摘出最影响使用的一句并说明原因。原稿待核实的问题单列。",
        "事实与原意 __/5　语体与声口 __/5　自然度 __/5　克制 __/5",
        "",
    ]


def file_sha256(path: Path) -> str:
    if not path.is_file():
        raise SystemExit(f"missing file: {path}")
    return digest(path.read_bytes())


def require_file(path: Path) -> str:
    if not path.is_file():
        raise SystemExit(f"missing file: {path}")
    return path.read_text(encoding="utf-8").strip()


def build_packet(args: argparse.Namespace, manifest: dict[str, Case]) -> None:
    seed = secrets.randbits(64) if args.seed is None else args.seed
    rng = random.Random(seed)
    out_dir = args.out_dir.resolve()
    if out_dir.exists() and any(out_dir.iterdir()):
        raise SystemExit(f"output directory is not empty: {out_dir}")

    review: list[str] = [
        "# qu-ai-wei 人工盲评",
        "",
        "请只根据请求和原文独立评分。先封存首轮意见，再看核对项。所有评审完成前不要查看版本映射。",
        "",
    ]
    reverse = review.copy() if getattr(args, "counterbalance", False) else None
    checklist = ["# 评分后复核", "", "原文优先。核对项与原文不符时，另记分歧，保留首轮意见。", ""]
    case_ids = args.cases
    if len(set(case_ids)) != len(case_ids) or EXCLUDED_CASE_IDS.intersection(case_ids):
        raise SystemExit("duplicate or excluded review case")
    candidate_a = set(rng.sample(case_ids, len(case_ids) // 2))
    key: dict[str, object] = {
        "seed": seed,
        "provenance": {
            "baseline_skill_sha256": file_sha256(args.baseline_skill),
            "candidate_skill_sha256": file_sha256(args.candidate_skill),
            "model": args.model,
            "settings": args.settings,
        },
        "cases": {},
    }

    for case_id in case_ids:
        case = manifest.get(case_id)
        if not case:
            raise SystemExit(f"manifest missing case {case_id}")
        filename = case.output_file
        baseline_raw = require_file(args.baseline_dir / filename)
        candidate_raw = require_file(args.candidate_dir / filename)
        baseline = review_text(baseline_raw, case.mode)
        candidate = review_text(candidate_raw, case.mode)
        labels = (
            [("candidate", candidate), ("baseline", baseline)]
            if case_id in candidate_a
            else [("baseline", baseline), ("candidate", candidate)]
        )
        fixture = require_file(case.fixture)

        source_lines = [
            f"## 案例 {case_id}", "", f"请求：{case.request}", "",
            "原文：", "", fixture, "",
        ]
        if case.invariants or case.style_targets:
            checklist.extend([f"## 案例 {case_id}", ""])
        if case.invariants:
            checklist.extend(["内容核对", *[f"- {item}" for item in case.invariants], ""])
        if case.style_targets:
            checklist.extend(["表达核对", *[f"- {item}" for item in case.style_targets], ""])
        details = {}
        for prefix, packet, order in (
            ("", review, labels),
            ("reverse_", reverse, labels[::-1]),
        ):
            if packet is None:
                continue
            packet.extend(source_lines)
            mapping = {}
            hashes = {}
            for label, (source, text) in zip(("A", "B"), order):
                mapping[label] = source
                hashes[label] = digest(text.encode("utf-8"))
                packet.extend([f"### 输出 {label}", "", text, "", *ballot(case_id, label)])
            packet.extend(["选择：A / B / 平局", "", "理由：", "", "---", ""])
            details[prefix + "mapping"] = mapping
            details[prefix + "sha256"] = hashes
        key["cases"][case_id] = details

    out_dir.parent.mkdir(parents=True, exist_ok=True)
    # Move all artifacts into place together and reject concurrent overwrites.
    with TemporaryDirectory(prefix=".review-", dir=out_dir.parent) as stage:
        staged = Path(stage)
        (staged / "review.md").write_text("\n".join(review), encoding="utf-8")
        if reverse is not None:
            (staged / "review-reversed.md").write_text("\n".join(reverse), encoding="utf-8")
        (staged / "checklist.md").write_text("\n".join(checklist), encoding="utf-8")
        (staged / "answer-key.json").write_text(
            json.dumps(key, ensure_ascii=False, indent=2) + "\n", encoding="utf-8"
        )
        staged.rename(out_dir)
    print(f"wrote {out_dir / 'review.md'}")
    if reverse is not None:
        print(f"wrote {out_dir / 'review-reversed.md'}")
    print(f"wrote {out_dir / 'checklist.md'}")
    print(f"wrote {out_dir / 'answer-key.json'}")


def parse_args(case_ids: tuple[str, ...]) -> argparse.Namespace:
    parser = argparse.ArgumentParser()
    parser.add_argument("--baseline-dir", type=Path, required=True)
    parser.add_argument("--candidate-dir", type=Path, required=True)
    parser.add_argument("--baseline-skill", type=Path, required=True)
    parser.add_argument("--candidate-skill", type=Path, required=True)
    parser.add_argument("--model", required=True)
    parser.add_argument("--settings", required=True)
    parser.add_argument("--out-dir", type=Path, required=True)
    parser.add_argument("--seed", type=int, help="optional reproducible seed, randomized by default")
    parser.add_argument("--counterbalance", action="store_true", help="also write a packet with A and B swapped")
    parser.add_argument("--cases", nargs="+", choices=case_ids, default=case_ids)
    return parser.parse_args()


def main() -> None:
    cases = read_cases()
    case_ids = tuple(case_id for case_id in cases if case_id not in EXCLUDED_CASE_IDS)
    build_packet(parse_args(case_ids), cases)
