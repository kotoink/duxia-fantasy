from core import *
from palette import *
from structure import *
from gothic import *
from lighting import *
def build():
 shell();quay();portal();roofscape()
 from range import surround
 surround();twilight();composite();v=views();stats()
 if mode=='study':
  for n,p,t,f in [('water',(18,-171,8.7),(0,12,15),31),('gate',(1,-14,6.51),(0,3,10),32),('roof',(-118,-143,110),(0,27,11),34)]:
   render_still('previews/shore_'+n+'.png',cam(n,p,t,f),1024,7)
  return
 from reliquary import book,sanctuary,magic
 b=book();sanctuary();magic(b)
 if mode=='details':
  for n,p,t,f,frame in [('codex',(.84,-2.64,9.53),(0,-.48,8.48),57,301),('unlock',(-.45,-1.92,9.92),(0,-.48,8.61),69,561),('oracle',(25,-166,139),(0,26,45),33,790),('rite',(-.42,-5,7.94),(0,0,11.3),31,642)]:
   S.frame_set(frame)
   render_still('previews/object_'+n+'.png',cam(n,p,t,f),992,8)
  return
 from actors import tailor
 from shots import direct
 tailor();cuts=direct()
 S.frame_set(1);S.camera=D.objects[cuts[0]['camera']]
 stats()
 Path('config/shots.json').write_text(json.dumps(cuts,indent=2,ensure_ascii=False))
 if mode=='lighting':save('scene/checkpoints/02_lighting.blend')
 if mode in ['lighting','polish']:
  if mode=='polish': save('scene/checkpoints/03_grade.blend')
  for i in [57,182,284,412,552,637,705,801]:
   S.frame_set(i)
   render_still(f'previews/{mode}_{i:04d}.png',S.camera,960,9)
