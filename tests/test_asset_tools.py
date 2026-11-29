import tempfile
import unittest
import xml.etree.ElementTree as ET
from pathlib import Path
from scripts.chart_svg import chart
from scripts.frame_screenshot import frame
try:
    from PIL import Image
except ImportError:
    Image=None

class AssetTests(unittest.TestCase):
    def setUp(self):
        self.temp=tempfile.TemporaryDirectory();self.root=Path(self.temp.name)
    def tearDown(self): self.temp.cleanup()
    def make_chart(self,data):
        src=self.root/'data.csv';src.write_text(data,encoding='utf-8');return chart(src,self.root/'chart.svg','Fixture','ms','Synthetic test data')
    def test_chart_valid(self):
        out=self.make_chart('label,value\nA,0\nB & C,12\n');ET.parse(out);self.assertIn('width="500.000"',out.read_text());self.assertIn('B &amp; C',out.read_text())
    def test_chart_rejects_negative(self):
        with self.assertRaises(ValueError): self.make_chart('label,value\nA,-1\n')
    def test_chart_rejects_nan(self):
        with self.assertRaises(ValueError): self.make_chart('label,value\nA,nan\n')
    def test_chart_refuses_overwrite(self):
        self.make_chart('label,value\nA,1\n')
        with self.assertRaises(FileExistsError): self.make_chart('label,value\nA,2\n')
    @unittest.skipIf(Image is None,'Optional Pillow unavailable')
    def test_frame_preserves_source_and_center(self):
        src=self.root/'input.png';Image.new('RGB',(240,120),(200,20,30)).save(src);before=src.read_bytes()
        out=frame(src,self.root/'framed.png',background='transparent',radius=0)
        with Image.open(out) as img:
            self.assertGreater(img.width,240);self.assertEqual(img.getpixel((img.width//2,img.height//2)),(200,20,30,255));self.assertEqual(img.getpixel((0,0))[3],0)
        self.assertEqual(before,src.read_bytes())
        with self.assertRaises(FileExistsError): frame(src,out)
