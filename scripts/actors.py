from core import *
from palette import *
# Characters face local +Y. Garments are swept radial patterns, not simulated cloth.
def garment(g,levels,m,pleat=.07,n=48,phase=0):
 # height, width, depth, y-offset, x-offset
 rings=[]
 for j,(z,w,d,y,x) in enumerate(levels):
  pts=[]
  for i in range(n):
   a=tau*i/n
   folds=pleat*(sin(11*a+z*.96+phase)+.64*cos(17*a-z*2.6))*(1.15-.51*j/len(levels))
   pts.append((x+w*cos(a)*(1+folds),y+d*sin(a)*(1+folds),z+(.0175*cos(6*a+phase) if j==0 else 0)))
  rings.append(pts)
 g.skins(rings,m,smooth=True)
def tailor():
 wool=patina('Flint | salt and pepper wool',(.052,.061,.079),(.242,.221,.191),8.6,.82,0,.004,local=True)
 ash=patina('Flint | bleached wool',(.089,.097,.103),(.376,.384,.391),7.2,.81,0,.003,local=True)
 felt=patina('Flint | old felt',(.032,.035,.042),(.147,.137,.133),11,.76,0,.003,local=True)
 oak=patina('Rowan | dark wood',(.038,.014,.004),(.277,.106,.043),16,.55,0,.005,local=True)
 grey=flat('Grey | silver',(.594,.571,.48),.76)
 onyx=patina('Eli | calfskin',(.003,.004,.007),(.018,.021,.029),9,.624,.05,.0012,local=True)
 lining=flat('Eli | grosgrain',(.012,.017,.024),.54,.14)
 hair=patina('Hair',(.002,.002,.003),(.028,.019,.016),48,.79,0,.0025,local=True)
 skin=patina('Earthen',(.056,.021,.014),(.241,.128,.081),12,.72,0,.001,local=True)
 glass=flat('Lenses',(.001,.005,.008),.102,.69)
 teal=emit('Reflected text',(.041,.67,.399),1.14)
 c=sub('CHARACTERS','The Warden • flint')
 anchor=empty('Warden | blocking',c,(-.337,-7.63,7))
 key(anchor,'scale',[(1,(1,)*3),(240,(1,)*3),(241,(0,)*3)])
 key(anchor,'rotation_euler',[(1,(0,0,-.41)),(122,(0,0,-.43)),(238,(0,0,-.127))])
 g=Geo()
 for s in [-1,1]:
  g.ball((s*.136,.071,.072),(.088,.175,.073),oak)
  g.cyl((s*.136,.0,.293),.079,.492,oak)
 garment(g,[(.068,.317,.279,.0,0),(.16,.302,.258,0,0),(.68,.213,.205,0,0),(.93,.21,.165,0,0),(1.24,.242,.166,.012,0),(1.43,.219,.161,.044,0),(1.522,.133,.133,.037,0)],wool,.073,72)
 garment(g,[(.054,.394,.359,-.107,0),(.19,.395,.334,-.107,0),(.64,.303,.225,-.067,0),(.96,.284,.209,-.048,0),(1.249,.29,.184,-.027,0),(1.426,.316,.179,-.021,0),(1.5,.247,.173,.019,0),(1.55,.117,.105,.047,0)],ash,.127,96)
 garment(g,[(1.13,.348,.225,-.051,0),(1.23,.335,.205,-.041,0),(1.412,.36,.21,0,0),(1.542,.211,.19,.01,0),(1.562,.118,.146,.04,0)],wool,.092,80)
 # Double-edged shoulder mantle
 for z in [1.181,1.202]:
  g.line([(.35*cos(a)*(1+.081*sin(11*a+1.12)),.227*sin(a)*(1+.081*sin(11*a+1.12))-.05,z-.037*sin(3*a)) for a in [i*tau/100 for i in range(100)]],.005,brass,5,True)
 g.emit('Warden | layered travelling cloak',c,anchor)
 head=empty('Warden | listening',c,(0,.039,1.626),anchor)
 key(head,'rotation_euler',[(1,(.04,0,.16)),(138,(.04,0,.16)),(218,(.145,-.094,-.51)),(240,(.14,-.09,-.51))])
 g=Geo();g.ball((0,0,.013),(.118,.141,.15),skin,22,14)
 g.ball((0,.137,-.015),(.032,.051,.036),skin,12,7)
 # Fallen hood and a broken asymmetric brim
 garment(g,[(-.297,.139,.125,-.133,0),(-.228,.206,.144,-.092,0),(-.093,.196,.16,-.028,0),(.027,.139,.125,-.016,0)],felt,.138)
 rings=[]
 for rr,z in [(.12,.115),(.291,.109),(.439,.076),(.44,.095),(.26,.136),(.151,.14)]:
  rings.append([(cos(a)*rr,sin(a)*rr*.865,z+rr*(.085*sin(a*3+.9)+.094*cos(a+1.4))) for a in [i*tau/64 for i in range(64)]])
 g.skins(rings,wool,True,False,True);g.line(rings[3],.006,brass,5,True)
 garment(g,[(.117,.199,.181,0,0),(.165,.183,.169,0,-.004),(.247,.159,.142,.012,.006),(.316,.122,.104,.006,-.022),(.341,.124,.104,-.005,-.032),(.42,.091,.075,-.024,-.067),(.53,.057,.062,-.028,-.105),(.565,.034,.03,-.061,-.162),(.573,.007,.007,-.11,-.231)],wool,.042,48)
 g.lathe((0,0,0),[(.14,.196),(.167,.191),(.205,.177)],oak,32,True)
 g.ring((0,0,.199),.18,.006,gild)
 g.emit('Warden | peregrine hat and cowl',c,head)
 for mat in (grey,ash):
  paths=[]
  for i in range(85):
   t=U(-1.55,1.55);l=U(.283,.512)*(1-.24*abs(t))
   paths.append([(.112*sin(t)*(1-.75*u)+u*.024*sin(6*u+2*t),.039+.107*cos(t)+.126*u+sin(8*u+t)*.012,-.026-l*u) for u in [q/11 for q in range(12)]])
  for i in range(45):
   t=U(1.13,5.23);l=U(.293,.508)
   paths.append([(.122*sin(t)*(1+.52*u)+.01*sin(9*u+t),.135*cos(t)-.17*u+.021*cos(u*10+t),.063-l*u) for u in [q/10 for q in range(11)]])
  curve('Warden | hair and beard',paths,mat,.0037,c,head,False,0)
 g=Geo()
 for s in (-1,1):
  elbow=(s*.391,.057,1.114);hand=(.499,.322,1.266) if s>0 else (-.217,.218,.94)
  g.rod((s*.22,.01,1.418),elbow,.113,wool,16,.115,True)
  g.rod(elbow,hand,.111,wool,16,.094,True)
  g.ball(hand,(.064,.063,.081),oak)
 g.emit('Warden | sleeves',c,anchor)
 cane=empty('Warden | rowan',c,(.495,.307,0),anchor)
 key(cane,'rotation_euler',[(1,(.01,.013,0)),(145,(.014,-.013,.05)),(223,(-.031,.02,-.172))])
 g=Geo()
 path=[(.019*sin(8*z),.012*sin(13*z),z) for z in [2.013*i/30 for i in range(31)]]
 for i in range(30):g.rod(path[i],path[i+1],.029+.005*sin(i*7),oak,10,.031)
 for z in [.068,1.122,1.163,1.401,1.92,1.952,1.99]:
  g.cyl((.019*sin(8*z),.012*sin(13*z),z),.041,.026,brass,10)
 for i in range(4):
  a=i*pi/2;path=[]
  for j in range(23):
   u=j/22;r=.017+.12*sin(pi*u)**1.7
   path.append((r*cos(a+2*u),r*sin(a+2*u),1.97+.342*u))
  g.line(path,.013,brass if i%2 else oak,7)
 g.ball((0,0,2.15),(.068,.068,.091),fire,10,7)
 g.emit('Warden | reliquary staff',c,cane)
 l=light('Warden | lantern',(.263,-7.21,9.1),(1,.395,.091),14,.133)
 key(l.data,'energy',[(1,14),(167,19),(212,14),(240,18),(241,0)])
 l=light('Warden | contour',(-1.341,-6.1,10.194),(.368,.594,1),193,.84,'AREA',(-.51,-7.81,8))
 key(l.data,'energy',[(1,0),(119,0),(121,183),(240,162),(241,0)])
 c=sub('CHARACTERS','The claimant • Eli')
 root=empty('Eli | blocking',c,(.46,-2.361,7))
 key(root,'scale',[(1,(0,)*3),(360,(0,)*3),(361,(1,)*3)])
 key(root,'rotation_euler',[(361,(0,0,.445)),(478,(0,0,.255)),(603,(0,0,.177)),(687,(0,0,.317))])
 g=Geo()
 for s in (-1,1):
  off=-.044*s
  g.ball((s*.144,.048+off,.061),(.078,.172,.059),onyx,18,9)
  g.rod((s*.141,off,.115),(s*.115,.013,.918),.076,onyx,17,.105,True)
 garment(g,[(.174,.324,.208,-.051,0),(.39,.299,.179,-.034,0),(.741,.243,.149,-.014,0),(.92,.208,.139,0,0),(1.123,.193,.137,0,0),(1.35,.264,.161,.01,0),(1.48,.298,.156,0,0),(1.532,.235,.119,0,0),(1.556,.139,.103,0,0)],onyx,.039,72)
 garment(g,[(1.023,.214,.149,0,0),(1.096,.219,.152,0,0)],lining,.007,48)
 garment(g,[(1.243,.262,.168,0,0),(1.447,.304,.174,0,0),(1.506,.284,.153,0,0),(1.548,.179,.132,0,0)],onyx,.014,48)
 for s in [-1,1]:
  shoulder=(s*.233,.014,1.432);elbow=(s*.309,.05,1.103);hand=(s*.278,.132,.859)
  g.ball(shoulder,(.092,.125,.102),onyx,18,9)
  g.rod(shoulder,elbow,.099,onyx,16,.079,True)
  g.rod(elbow,hand,.086,onyx,16,.064,True)
  g.ball(elbow,(.085,.094,.083),onyx)
  g.ball(hand,(.043,.064,.098),lining,12,7)
  g.cyl((s*.297,.104,.937),.078,.03,lining,16)
  g.line([(s*.042,-.252,.185),(s*.012,-.175,.694),(s*.012,-.148,1.053),(s*.012,-.18,1.232)],.004,lining)
  g.box((s*.136,-.107,1.053),(.026,.033,.081),onyx)
  g.box((s*.14,-.125,1.05),(.018,.011,.016),brass)
 # shoulder storm flap, welt seams, buckle and shoulder tabs
 for s in (-1,1):
  g.box((s*.215,-.006,1.501),(.132,.052,.022),lining,.163*s)
  g.ball((s*.234,-.019,1.516),(.014,.014,.006),bronze)
  g.line([(s*.071,-.123,1.5),(s*.115,-.155,1.422),(s*.143,-.154,1.288),(s*.09,-.143,1.1)],.0045,lining)
  g.line([(s*.243,-.08,1.283),(s*.151,-.15,1.253),(s*.019,-.174,1.189)],.0073,lining)
  g.line([(s*.283,-.079,1.429),(s*.336,-.057,1.308),(s*.356,-.016,1.098)],.005,lining)
 g.box((0,-.151,1.059),(.126,.012,.05),iron)
 g.box((0,-.159,1.059),(.09,.01,.026),onyx)
 g.line([(.263*cos(tau*j/64),.174*sin(tau*j/64),1.251) for j in range(64)],.005,lining,6,True)
 g.cyl((0,0,1.589),.089,.234,skin,20)
 garment(g,[(1.498,.137,.121,0,0),(1.545,.161,.147,0,0),(1.655,.18,.149,-.039,0)],lining,.013,64)
 g.emit('Eli | storm coat and gloves',c,root)
 head=empty('Eli | breath',c,(0,.014,1.647),root)
 key(head,'rotation_euler',[(361,(-.22,0,.068)),(457,(-.146,.041,-.176)),(594,(-.092,.033,-.2)),(649,(.389,0,-.415)),(686,(.524,-.044,-.47)),(712,(.432,0,-.268))])
 g=Geo()
 garment(g,[(-.052,.064,.053,.078,0),(-.005,.09,.101,.046,0),(.067,.11,.121,.018,0),(.119,.104,.139,.008,0),(.179,.077,.102,.016,0),(.193,.032,.054,.014,0)],skin,.007,36)
 g.ball((0,-.032,.113),(.118,.131,.137),hair,28,15)
 g.ball((0,.022,.174),(.119,.125,.079),hair,26,13)
 g.ball((0,.139,.039),(.019,.035,.027),skin)
 for side in (-1,1):
  g.ball((side*.107,-.004,.044),(.021,.031,.043),skin)
  g.ball((side*.059,.132,.087),(.060,.021,.039),glass,16,9)
  g.rod((side*.115,.13,.09),(side*.114,-.038,.08),.008,iron)
  g.rod((side*.116,.122,.094),(side*.118,.061,.092),.0029,teal,6)
  for j in range(3):g.rod((side*.043,.154,.083+j*.007),(side*.076,.154,.083+j*.007),.001,teal)
 g.rod((-.025,.144,.092),(.025,.144,.092),.005,iron)
 g.emit('Eli | obsidian spectacles',c,head)
 paths=[]
 for i in range(169):
  t=U(-pi,pi);h=U(.116,.155)
  paths.append([(.124*cos(t+.34*u)*(1-.34*u),.132*sin(t+.34*u)-.017-.044*u,h+.109*sin(2.78*u)+.003*sin(9*u+i)) for u in [k/7 for k in range(8)]])
 curve('Swept hair',paths,hair,.0022,c,head,False,0)
 for x,col in [(1.51,(.108,1,.648)),(-.8,(.34,.58,1))]:
  l=light('Decoder | rim',(x,-1.64,9.18),col,0,.867,'AREA',(.46,-2.36,8.32))
  key(l.data,'energy',[(1,0),(360,0),(361,28),(480,32),(481,0),(600,0),(601,31),(689,36),(690,0)])
