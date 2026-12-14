"""Exercise Git installs in a disposable home without publishing the checkout."""
from __future__ import annotations

import json
import os
import shutil
import subprocess
import tempfile
from pathlib import Path

from .common import ROOT, EvalError

CLI = 'skills@1.10.1'
AGENTS = ('codex', 'claude-code', 'kimi-code-cli', 'cursor', 'opencode')


def check_install(source: Path, installed: Path) -> None:
    """Check contents even when discovery, VERSION and the CLI exit code look good."""
    def files(root: Path) -> set[str]:
        return {p.relative_to(root).as_posix() for p in root.rglob('*')
                if '.git' not in p.relative_to(root).parts and p.is_file()}

    expected, actual = files(source), files(installed)
    if actual != expected:
        missing, extra = sorted(expected - actual), sorted(actual - expected)
        raise EvalError(f'{installed}: missing {missing}, unexpected {extra}')
    for path in sorted(expected):
        if (installed / path).read_bytes() != (source / path).read_bytes():
            raise EvalError(f'changed installed file: {installed / path}')


def exercise(tmp: Path) -> None:
    home, source, project = tmp / 'home', tmp / 'source', tmp / 'project'
    for directory in (home, source, project):
        directory.mkdir()
    # Drop inherited Git hook settings (including the caller's index/worktree).
    env = {key: val for key, val in os.environ.items() if not key.startswith('GIT_')}
    env.update(HOME=str(home), CODEX_HOME=str(home / '.codex'),
               XDG_STATE_HOME=str(home / '.local/state'), XDG_CACHE_HOME=str(home / '.cache'),
               XDG_CONFIG_HOME=str(home / '.config'), CLAUDE_CONFIG_DIR=str(home / '.claude'),
               DO_NOT_TRACK='1', GIT_TERMINAL_PROMPT='0')

    def git(*args: str) -> str:
        return subprocess.check_output(
            ['git', '-c', 'user.name=CI', '-c', 'user.email=ci@example.invalid', *args],
            cwd=source, env=env, text=True,
        ).strip()

    def skills(*args: str, cwd: Path = project) -> None:
        result = subprocess.run(['npx', '--yes', CLI, *args, '-y'], cwd=cwd,
                                env=env, stdout=subprocess.PIPE, stderr=subprocess.STDOUT,
                                text=True, timeout=120)
        if result.returncode:
            raise EvalError(result.stdout)

    # A directory install bypasses the CLI's remote root-skill path. Use a real
    # clone, first from an incomplete source, then from the candidate tree.
    git('init', '-q')
    shutil.copyfile(ROOT / 'SKILL.md', source / 'SKILL.md')
    git('add', 'SKILL.md')
    git('commit', '-qm', 'Partial installation')
    add = ('add', source.as_uri(), *(arg for agent in AGENTS for arg in ('-a', agent)))
    skills(*add)
    installed = Path('skills/qu-ai-wei')
    check_install(source, project / '.agents' / installed)

    tracked = subprocess.check_output(['git', 'ls-files', '-z'], cwd=ROOT, env=env).split(b'\0')
    for name in filter(None, tracked):
        path = Path(os.fsdecode(name))
        if (ROOT / path).is_symlink():
            raise EvalError(f'expected a regular package file: {path}')
        (source / path).parent.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(ROOT / path, source / path)
    git('add', '-f', '.')
    git('commit', '-qm', 'Candidate')
    commit = git('rev-parse', 'HEAD')

    fresh = tmp / 'fresh'
    fresh.mkdir()
    skills('add', source.as_uri(), cwd=fresh)
    skills('update', 'qu-ai-wei', '-p')
    for root in (fresh, project):
        check_install(source, root / '.agents' / installed)
        lock = root / 'skills-lock.json'
        entries = json.loads(lock.read_text(encoding='utf-8'))['skills']
        if set(entries) != {'qu-ai-wei'} or entries['qu-ai-wei'].get('commit') != commit:
            raise EvalError(f'{lock}: expected only qu-ai-wei at {commit}')
    check_install(source, project / '.claude' / installed)

    skills(*add, '-g')
    for client in ('.agents', '.claude'):
        check_install(source, home / client / installed)
    print(f'{CLI}: fresh project install, upgrade and global install verified')


if __name__ == '__main__':
    try:
        with tempfile.TemporaryDirectory() as directory:
            exercise(Path(directory).resolve())
    except (OSError, ValueError, subprocess.SubprocessError) as exc:
        raise SystemExit(str(exc))
