"""Shared scene, geometry and keyframe tools. Coordinates in m, +Y north, +Z up."""
import os,sys,bpy,bmesh,time,random,math,json,shutil
from pathlib import Path
from math import *
from mathutils import Vector as V,Matrix,Euler
ROOT=Path(__file__).resolve().parents[1]
os.chdir(ROOT)
random.seed(4617)
U=random.uniform; pick=random.choice; rand=random.random
args=sys.argv[sys.argv.index('--')+1:] if '--' in sys.argv else []
mode=args[0] if args else 'block'
clay=mode=='block'
bpy.ops.wm.read_factory_settings(use_empty=True)
S=bpy.context.scene; D=bpy.data; S.name='Duxia | The First Reader'
R=S.render; R.engine='BLENDER_EEVEE'; R.threads_mode='FIXED';R.threads=4
R.resolution_percentage=100; R.resolution_x=960; R.resolution_y=540;R.fps=24;R.image_settings.file_format='PNG';R.image_settings.color_mode='RGB';R.image_settings.compression=15
R.use_motion_blur=False; S.eevee.taa_render_samples=8;S.eevee.taa_samples=8
S.world=D.worlds.new('Nacre • over the flood');S.world.use_nodes=True
S.view_settings.view_transform='AgX';S.view_settings.look='AgX - Medium High Contrast'
S.unit_settings.system='METRIC';S.frame_start=1;S.frame_end=840
bpy.context.preferences.filepaths.save_version=0
C={}
for c in 'ARCHITECTURE LANDSCAPE WATER ALTAR CHARACTERS MAGIC LIGHTS CAMERAS'.split():
 C[c]=D.collections.new(c);S.collection.children.link(C[c])
def sub(parent,child):
 if child not in C:
  C[child]=D.collections.new(child);C[parent].children.link(C[child])
 return child
def obj(name,data,c='ARCHITECTURE',p=(0,0,0),parent=None):
 o=D.objects.new(name,data);C[c].objects.link(o);o.parent=parent;o.location=p
 if data==None:o.empty_display_size=.22
 return o
def empty(name,c,p=(0,0,0),parent=None):
 return obj(name,None,c,p,parent)
def aim(o,t):o.rotation_euler=(V(t)-o.location).to_track_quat('-Z','Y').to_euler()
def cam(name,p,t,lens):
 d=D.cameras.new(name);o=obj(name,d,'CAMERAS',p);aim(o,t)
 d.lens=lens;d.clip_start=.034;d.clip_end=1800;d.display_size=.45;return o
def light(name,p,color,power,rad=1,kind='POINT',t=None,shadow=True):
 d=D.lights.new(name,kind);o=obj(name,d,'LIGHTS',p)
 d.color=color;d.energy=power;d.use_shadow=shadow
 if kind=='AREA':d.shape='DISK';d.size=rad
 elif kind=='SUN':d.angle=rad
 else:d.shadow_soft_size=rad
 if t is not None:aim(o,t)
 return o
def key(o,prop,pairs):
 for frame,value in pairs:
  setattr(o,prop,value);o.keyframe_insert(data_path=prop,frame=frame)
def save(path):
 path=Path(path).absolute()
 if path.exists():
  archive=Path('scene/checkpoints')/(path.stem+'_'+str(time.time_ns())+'.blend')
  shutil.copyfile(path,archive)
 S.frame_set(1)
 bpy.ops.wm.save_as_mainfile(filepath=str(path),compress=True,relative_remap=True)
def stats():
 count={}
 for o in S.objects:
  if o.type=='MESH':count[o.data.name]=sum(len(f.vertices)-2 for f in o.data.polygons) if o.data.name not in count else count[o.data.name]
 print('OBJECTS',len(S.objects),'UNIQUE MESH TRIANGLES',sum(count.values()),'INSTANCED MESH TRIANGLES',sum(count.get(o.data.name,0) for o in S.objects if o.type=='MESH'),flush=True)
def bevel(o,b,seg=2):
 if b>0:
  m=o.modifiers.new('Worn edges','BEVEL');m.width=b;m.segments=seg;m.limit_method='ANGLE';m.angle_limit=.57;m.harden_normals=True
 return o
def unit(v):return V(v).normalized()
def cross(a,b):return V(a).cross(V(b))
def circle(r,z=0,n=64,start=0,end=tau,center=(0,0)):
 return [(center[0]+r*cos(start+(end-start)*i/n),center[1]+r*sin(start+(end-start)*i/n),z) for i in range(n+int(abs(end-start)<tau-.0001))]
def curve(name,paths,m,r,c,parent=None,cyc=False,res=1):
 d=D.curves.new(name,'CURVE');d.dimensions='3D';d.resolution_u=2;d.bevel_depth=r;d.bevel_resolution=res;d.materials.append(m)
 for path in paths:
  if len(path)<2:continue
  s=d.splines.new('POLY');s.points.add(len(path)-1);s.points.foreach_set('co',[x for p in path for x in (*p,1)]);s.use_cyclic_u=cyc
 return obj(name,d,c,parent=parent)
class Geo:
 # Build logically grouped editable meshes. Per-corner parametrization via warp.
 def __init__(self,warp=None):
  self.v=[];self.f=[];self.idx=[];self.mats=[];self.smooth=[];self.warp=warp
 def add(self,points,faces,m,smooth=False):
  start=len(self.v)
  self.v.extend([self.warp(*p) for p in points] if self.warp else points)
  if m not in self.mats:self.mats.append(m)
  ix=self.mats.index(m)
  self.f.extend([tuple(j+start for j in face) for face in faces]);self.idx.extend([ix]*len(faces));self.smooth.extend([smooth]*len(faces))
 def face(self,p,m):self.add(p,[tuple(range(len(p)))],m)
 def skins(self,rings,m,closed=True,caps=True,smooth=False):
  k=len(rings[0]);end=(len(rings)-1)*k
  faces=[(j+i,j+(i+1)%k,j+(i+1)%k+k,j+i+k) for j in range(0,end,k) for i in range(k-int(not closed))]
  if caps:faces.extend([tuple(reversed(range(k))),tuple(range(end,end+k))])
  self.add([p for row in rings for p in row],faces,m,smooth)
 def box(self,p,d,m,a=0):
  x,y,z=p;w,b,h=[v*.5 for v in d];u=cos(a);v=sin(a)
  self.skins([[(x+u*i-v*j,y+v*i+u*j,z+k) for i,j in ((-w,-b),(w,-b),(w,b),(-w,b))] for k in (-h,h)],m)
 def cyl(self,p,r,h,m,n=12,r2=None,a=0,smooth=False):
  x,y,z=p
  self.skins([[(x+ra*cos(tau*i/n+a),y+ra*sin(tau*i/n+a),z+k) for i in range(n)] for k,ra in [(-h*.5,r),(h*.5,r if r2 is None else r2)]],m,smooth=smooth)
 def lathe(self,p,profile,m,n=32,smooth=False,a=0):
  x,y,z=p
  self.skins([[(x+r*cos(tau*i/n+a),y+r*sin(tau*i/n+a),z+k) for i in range(n)] for k,r in profile],m,smooth=smooth)
 def ball(self,p,d,m,n=12,k=8):
  x,y,z=p;w,b,h=d
  self.skins([[(x+w*cos(phi)*cos(tau*i/n),y+b*cos(phi)*sin(tau*i/n),z+h*sin(phi)) for i in range(n)] for phi in [-1.568+3.136*j/k for j in range(k+1)]],m,smooth=True)
 def rod(self,p,q,r,m,n=7,r2=None,smooth=False):
  p,q=V(p),V(q);w=(q-p).normalized();u=w.orthogonal().normalized();v=w.cross(u)
  dirs=[cos(tau*i/n)*u+sin(tau*i/n)*v for i in range(n)]
  self.skins([[tuple(a+b*d) for d in dirs] for a,b in [(p,r),(q,r if r2 is None else r2)]],m,smooth=smooth)
 def line(self,path,r,m,n=6,closed=False):
  for a,b in zip(path,path[1:]+path[:int(closed)]):self.rod(a,b,r,m,n)
 def ring(self,p,r,t,m,n=48,k=6):
  x,y,z=p
  self.skins([[(x+(r+t*cos(tau*j/k))*cos(i*tau/n),y+(r+t*cos(tau*j/k))*sin(i*tau/n),z+t*sin(tau*j/k)) for j in range(k)] for i in range(n+1)],m,caps=False,smooth=True)
 def emit(self,name,c='ARCHITECTURE',parent=None,b=0,p=(0,0,0),seg=2):
  if not self.v:return None
  d=D.meshes.new(name);d.from_pydata(self.v,[],self.f)
  for m in self.mats:d.materials.append(m)
  d.polygons.foreach_set('material_index',self.idx);d.polygons.foreach_set('use_smooth',self.smooth)
  d.update()
  return bevel(obj(name,d,c,p,parent),b,seg)
def render_still(path,o,w,samples=5):
 S.camera=o;R.resolution_x=w;R.resolution_y=w*9//16;S.eevee.taa_render_samples=samples;R.filepath=str(Path(path).absolute())
 bpy.ops.render.render(write_still=True)
