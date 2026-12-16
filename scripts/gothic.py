from core import *
from palette import *
# Pointed two-centred tracery. Front faces local -Y.
def lancet(x,y,z,w,h,k=6):
 r=w*.5;rise=min(h*.51,r*1.58)
 def pt(t):return (x+r*(-1+1.38*(1-cos(t))),y,z+h-rise+rise*sin(t)/sin(acos(1-1/1.38)))
 a=[(x-r,y,z)]+[pt(acos(1-1/1.38)*i/k) for i in range(k+1)]
 return a+[(2*x-u,v,b) for u,v,b in reversed(a[:-1])]
def arch(g,x,y,z,w,h,m,b=.12,th=.14,frame=None,k=5):
 a=lancet(x,y,z,w,h,k);g.face(a[::-1],m)
 if frame:
  p=lancet(x,y-th,z-b*.7,w+2*b,h+1.8*b,k)
  q=lancet(x,y-th,z,w,h,k)
  g.skins([a,q,p,[(u,y+.035,v) for u,_,v in p]],frame,caps=False)
def rose(g,x,y,z,r,m,n=10,fine=True):
 def wheel(a,b,rad,q,count=24,t=.046):
  path=[(a+rad*sin(tau*j/count),y,b+rad*cos(tau*j/count)) for j in range(count)]
  g.line(path,t*r,q,5,True)
 wheel(x,z,r,m,36,.046);wheel(x,z,r*.29,m,18,.031)
 for j in range(n):
  a=j*tau/n;u=sin(a);v=cos(a)
  g.rod((x+r*.27*u,y,z+r*.27*v),(x+r*u,y,z+r*v),.026*r,m,5)
  if fine:
   a+=pi/n;wheel(x+r*.73*sin(a),z+r*.73*cos(a),r*.224,m,10,.025)
def bay(func,w,H,style,c):
 g=Geo(func);front=style in ['inclined','upright'];step=(H-2)/5
 if front:
  # A second order of paired lancets inside each of the book's page ribs.
  for j in range(5):
   z=2+step*j+.56;pane=lum()
   for side in [-1,1]:
    x=side*w*.25;wid=w*.342;h=step-.96
    arch(g,x,-.14,z,wid,h,pane if rand()<.58 else lum(),.079,.162,edge if j in [1,4] else basalt)
    g.box((x,-.296,z+.39*h),(.052,.115,h*.78),iron)
    for k in (1,2):g.box((x,-.26,z+h*k/3),(wid,.083,.055),bronze)
    if j in [1,4]:
     g.line([(x-wid*.43,-.302,z+h*.68),(x,-.302,z+h*.88),(x+wid*.43,-.302,z+h*.68)],.052,bronze,4)
  g.box((-w/2,-.712,H/2+1),(.12,.116,H-2),bronze)
  for j in range(6):g.box((-w/2,-.4,2+j*step),(.61,1.04,.29),edge)
  g.box((-w/2,-.19,H+.89),(.63,.8,1.22),stone)
  g.cyl((-w/2,-.17,H+2.13),.47,1.4,roof,4,.036,pi/4)
 else:
  interior=style=='cloister'
  for j in range(5):
   z=2+step*j+.69
   if rand()<.19 and style=='folios':continue
   x=0 if interior else pick([-.13,.075,-.075])*w
   wid=w*(.5 if interior else pick([.205,.26,.348]))
   h=step-1.195
   arch(g,x,-.065,z,wid,h,lum(),.167,.218,basalt if j%2 else edge)
   g.box((x,-.165,z-.114),(wid+.51,.66,.16),edge)
   g.box((x,-.274,z+h*.408),(.099,.14,h*.816),bronze)
   g.box((x,-.22,z+h*.43),(wid,.082,.071),iron)
   if j in [0,4]:g.box((x,-.194,z-.34),(wid+.226,.42,.235),stone)
  g.box((-w/2,-.21,4),(.78,1.27,4.0),base)
  g.box((-w/2,-.2,H+.64),(1.38,.86,.86),stone)
  g.box((-w/2,-.2,H+1.1),(1.55,1.01,.16),edge)
 g.emit('Fenestration • '+style,c)
def spire(x,y,bottom,r,h,kind,seed):
 c=sub('ARCHITECTURE','Bell towers');g=Geo();n=8 if kind!=2 else 12
 a=pi/n;rise=h*(.52 if kind==0 else .6 if kind==1 else .71);z=bottom+rise
 g.cyl((0,0,bottom+rise/2),r,rise,stone,n,None,a)
 for f,s in [(0,1.1),(.23,1.007),(.32,1.03),(.86,1.05),(.95,1.105),(1,1.17)]:
  g.cyl((0,0,bottom+f*rise),r*s,.09*r+(.33 if f==1 else .1),edge if f in [.32,.95] else base,n,None,a)
 for i in range(n):
  t=tau*i/n
  def face(u,v,w):return (cos(t)*(r*cos(a)-v)-sin(t)*u,sin(t)*(r*cos(a)-v)+cos(t)*u,w)
  g.warp=face
  width=2*r*sin(a)
  for j in range(2 if kind==2 else 1):
   wh=width*(.292 if kind==2 else .55)
   xx=width*(j-.5)*.35 if kind==2 else 0
   arch(g,xx,-.035,bottom+.388*rise,wh,rise*.425,lum(),.036*r,.061*r,edge,6)
   if wh>.68:g.box((xx,-.144,bottom+.541*rise),(.081,.18,rise*.329),iron)
   if kind!=0:arch(g,xx,-.06,bottom+.064*rise,wh*.7,rise*.112,lum(),.17,.18,base)
  g.box((-width/2,-.057*r,bottom+rise*.48),(.139*r,.2*r,rise*.96),edge)
  if kind==2:
   g.box((0,-.08*r,z+r*.24),(width*.60,.24*r,.42*r),stone)
   g.cyl((0,-.09*r,z+r*.49),.191*r,.15*r,edge,4,None,pi/4)
   g.cyl((0,-.09*r,z+r*.9),.18*r,.72*r,roof,5,.02)
  g.warp=None
 hroof=h-rise
 if kind!=2:
  profile=[(0,r*1.205),(.08*hroof,r*.97),(.56*hroof,.351*r),(.76*hroof,.148*r),(.96*hroof,.032*r)]
  g.lathe((0,0,z),profile,roof,n,a=a)
  for k,(dz,rad) in enumerate(profile[:-1]):
   g.cyl((0,0,z+dz),rad*1.034,.033*r,bronze,n,None,a)
  for j in range(n):
   t=j*tau/n+a
   g.line([(cos(t)*s,sin(t)*s,z+dz) for dz,s in profile],r*.012,bronze,4)
  if kind==1:
   for j in range(4):
    t=tau*j/4
    u,v=cos(t)*r*.89,sin(t)*r*.89
    g.cyl((u,v,z),r*.19,.49*hroof,stone,8)
    g.cyl((u,v,z+.39*hroof),r*.246,.413*hroof,roof,8,.032)
    g.ball((u,v,z+.59*hroof),(.18,.18,.215),gild,6,4)
  z+=hroof*.96
 else:
  g.cyl((0,0,z+.21*hroof),r*.767,hroof*.42,stone,12,None,pi/12)
  g.cyl((0,0,z+.65*hroof),r*.93,hroof*.52,roof,12,.1)
  z+=hroof*.91
 g.cyl((0,0,z+1.3),r*.026,3.1,bronze,7,.021)
 g.ball((0,0,z+.32),(.065*r,.065*r,.11*r),gild,8,5)
 if kind==1:g.rod((-.76,0,z+1.34),(.76,0,z+1.34),.065,gild,5)
 g.emit('Carillon %02d'%seed,c,p=(x,y,0))
def roofscape():
 c=sub('ARCHITECTURE','Lead ridges')
 for x,y,w,d,z,h in [(-41,26,48,37,29,7),(-50,86,36,25,27,5.5),(-17,88,34,19,27,7.4),(46,34,38,48,29,6.4),(48,80,28,32,29,5.8),(0,24,22,28,20.6,4.4)]:
  g=Geo();g.skins([[(x+d1*width*.5,y+d2*depth*.5,k) for d1,d2 in [(-1,-1),(1,-1),(1,1),(-1,1)]] for k,width,depth in [(z-.2,w,d),(z+h,w*.51,.24)]],roof)
  g.rod((x-w*.3,y,z+h),(x+w*.3,y,z+h),.181,bronze)
  for sign in [-1,1]:
   for i in range(int(w/3)):
    u=(i+.5)*3/w-.5
    g.rod((x+u*w,y+sign*d*.5,z),(x+u*w*.51,y,z+h),.061,bronze,5)
  g.emit('Raked lead roof',c)
 sites=[(-58,19,28,4.7,19,2),(-37,24,28,5.2,36,1),(-20,32,28,2.57,18,0),(-48,35,29,3.55,24,0),(-64,47,28,2.7,12,0),
        (33,22,28,3.28,23,0),(48,38,28,5.4,28,2),(57,20,28,2.75,14,0),(39,64,28,3.45,25,1),(63,91,28,4.7,20,0),
        (-5,86,26,4.2,28,1),(-39,83,26,3,16,0),(-58,81,26,3.86,21,2),(-56,97,26,2,11,0),(30,82,28,2.8,13,0)]
 for i,vals in enumerate(sites):spire(*vals,i)
def portal():
 c=sub('ARCHITECTURE','The binding | portico')
 g=Geo()
 for side in [-1,1]:
  for i in range(3):
   x=side*(5.8+i*2.68)
   arch(g,x,7.73,7.35,2.09,11.9,windows[1],.251,.468,stone,10)
   for dx in [-.473,0,.473]:g.box((x+dx,7.368,12.2),(.076,.116,9.57),iron)
   for j in range(13):g.box((x,7.521,7.78+j*.791),(2.1,.17,.071),bronze)
   for j in range(2):
    u=x-.523+j*1.046
    g.line(lancet(u,7.22,7.34,.94,9.81),.065,brass,6)
   g.line(lancet(x,7.19,7.4,2.04,11.74),.058,brass,6)
   rose(g,x,7.13,17.75,.663,brass,7,False)
   x+=side*1.27
   g.box((x,7.36,13.42),(.44,1.23,12.84),stone)
   g.cyl((x,6.67,13.21),.238,12.42,edge,10)
   for z in [7.3,7.68,14.7,18.6,19.44]:
    g.cyl((x,6.67,z),.385,.165,brass,8)
   g.cyl((x,6.94,20.4),.41,2,stone,8)
   g.cyl((x,6.94,22.13),.61,2.08,roof,8,.04)
   g.ball((x,6.94,23.23),(.132,.132,.17),gild,8,6)
  g.box((side*4.43,7.035,13.7),(.65,1.89,13.46),edge)
  g.cyl((side*4.45,5.95,13.7),.32,13.4,base,9)
  for z in (7.49,10.36,13,17.45,19.5,20.28):g.cyl((side*4.45,5.95,z),.47,.23,brass,10)
  # Flanking procession standards hang freely beside the gate.
  x=side*9.7;y=6.04
  g.rod((x-1.5,y,17.5),(x+1.5,y,17.5),.089,gild)
  def flag(u,v):return (x+u*1.15,y+.133*cos(u*8+v*3)-.29*v,17.45-v*(7.08-.9*abs(u)))
  g.skins([[flag(-1+j/12,i/18) for j in range(25)] for i in range(19)],crimson,False,False,True)
  for a in (-.91,.91):g.line([flag(a,j/15) for j in range(16)],.036,gild,4)
  g.line([(x+1.01*sin(j*pi/2),y-.38,14.52+2.31*cos(j*pi/2)) for j in range(4)],.043,gild,5,True)
  rose(g,x,y-.43,14.52,.57,gild,8,False)
 # The eye recurs in the gate, the reliquary, and the sky.
 g.box((0,7.31,13.4),(8.4,1.12,12.94),base)
 arch(g,0,6.77,7,6.33,6.61,bronze,.35,.55,stone,12)
 for j in range(4):
  w=6.36+j*.46
  g.line(lancet(0,6.14-.145*j,7,w,6.62+j*.33,14),.133,[brass,edge,base,edge][j],8)
 for i in range(-9,10):
  x=i*.302;h=6.47-abs(x)**1.52*.64
  g.box((x,6.696,7+h*.5),(.29,.13,h),basalt)
  for z in (7.55,8.25,9.86):g.ball((x,6.58,z),(.042,.06,.042),gild,6,4)
 g.box((0,6.582,9.85),(.044,.08,5.7),windows[3])
 for z in (7.57,8.18,9.79):
  for side in [-1,1]:g.box((side*1.76,6.57,z),(2.66,.08,.103),brass)
 g.rod((0,6.59,17.09),(0,6.43,17.09),2.856,windows[2],64)
 for r,y,m in [(3.26,6.39,stone),(3.04,6.28,brass),(2.897,6.12,edge),(1.988,6.05,brass)]:
  g.line([(r*sin(tau*j/64),y,17.09+r*cos(tau*j/64)) for j in range(64)],.104,m,8,True)
 rose(g,0,6.081,17.09,2.831,basalt,12)
 rose(g,0,5.942,17.09,1.818,gild,8)
 for side in [-1,1]:
  g.line([(1.82*a,5.78,17.09+side*.69*(1-a*a)) for a in [j*.1 for j in range(-10,11)]],.115,iron)
 g.rod((0,5.71,17.09),(0,5.37,17.09),.46,fire,24)
 g.box((0,7.24,20.36),(28,2.18,.47),edge)
 g.box((0,7.18,20.59),(28.3,2.23,.115),brass)
 g.emit('Solar door • rose and tracery',c)
 # Handrail sentinels
 g=Geo()
 for s in [-1,1]:
  for i in range(6):
   y=-23.5+3*i;z=2+i
   x=s*12.47
   g.box((x,y,z+.82),(1.35,1.35,1.66),base)
   g.box((x,y,z+1.58),(1.49,1.49,.23),edge)
   g.cyl((x,y,z+2.15),.51,1.14,bronze,8,.31)
   g.cyl((x,y,z+3.12),.225,.86,fire,8,.31)
   for j in range(6):
    a=tau*j/6;g.rod((x+.255*cos(a),y+.255*sin(a),z+2.63),(x+.343*cos(a),y+.343*sin(a),z+3.6),.049,iron,5)
   g.cyl((x,y,z+3.9),.518,.82,iron,8,.046)
   if i in [2,5]:light('Step | lantern',(x-s*.62,y,z+3.1),(1,.32,.078),370,1,shadow=False)
 for s in [-1,1]:
  light('Portico | sanctuary',(s*6,4.2,12),(1,.441,.142),411,3.85,'AREA',(s*6,7.1,11))
  light('Wash | reading lamp',(s*33,-4,8),(1,.414,.103),1000,6.75,'AREA',(s*33,3,11),False)
 g.emit('Procession lights',c,b=.034,seg=1)
