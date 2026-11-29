import tempfile
import unittest
import xml.etree.ElementTree as ET
from pathlib import Path
from scripts.make_art import artwork, write_art, STYLES
from scripts.check_visual import inspect

class VisualTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.root = Path(self.temp.name)
        self.path = self.root / 'README.md'

    def tearDown(self):
        self.temp.cleanup()

    def check(self, text):
        self.path.write_text(text, encoding='utf-8')
        return inspect(self.path)

    def test_plain_readme_fails(self):
        errors = self.check('# App\n## Install\n## Usage\n## License')
        self.assertTrue(any('opening artwork' in e for e in errors))
        self.assertTrue(any('Body is too' in e for e in errors))

    def test_emoji_only_fails(self):
        errors = self.check('# App\n## ⚡ Install\n## 🎨 Usage\n## 📌 License\n- 🔎 Search\n- 📦 Export')
        self.assertEqual(len(errors), 2)

    def complete(self, headings='## ⚡ Install\n## 🎨 Usage\n## 📌 License', body='- 🔎 Search\n- 📦 Export'):
        write_art(self.root / 'art', 'App', 'candy')
        (self.root / 'art' / 'diagram.svg').write_text('<svg xmlns="http://www.w3.org/2000/svg"/>')
        return '![Hero](art/hero.svg)\n# App\n' + headings + '\n![Diagram](art/diagram.svg)\n' + body

    def test_actual_assets_pass(self):
        self.assertEqual(self.check(self.complete()), [])

    def test_table_body_passes(self):
        self.assertEqual(self.check(self.complete(body='| | Feature |\n|--|--|\n| 🔎 | Search |\n| 📦 | Export |')), [])

    def test_flat_body_fails_despite_artwork(self):
        self.assertTrue(any('Body is too' in e for e in self.check(self.complete(body='Plain text.'))))

    def test_sparse_heading_icons_allowed(self):
        self.assertEqual(self.check(self.complete(headings='## ⚡ Install\n## Usage\n## 📌 License')), [])

    def test_symbols_only_allowed(self):
        self.assertEqual(self.check(self.complete(headings='## ✦ Install\n## ◆ Usage\n## → License')), [])

    def test_repeated_heading_icon_not_automatic_failure(self):
        self.assertEqual(self.check(self.complete(headings='## ⚡ Install\n## ⚡ Usage\n## ⚡ License')), [])

    def test_repeated_body_icon_fails(self):
        self.assertTrue(any('Body is too' in e for e in self.check(self.complete(body='- 🔎 Search\n- 🔎 Export'))))

    def test_code_markers_do_not_count(self):
        self.assertTrue(any('Body is too' in e for e in self.check(self.complete(body='```markdown\n- 🔎 Search\n- 📦 Export\n```'))))

    def test_repeated_hero_fails(self):
        write_art(self.root, 'App', 'candy')
        self.assertTrue(any('distinct body artwork' in e for e in self.check('![Hero](hero.svg)\n# App\n## ⚡ Install\n![Hero](hero.svg)')))

    def test_unreferenced_art_fails(self):
        write_art(self.root, 'App', 'candy')
        errors = self.check('# App\n## ⚡ Install')
        self.assertTrue(any('opening artwork' in e for e in errors))
        self.assertTrue(any('distinct body artwork' in e for e in errors))

    def test_remote_only_fails(self):
        errors = self.check('![Hero](https://example.org/hero.svg)\n# App\n## ⚡ Install\n![Other](https://example.org/other.svg)')
        self.assertTrue(any('opening artwork' in e for e in errors))
        self.assertTrue(any('distinct body artwork' in e for e in errors))

    def test_decorative_ribbon_only_fails(self):
        write_art(self.root, 'App', 'security')
        errors=self.check('![Hero](hero.svg)\n# App\n## Evidence\n![Ribbon](ribbon.svg)\n- 🔎 Search\n- 📦 Export')
        self.assertTrue(any('decorative only' in e for e in errors))

    def test_badges_do_not_fulfill_hero(self):
        (self.root / 'download-badge.svg').write_text('<svg xmlns="http://www.w3.org/2000/svg"/>')
        (self.root / 'diagram.svg').write_text('<svg xmlns="http://www.w3.org/2000/svg"/>')
        errors=self.check('![Download](download-badge.svg)\n# App\n## Evidence\n![Diagram](diagram.svg)\n- 🔎 Search\n- 📦 Export')
        self.assertTrue(any('opening artwork' in e for e in errors))

    def test_variant_dividers_do_not_fulfill_body(self):
        write_art(self.root,'App','security')
        (self.root / 'green-divider.svg').write_text('<svg xmlns="http://www.w3.org/2000/svg"/>')
        errors=self.check('![Hero](hero.svg)\n# App\n## Evidence\n![Divider](green-divider.svg)\n- 🔎 Search\n- 📦 Export')
        self.assertTrue(any('decorative only' in e for e in errors))

    def test_mermaid_body_allowed(self):
        write_art(self.root, 'App', 'security')
        self.assertEqual(self.check('![Hero](hero.svg)\n# App\n## Evidence\n```mermaid\ngraph TD\nA-->B\n```\n- 🔎 Search\n- 📦 Export'), [])

    def test_inline_code_not_artwork(self):
        write_art(self.root,'App','security')
        errors=self.check('`![Hero](hero.svg)`\n# App\n## Evidence\n`![Body](ribbon.svg)`\n- 🔎 Search\n- 📦 Export')
        self.assertTrue(any('opening artwork' in e for e in errors))
        self.assertTrue(any('distinct body artwork' in e for e in errors))
    def test_reference_style_artwork(self):
        text=self.complete().replace('![Hero](art/hero.svg)','![Hero][cover]').replace('![Diagram](art/diagram.svg)','![Diagram][]')
        text+='\n[cover]: art/hero.svg\n[Diagram]: art/diagram.svg\n'
        self.assertEqual(self.check(text),[])
    def test_multiline_html_img(self):
        text=self.complete().replace('![Hero](art/hero.svg)','<img\n  alt="Hero"\n  src="art/hero.svg">').replace('![Diagram](art/diagram.svg)','<img\n  src="art/diagram.svg"\n  alt="Diagram">')
        self.assertEqual(self.check(text),[])
    def test_unused_reference_does_not_count(self):
        write_art(self.root,'App','security')
        errors=self.check('# App\n## Evidence\n[cover]: hero.svg\n- 🔎 Search\n- 📦 Export')
        self.assertTrue(any('opening artwork' in e for e in errors))
    def test_all_palettes_produce_valid_xml(self):
        for style in STYLES:
            for asset in artwork('A & B < C', style).values():
                ET.fromstring(asset)
                self.assertNotIn('<script', asset)

    def test_refuse_overwrite(self):
        write_art(self.root, 'Original', 'candy')
        original = (self.root / 'hero.svg').read_bytes()
        with self.assertRaises(FileExistsError):
            write_art(self.root, 'Changed', 'precision')
        self.assertEqual((self.root / 'hero.svg').read_bytes(), original)

    def test_bad_accent(self):
        with self.assertRaises(ValueError):
            artwork('App', 'candy', 'url(https://example.org)')

if __name__ == '__main__':
    unittest.main()
