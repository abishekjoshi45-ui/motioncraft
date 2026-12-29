import importlib.util,json,subprocess,sys,tempfile,unittest
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
def load(skill,script):
    spec=importlib.util.spec_from_file_location(skill+'_'+script,ROOT/'skills'/skill/'scripts'/(script+'.py'))
    module=importlib.util.module_from_spec(spec);spec.loader.exec_module(module);return module

import wave
from array import array
render=load('motion-graphics','render')
cap=load('animated-captions','captions')
trim=load('silence-trim','trim')
class CaptionTests(unittest.TestCase):
    def test_example(self):
        w=json.loads((ROOT/'skills/animated-captions/assets/words.json').read_text());out=cap.build(w);self.assertEqual(out.count('Dialogue:'),len(w));self.assertIn('0:00:00.42',out)
    def test_overlap(self):
        with self.assertRaises(ValueError):cap.build([{'word':'one','start':0,'end':2},{'word':'two','start':1,'end':3}])
    def test_unicode(self):self.assertIn('नमस्ते',cap.build([{'word':'नमस्ते','start':0,'end':1}]))
    def test_escape(self):self.assertNotIn(r'{\pos(0,0)}',cap.safe(r'{\pos(0,0)}'))
    def test_rounding(self):self.assertEqual(cap.stamp(59.999),'0:01:00.00')
class SilenceTests(unittest.TestCase):
    def test_cut_and_mapping(self):
        a=array('h',[3000]*1000+[0]*1000+[3000]*1000);k=trim.plan(a,1000,1);m=trim.mapping(k,1000)
        self.assertEqual(k,[(0,1120),(1880,3000)]);self.assertIsNone(trim.map_sample(1500,m));self.assertEqual(trim.map_sample(2000,m),1240)
    def test_quiet_input(self):self.assertEqual(trim.plan(array('h',[0]*1000),1000,1),[(0,1000)])
    def test_short_pause(self):self.assertEqual(trim.plan(array('h',[3000]*500+[0]*200+[3000]*500),1000,1),[(0,1200)])
    def test_stereo(self):self.assertEqual(trim.plan(array('h',[0,4000]*500),1000,2),[(0,500)])
    def test_wav_cli(self):
        with tempfile.TemporaryDirectory() as t:
            t=Path(t);a=array('h',[3000]*1000+[0]*1000+[3000]*1000)
            with wave.open(str(t/'in.wav'),'wb') as w:w.setparams((1,2,1000,0,'NONE','not compressed'));w.writeframes(a.tobytes())
            subprocess.run([sys.executable,str(ROOT/'skills/silence-trim/scripts/trim.py'),str(t/'in.wav'),str(t/'out.wav'),str(t/'map.json')],check=True)
            with wave.open(str(t/'out.wav'),'rb') as w:self.assertEqual(w.getnframes(),2240)
            self.assertEqual(json.loads((t/'map.json').read_text())['output_samples'],2240)
class MotionTests(unittest.TestCase):
    def config(self):return json.loads((ROOT/'skills/motion-graphics/assets/sequence.json').read_text())
    def test_frame_motion(self):
        c=render.validate(self.config());s=c['scenes'][0];a=render.render_frame(c,s,0,0);b=render.render_frame(c,s,2,0);self.assertEqual(a.size,(540,960));self.assertNotEqual(a.tobytes(),b.tobytes())
    def test_bad_size(self):
        c=self.config();c['width']=333
        with self.assertRaises(ValueError):render.validate(c)
    def test_export_smoke(self):
        with tempfile.TemporaryDirectory() as t:
            t=Path(t);c=self.config();c.update(width=180,height=320,fps=8);c['scenes']=c['scenes'][:1];c['scenes'][0]['duration']=.5;(t/'scene.json').write_text(json.dumps(c))
            subprocess.run([sys.executable,str(ROOT/'skills/motion-graphics/scripts/render.py'),str(t/'scene.json'),str(t/'out.mp4')],check=True)
            m=json.loads(subprocess.check_output(['ffprobe','-v','error','-show_streams','-of','json',str(t/'out.mp4')]))['streams'][0];self.assertEqual((m['width'],m['height']),(180,320));self.assertAlmostEqual(float(m['duration']),.5,places=2)
