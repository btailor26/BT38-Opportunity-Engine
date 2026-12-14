"""Encode the hand-placement insert using the permanent engine export gate."""
from pathlib import Path
import json, sys, wave
from PIL import Image, ImageFilter
import numpy as np
ROOT=Path(__file__).resolve().parents[2]
sys.path.insert(0,str(ROOT))
from engine.media import open_encoder, verify_export
def sound(path):
 r=24000; t=np.arange(5*r)/r; n=np.random.default_rng(38).normal(0,.007,len(t))
 n=np.diff(n,prepend=0)*.30
 f=np.exp(-((t-2.39)/.15)**2)+.59*np.exp(-((t-3.40)/.22)**2)
 d=np.maximum(0,t-3.31); hit=(t>=3.31)*(np.sin(1050*d)+.46*np.sin(1820*d))*np.exp(-54*d)*.067
 samples=(hit+n*f+np.sin(2*np.pi*110*t)*.0011)*32767
 with wave.open(str(path),'wb') as w:
  w.setparams((1,2,r,0,'NONE','not compressed'));w.writeframes(samples.astype('<i2').tobytes())
def export(src,out):
 frames=sorted(src.glob('f-*.jpg'))
 if len(frames)!=150 or [p.name for p in frames]!=[f'f-{i:04d}.jpg' for i in range(150)]:
  raise ValueError('Expected 150 consecutive uniquely rendered 3D frames, numbered 0000–0149')
 wav=out.with_suffix('.wav');sound(wav)
 with Image.open(frames[0]) as first:w,h=first.size
 enc=open_encoder(out,w,h,30,wav,5.0)
 try:
  for fp in frames:
   with Image.open(fp) as im:
    frame=im.convert('RGB').filter(ImageFilter.GaussianBlur(.38))
    enc.stdin.write(frame.tobytes())
 finally:enc.stdin.close()
 if enc.wait():raise RuntimeError('Permanent BT38 encoder failed')
 quality=verify_export(out,5.0,required_audio=False)
 quality['rendered_source_size']=[w,h];quality['rendered_poses']=len(frames)
 quality['audio_note']='Procedurally built handling cues, no narration for the isolated motion proof.'
 out.with_suffix('.qc.json').write_text(json.dumps(quality,indent=2)+'\n')
 print(json.dumps(quality,indent=2))
if __name__=='__main__':export(Path(sys.argv[1]).resolve(),Path(sys.argv[2]).resolve())
