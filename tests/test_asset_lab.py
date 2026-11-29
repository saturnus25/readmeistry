import tempfile
import unittest
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
from scripts.asset_lab import read_svg, inspect_svg, pack, audit
from scripts.contact_sheet import sheet
try:
    from PIL import Image
except ImportError:
    Image=None

@unittest.skipUnless(Image,'Pillow optional')
class AssetLabTests(unittest.TestCase):
    def setUp(self):
        self.temp=tempfile.TemporaryDirectory();self.root=Path(self.temp.name)
        Image.new('RGBA',(40,30),(10,20,30,128)).save(self.root/'sample.png')
    def tearDown(self): self.temp.cleanup()
    def svg(self,body):
        p=self.root/'source.svg';p.write_text('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 40 30">'+body+'</svg>',encoding='utf-8');return p
    def test_pack_image(self):
        p=pack(self.svg('<image href="sample.png" width="40" height="30"/>'),self.root/'packed.svg')
        self.assertIn('data:image/png;base64,',p.read_text());self.assertEqual(audit(p)['issues'],[])
    def test_refuse_overwrite(self):
        p=self.svg('<rect width="40" height="30"/>');d=self.root/'packed.svg';d.write_text('keep')
        with self.assertRaises(FileExistsError): pack(p,d)
        self.assertEqual(d.read_text(),'keep')
    def test_no_remote(self):
        with self.assertRaises(ValueError): pack(self.svg('<image href="https://example.com/a.png"/>'),self.root/'out.svg')
    def test_no_escape(self):
        with self.assertRaises(ValueError): pack(self.svg('<image href="../sample.png"/>'),self.root/'out.svg')
    def test_no_active(self):
        for body in ['<script/>','<rect onclick="alert(1)"/>','<foreignObject/>','<style/>','<image href="data:image/svg+xml;base64,YQ=="/>']:
            with self.subTest(body=body): self.assertTrue(inspect_svg(read_svg(self.svg(body))))
    def test_fragment_valid(self):
        self.assertFalse(inspect_svg(read_svg(self.svg('<defs><linearGradient id="g"/></defs><rect fill="url(#g)"/>'))))
    def test_fragment_missing(self): self.assertTrue(inspect_svg(read_svg(self.svg('<rect fill="url(#g)"/>'))))
    def test_dtd(self):
        p=self.svg('');p.write_text('<!DOCTYPE svg [<!ENTITY x "a">]>'+p.read_text())
        with self.assertRaises(ValueError): read_svg(p)
    def test_duplicate(self): self.assertTrue(inspect_svg(read_svg(self.svg('<rect id="x"/><rect id="x"/>'))))
    def test_bad_raster(self): self.assertTrue(inspect_svg(read_svg(self.svg('<image href="data:image/png;base64,YQ=="/>'))))
    def test_raster_audit(self):
        a=audit(self.root/'sample.png');self.assertEqual((a['width'],a['height']),(40,30));self.assertTrue(a['notes'])
    def test_sheet(self):
        p=sheet([self.root/'sample.png'],self.root/'sheet.png',240)
        with Image.open(p) as im: self.assertEqual(im.width,534)
    def test_sheet_no_overwrite(self):
        p=self.root/'sample.png'
        with self.assertRaises(FileExistsError): sheet([p],p,240)
    def test_sheet_bounds(self):
        with self.assertRaises(ValueError): sheet([],self.root/'sheet.png')

if __name__=='__main__': unittest.main()
