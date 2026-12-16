"""EXR is multipart. Never color manage vectors or distances. A manifest row is written only on successful decode."""
import sys,json,os
from pathlib import Path
import numpy as np
from PIL import Image
import OpenEXR as exr
if hasattr(exr,'setGlobalThreadCount'):exr.setGlobalThreadCount(2)
def readraw(path):
 with exr.File(str(path),separate_channels=True) as e:
  ch={k:o.pixels for p in e.parts for k,o in p.channels.items()}
  z=ch['Depth.V'];n=np.stack([ch['Normal.'+axis] for axis in 'XYZ'],axis=2)
  assert z.dtype=='float32' and n.dtype=='float32'
  return z,n
def display(z,n,limits):
 near,far=limits;valid=(z<1e8)&(z>0)&np.isfinite(z)
 depth=np.clip((far-z)/(far-near),0,1);depth[~valid]=0
 norm=np.clip(n*.5+.5,0,1);norm[~valid]=0
 return np.rint(depth*255).astype('uint8'),np.rint(norm*255).astype('uint8')
def process(j):
 f={k:Path(v) for k,v in j['files'].items()};w,h=j['size'];temp=Path(j['temp']);check=j.get('check',False)
 files=f if check else dict(rgb=temp/'color.png',raw=temp/('pass_%04d.exr'%j['frame']),depth=temp/'depth.png',normal=temp/'normal.png')
 z,n=readraw(files['raw'])
 assert z.shape==(h,w) and n.shape==(h,w,3)
 assert np.isfinite(z).all() and np.isfinite(n).all() and n.max()<=1.005 and n.min()>=-1.005
 valid=(z<1e8)&(z>0);assert valid.mean()>.05
 zq=np.percentile(z[::5,::5][valid[::5,::5]],[0,1,10,50,88,99,100])
 limits=json.load(open('config/depth.json'))[j['shot']]
 if not check:
  for k,im in zip(('depth','normal'),display(z,n,limits)):
   Image.fromarray(im).save(files[k],compress_level=1)
 for k in ['rgb','depth','normal']:
  with Image.open(files[k]) as im:
   im.load();assert im.size==(w,h)
   if k=='rgb':assert np.std(np.asarray(im)[::8,::8,:3])>2
   if k=='normal':assert np.mean(np.asarray(im)[::8,::8])>1
 if not check:
  for k in f:os.replace(files[k],f[k])
 return dict(valid=True,qz=[round(float(a),3) for a in zq],limits=limits,bytes={k:p.stat().st_size for k,p in f.items()})
if __name__=='__main__':
 for line in sys.stdin:
  job=json.loads(line)
  try:ret=process(job)
  except Exception:
   if job.get('check'):ret={'valid':False}
   else:raise
  print(json.dumps(ret),flush=True)
