"""Extract text according to the regression and A/B review contracts."""
from __future__ import annotations

import re

from .common import EvalError

SECTION_END = re.compile(r"^(?:【(?:打磨报告|需作者确认|改动摘要)】|#{1,6}\s*(?:打磨报告|需作者确认|改动摘要|自审)\s*)$")
CONFIRMATION_START = re.compile(r"^(?:【需作者确认】|#{1,6}\s*需作者确认\s*)$")
REPORT_START = re.compile(r"^(?:【(?:打磨报告|改动摘要)】|#{1,6}\s*(?:打磨报告|改动摘要|自审)\s*)$")
FINAL_START = re.compile(r"^(?:#{2,6}\s*)?终稿\s*$")


def review_text(output: str, mode: str) -> str:
    if mode == "embedded":
        return output.strip()

    lines = output.splitlines()
    start = next((index + 1 for index, line in enumerate(lines) if FINAL_START.match(line)), None)
    if start is None:
        return output.strip()

    selected: list[str] = []
    for line in lines[start:]:
        if SECTION_END.match(line):
            break
        selected.append(line)
    confirmation: list[str] = []
    confirmation_start = next((index for index, line in enumerate(lines) if CONFIRMATION_START.match(line)), None)
    if confirmation_start is not None:
        confirmation.append("【需作者确认】")
        for line in lines[confirmation_start + 1 :]:
            if REPORT_START.match(line):
                break
            confirmation.append(line)
    parts = ["\n".join(selected).strip()]
    if confirmation:
        parts.append("\n".join(confirmation).strip())
    text = "\n\n".join(part for part in parts if part)
    return text or output.strip()


CHECK_FINAL_START = re.compile(r"^(?:#{2,6}[^\S\n]*)?终稿[^\S\n]*$")
CHECK_FINAL_END = re.compile(r"^【(?:打磨报告|需作者确认|改动摘要)】")


def check_final(output: str) -> str | None:
    """Match the historical run checker, including its required final heading."""
    selected = []
    active = found = False
    for line in output.split("\n"):
        if CHECK_FINAL_START.match(line):
            active = found = True
        elif active and CHECK_FINAL_END.match(line):
            active = False
        elif active:
            selected.append(line)
    return "\n".join(selected).rstrip("\n") if found else None


def check_preservation(source: str, final: str, output: str, pattern: re.Pattern[str]) -> None:
    if not output.lstrip().startswith("【门检】"):
        raise EvalError("missing opening gate")
    if len(re.findall(r"(?m)^(?:#{2,6}[ \t]*)?终稿[ \t]*$", output)) != 1:
        raise EvalError("expected one final draft")
    reports = re.split(r"(?m)^【打磨报告】[ \t]*$", output)
    if len(reports) != 2:
        raise EvalError("expected a single polishing report")
    report = re.split(r"(?m)^【需作者确认】", reports[1])[0]
    rows = [line.strip() for line in report.splitlines() if line.strip()]
    labels = ("结构", "语言", "保留")
    if len(rows) != len(labels) or not all(
        re.match(rf"· {name}：\s*\S", row) for row, name in zip(rows, labels)
    ):
        raise EvalError("expected three report rows")
    match = re.fullmatch(r"· 保留：\s*「(.+?)」(?:\s*→\s*「(.+)」)?", rows[2])
    if not match:
        raise EvalError("expected one shared excerpt or a source → final pair")
    before, after = match.groups()
    if before == after:
        raise EvalError("quote an unchanged excerpt only once")
    for side, excerpt, text in (("source", before, source), ("final", after or before, final)):
        if excerpt not in text:
            raise EvalError(f"excerpt missing from {side}")
        if not pattern.search(excerpt):
            raise EvalError(f"missing key detail in {side} excerpt")
