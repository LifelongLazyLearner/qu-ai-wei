"""Load the shared evaluation inventory for the run checker and A/B review."""
from __future__ import annotations

import re
from dataclasses import dataclass
from pathlib import Path

from .common import ROOT, EvalError, read_text
from .manifests import read_sections

EXTRA_KEYS = {"require_preserved_regex", "require_unchanged", "require_bullets"}
MANIFEST = ROOT / "tests/eval-manifest.txt"
# Preserve the historical order in which the run checker reports failures.
CHECK_KEYS = ("require_output_exact",) + tuple(
    f"{action}_{scope}_{kind}"
    for scope in ("output", "final", "editable", "heading")
    for kind in ("fixed", "regex")
    for action in ("require", "forbid")
)
META_KEYS = {"fixture", "file", "mode", "request", "note", "protected", "protected_block", "invariant", "style_target"}


@dataclass(frozen=True)
class Assertion:
    key: str
    value: str


@dataclass(frozen=True)
class ProtectedText:
    literal: str
    count: int


@dataclass(frozen=True)
class Case:
    id: str
    fixture: Path
    output_file: str
    mode: str
    request: str
    assertions: tuple[Assertion, ...]
    protected: tuple[ProtectedText, ...] = ()
    invariants: tuple[str, ...] = ()
    style_targets: tuple[str, ...] = ()
    preserved_pattern: re.Pattern[str] | None = None
    unchanged: bool = False
    bullets: int | None = None


def read_cases(path: Path = MANIFEST) -> dict[str, Case]:
    cases = {}
    for case_id, section in read_sections(path, META_KEYS | EXTRA_KEYS | set(CHECK_KEYS)).items():
        fixture = ROOT / section.single("fixture")
        if not fixture.is_file():
            raise EvalError(f"{case_id}: missing eval fixture: {fixture}")
        protected = []
        # Keep ordinary protected strings literal, including code with backslashes.
        blocks = tuple(value.replace(r"\n", "\n") for value in section.many("protected_block"))
        literals = section.many("protected") + blocks
        if literals:
            source = read_text(fixture)
            for literal in literals:
                count = source.count(literal)
                if not count:
                    raise EvalError(f"{case_id}: protected text absent from fixture: {literal}")
                protected.append(ProtectedText(literal, count))
        pattern = None
        if section.many("require_preserved_regex"):
            try:
                pattern = re.compile(section.single("require_preserved_regex"))
            except re.error as exc:
                raise EvalError(f"{case_id}: invalid preservation pattern: {exc}") from exc
        unchanged = bool(section.many("require_unchanged"))
        if unchanged and section.single("require_unchanged") != "yes":
            raise EvalError(f"{case_id}: expected require_unchanged=yes")
        bullets = section.single("require_bullets") if section.many("require_bullets") else None
        if bullets is not None and not bullets.isdecimal():
            raise EvalError(f"{case_id}: invalid bullet count")
        mode = section.single("mode")
        if mode not in {"normal", "embedded"}:
            raise EvalError(f"{case_id}: invalid mode: {mode}")
        if mode == "normal" and (unchanged or bullets is not None):
            raise EvalError(f"{case_id}: unchanged and bullet checks require embedded mode")
        if mode == "embedded" and pattern:
            raise EvalError(f"{case_id}: preservation report requires normal mode")
        cases[case_id] = Case(
            preserved_pattern=pattern,
            unchanged=unchanged,
            bullets=int(bullets) if bullets is not None else None,
            id=case_id,
            fixture=fixture,
            output_file=section.single("file"),
            mode=mode,
            request=section.single("request"),
            assertions=tuple(
                Assertion(key, value)
                for key in CHECK_KEYS
                for value in section.many(key)
            ),
            protected=tuple(protected),
            invariants=section.many("invariant"),
            style_targets=section.many("style_target"),
        )
    return cases
