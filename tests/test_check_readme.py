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
        self.assertEqual(self.findings('# X\nA real description.\n![A](a%20b.png)'), [])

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
        self.assertEqual(self.findings('# X\nA real description.\n<img src="https://example.org/a" alt="" role="presentation">'), [])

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

    def test_todo_fixme_before_space(self):
        for marker in ('TODO: write', 'FIXME: repair', 'TODO:x', 'FIXME : repair', 'TODO:'):
            with self.subTest(marker=marker):
                self.assertTrue(self.has('# X\n'+marker, 'template residue', 'WARN'))

    def test_template_markers_in_code_not_reported(self):
        self.assertEqual(self.findings('# X\n`TODO: example`\n```text\nFIXME: example\n```\n<!-- TODO: internal -->'), [])

    def test_empty_markdown_alt_and_missing_source(self):
        self.assertTrue(self.has('# X\nPurpose.\n![]()', 'empty alt', 'WARN'))
        self.assertTrue(self.has('# X\nPurpose.\n![]()', 'empty or unresolved source', 'ERROR'))

    def test_empty_alt_still_checks_local_path(self):
        self.assertTrue(self.has('# X\nPurpose.\n![](missing.png)', 'not found', 'ERROR'))

    def test_reference_image_empty_alt(self):
        self.assertTrue(self.has('# X\nPurpose.\n![][hero]\n[hero]: https://example.org/a.png', 'empty alt', 'WARN'))

    def test_multiline_html_alt(self):
        self.assertTrue(self.has('# X\nPurpose.\n<picture>\n    <img\n      src="https://example.org/a.png"\n      alt=" ">\n</picture>', 'empty alt', 'WARN'))

    def test_html_empty_src(self):
        self.assertTrue(self.has('# X\nPurpose.\n<img src="" alt="A">', 'empty or unresolved source', 'ERROR'))

    def test_image_only_stub_is_rejected(self):
        self.assertTrue(self.has('# X\n![Hero](https://example.org/a.png)\n## More\n![Body](https://example.org/b.png)', 'Image-only', 'ERROR'))

    def test_multiline_image_attributes_are_not_native_content(self):
        self.assertTrue(self.has('# X\n<img\n    src="https://example.org/a.png"\n    alt="Hero">', 'Image-only', 'ERROR'))

    def test_minimal_code_and_art_can_be_valid(self):
        self.assertEqual(self.findings('# X\n![Hero](https://example.org/a.png)\n```sh\n    example --help\n```'), [])

    def test_inline_image_example_is_not_an_actual_use(self):
        self.assertEqual(self.findings('# X\n`![]()`'), [])

    def test_missing_file_exit(self):
        with contextlib.redirect_stderr(io.StringIO()):
            self.assertEqual(main([str(self.path)]), 2)


if __name__ == '__main__':
    unittest.main()
