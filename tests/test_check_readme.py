import contextlib
import io
import json
import tempfile
import unittest
from pathlib import Path
from scripts.check_readme import check, main, scan, anchors


class ReadmeTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.root = Path(self.temp.name)
        self.path = self.root / 'README.md'

    def tearDown(self):
        self.temp.cleanup()

    def findings(self, text):
        self.path.write_text(text, encoding='utf-8')
        return check(self.path)

    def has(self, text, part, level=None):
        return any(part in m and (level is None or level == l) for l, _, m in self.findings(text))

    def test_clean(self):
        self.assertEqual(self.findings('# Example\n\n## Setup\n\n[Setup](#setup)'), [])

    def test_missing_asset(self):
        self.assertTrue(self.has('# X\n![A](missing.png)', 'not found', 'ERROR'))

    def test_existing_asset(self):
        (self.root / 'a b.png').touch()
        self.assertEqual(self.findings('# X\n![A](a%20b.png)'), [])

    def test_fenced_example_not_checked(self):
        self.assertEqual(self.findings('# X\n````md\n```\n[bad](missing)\n````'), [])

    def test_unclosed_fence(self):
        self.assertTrue(self.has('# X\n~~~\nfoo', 'Unclosed', 'ERROR'))

    def test_html_h1(self):
        self.assertEqual(self.findings('<h1 align="center">X</h1>\n\n## Setup'), [])

    def test_setext_h1(self):
        self.assertEqual(self.findings('X\n===\n\n## Setup'), [])

    def test_duplicate_h1(self):
        self.assertTrue(self.has('# X\n# Y', 'Expected one H1'))

    def test_heading_jump(self):
        self.assertTrue(self.has('# X\n### Y', 'Heading level jumps'))

    def test_template(self):
        self.assertTrue(self.has('# X\nYOUR_PROJECT', 'template residue'))

    def test_inline_code(self):
        self.assertEqual(self.findings('# X\n`[bad](missing)`'), [])

    def test_comment(self):
        self.assertEqual(self.findings('# X\n<!--\n[bad](missing)\n-->'), [])

    def test_emoji_anchor(self):
        self.assertEqual(self.findings('# X\n## 🎨 Diseño\n[link](#-diseño)'), [])

    def test_explicit_anchor(self):
        self.assertEqual(self.findings('# X\n<a name="setup"></a>\n[link](#setup)'), [])

    def test_duplicate_anchor(self):
        self.assertEqual(self.findings('# X\n## A\n## A\n[link](#a-1)'), [])

    def test_missing_anchor_warning(self):
        self.assertTrue(self.has('# X\n[link](#missing)', 'Anchor not recognized', 'WARN'))

    def test_alt_attribute(self):
        self.assertTrue(self.has('# X\n<img src="https://example.org/a">', 'without alt'))

    def test_decorative_alt(self):
        self.assertEqual(self.findings('# X\n<img src="https://example.org/a" alt="">'), [])

    def test_unsafe_scheme(self):
        self.assertTrue(self.has('# X\n<a href="javascript:alert(1)">x</a>', 'Unsafe', 'ERROR'))

    def test_style(self):
        self.assertTrue(self.has('# X\n<p style="color:red">x</p>', 'unsupported'))

    def test_srcset(self):
        self.assertTrue(self.has('# X\n<source srcset="missing.svg">', 'not found', 'ERROR'))

    def test_reference_definition(self):
        self.assertTrue(self.has('# X\n[a]: missing.md', 'not found', 'ERROR'))

    def test_no_network(self):
        self.assertEqual(self.findings('# X\n[External](https://example.invalid)'), [])

    def test_json_and_strict(self):
        self.findings('# X\n[link](#missing)')
        out = io.StringIO()
        with contextlib.redirect_stdout(out):
            rc = main([str(self.path), '--strict', '--json'])
        self.assertEqual(rc, 1)
        self.assertEqual(json.loads(out.getvalue())[0]['level'], 'WARN')

    def test_missing_file_exit(self):
        with contextlib.redirect_stderr(io.StringIO()):
            self.assertEqual(main([str(self.path)]), 2)


if __name__ == '__main__':
    unittest.main()
