from core import *
from palette import *
def twilight():
 t=S.world.node_tree;t.nodes.clear()
 v=node(t,'ShaderNodeTexCoord',-1800,220).outputs[0]
 n=node(t,'ShaderNodeTexEnvironment',-1460,650);n.image=img(t,'qwantani_dusk_2_puresky_2k.exr');plug(t,v,n.inputs[0])
 z=vec(t,'DOT_PRODUCT',v,(0,0,1),-1520,180)
 sky=ramp(t,z,[(0,(.704,.875,1.159)),(.133,(.331,.511,.819)),(.48,(.066,.166,.42)),(.82,(.038,.073,.161))],-1070,660)
 bg=mix(t,sky,n.outputs[0],.78,-610,655,'MULTIPLY')
 cloud=noise(t,vec(t,'MULTIPLY',v,(2.5,3.6,7.7),-1490,-120),2.19,8,-1240,-120,.66)
 density=ramp(t,cloud,[(.27,(.084,.094,.135)),(.483,(.23,.32,.386)),(.54,(.638,.72,.77)),(.614,(1,1,1))],-947,120)
 storm=mix(t,bg,density,1,-318,474,'MULTIPLY')
 dot=vec(t,'DOT_PRODUCT',v,tuple(unit((-.123,1,.262))),-1190,-620)
 sky_lobe=op(t,'POWER',op(t,'MAXIMUM',dot,0,-910,-430),39,-715,-322)
 moon=op(t,'GREATER_THAN',dot,.99868,-712,-554)
 halo=op(t,'POWER',op(t,'MAXIMUM',dot,0,-910,-724),520,-708,-760)
 core=op(t,'ADD',op(t,'MULTIPLY',moon,4,-380,-460),op(t,'ADD',sky_lobe,halo,-376,-212),-158,-166)
 disc=vec(t,'SCALE',(.85,.924,1.05),core,64,-108)
 shroud=mix(t,disc,density,.82,280,-65,'MULTIPLY')
 color=mix(t,storm,shroud,1,556,334,'ADD')
 world=node(t,'ShaderNodeBackground',812,384);world.inputs[1].default_value=.39
 t.links.new(color,world.inputs[0]);t.links.new(world.outputs[0],node(t,'ShaderNodeOutputWorld',1113,359).inputs[0])
 light('Silver | moonlight',(-72,30,84),(.523,.721,1),2.17,.117,'SUN',(0,0,0))
 light('Blue | sky',(37,-52,38),(.48,.63,1),.62,.24,'SUN',(0,20,12),False)
 R.film_transparent=False;S.view_settings.exposure=-.49
 S.eevee.use_fast_gi=True;S.eevee.fast_gi_method='AMBIENT_OCCLUSION_ONLY';S.eevee.fast_gi_distance=2.5
 S.eevee.use_raytracing=True;S.eevee.ray_tracing_method='SCREEN'
 rt=S.eevee.ray_tracing_options;rt.resolution_scale='2';rt.screen_trace_quality=.51;rt.trace_max_roughness=.42
 p=D.lightprobes.new('Lake | planar','PLANE');p.influence_distance=1.6;p.clip_start=.076
 probe=obj('Still water | plane',p,'WATER',(0,5,.012));probe.scale=(234,239,1);probe.hide_render=True;probe.hide_viewport=True
def composite():
 L=bpy.context.view_layer;L.use_pass_position=True;L.use_pass_z=True;L.use_pass_normal=True
 t=S.compositing_node_group=D.node_groups.new('Print | lamp bloom · aerial perspective','CompositorNodeTree')
 t.interface.new_socket(name='Image',in_out='OUTPUT',socket_type='NodeSocketColor')
 r=node(t,'CompositorNodeRLayers',-960,340);output=node(t,'NodeGroupOutput',1080,371)
 f=node(t,'CompositorNodeOutputFile',-430,-400);f.name='GEOMETRY';f.label='Sensor • Z and XYZ • 32f'
 f.directory='//../previews/inspection';f.file_name='geometry_####';f.format.file_format='OPEN_EXR_MULTILAYER';f.format.color_depth='32';f.format.exr_codec='ZIP'
 for name,tp in [('Depth','FLOAT'),('Normal','VECTOR')]:
  f.file_output_items.new(tp,name);t.links.new(r.outputs[name],f.inputs[name])
 f.mute=True
 # Extinction on geometry only. Clear sky is supplied by the world.
 z=r.outputs['Depth'];d=op(t,'MULTIPLY',z,-.00139,-694,8);d.node.name='Extinction'
 trans=op(t,'POWER',2.7182818,d,-477,24)
 hit=op(t,'LESS_THAN',z,1600,-453,-162)
 haze=op(t,'MULTIPLY',op(t,'SUBTRACT',1,trans,-251,34),hit,-40,5)
 fog=mix(t,r.outputs[0],(.062,.122,.18,1),haze,154,236)
 # Render-position pass for a thin irregular bank of mist above the water.
 pos=r.outputs['Position']
 height=vec(t,'DOT_PRODUCT',pos,(0,0,1),-962,-1009)
 bank=op(t,'SUBTRACT',1,op(t,'MULTIPLY',height,.073,-703,-951),-491,-833,True)
 nf=noise(t,vec(t,'MULTIPLY',pos,(.041,.034,.221),-714,-1302),1,4,-438,-1209)
 dist=op(t,'MULTIPLY',z,.00457,-637,-659,True)
 varying=op(t,'POWER',nf,2.1,-193,-970)
 falloff=op(t,'MULTIPLY',bank,dist,-192,-747)
 fogfactor=op(t,'MULTIPLY',op(t,'MULTIPLY',falloff,varying,9,-719),hit,219,-484)
 fog=mix(t,fog,(.14,.227,.311,1),fogfactor,452,188)
 g=node(t,'CompositorNodeGlare',750,396);g.inputs['Type'].default_value='Fog Glow';g.inputs['Strength'].default_value=.54;g.inputs['Threshold'].default_value=.7;g.inputs['Size'].default_value=.59
 t.links.new(fog,g.inputs[0]);t.links.new(g.outputs[0],output.inputs[0])
