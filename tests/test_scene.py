import copy
import tempfile
import unittest
from pathlib import Path
from scripts.compose_scene import render, backdrop, add_subject, resolve_layout
from scripts.frame_screenshot import frame
try:
    from PIL import Image, ImageChops
except ImportError:
    Image = None


@unittest.skipIf(Image is None, 'Optional Pillow unavailable')
class SceneTests(unittest.TestCase):
    def setUp(self):
        self.temp=tempfile.TemporaryDirectory();self.root=Path(self.temp.name)
        self.src=self.root/'ui.png';Image.new('RGB',(240,120),'#CB2714').save(self.src)
        self.scene={'version':1,'canvas':[400,300],'backdrop':{'style':'transparent'},'subjects':[{'source':'ui.png','box':[.2,.25,.6,.4],'radius':0}]}
    def tearDown(self): self.temp.cleanup()
    def result(self, scene=None, name='out.png'):
        return render(self.scene if scene is None else scene,self.root,self.root/name)
    def test_source_unchanged(self):
        before=self.src.read_bytes();self.result();self.assertEqual(self.src.read_bytes(),before)
    def test_exact_unscaled_interior(self):
        with Image.open(self.result()) as im: self.assertEqual(im.getpixel((200,150)),(203,39,20,255))
    def test_transparent_border_and_shadow(self):
        with Image.open(self.result()) as im:
            self.assertEqual(im.getpixel((0,0))[3],0)
            self.assertGreater(im.getpixel((200,214))[3],0)
            self.assertLess(im.getpixel((200,214))[3],255)
            self.assertEqual(im.getpixel((200,214))[:3],(0,0,0))
    def test_shadow_outside_backdrop(self):
        self.scene['layout']='free'
        self.scene['backdrop']={'style':'studio','box':[.05,.05,.90,.60]}
        with Image.open(self.result()) as im:
            self.assertGreater(im.getpixel((200,204))[3],0)
            self.assertLess(im.getpixel((200,204))[3],255)
    def test_distinct_backgrounds(self):
        a=backdrop((320,240),{'style':'ribbons'});b=backdrop((320,240),{'style':'contours'})
        self.assertIsNotNone(ImageChops.difference(a.convert('RGB'),b.convert('RGB')).getbbox())
    def test_deterministic_grain(self):
        spec={'style':'studio','grain':.04,'seed':7}
        self.assertEqual(backdrop((320,240),spec).tobytes(),backdrop((320,240),spec).tobytes())
    def test_clipped_shadow_rejected(self):
        self.scene['layout']='free'
        self.scene['subjects'][0]['box']=[0,.25,.6,.4]
        with self.assertRaisesRegex(ValueError,'clipped'):self.result()
    def test_no_shadow(self):
        self.scene['subjects'][0]['shadow']={k:{'blur':0,'dx':0,'dy':0,'opacity':0} for k in ('ambient','contact')}
        with Image.open(self.result()) as im:self.assertEqual(im.getpixel((200,214))[3],0)
    def test_invalid_scene_version(self):
        self.scene['version']=2
        with self.assertRaises(ValueError):self.result()
    def test_invalid_color(self):
        self.scene['backdrop']={'style':'studio','accent':'url(https://example.com)'}
        with self.assertRaises(ValueError):self.result()
    def test_invalid_shape(self):
        self.scene['backdrop']={'style':'custom','shapes':[{'type':'script'}]}
        with self.assertRaises(ValueError):self.result()
    def test_invalid_light(self):
        self.scene['backdrop']={'style':'custom','lights':[{'x':.5}]}
        with self.assertRaises(ValueError):self.result()
    def test_nonfinite_values(self):
        self.scene['subjects'][0]['box']=[.2,.25,float('nan'),.4]
        with self.assertRaises(ValueError):self.result()
    def test_huge_canvas_rejected(self):
        self.scene['canvas']=[4096,4096]
        with self.assertRaises(ValueError):self.result()
    def test_absolute_source_rejected(self):
        self.scene['subjects'][0]['source']=str(self.src)
        with self.assertRaises(ValueError):self.result()
    def test_parent_source_rejected(self):
        self.scene['subjects'][0]['source']='../ui.png'
        with self.assertRaises(ValueError):self.result()
    def test_no_overwrite(self):
        path=self.result();before=path.read_bytes()
        with self.assertRaises(FileExistsError):self.result()
        self.assertEqual(path.read_bytes(),before)
    def test_aspect_ratio_fit(self):
        im=Image.new('RGBA',(400,400));source=Image.new('RGBA',(240,120),'red')
        spec={'box':[.2,.2,.6,.6],'radius':0}
        self.assertEqual(add_subject(im,source,spec),(80,140,240,120))
    def test_no_upscale_by_default(self):
        im=Image.new('RGBA',(400,400));source=Image.new('RGBA',(100,50),'red')
        self.assertEqual(add_subject(im,source,{'box':[.2,.2,.6,.6],'radius':0}),(150,175,100,50))
    def test_multiple_subjects(self):
        self.scene['canvas']=[600,400]
        self.scene['subjects']=[{'source':'ui.png','box':[.10,.15,.4,.4],'radius':0},{'source':'ui.png','box':[.55,.4,.35,.4],'radius':0}]
        with Image.open(self.result()) as im:
            self.assertEqual(im.getpixel((180,140))[:3],(203,39,20));self.assertEqual(im.getpixel((435,240))[:3],(203,39,20))
    def test_single_default_recenters_legacy_box(self):
        self.scene['subjects'][0]['box']=[.05,.1,.6,.4]
        self.assertEqual(self.scene['subjects'][0]['box'],[.05,.1,.6,.4])
        box=resolve_layout(self.scene)[0]['box']
        self.assertAlmostEqual(box[0]+box[2]/2,.5)
        self.assertAlmostEqual(box[1]+box[3]/2,.5)
        with Image.open(self.result()) as im:
            self.assertEqual(im.getpixel((200,150)),(203,39,20,255))
            self.assertEqual(im.getpixel((81,91)),(203,39,20,255))
    def test_center_on_custom_stage_not_shadow(self):
        self.scene['backdrop']={'style':'studio','box':[.1,.1,.8,.7]}
        box=resolve_layout(self.scene)[0]['box']
        self.assertAlmostEqual(box[0]+box[2]/2,.5)
        self.assertAlmostEqual(box[1]+box[3]/2,.45)
    def test_centered_envelope_leaves_stage_margins(self):
        self.scene['backdrop']={'style':'studio','box':[.1,.1,.8,.8]}
        self.scene['subjects'][0]['box']=[0,0,1,1]
        x,y,w,h=resolve_layout(self.scene)[0]['box']
        self.assertGreater(x,.1);self.assertGreater(y,.1)
        self.assertLess(x+w,.9);self.assertLess(y+h,.9)
    def test_explicit_free_preserves_coordinates(self):
        self.scene['layout']='free'
        self.scene['subjects'][0]['box']=[.1,.15,.6,.4]
        self.assertEqual(resolve_layout(self.scene),self.scene['subjects'])
    def test_invalid_layout(self):
        self.scene['layout']='random'
        with self.assertRaisesRegex(ValueError,'layout'): self.result()
    def test_centered_multiple_rejected(self):
        self.scene['layout']='centered'; self.scene['subjects']*=2
        with self.assertRaisesRegex(ValueError,'exactly one'): self.result()
    def test_default_backdrop_is_centered(self):
        im=backdrop((400,300),{'style':'studio'})
        self.assertEqual(im.getchannel('A').getbbox(),(10,15,390,285))
    def test_quick_frame_stage_and_subject_share_center(self):
        with Image.open(frame(self.src,self.root/'stage.png',background='studio',radius=0,shadow='none')) as im:
            x,y,r,b=im.getchannel('A').getbbox()
            self.assertLessEqual(abs(x+r-im.width),1)
            self.assertLessEqual(abs(y+b-im.height),1)
    def test_report_measures_fitted_window_not_shadow(self):
        self.scene['backdrop']={'style':'studio','box':[.1,.1,.8,.8]}
        report={}
        render(self.scene,self.root,self.root/'report.png',report)
        self.assertEqual(report['stage_bounds'],[40,30,360,270])
        self.assertEqual(report['subjects'][0]['bounds'],[80,90,320,210])
        self.assertEqual(report['subjects'][0]['center_delta'],[0,0])
        self.assertEqual(report['subjects'][0]['stage_margins'],{'left':40,'top':60,'right':40,'bottom':60})
    def test_report_free_layout_records_overhang(self):
        self.scene['layout']='free'
        self.scene['backdrop']={'style':'studio','box':[.2,.1,.6,.5]}
        self.scene['subjects'][0]['box']=[.2,.4,.6,.4]
        report={}
        render(self.scene,self.root,self.root/'report.png',report)
        self.assertLess(report['subjects'][0]['stage_margins']['bottom'],0)
        self.assertNotEqual(report['subjects'][0]['center_delta'][1],0)
    def test_clipped_outline_rejected_without_shadow(self):
        self.scene['layout']='free'
        self.scene['subjects'][0].update(box=[0,.3,.6,.4],edge={'color':'#ffffff','opacity':1,'width':2},shadow={k:{'blur':0,'dx':0,'dy':0,'opacity':0} for k in ('ambient','contact')})
        with self.assertRaisesRegex(ValueError,'Outer edge would be clipped'): self.result()
    def test_large_capture_autofits_effects_without_offset(self):
        self.src.unlink()
        Image.new('RGB',(2400,1400),'#CB2714').save(self.src)
        scene={'version':1,'canvas':[1600,900],'backdrop':{'style':'studio'},'subjects':[{'source':'ui.png','box':[0,0,1,1],'radius':0}]}
        before=copy.deepcopy(scene); report={}
        render(scene,self.root,self.root/'large.png',report)
        self.assertEqual(scene,before)
        info=report['subjects'][0]
        self.assertTrue(info['auto_fit_for_effects'])
        self.assertTrue(all(abs(v)<=1 for v in info['center_delta']))
        self.assertGreaterEqual(min(info['stage_margins'].values()),0)
        l,t,r,b=info['bounds']
        self.assertAlmostEqual((r-l)/(b-t),2400/1400,places=2)
        with Image.open(self.root/'large.png') as im:
            self.assertEqual(im.size,(1600,900))
            self.assertEqual(im.getchannel('A').getbbox()[0],40)

    def test_explicit_effects_impossible_still_fail(self):
        self.scene['subjects'][0]['shadow']={'ambient':{'blur':160,'dx':400,'dy':400,'opacity':1}}
        with self.assertRaisesRegex(ValueError,'cannot fit'):
            self.result()

    def test_small_capture_not_unnecessarily_resized(self):
        report={}
        render(self.scene,self.root,self.root/'small.png',report)
        self.assertFalse(report['subjects'][0]['auto_fit_for_effects'])
        self.assertEqual(report['subjects'][0]['bounds'],[80,90,320,210])

    def test_quick_frame_ribbons(self):
        with Image.open(frame(self.src,self.root/'quick.png',background='ribbons',radius=0)) as im:
            self.assertEqual(im.getpixel((im.width//2,im.height//2)),(203,39,20,255))
    def test_custom_light_and_geometry(self):
        self.scene['backdrop']={'style':'custom','base':'#111111','lights':[], 'shapes':[{'type':'rectangle','box':[0,0,.4,1],'color':'#FF0000','opacity':1}]}
        with Image.open(self.result()) as im:
            self.assertEqual(im.getpixel((30,80)),(255,0,0,255));self.assertEqual(im.getpixel((370,80)),(17,17,17,255))

if __name__=='__main__':unittest.main()
