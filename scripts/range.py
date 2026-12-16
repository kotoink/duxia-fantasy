from core import *
from palette import *
from mathutils import noise as field
def surround():
 random.seed(226)
 c=sub('LANDSCAPE','The far bank')
 pine=[flat('Cypress • '+str(j),col) for j,col in enumerate([(.012,.028,.024),(.027,.04,.026),(.032,.061,.046),(.026,.037,.046)])]
 turf=patina('Fjord | peat',(.018,.024,.019),(.085,.107,.085),.34,.84,0,.25)
 shale=patina('Fjord | glacial rock',(.021,.036,.047),(.183,.172,.17),.125,.78,0,.49)
 def mount(i,r,h):
  g=Geo()
  count=508;rr=26
  for j in range(count):
   a=j*tau/count
   for k in range(rr):
    b=k/(rr-1);ang=a+.003*U(-1,1)
    rho=r*(b*.58+.63)+U(-.9,.9)
    x,y=rho*cos(ang),rho*sin(ang)
    fract=field.fractal(V((x/91,y/91,i*4.8)),.92,2,5)
    v=abs(field.noise(V((x/102,y/102,i+.4))))
    z=(.54+.163*sin(7*a+i)+.29*fract-.24*v)*h*sin(b*pi)**1.32-3
    if sin(a)>.5:z*=1-.52*max(0,1-abs(cos(a)*2.6))
    g.v.append((x,y+36,z))
  for j in range(count):
   for k in range(rr-1):
    a=j*rr+k;b=((j+1)%count)*rr+k
    g.f.extend([(a,a+1,b+1),(b+1,b,a)]);g.idx.extend([int(k>6)]*2);g.smooth.extend([True,True])
  g.mats=[turf,shale]
  g.emit('Highlands • '+str(i),c)
 for i,r,h in [(0,348,54),(1,494,123),(2,697,194)]:mount(i,r,h)
 pines=[]
 for i in range(6):
  g=Geo();g.cyl((0,0,4.2),.15,8.3,base,7,.034)
  for j in range(18):
   top=1.3+j*.438;span=(1-(j/20))**.84*U(1.32,2.01)
   layers=[]
   for q in range(3):
    points=[]
    for k in range(17):
     a=k*tau/17+j*2;r=span*U(.58,1.21)*[1,.69,.08][q]
     points.append((cos(a)*r,sin(a)*r,top+[-U(.06,.66),.42,1.36][q]))
    layers.append(points)
   g.skins(layers,pick(pine),caps=False)
  pines.append(g.emit('Fir seedling %d'%i,c,p=(76,23+8*i,2)).data)
 def tree(x,y,z,h,w=1):
  o=obj('Pine',pick(pines),c,(x,y,z));h*=.1;w*=h*U(.77,1.18);o.scale=(w,w,h);o.rotation_euler=(U(-.064,.064),U(-.064,.064),U(0,tau))
 for i in (-1,1):
  # Shore ridges taper to the two abutments, leaving an uninterrupted central reflection
  g=Geo()
  for j in range(52):
   a=j/51
   x=i*(16+133*a)
   for k in range(9):
    dy=(k-4)/4
    y=-61-38*a+dy*(6+a*21)
    z=-.35+(1-dy**4)*(2.21+U(-.6,2.2)*a+sin(a*13)*a*2.1)
    if k==0 or k==8 or j==0 or j==51:z=-2.5
    g.v.append((x,y,z))
    if k in [2,3,4,6] and j in range(4,50) and rand()<.4:tree(x,y,z-.27,U(3.4,11.5)*(.53+a),1.11)
  for j in range(51):
   for k in range(8):
    a=j*9+k;f=(a,a+9,a+10,a+1);g.f.append(f if i==1 else f[::-1]);g.idx.append(0);g.smooth.append(True)
  g.mats=[turf];g.emit('The causeway',c)
  for j in range(62):
   x=U(22,139);y=-61-38*(x-16)/133
   stonelet=Geo()
   for k in (-1,1):
    r=U(1.2,4.5)
    stonelet.ball((i*x,y+k*(6+21*(x-16)/133),.04),(r,r*.95,r*U(.24,.54)),shale,7,5)
   stonelet.emit('Blackwater scree',c)
  for j in range(33):
   x=U(27,76)*i;y=U(-26,-4);tree(x,y,1.69,U(3.0,13.1)*(1 if abs(x)>43 else .64))
  for j in range(46):
   y=U(-23,112);x=U(72,78)*i
   tree(x,y,1.76,U(4.7,15.2))
  for j in range(28):
   x=U(2,75)*i;tree(x,U(107,113),1.81,U(4,11))
 # A band of smaller trees on the far shore.
 mats=[pine[0],pine[3],pine[2]];g=Geo()
 for i in range(1180):
  t=U(0,tau);r=U(254,286)
  x,y=r*cos(t),36+r*sin(t);h=U(9,29)
  for j in range(3):g.cyl((x,y,1+h*(.22+j*.25)),.117*h*(1-j*.24),.78*h,pick(mats),5,.013)
 g.emit('Highland forest • distant LOD',c)
 # Layered shore gardens and flanking cast-iron lamps
 g=Geo()
 for sign in (-1,1):
  for j in range(6):
   x=sign*(30+j*8)
   for y in [-25,-9]:
    g.box((x,y,2.143),(6.7,4.8,.31),base)
    g.box((x,y,2.294),(6.66,4.72,.16),turf)
    for k in range(9):
     r=U(.35,1.135);g.ball((x+U(-2.9,2.9),y+U(-2,2),2.27),(r,r,r*U(.6,1.2)),pick(pine),7,4)
  for j in range(10):
   x=sign*(14.7+j*6.78);y=-28.3
   g.box((x,y,2.52),(.58,.63,1.13),edge)
   g.cyl((x,y,3.63),.122,1.88,bronze,7,.098)
   g.cyl((x,y,4.55),.22,.74,fire,7,.285)
   g.cyl((x,y,5.16),.455,.54,iron,8,.027)
   if j in (0,3,7):light('Promenade',(x,y+.51,4.35),(1,.458,.155),190,1,shadow=False)
  for i in range(3):
   x=sign*(15.6+3*i);tree(x,-5.8-3*i,2,7.55+i*.8,.9)
 g.emit('South promenade • gardens',c)
 # Roofline filigree, peripheral chimneys and archivists' dormers
 g=Geo()
 for x,y,z,w in [(-41,26,29,45),(45,34,29,35),(-42,85,27,43)]:
  for j in range(7):
   xx=x+(j-3)*w/7
   yy=y-(14 if x==-41 else 19 if x==45 else 10)
   g.box((xx,yy,z+1.47),(2.98,3.63,3.02),stone)
   g.skins([[(xx+s1*u,yy+s2*v,z+h) for s1,s2 in [(-1,-1),(1,-1),(1,1),(-1,1)]] for u,v,h in [(1.84,2.17,2.84),(.034,1.65,5.43)]],roof)
   from gothic import arch
   arch(g,xx,yy-1.837,z+.45,1.22,2.32,lum(),.13,.19,edge)
   g.box((xx,yy-1.97,z+1.32),(.09,.11,1.74),iron)
  for j in range(10):
   xx=x+U(-.48,.48)*w;yy=y+U(-6,5);h=U(6.4,9.46)
   g.box((xx,yy,z+h*.5),(.87,1.06,h),base)
   g.box((xx,yy,z+h),(1.18,1.34,.31),edge)
 g.emit('Lucarnes and chimneys','ARCHITECTURE')
