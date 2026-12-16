from core import *
from palette import *
O=(0,-.48,7)
amber=(1,.414,.071);jade=(.034,.676,.345);wine=(.943,.023,.012);aurum=(1,.51,.137)
def radiance(name,col,power,change=True):
 m=emit(name,col,power)
 if change:
  key(shader(m).inputs[0],'default_value',[(1,(*col,1)),(357,(*col,1)),(378,(*jade,1)),(694,(*jade,1)),(729,(*aurum,1)),(748,(*wine,1)),(840,(*wine,1))])
 return m
ink=radiance('Ink | forbidden lexicon',amber,2.57)
hairline=radiance('Ink | gossamer',(.98,.489,.155),.814)
corona=radiance('Ink | corona',(1,.521,.139),4.64)
ruby=patina('Garnet',(.035,.0004,.0014),(.64,.011,.021),10,.159,.39,.0009,local=True)
# The fictional alphabet uses disconnected strokes, chisel slants and tall counters.
SIGNS=[[[0,3,8],[2,5,6],[1,7]],[[0,4,2],[4,7],[6,8]],[[1,7],[3,1,5],[6,4,8]],[[0,7,2],[1,4],[3,5]],[[6,0,4,2,8],[4,7]],[[2,0,4,6,8],[1,7]],[[1,3,7,5,1],[0,2],[4,7]],[[0,8,2],[3,5],[6,4]],[[2,6,0],[4,8],[1,2]],[[0,2,7,0],[4,6],[4,8]],[[3,1,5,3,7],[6,8]],[[0,4,6],[2,4,8],[1,7]],[[0,3,7,5,2],[3,5],[1,4]],[[2,1,3,5,7,6],[0,8]],[[0,1,4,8],[2,5,7,3]],[[2,6,3,1,5,8],[3,5]]]
def rune(i,x,y,z,h,a=0):
 def pt(num):
  u=(num%3-1)*.298*h;v=(1-num//3)*.5*h
  return (x+u*cos(a)-v*sin(a),y+u*sin(a)+v*cos(a),z)
 return [[pt(j) for j in path] for path in SIGNS[i%len(SIGNS)]]
def seal(parent,c,r,z,m,iris,style=0):
 lines=[]
 for s in [1,-1]:
  lines.append([(r*(j/21),r*s*.426*(1-(j/21)**2),z+.006*r) for j in range(-21,22)])
 curve('The open eye • lid',lines,m,r*.031,c,parent)
 g=Geo()
 for rad,th,mat in [(.383,.029,m),(.326,.014,iris),(.185,.025,m)]:g.ring((0,0,z),r*rad,r*th,mat,72,8)
 for i in range(40):
  a=tau*i/40;u,v=cos(a),sin(a)
  g.rod((u*r*.187,v*r*.187,z),(u*r*.317,v*r*.317,z),r*(.012 if i%4==0 else .006),iris,5)
 for i in range(29):
  a=pi*(i+1)/30
  for s in [-1,1]:
   u=cos(a)*.96;v=sin(a)*.49
   d=.056+(.15 if i%3==2 else 0)+(.26 if i==14 else 0)
   g.rod((u*r,s*v*r,z),((u+d*cos(a))*r,s*(v+d*sin(a))*r,z),.012*r,m,5,.004*r)
 g.emit('Iris • filaments',c,parent)
 pupil=Geo();pupil.ball((0,0,z+.007*r),(.063*r,.187*r,.048*r),iris,20,9)
 pupil.emit('Iris • vertical pupil',c,parent)
def book():
 random.seed(457)
 c=sub('ALTAR','Codex • the language')
 leather=patina('Binding | oxblood morocco',(.093,.025,.013),(.435,.146,.097),8,.416,.07,.0033,'brown_leather',.495,True)
 vellum=[patina('Vellum | '+str(i),(.164+i*.04,.082+i*.028,.024),(.68+i*.047,.467+i*.04,.219),22,.625,0,.001,local=True) for i in range(3)]
 space=empty('Codex | levitation',c,O);root=empty('Codex | boards',c,(0,0,1.49),space)
 key(root,'location',[(1,(0,0,1.375)),(238,(0,0,1.375)),(339,(0,0,1.529)),(418,(0,0,1.45)),(555,(0,0,1.61)),(649,(0,0,1.54)),(752,(0,0,1.795)),(840,(0,0,1.69))])
 key(root,'rotation_euler',[(1,(.435,.04,-.166)),(239,(.435,.04,-.166)),(359,(.605,-.054,.098)),(476,(.53,.085,.2)),(599,(.35,-.01,-.09)),(676,(.46,.03,-.04)),(840,(.32,0,.19))])
 for side in [-1,1]:
  g=Geo();g.box((0,0,side*.078),(.653,.824,.037),leather);g.emit('Leather • board',c,root,.012,seg=4)
 g=Geo();g.rod((-.307,-.41,0),(-.307,.41,0),.097,leather,24,smooth=True)
 for i in range(46):
  z=(i-22.5)*.00259
  g.box((U(-.005,.004),U(-.004,.004),z),(.593+U(-.003,.002),.78+U(-.011,.01),.00254),pick(vellum) if i%12 else brass)
 g.emit('Spine and 46 uneven leaves',c,root,.00051,seg=1)
 g=Geo()
 for i in [-.356,-.25,-.137,.137,.25,.356]:
  g.rod((-.309,i-.012,0),(-.309,i+.012,0),.105,brass,20,smooth=True)
  for b in [-1,1]:
   g.rod((-.309,i-.003+b*.009,0),(-.309,i+.003+b*.009,0),.107,gild,20)
 for sx in (-1,1):
  for sy in (-1,1):
   x=sx*.321;y=sy*.41
   tri=[(x,y),(x-sx*.162,y),(x-sx*.108,y-sy*.038),(x-sx*.082,y-sy*.082),(x-sx*.034,y-sy*.116),(x,y-sy*.179)]
   if sx*sy<0:tri=tri[::-1]
   for z in [.075,-.105]:
    g.skins([[(a,b,z+dz) for a,b in tri] for dz in [0,.03]],brass)
   g.box((x-sx*.056,y,.084),(.123,.014,.046),gild);g.box((x,y-sy*.055,.084),(.012,.124,.046),brass)
   for d,e in [(.031,.031),(.117,.013),(.013,.117)]:
    g.ball((x-sx*d,y-sy*e,.106),(.011,.011,.006),gild,10,5)
   g.cyl((x-sx*.057,y-sy*.057,.107),.027,.011,gild,8)
   g.ball((x-sx*.057,y-sy*.057,.114),(.017,.017,.013),ruby,10,5)
   for i in range(5):
    g.rod((x-sx*(.038+.015*i),y-sy*.042,.11),(x-sx*.042,y-sy*(.108-.016*i),.11),.0016,gild,5)
  x=sx*.305
  for i in range(23):g.box((x,-.33+i*.03,.097),(.005,.019,.003),brass)
 for i in range(3):
  w,h=.275-.012*i,.365-.012*i
  g.line([(-w,-h,.098),(w,-h,.098),(w,h,.098),(-w,h,.098)],.0036 if i!=1 else .0016,gild if i==1 else brass,6,True)
 for y in [-.204,.204]:
  g.box((.309,y,0),(.039,.069,.188),brass)
  g.box((.296,y,.096),(.107,.066,.018),bronze)
  g.cyl((.263,y,.108),.033,.013,brass,8)
  g.cyl((.263,y,.119),.017,.013,gild,6,.009)
  g.box((.331,y,-.023),(.012,.045,.034),gild)
 for i in range(4):
  a=pi*i/4
  pts=[(.232*cos(a+j*pi/2),.30*sin(a+j*pi/2),.098) for j in range(4)]
  g.line(pts,.0023,brass,5,True)
 g.cyl((0,0,.101),.203,.009,brass,80)
 g.cyl((0,0,.109),.177,.012,iron,80)
 for r,th,m in [(.211,.005,gild),(.2,.0028,bronze),(.183,.0045,gild),(.167,.002,ink),(.125,.0025,brass)]:
  g.ring((0,0,.113),r,th,m,84,6)
 for i in range(64):
  a=tau*i/64;d=.216;e=.249 if i%4==0 else .227
  g.rod((d*cos(a),d*sin(a),.103),(e*cos(a),e*sin(a),.103),.0026,gild,5,.0008)
 g.emit('Brasswork | corner bosses and clasps',c,root,.00093,seg=1)
 seal(root,c,.155,.121,gild,corona)
 for j in range(8):
  m=radiance('Phrase %02d'%j,amber,.035);of=481+j*11
  key(shader(m).inputs[1],'default_value',[(1,.146),(of,.146),(of+6,6.5),(of+13,2.92),(839,3)])
  paths=[]
  for k in range(3):
   a=tau*(3*j+k)/24;paths+=rune(3*j+k,.146*cos(a),.146*sin(a),.122,.024,a-pi/2)
  for s in [-1,1]:paths+=rune(j+2*s,(j-3.5)*.043,s*.301,.102,.032)
  curve('Cipher • line %02d'%j,paths,m,.00169,c,root)
 g=Geo()
 for i in range(27):
  y=-.29+i*.022
  for x in [-.239,.239]:g.ball((x,y,.102),(.003,.003,.003),brass,5,3)
 g.emit('Brasswork | tooling',c,root)
 # Twin ribbon bookmarks
 for x,length in [(-.15,.143),(.096,.196)]:
  g=Geo()
  g.skins([[(x+.024*s+.011*sin(u*3),-.346-.143*u,-.012-length*u*u) for s in [-1,1]] for u in [i/12 for i in range(13)]],crimson,False,False)
  g.emit('Cut silk',c,root)
 return root
def sanctuary():
 c=sub('ALTAR','The reliquary');r=empty('Mensa',c,O);g=Geo()
 marble=patina('Porphyry',(.011,.017,.02),(.133,.167,.148),7,.29,.18,.0029)
 wax=patina('Beeswax',(.326,.186,.09),(.752,.594,.36),19,.46,.03,.0016)
 g.lathe((0,0,0),[(.001,1.47),(.066,1.47),(.073,1.31),(.119,1.31),(.126,1.14),(.164,1.14)],basalt,24)
 g.lathe((0,0,.15),[(0,.52),(.11,.49),(.18,.34),(.24,.31),(.524,.231),(.59,.31),(.69,.537),(.706,.674),(.793,.725)],marble,12)
 g.lathe((0,0,.924),[(0,.78),(.046,.78),(.059,.733),(.072,.722)],marble,72)
 for z,rad,t,m in [(.065,1.418,.009,brass),(.14,1.132,.011,gild),(.268,.461,.018,gild),(.33,.351,.025,brass),(.674,.266,.021,bronze),(.884,.681,.013,gild),(.952,.779,.012,brass),(.992,.72,.008,gild),(1,.657,.005,ink),(1,.628,.006,brass),(1,.52,.009,gild),(1,.41,.003,brass)]:
  g.ring((0,0,z),rad,t,m,96,6)
 for j in range(12):
  a=tau*j/12+pi/12;x,y=cos(a),sin(a)
  g.rod((x*.35,y*.35,.29),(x*.268,y*.268,.68),.024,brass,9,.016)
  g.rod((x*.31,y*.31,.718),(x*.568,y*.568,.866),.046,bronze,9,.068)
  g.ball((x*.766,y*.766,.935),(.027,)*3,gild,8,5)
 for j in range(32):
  a=tau*j/32
  for path in rune(j,.579*cos(a),.579*sin(a),1,.064,a-pi/2):g.line(path,.0036,brass,5)
 g.emit('Altar | stepped porphyry',c,r,.003,seg=1)
 g=Geo();flames=Geo()
 for j in range(16):
  a=tau*j/16
  x,y=2.68*cos(a),2.68*sin(a)
  if y<-.8 and abs(x)<1.9:continue
  for i in range(random.randint(3,8)):
   u=x+U(-.43,.43);v=y+U(-.43,.43);rad=U(.025,.071);h=U(.075,.47)
   candle(g,flames,u,v,.005,rad,h,wax)
  if j%3==0:light('Wax pool',(x,y+O[1],7.52),(1,.33,.057),14,.28,shadow=False)
 for s in [-1,1]:
  for i in range(4):
   candle(g,flames,s*(.474+U(.019,.059)),.17+i*.069,1,.022,U(.06,.215),wax)
  for j in range(4):
   x=s*(1.56+j*.57);y=1.6+j*.68;h=1+j*.49
   g.lathe((x,y,0),[(0,.246),(.081,.222),(.18,.084),(.68*h,.047),(.81*h,.126),(.888*h,.059),(h,.216),(h+.04,.204)],bronze,12)
   g.ring((x,y,h+.04),.21,.013,gild)
   for i in range(6):
    a=tau*i/6;candle(g,flames,x+.127*cos(a),y+.127*sin(a),h+.04,.033,U(.15,.4),wax)
  light('Censer',(s*1.55,1.14,8.6),(1,.359,.084),22,.46,shadow=False)
 g.emit('Votive candles • gallery',c,r);flames.emit('Flames',c,r)
 # A hinged lamp set down on its side and an unfurled parchment strip
 ash=empty('Exile | cold lantern',c,(-.896,.134,.36),r);ash.rotation_euler=(0,-1.405,.25)
 g=Geo();g.cyl((0,0,.032),.17,.064,bronze,8);g.cyl((0,0,.349),.173,.055,bronze,8)
 for j in range(8):
  a=tau*j/8;g.cyl((.138*cos(a),.138*sin(a),.19),.012,.31,brass,5)
 g.cyl((0,0,.417),.166,.16,iron,8,.05);g.cyl((0,0,.173),.063,.22,crimson,9);g.emit('Shuttered lamp',c,ash)
 g=Geo();g.skins([[(.949+u*.651+v*.048,.267+.72*u+v*.341,.012+.046*cos(6*u)**6) for v in [-.5,.5]] for u in [i/24 for i in range(25)]],wax,False,False,True);g.emit('Cipher fragment',c,r)
 # Center, rim and moving spill
 light('Binding • raking key',(-1.6,-2.28,10.36),(1,.645,.314),64,1.24,'AREA',(0,-.48,8.43))
 light('Blue glass • rim',(1.4,.79,10.4),(.29,.6,1),89,1.47,'AREA',(0,-.48,8.03))
 l=light('Cipher • bounce',(0,-.68,8.128),amber,28,.37,shadow=False)
 key(l.data,'color',[(1,amber),(360,amber),(386,jade),(700,jade),(750,wine)])
 key(l.data,'energy',[(1,9),(242,13),(358,23),(370,2),(399,29),(552,18),(585,61),(604,22),(716,12),(742,101),(840,6)])
def candle(g,fl,x,y,z,r,h,m):
 g.lathe((x,y,z),[(0,r*1.12),(.04*h,r*1.15),(.11*h,r),(.96*h,r),(h,.89*r),(.94*h,.46*r)],m,10)
 for i in range(3):
  a=U(0,tau);l=U(.08,.57)*h;g.ball((x+r*.965*cos(a),y+r*.965*sin(a),z+h-l*.55),(r*.143,r*.143,l*.52),m,5,4)
 g.cyl((x,y,z+h),.0027,.029,iron,6)
 fl.lathe((x,y,z+h+.008),[(0,.006),(.019,.014),(.036,.01),(.069,.0007)],fire,7)
def orbit(parent,c,r,z,layers,number,scale=1,sky=False):
 # each parent has its own pivot. Ticks and characters sit on different planes.
 for j,(off,th,mat) in enumerate(layers):
  curve('Orbit • %02d • band %s'%(number,j),[circle(r+off,z,144)],mat,th*scale,c,parent,True,1)
 strokes=[];g=Geo()
 for i in range(number):
  a=tau*i/number;b=r-.047*scale
  strokes.extend(rune(i*3+2,b*cos(a),b*sin(a),z+.005*scale,.052*scale,a-pi/2))
  for k in range(5):
   t=a+tau*k/(number*5);w=.032 if k==0 else .018 if k==2 else .009
   s=r+.01*scale
   g.rod((s*cos(t),s*sin(t),z),((s+w*scale)*cos(t),(s+w*scale)*sin(t),z),.00186*scale,ink if i%3 else corona,5)
  if i%4==0:
   s=r+.044*scale;g.cyl((s*cos(a),s*sin(a),z),.008*scale,.009*scale,corona,4,None,a)
 g.emit('Dial • minute marks',c,parent)
 curve('Annulus • alphabet',strokes,ink,.0025*scale,c,parent,False,0)
def magic(bookroot):
 c=sub('MAGIC','The first sentence')
 # Nested planes follow the tilted codex.
 outer=empty('01 | sandglass',c,(0,0,.087),bookroot)
 orbit(outer,c,.604,0,[(0,.0032,ink),(-.087,.0025,hairline),(.051,.0017,hairline)],36)
 key(outer,'rotation_euler',[(1,(0,0,0)),(242,(.054,-.11,.326)),(366,(.126,-.035,1.11)),(457,(-.18,.08,2.237)),(576,(0,0,pi)),(645,(.14,.23,3.77)),(840,(0,.17,5.61))])
 inner=empty('02 | counterweight',c,(0,0,.15),bookroot)
 for r in [.431,.453]:
  curve('Rim • split arcs',[circle(r,.01,26,i*pi/4+.024,(i+1)*pi/4-.059) for i in range(8)],ink,.0035,c,inner)
 key(inner,'rotation_euler',[(1,(0,0,0)),(242,(-.11,.043,-.23)),(358,(.14,.107,-1.37)),(474,(.25,.29,-2.6)),(576,(0,0,-pi)),(665,(.19,.072,-2.47))])
 key(inner,'location',[(1,(0,0,.148)),(364,(0,0,.148)),(444,(0,0,.312)),(572,(0,0,.104)),(630,(0,0,.255))])
 g=Geo()
 for i in range(8):
  a=i*pi/4
  for b in [a-.09,a+.09]:
   g.rod((.431*cos(b),.431*sin(b),.01),(.492*cos(a),.492*sin(a),.01),.0039,ink,6)
  g.ball((.465*cos(a),.465*sin(a),.01),(.008,)*3,corona,8,4)
 g.emit('Star • the translators',c,inner)
 # A ring at floor level visually ties the actor to the lectern.
 floorR=empty('03 | threshold',c,(0,O[1],7.018))
 orbit(floorR,c,2.21,0,[(0,.006,hairline),(-.291,.004,hairline),(.16,.004,hairline)],48,3.3)
 key(floorR,'rotation_euler',[(1,(0,0,0)),(600,(0,0,-1.1)),(828,(0,0,.26))])
 # Ascension. A much larger form of the same seal turns to face the high camera.
 sky=sub('MAGIC','The first reader')
 master=empty('Aperture • apotheosis',sky)
 key(master,'location',[(1,(0,-.48,8.64)),(599,(0,-.48,8.73)),(611,(0,.11,10.69)),(661,(0,1.35,13.29)),(684,(0,1.41,15.25)),(701,(0,7,42)),(720,(0,24,71)),(840,(0,32,77))])
 key(master,'scale',[(1,(0,)*3),(600,(0,)*3),(612,(1.59,)*3),(643,(3.52,)*3),(683,(5.57,)*3),(701,(19,)*3),(720,(44,)*3),(840,(56,)*3)])
 key(master,'rotation_euler',[(1,(1.23,0,0)),(615,(1.11,0,.01)),(687,(1.36,0,.0)),(720,(.56,.045,.106)),(840,(.64,-.08,.227))])
 rim=empty('Heaven | revolving script',sky,parent=master)
 orbit(rim,sky,1,0,[(0,.0045,ink),(-.108,.003,ink),(.064,.00198,corona),(.092,.0016,hairline)],48,1.28,True)
 key(rim,'rotation_euler',[(1,(0,0,0)),(597,(0,0,0)),(719,(.04,.08,1.4)),(735,(0,0,1.52)),(840,(0,0,-.69))])
 pivot=empty('Heaven | ecliptic',sky,(0,0,.059),master)
 key(pivot,'rotation_euler',[(1,(0,0,0)),(597,(.37,0,0)),(720,(-.49,.06,-1.86)),(766,(.0,0,-2.34)),(840,(.126,-.08,-1.42))])
 gold=emit('Last gold',aurum,2.45)
 for r,th,m in [(.868,.002,ink),(.829,.004,gold),(.634,.003,gold),(.603,.002,ink)]:
  curve('Ecliptic • bands',[circle(r,.01,160)],m,th,sky,pivot,True)
 for k in range(2):
  curve('Ecliptic • hexagon',[circle(.829,.0,6,k*pi/6,tau+k*pi/6)],gold,.0022,sky,pivot,True)
 g=Geo()
 for j in range(120):
  a=tau*j/120;u,v=cos(a),sin(a);r=.749 if j%5==0 else .818
  g.rod((r*u,r*v,0),(.86*u,.86*v,0),.0022,gold,5)
 g.emit('Ecliptic | fine indices',sky,pivot)
 lid=empty('The witness | awaken',sky,(0,0,.124),master)
 seal(lid,sky,.695,.034,gold,corona)
 key(lid,'scale',[(1,(.01,)*3),(601,(.28,.02,.22)),(689,(1,.175,1)),(720,(1,.087,1)),(741,(1,.092,1)),(765,(1,1.14,1)),(783,(1,.96,1)),(837,(1,1.03,1))])
 l=light('Sky | blood tide',(0,13,51),wine,0,47,'AREA',(0,19,3),False)
 l.data.specular_factor=0.032
 key(l.data,'energy',[(1,0),(727,0),(752,78000),(760,42600),(840,25900)])
 # Dust with independent local pivots and small differences in vertical drift.
 for k in range(6):
  a=empty('Motes %02d'%k,c,(0,-.48,7))
  g=Geo()
  for i in range(58):
   t=U(0,tau);r=U(.43,3.63);s=U(.0011,.0034)
   if sin(t)<0 and abs(cos(t)*r)<1.96:continue
   g.ball((cos(t)*r,sin(t)*r,U(.235,3.4)),(s,s,s*U(1.1,3.7)),pick([hairline,ink,fire]),5,3)
  g.emit('Resin sparks',c,a)
  key(a,'rotation_euler',[(1,(0,0,0)),(840,(0,0,U(2.11,7.94)))])
  key(a,'location',[(1,(0,-.48,6)),(840,(0,-.48,U(7,9.3)))])
