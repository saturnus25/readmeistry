import tempfile
import unittest
import xml.etree.ElementTree as ET
from pathlib import Path
from scripts.make_art import artwork, write_art, STYLES
from scripts.check_visual import inspect, raster_dimensions
import base64
import struct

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
        self.assertTrue(any('meaningful native content' in e for e in errors))

    def test_emoji_only_fails(self):
        errors = self.check('# App\n## ⚡ Install\n## 🎨 Usage\n## 📌 License\n- 🔎 Search\n- 📦 Export')
        self.assertEqual(len(errors), 2)

    def complete(self, headings='## ⚡ Install\n## 🎨 Usage\n## 📌 License', body='- 🔎 Search\n- 📦 Export'):
        write_art(self.root / 'art', 'App', 'candy')
        (self.root / 'art' / 'diagram.svg').write_text('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 120 80"><rect width="120" height="80" fill="#123456"/></svg>')
        return '![Hero](art/hero.svg)\n# App\n' + headings + '\n![Diagram](art/diagram.svg)\n' + body

    def test_actual_assets_pass(self):
        self.assertEqual(self.check(self.complete()), [])

    def test_table_body_passes(self):
        self.assertEqual(self.check(self.complete(body='| | Feature |\n|--|--|\n| 🔎 | Search |\n| 📦 | Export |')), [])

    def test_icon_free_body_is_not_a_structural_failure(self):
        self.assertEqual(self.check(self.complete(body='Install the application using the verified package.')), [])

    def test_sparse_heading_icons_allowed(self):
        self.assertEqual(self.check(self.complete(headings='## ⚡ Install\n## Usage\n## 📌 License')), [])

    def test_symbols_only_allowed(self):
        self.assertEqual(self.check(self.complete(headings='## ✦ Install\n## ◆ Usage\n## → License')), [])

    def test_repeated_heading_icon_not_automatic_failure(self):
        self.assertEqual(self.check(self.complete(headings='## ⚡ Install\n## ⚡ Usage\n## ⚡ License')), [])

    def test_repeated_body_icon_is_not_a_structural_failure(self):
        self.assertEqual(self.check(self.complete(body='- 🔎 Search\n- 🔎 Export')), [])

    def test_code_markers_do_not_substitute_for_body_art(self):
        text=self.complete().replace('![Diagram](art/diagram.svg)', '```markdown\n![Diagram](art/diagram.svg)\n```')
        self.assertTrue(any('distinct body artwork' in e for e in self.check(text)))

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
        self.assertTrue(any('decorative assets alone' in e for e in errors))

    def test_badges_do_not_fulfill_hero(self):
        (self.root / 'download-badge.svg').write_text('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 120 80"><rect width="120" height="80" fill="#123456"/></svg>')
        (self.root / 'diagram.svg').write_text('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 120 80"><rect width="120" height="80" fill="#123456"/></svg>')
        errors=self.check('![Download](download-badge.svg)\n# App\n## Evidence\n![Diagram](diagram.svg)\n- 🔎 Search\n- 📦 Export')
        self.assertTrue(any('opening artwork' in e for e in errors))

    def test_variant_dividers_do_not_fulfill_body(self):
        write_art(self.root,'App','security')
        (self.root / 'green-divider.svg').write_text('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 120 80"><rect width="120" height="80" fill="#123456"/></svg>')
        errors=self.check('![Hero](hero.svg)\n# App\n## Evidence\n![Divider](green-divider.svg)\n- 🔎 Search\n- 📦 Export')
        self.assertTrue(any('decorative assets alone' in e for e in errors))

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
    def test_two_one_pixel_pngs_do_not_pass(self):
        pixel=base64.b64decode('iVBORw0KGgoAAAANSUhEUgAAAAEAAAABCAQAAAC1HAwCAAAAC0lEQVR42mP8/x8AAwMCAO+jf2kAAAAASUVORK5CYII=')
        for name in ('a.png','b.png'):
            (self.root/name).write_bytes(pixel)
        errors=self.check('# App\n![](a.png)\n## More\n![](b.png)\n![]()')
        self.assertTrue(any('native content' in e for e in errors))
        self.assertTrue(any('opening artwork' in e for e in errors))
        self.assertTrue(any('distinct body artwork' in e for e in errors))
        self.assertTrue(any('empty alt' in e for e in errors))
        self.assertTrue(any('empty or unresolved image' in e for e in errors))
        self.assertEqual(raster_dimensions(self.root/'a.png'),(1,1))

    def test_two_tiny_pngs_with_alt_still_fail(self):
        import zlib
        def chunk(name, data):
            return struct.pack('>I',len(data))+name+data+struct.pack('>I',zlib.crc32(name+data)&0xffffffff)
        pixel=b'\x89PNG\r\n\x1a\n'+chunk(b'IHDR',struct.pack('>IIBBBBB',1,1,8,2,0,0,0))+chunk(b'IDAT',zlib.compress(b'\x00\x10\x20\x30'))+chunk(b'IEND',b'')
        (self.root/'a.png').write_bytes(pixel)
        (self.root/'b.png').write_bytes(pixel)
        errors=self.check('# App\nDescription.\n![Hero](a.png)\n## Usage\n![Body](b.png)\nInstructions.')
        self.assertTrue(any('opening artwork' in e for e in errors))
        self.assertTrue(any('distinct body artwork' in e for e in errors))

    def test_tiny_informative_asset_cannot_satisfy_showcase(self):
        write_art(self.root,'App','soft-editorial')
        (self.root/'tiny.svg').write_text('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1 1"><rect width="1" height="1"/></svg>')
        errors=self.check('# App\nA useful tool.\n![Hero](hero.svg)\n## Setup\n![Tiny](tiny.svg)\nRun the application.')
        self.assertTrue(any('distinct body artwork' in e for e in errors))

    def test_empty_svg_is_not_focal_art(self):
        write_art(self.root,'App','soft-editorial')
        (self.root/'empty.svg').write_text('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 100 100"/>')
        errors=self.check('# App\nA useful tool.\n![Hero](hero.svg)\n## Setup\n![Empty](empty.svg)\nRun the application.')
        self.assertTrue(any('no visible graphical' in e for e in errors))

    def test_non_showcase_profiles_can_use_native_hierarchy_only(self):
        self.path.write_text('# Library\nA small library.\n## Usage\nImport it.',encoding='utf-8')
        for profile in ('expressive','restrained','documentation-only'):
            self.assertEqual(inspect(self.path,profile),[])
        self.assertTrue(inspect(self.path,'showcase'))

    def test_empty_mermaid_does_not_count(self):
        write_art(self.root,'App','soft-editorial')
        errors=self.check('# App\nPurpose.\n![Hero](hero.svg)\n## Usage\n```mermaid\n```')
        self.assertTrue(any('distinct body artwork' in e for e in errors))

    def test_commented_mermaid_does_not_count(self):
        write_art(self.root,'App','soft-editorial')
        errors=self.check('# App\nPurpose.\n![Hero](hero.svg)\n## Usage\n<!--\n```mermaid\ngraph TD\nA-->B\n```\n-->')
        self.assertTrue(any('distinct body artwork' in e for e in errors))

    def test_legacy_palette_alias(self):
        self.assertEqual(artwork('App','candy'),artwork('App','soft-editorial'))
        self.assertNotIn('candy',STYLES)

    def test_duplicate_bytes_under_different_names_do_not_count(self):
        write_art(self.root,'App','soft-editorial')
        (self.root/'copy.svg').write_bytes((self.root/'hero.svg').read_bytes())
        errors=self.check('# App\nPurpose.\n![Hero](hero.svg)\n## Usage\n![Copy](copy.svg)')
        self.assertTrue(any('distinct body artwork' in e for e in errors))

    def test_indented_html_code_is_not_artwork(self):
        write_art(self.root,'App','soft-editorial')
        errors=self.check('# App\nPurpose.\n    <img src="hero.svg" alt="Hero">\n## Usage\n    <img src="ribbon.svg" alt="Body">')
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
