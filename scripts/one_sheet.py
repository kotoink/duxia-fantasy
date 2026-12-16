"""A portrait publicity shot. Run in an unsaved copy of the locked world. It is outside the film timeline."""
import bpy,math,sys
from mathutils import Vector
from pathlib import Path
s=bpy.context.scene
d=bpy.data
r=s.render
s.frame_set(53)
for m in list(s.timeline_markers):s.timeline_markers.remove(m)
s.compositing_node_group.nodes['GEOMETRY'].mute=True
o=d.objects['Survey | South'];s.camera=o
o.location=(21.2,-199,9.25)
o.rotation_euler=(Vector((0,0,26.0))-o.location).to_track_quat('-Z','Y').to_euler()
o.data.lens=29.8
o.data.sensor_fit='AUTO'
# The circular disc, arch and ribbon of light follow a single optical axis.
bpy.context.view_layer.update()
master=d.objects['Aperture • apotheosis']
master.animation_data_clear()
aim=Vector((0,.255*36/29.8,-1))
delta=o.rotation_euler.to_matrix()@aim
master.location=o.location+delta*278
master.rotation_euler=o.rotation_euler
master.scale=(43.3,)*3
for k,rot in [('Heaven | revolving script',(.0,.0,.19635)),('Heaven | ecliptic',(.03,.0,-.2618)),('The witness | awaken',(0,0,0))]:
 ob=d.objects[k];ob.animation_data_clear();ob.rotation_euler=rot
 if k.startswith('The witness'):ob.scale=(1.,.944,1.)
d.objects['The witness | awaken'].location.z=.083
# Put the moon inside the iris.
for n in s.world.node_tree.nodes:
 if n.type=='VECT_MATH' and n.operation=='DOT_PRODUCT' and n.inputs[1].default_value[1]>.8:
  n.inputs[1].default_value=delta.normalized()
  print('moondirection',tuple(n.inputs[1].default_value))
 if n.type=='MATH' and n.operation=='GREATER_THAN' and n.inputs[1].default_value>.99:
  n.inputs[1].default_value=.999519
 if n.type=='BACKGROUND':n.inputs[1].default_value=.22
def emitter(name,tone,intensity):
 m=d.materials.new(name);m.use_nodes=True;tr=m.node_tree;tr.nodes.clear()
 n=tr.nodes.new('ShaderNodeEmission');n.inputs[0].default_value=(*tone,1);n.inputs[1].default_value=intensity
 tr.links.new(n.outputs[0],tr.nodes.new('ShaderNodeOutputMaterial').inputs[0]);return m
g=emitter('Aged ormolu',(1,.526,.156),1.29)
br=emitter('Folded light',(1,.696,.285),1.86)
red=emitter('Garnet',(.72,.036,.017),.54)
dim=emitter('Tarnished',(.99,.486,.151),.51)
for v in master.children_recursive:
 if v.type not in ['CURVE','MESH']:continue
 print('component',v.name,[mat.name for mat in v.data.materials])
 for i,slot in enumerate(v.material_slots):
  slot.link='OBJECT'
  slot.material=red if 'pupil' in v.name else br if 'open eye' in v.name else g if 'Iris' in v.name or 'alphabet' in v.name or 'fine indices' in v.name else dim
draft='--draft' in sys.argv
r.resolution_percentage=100;r.resolution_x=600 if draft else 1600;r.resolution_y=r.resolution_x*3//2
s.eevee.taa_render_samples=10 if draft else 40
r.threads_mode='FIXED';r.threads=4;r.use_overwrite=True;r.image_settings.file_format='PNG';r.image_settings.color_mode='RGB';r.image_settings.color_depth='8'
r.filepath=str(Path('previews/onesheet_'+('study' if draft else 'plate')+'.png').absolute())
s.view_settings.exposure=-.32
bpy.ops.render.render(write_still=True)
