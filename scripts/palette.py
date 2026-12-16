from core import *
def flat(name,rgb,rough=.64,metal=0.0):
 m=D.materials.new(name);m.diffuse_color=(*rgb,1);m.use_nodes=True
 pr=m.node_tree.nodes.get('Principled BSDF')
 pr.inputs['Base Color'].default_value=(*rgb,1)
 pr.inputs['Roughness'].default_value=rough
 pr.inputs['Metallic'].default_value=metal
 return m
if clay:
 stone=flat('Plaster',(.72,.68,.6));edge=flat('Papier',(.84,.82,.75));shade=flat('Graphite',(.28,.31,.36));floor=flat('Paving',(.65,.6,.55));water=flat('Resin',(.13,.22,.28),.24,.27);base=flat('Base',(.41,.37,.34));roof=flat('Gesso',(.5,.47,.44))
def node(t,name,x=0,y=0):
 n=t.nodes.new(name);n.location=(x,y);return n
def plug(t,src,dst):
 if hasattr(src,'node'):t.links.new(src,dst)
 else:dst.default_value=src
def op(t,kind,a,b,x=0,y=0,clamp=False):
 n=node(t,'ShaderNodeMath',x,y);n.operation=kind;n.use_clamp=clamp
 plug(t,a,n.inputs[0]);plug(t,b,n.inputs[1]);return n.outputs[0]
def vec(t,kind,a,b,x=0,y=0):
 n=node(t,'ShaderNodeVectorMath',x,y);n.operation=kind
 plug(t,a,n.inputs[0]);plug(t,b,n.inputs[3 if kind=='SCALE' else 1]);return n.outputs[1 if kind=='DOT_PRODUCT' else 0]
def mix(t,a,b,f,x=0,y=0,kind='MIX'):
 n=node(t,'ShaderNodeMix',x,y);n.data_type='RGBA';n.blend_type=kind
 for i,v in [(0,f),(6,a),(7,b)]:plug(t,v,n.inputs[i])
 return n.outputs[2]
def ramp(t,v,stops,x=0,y=0):
 n=node(t,'ShaderNodeValToRGB',x,y);r=n.color_ramp
 r.elements.remove(r.elements[1])
 for i,(p,c) in enumerate(stops):
  e=r.elements.new(p) if i else r.elements[0];e.position=p;e.color=(*c,1)
 plug(t,v,n.inputs[0]);return n.outputs[0]
def noise(t,v,k,det,x=0,y=0,rough=.63):
 n=node(t,'ShaderNodeTexNoise',x,y);plug(t,v,n.inputs['Vector'])
 n.inputs['Scale'].default_value=k;n.inputs['Detail'].default_value=det;n.inputs['Roughness'].default_value=rough
 return n.outputs[0]
def img(t,path):
 return D.images.load(str((ROOT/'assets/textures'/path).absolute()),check_existing=True)
def emit(name,col,strength):
 m=D.materials.new(name);m.use_nodes=True;m.diffuse_color=(*[min(1,j*strength) for j in col],1)
 t=m.node_tree;t.nodes.clear();a=node(t,'ShaderNodeEmission');a.inputs[0].default_value=(*col,1);a.inputs[1].default_value=strength
 t.links.new(a.outputs[0],node(t,'ShaderNodeOutputMaterial',270,0).inputs[0])
 return m
def shader(m):return next(n for n in m.node_tree.nodes if n.type=='EMISSION')
def patina(name,c1,c2,k=.6,rough=.69,metal=0,b=.025,tex=None,tile=4,local=False):
 m=flat(name,c1,rough,metal);t=m.node_tree;pr=t.nodes.get('Principled BSDF');pr.location=(430,400);t.nodes.get('Material Output').location=(760,400)
 co=node(t,'ShaderNodeTexCoord',-1250,310).outputs['Object'] if local else node(t,'ShaderNodeNewGeometry',-1250,310).outputs['Position']
 nv=noise(t,co,k,5,-990,450,.7)
 col=ramp(t,nv,[(.24,c1),(.77,c2)],-700,450)
 if tex:
  tc=vec(t,'SCALE',co,1/tile,-1020,-30)
  def photo(s,y):
   n=node(t,'ShaderNodeTexImage',-670,y);n.image=img(t,tex+'_'+s+'_1k.jpg');n.projection='BOX';n.projection_blend=.19
   if s=='disp':n.image.colorspace_settings.name='Non-Color'
   t.links.new(tc,n.inputs['Vector']);return n.outputs[0]
  col=mix(t,photo('albedo' if tex=='brown_leather' else 'diff',50),col,1,-20,310,'MULTIPLY')
  heights=photo('disp',-300)
 else:heights=noise(t,co,k*6,4,-470,-100,.63)
 t.links.new(col,pr.inputs['Base Color'])
 if b:
  bb=node(t,'ShaderNodeBump',160,-120);bb.inputs['Strength'].default_value=.58;bb.inputs['Distance'].default_value=b
  t.links.new(heights,bb.inputs['Height']);t.links.new(bb.outputs[0],pr.inputs['Normal'])
 t.links.new(op(t,'ADD',op(t,'MULTIPLY',nv,.46,-200,680),rough-.23,135,690),pr.inputs['Roughness'])
 return m
def lake():
 m=flat('Water | wind comb',(.205,.263,.31),.077,.81);t=m.node_tree;pr=t.nodes.get('Principled BSDF');pr.inputs['IOR'].default_value=1.36
 v=node(t,'ShaderNodeNewGeometry',-1290,350).outputs[0]
 offset=node(t,'ShaderNodeVectorMath',-1040,350);offset.operation='ADD';t.links.new(v,offset.inputs[0])
 key(offset.inputs[1],'default_value',[(1,(0,0,0)),(841,(.7,3.2,.1))])
 v=offset.outputs[0]
 h1=noise(t,vec(t,'MULTIPLY',v,(.38,2.6,1),-820,350),1.87,3,-630,350)
 h2=noise(t,vec(t,'MULTIPLY',v,(.21,.48,1),-820,-90),.69,4,-630,-90)
 h=op(t,'ADD',op(t,'MULTIPLY',h1,.22,-410,300),h2,-355,-20)
 bb=node(t,'ShaderNodeBump',-150,-5);bb.inputs['Strength'].default_value=.65;bb.inputs['Distance'].default_value=.072
 t.links.new(h,bb.inputs['Height']);t.links.new(bb.outputs[0],pr.inputs['Normal'])
 return m
if not clay:
 stone=patina('Abbey | hewn ashlar',(.32,.36,.42),(1.25,1.15,.96),.34,b=.11,tex='medieval_blocks_03',tile=4.7)
 edge=patina('Ivory limestone',(.108,.103,.10),(.5,.462,.365),1.53,b=.042)
 shade=patina('Recess | leaded glass',(.009,.018,.03),(.065,.103,.125),2,.32,.42,.01)
 base=patina('Foundation | old rampart',(.29,.35,.42),(.98,1.08,1.15),.44,b=.185,tex='castle_brick_01',tile=3.35)
 roof=patina('Roof | dusk slates',(.07,.11,.18),(.29,.41,.51),.54,.48,.19,.095,'roof_slates_02',4.7)
 floor=patina('Wet paving',(.265,.26,.235),(.87,.87,.86),.65,.39,.14,.055,'slate_floor_02',3)
 basalt=patina('Black basalt',(.023,.023,.027),(.113,.127,.125),3.5,.48,.18,.019)
 brass=patina('Excavated gold',(.16,.05,.009),(.82,.46,.131),13.4,.32,.79,.0014,local=True)
 bronze=patina('Aged copper',(.022,.047,.051),(.306,.136,.048),3.3,.41,.65,.006)
 iron=flat('Hammered iron',(.022,.024,.032),.391,.684)
 gild=flat('Burnished highlights',(.92,.55,.167),.245,.81)
 crimson=patina('Oxblood damask',(.029,.0018,.006),(.27,.016,.026),2.4,.72,.07,.003)
 water=lake();fire=emit('Honey flame',(1,.35,.064),8)
 windows=[]
 for i,(s,col) in enumerate([(0.13,(.59,.45,.34)),(.51,(.96,.46,.16)),(1.55,(1,.47,.173)),(3.1,(1,.535,.196)),(5.1,(1,.64,.31)),(.53,(.38,.55,.69))]):
  m=emit('Vigil · '+str(i),col,s);windows.append(m)
  t=m.node_tree;pos=node(t,'ShaderNodeNewGeometry',-967,323).outputs[0]
  stain=noise(t,pos,2.4,4,-724,410)
  lightmap=ramp(t,stain,[(.22,(.092,.064,.054)),(.48,(.63,.425,.27)),(.73,(1.33,1.27,1.04))],-481,424)
  t.links.new(mix(t,lightmap,(*col,1),1,-202,268,'MULTIPLY'),shader(m).inputs[0])
  key(shader(m).inputs[1],'default_value',[(1,s),(24*(30.6+.135*i),s),(24*(30.99+.135*i),.03 if i!=1 else .42)])
 def lum():return random.choices([shade]+windows,[36,15,13,12,12,6,6])[0]
