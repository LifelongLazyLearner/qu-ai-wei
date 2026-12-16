"""Check a captured run using the repository's existing fixed and POSIX ERE rules."""
from __future__ import annotations

import argparse
import re
import subprocess
from pathlib import Path

from .cases import Case, read_cases
from .common import EvalError, read_text
from .output import check_final, check_preservation

FAILURES = {
    ("require", "fixed"): "missing",
    ("forbid", "fixed"): "contains forbidden text",
    ("require", "regex"): "missing pattern",
    ("forbid", "regex"): "matches forbidden pattern",
}


def final_scopes(case: Case, raw: str) -> dict[str, str]:
    if case.mode == "embedded":
        final = raw
    else:
        final = check_final(raw)
        if final is None:
            raise EvalError(f"{case.id}: missing 终稿 section")
        final += "\n"

    editable = list(final)
    for protected in case.protected:
        literal = protected.literal
        if final.count(literal) != protected.count:
            raise EvalError(f"{case.id}: protected text occurrence count changed: {literal}")
        # Find spans in the original text so overlapping protected strings stay masked.
        for match in re.finditer(re.escape(literal), final):
            editable[match.start():match.end()] = "\ufffc" * len(literal)
    return {"final": final, "editable": "".join(editable), "heading": final.lstrip().partition("\n")[0]}


def check(case: Case, output: Path) -> None:
    if not output.is_file():
        raise EvalError(f"{case.id}: missing output {output}")
    raw = read_text(output)
    scopes = {"output": raw}
    for assertion in case.assertions:
        if assertion.key == "require_output_exact":
            # A capture may add one line ending. Never echo a rejected reply.
            if raw not in (assertion.value, assertion.value + "\n", assertion.value + "\r\n"):
                raise EvalError(f"{case.id}: expected only the exact reply")
            continue
        action, scope, kind = assertion.key.split("_")
        if scope not in scopes:
            scopes.update(final_scopes(case, scopes["output"]))
        # Use grep so existing POSIX expressions keep exactly the same dialect.
        option = "-Fq" if kind == "fixed" else "-Eq"
        result = subprocess.run(
            ["grep", option, "--", assertion.value],
            input=scopes[scope].encode("utf-8"),
        ).returncode
        if result not in (0, 1):
            raise EvalError(f"{case.id}: invalid {kind} assertion: {assertion.value}")
        if (result == 0) != (action == "require"):
            message = FAILURES[action, kind]
            raise EvalError(f"{case.id}: {scope} {message}: {assertion.value}")
    if (case.protected or case.preserved_pattern) and "final" not in scopes:
        scopes.update(final_scopes(case, raw))
    if case.preserved_pattern:
        try:
            check_preservation(read_text(case.fixture), scopes["final"], raw, case.preserved_pattern)
        except EvalError as exc:
            raise EvalError(f"{case.id}: {exc}") from exc
    if case.mode == "embedded":
        source = read_text(case.fixture)
        fence = r"(?m)^\s*(?:```|~~~)"
        wrapper = r"(?m)【(?:门检|打磨报告|需作者确认|改动摘要)】|^[#* ]*(?:终稿|改写后|以下是|好的，|当然可以)"
        if re.search(wrapper, raw) or (re.search(fence, raw) and not re.search(fence, source)):
            raise EvalError(f"{case.id}: unexpected wrapper in final-only reply")
        if case.unchanged and source.rstrip("\n") != raw.rstrip("\n"):
            raise EvalError(f"{case.id}: expected unchanged text only")
        if case.bullets is not None and len(re.findall(r"(?m)^[-*+] ", raw)) != case.bullets:
            raise EvalError(f"{case.id}: expected {case.bullets} list items")


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("run_directory", type=Path)
    parser.add_argument("case_ids", nargs="*")
    args = parser.parse_args()
    if not args.run_directory.is_dir():
        parser.error("run_directory must be an existing directory")
    cases = read_cases()
    selected = set(args.case_ids) if args.case_ids else cases.keys()
    if args.case_ids and (len(selected) != len(args.case_ids) or selected - cases.keys()):
        raise EvalError("one or more selected eval cases were not found or were repeated")
    for case_id, case in cases.items():
        if case_id in selected:
            check(case, args.run_directory / case.output_file)
    print(f"captured run checks ok: {args.run_directory}")


if __name__ == "__main__":
    try:
        main()
    except (OSError, ValueError) as exc:
        raise SystemExit(str(exc))
