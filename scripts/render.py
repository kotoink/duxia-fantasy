"""Run from project/ with Blender. Set Blender --python-exit-code 1. Uses external lightweight validation helper."""
import os,sys,json,subprocess,bpy,time,shutil,argparse
from pathlib import Path
p=argparse.ArgumentParser()
p.add_argument('--mode',choices=['test','run','reopen'],default='test')
p.add_argument('--tag',default='H');p.add_argument('--width',type=int,default=1920)
p.add_argument('--samples',type=int,default=24);p.add_argument('--shot')
p.add_argument('--start',type=int);p.add_argument('--end',type=int)
p.add_argument('--frames',type=int,nargs='*')
a=p.parse_args(sys.argv[sys.argv.index('--')+1:])
s=bpy.context.scene;r=s.render
assert Path.cwd()==Path(__file__).resolve().parents[1]
s.eevee.taa_render_samples=a.samples
r.resolution_x=a.width;r.resolution_y=a.width*9//16;r.resolution_percentage=100
r.image_settings.file_format='PNG';r.image_settings.compression=15;r.image_settings.color_mode='RGB';r.image_settings.color_depth='8'
r.threads_mode='FIXED';r.threads=4
assert s.view_layers[0].use_pass_normal and s.view_layers[0].use_pass_z
sh=json.load(open('config/shots.json'))[:-1]
outs=Path('renders') if a.mode=='run' else Path('previews')/('timing_'+a.tag if a.mode=='test' else 'reopen')
outs.mkdir(parents=True,exist_ok=True)
if a.frames:frames=a.frames
elif a.mode=='test':frames=[f for first in (51,176,299,410,546,772) for f in range(first,first+5)]
else:
 frames=[k for t in sh if a.shot is None or a.shot==t['shot_id'] for k in range(t['first'],t['last']+1) if (a.start or 1)<=k<=(a.end or 840)]
if a.mode=='run' and len(frames)>120:raise SystemExit('Use slices of at most 120 frames.')
f=s.compositing_node_group.nodes['GEOMETRY'];f.mute=False;f.file_name='pass_####'
tmp=(outs/'staging').absolute();tmp.mkdir(exist_ok=True);f.directory=str(tmp)
r.filepath=str(tmp/'color.png')
print('RENDER',bpy.app.version_string,bpy.context.preferences.system.gpu_backend,'threads',r.threads,'settings',vars(a),flush=True)
for i in bpy.data.images:
 if i.source=='FILE' and not i.packed_file:assert Path(bpy.path.abspath(i.filepath)).is_file(),i.filepath
print('ASSETS OK',len([i for i in bpy.data.images if i.source=='FILE']),flush=True)
helper=subprocess.Popen(['.venv/bin/python','-u','scripts/channels.py'],stdin=subprocess.PIPE,stdout=subprocess.PIPE,text=True)
def channel(task):
 helper.stdin.write(json.dumps(task)+'\n');helper.stdin.flush()
 v=helper.stdout.readline()
 if not v:raise RuntimeError('EXR helper failed')
 return json.loads(v)
try:
 for k in frames:
  if shutil.disk_usage('.').free<5*1024**3:raise RuntimeError('Disk guard')
  t=next(x for x in sh if x['first']<=k<=x['last']);start=time.monotonic()
  shot=t['shot_id'];prefix=outs/shot
  if a.mode=='run':
   schedules=json.load(open('config/project.json'))['samples_by_frame']
   a.samples=next(q[2] for q in schedules if q[0]<=k<=q[1])
   s.eevee.taa_render_samples=a.samples
  for kind in ['rgb','depth','normal','raw']:(prefix/kind).mkdir(parents=True,exist_ok=True)
  filenames={kind:str(prefix/kind/(('%04d'%k)+('.exr' if kind=='raw' else '.png'))) for kind in ['rgb','depth','normal','raw']}
  job=dict(frame=k,shot=shot,files=filenames,size=[r.resolution_x,r.resolution_y],temp=str(tmp),samples=a.samples,camera=t['camera'],time_sec=(k-1)/24)
  if any(Path(file).exists() for file in filenames.values()):
   if channel(dict(**job,check=True))['valid']:
    print('RESUME verified',shot,k,flush=True);continue
   lost=outs/'incomplete'/str(time.time_ns());lost.mkdir(parents=True)
   for name,file in filenames.items():
    if Path(file).exists():shutil.move(file,str(lost/(name+Path(file).suffix)))
  s.frame_set(k)
  assert s.camera.name==t['camera'],s.camera.name
  for staged in [tmp/'color.png',tmp/f'pass_{k:04d}.exr']:
   if staged.exists():staged.unlink()
  bpy.ops.render.render(write_still=True)
  rendered=time.monotonic()-start
  result=channel(job)
  assert result['valid']
  job.pop('temp');dt=time.monotonic()-start
  rec=dict(**job,**result,render_seconds=round(rendered,4),seconds=round(dt,4),completed=time.time())
  with open(outs/'frame_manifest.jsonl','a') as out:out.write(json.dumps(rec,ensure_ascii=False)+'\n')
  print('READY',k,shot,round(dt,3),'percentiles',rec['qz'],'MiB',round(sum(rec['bytes'].values())/2**20,2),flush=True)
finally:
 helper.stdin.close();helper.wait()
