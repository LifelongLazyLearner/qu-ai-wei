"""Counterexamples for repository validators that previously skipped malformed input."""
import shutil
import tempfile
import unittest
from pathlib import Path

from skill_checks.common import ROOT, EvalError
from skill_checks.distribution import CLI, check_install
from skill_checks.package import REQUIRED_REFERENCES, check_references, check_triggers


class PackageChecks(unittest.TestCase):
    def test_readmes_use_the_cli_we_install(self):
        command = f'npx {CLI} add https://github.com/LifelongLazyLearner/qu-ai-wei'
        for path in (ROOT / 'README.md', *sorted((ROOT / 'readmes').glob('README.*.md'))):
            with self.subTest(path=path):
                self.assertIn(command, path.read_text(encoding='utf-8').splitlines())

    def test_install_needs_matching_contents_even_with_correct_version(self):
        with tempfile.TemporaryDirectory() as directory:
            source = Path(directory) / 'source'
            installed = Path(directory) / 'installed'
            for name in ('SKILL.md', 'VERSION', 'agents/openai.yaml', 'references/examples.md'):
                (source / name).parent.mkdir(parents=True, exist_ok=True)
                shutil.copyfile(ROOT / name, source / name)
            shutil.copytree(source, installed)
            (installed / '.git').mkdir()
            (installed / '.git/HEAD').touch()
            check_install(source, installed)
            extra = installed / 'obsolete.md'
            extra.touch()
            with self.assertRaisesRegex(EvalError, extra.name):
                check_install(source, installed)
            extra.unlink()
            for name in ('agents/openai.yaml', 'references/examples.md'):
                target = installed / name
                target.unlink()
                with self.assertRaisesRegex(EvalError, target.name):
                    check_install(source, installed)
                target.write_bytes(b'stale')
                with self.assertRaisesRegex(EvalError, target.name):
                    check_install(source, installed)
                shutil.copyfile(source / name, target)

    def test_invalid_trigger_expectation_does_not_get_skipped(self):
        with tempfile.TemporaryDirectory() as directory:
            manifest = Path(directory) / 'trigger-manifest.txt'
            manifest.write_text(
                '[01]\nquery=q\nexpect=TRIGGER\nanchor=present\n'
                '[02]\nquery=q\nexpect=TYPO\nanchor=present\n',
                encoding='utf-8',
            )
            with self.assertRaisesRegex(EvalError, '02: expected TRIGGER or EXCLUDE'):
                check_triggers('present', manifest)

    def test_route_must_be_a_local_link_to_the_reference(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            (root / 'references').mkdir()
            (root / 'tests/blind-review').mkdir(parents=True)
            for document in ('README.md', 'tests/README.md', 'tests/blind-review/README.md'):
                (root / document).touch()
            names = sorted(REQUIRED_REFERENCES)
            for name in names:
                (root / 'references' / name).touch()
            routes = '\n'.join(f'[rule](./references/{name}#section)' for name in names)
            (root / 'SKILL.md').write_text(routes, encoding='utf-8')
            check_references(root, routes)

            omitted = routes.replace(f'[rule](./references/{names[0]}#section)', f'`references/{names[0]}`')
            with self.assertRaisesRegex(EvalError, 'SKILL.md does not route to'):
                check_references(root, omitted)
            (root / 'README.md').write_text('[missing](./references/missing.md)', encoding='utf-8')
            with self.assertRaisesRegex(EvalError, 'README.md: broken local link'):
                check_references(root, routes)
