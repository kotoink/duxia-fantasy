from core import *
from plan import *
from palette import *
def at(p,z):return V((p[0]+p[2]*(z-2)/27,p[1],z))
def surface(a,b):
 # Local X along facade and negative Y toward air, Z in metres
 length=(at(b,2)-at(a,2)).length; inward=unit(cross((0,0,1),at(b,2)-at(a,2)))
 def transform(x,y,z):return tuple(at(a,z).lerp(at(b,z),x/length+.5)+inward*y)
 return length,transform
def shell():
 for title,wing,H in wings:
  c=sub('ARCHITECTURE',title)
  g=Geo();p=outline(wing)
  g.face([at(v,H) for v in p],roof)
  g.face([at(v,1.8) for v in p[::-1]],stone)
  for style,pts in wing:
   for a,b in zip(pts,pts[1:]):
    height=H-5.3 if style=='joint' else H
    w,func=surface(a,b);g.warp=func
    g.face([(-w/2,0,1.8),(w/2,0,1.8),(w/2,0,H),(-w/2,0,H)],shade if style in ['inclined','upright','joint'] else stone)
    g.box((0,-.12,2.45),(w+.045,.64,1.05),base)
    for i in range(1,5):
     z=2+i*(height-2)/5
     g.box((0,-.15,z),(w+.09,.54,.24),edge)
    for z,h,d,m in [(height-.5,.55,.8,stone),(height,.32,1.05,edge),(height+.25,.22,.86,stone)]:
     g.box((0,-.10,z),(w+.085,d,h),m)
    for x in [-.5,0] if style in ['inclined','upright'] else [-.5]:
     g.box((x*w,-.34,(height+2)/2),(.24 if x==0 else .39,.68,height-2),edge)
    if not clay:
     from gothic import bay
     bay(func,w,height,style,c)
  g.emit(title+' | folded shell, page fins',c)
 # Two smaller links, one atrium.
 g=Geo();g.box((-54,62.7,11),(11,21,18),stone);g.box((23,90,12),(28,10,14),stone)
 g.box((-54,62.7,20),(11.6,21.6,.44),edge);g.box((23,90,19),(28.6,10.6,.44),edge)
 g.box((0,25,7.6),(19,34,12),stone);g.emit('Courtyard • three connections')


 g=Geo();g.skins([[(-w,y,z),(w,y,z),(w,40,z),(-w,40,z)] for z,w,y in [(2,11.4,8.8),(20,13.5,8)]],shade)
 g.box((0,23,20.32),(27.8,31,.64),edge)
 for sign in [-1,1]:g.rod((sign*11.4,8.7,2),(sign*13.5,7.92,20.4),.55,edge,8)
 if clay:
  for i in range(-6,7):g.box((i*1.85,7.91,13.5),(.13,.22,12.8),edge)
  g.box((0,7.6,9),(7,.6,4),base)
 g.emit('Spine • trapezoid entrance')
 g=Geo();g.box((0,5,4.47),(27,27,5.06),base);g.box((0,4.05,6.87),(27.7,25.1,.26),floor)
 for i in range(30):
  top=2+(i+1)/6
  y=-23.5+(i+.5)*.5
  g.box((0,y,(top+1.9)/2),(24,.5,top-1.9),stone)
  g.box((0,y-.012,top-.04),(24.25,.538,.08),floor)
 for side in [-1,1]:
  x=12.48*side
  for i in range(15):
   g.box((x,-23+i,2+(i+1)/6),(.97,1,(i+1)/3),stone)
  for a,h,m in [(.05,.81,stone),(.87,.16,edge)]:
   g.skins([[(x+dx,y,z+z0) for dx,y,z in [(-.56,-23.5,2),(.56,-23.5,2),(.56,-8.5,7),(-.56,-8.5,7)]] for z0 in [a,a+h]],m)
  g.box((side*13.3,-.6,7.5),(.97,15.85,1.0),base)
  g.box((side*13.3,-.6,8.02),(1.2,16,.18),edge)
 g.emit('Stereobate • thirty treads','ARCHITECTURE',b=.022,seg=1)
def quay():
 g=Geo();g.box((0,42.5,.16),(158,143,3.46),base);g.box((0,42.5,1.9),(158.6,143.6,.2),floor)
 for i in [-1,1]:
  g.box((79.22*i,42.5,.6),(.3,143,.5),edge)
  g.box((0,42.5+71.65*i,.6),(158.5,.3,.42),edge)
 g.emit('Island • stone revetment','LANDSCAPE',b=.065)
 g=Geo();g.face([(-700,-700,0),(700,-700,0),(700,700,0),(-700,700,0)],water);g.emit('Lethe • lake and canal','WATER')
 for side in (-1,1):
  x=side*21;g=Geo()
  for i in range(32):
   y0=-54+i*25/32;y1=y0+25/32
   def arc(y):return 1-((y+41.5)/12.5)**2
   g.skins([[(x+u,y,z1+arc(y)*d) for u,y in [(-4,y0),(4,y0),(4,y1),(-4,y1)]] for z1,d in [(-.85,3.4),(2,1.24)]],stone)
   for off in (-3.92,3.92):
    g.rod((x+off,y0,3.02+arc(y0)*1.24),(x+off,y1,3.02+arc(y1)*1.24),.123,edge,8)
    g.rod((x+off,y0,2+arc(y0)*1.24),(x+off,y1,2+arc(y1)*1.24),.23,edge,8)
    if i%2==0:
     g.cyl((x+off,y0,2.5+arc(y0)*1.24),.16,1.14,edge,8)
     g.ball((x+off,y0,3.14+arc(y0)*1.24),(.16,.16,.19),edge,7,4)
  g.box((x,-60,.15),(10,12.4,3.7),base)
  g.box((x,-60,1.85),(10.3,12.4,.3),floor)
  g.emit('Jade crossing • '+str(side),'LANDSCAPE')
def views():
 return {
 'front':cam('Survey | South',(2,-187,17),(0,15,19),35),
 'left':cam('Survey | West',(-207,-55,63),(0,40,14),32),
 'right':cam('Survey | East',(207,-55,52),(0,40,12),32),
 'rear':cam('Survey | North',(-41,297,57),(0,58,14),36),
 'aerial':cam('Survey | Plan',(18,-74,292),(0,27,3),28)}
def blockout():
 S.world.node_tree.nodes.get('Background').inputs[0].default_value=(.55,.64,.75,1)
 light('White key',(-64,-45,95),(1,.87,.74),3.1,.16,'SUN',(0,30,2))
 S.eevee.use_fast_gi=True
 S.eevee.fast_gi_distance=4
 shell();quay();v=views();S.camera=v['front'];stats()
 save('scene/checkpoints/01_massing.blend')
 for name,o in v.items():render_still('previews/block_'+name+'.png',o,880,6)
