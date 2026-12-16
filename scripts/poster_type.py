"""Press lettering. Transparent title plate using the film's original brass mask and local fonts."""
from titles import font,plate,track,art
from PIL import Image,ImageDraw
from math import pi,sin,cos
import numpy as np
w,h=1600,2400
y,x=np.ogrid[-1:1:2400j,-1:1:1600j]
t=(y+1)/2
def fall(f):
 a=np.clip(f,0,1)
 return a*a*(3-2*a)
v=np.minimum(91,27*(x*x+y*y)**1.88)
alpha=1-(1-v/255)*(1-.897*fall((t-.637)/.333))*(1-.725*fall((.188-t)/.195))
press=Image.new('RGBA',(w,h),(2,5,12,0))
press.putalpha(Image.fromarray(np.round(255*alpha).astype('uint8')))
glyphs=plate(w,h);d=ImageDraw.Draw(glyphs)
mid=800;rich='#d6ae6e';dim='#b68c57';bright='#f6deb0'
def glint(x,y,n,col):
 pts=[]
 for i in range(8):
  a=i*pi/4
  s=n*(1 if i%2==0 else .215)
  pts.append((x+cos(a)*s*.7,y+sin(a)*s))
 d.polygon(pts,fill=col)
def diamond(x,y,r):
 d.polygon(((x,y-r),(x+r*.6,y),(x,y+r),(x-r*.6,y)),fill=rich)
track(d,(mid,126),'THE SPELL WAS WAITING FOR A READER.',font('rome',31),6.4,bright)
for side in (-1,1):
 d.line((mid+side*27,191,mid+side*128,191),fill=(205,162,103,155),width=1)
 diamond(mid+side*134,191,4)
glint(mid,191,17,rich)
_,gold=art()
glyphs.alpha_composite(gold,(230,1776))
track(d,(mid,2074),'THE SOURCE CODE OF GOD',font('rome',48),10.6,bright)
for side in (-1,1):
 d.line((mid+side*33,2180,mid+side*278,2180),fill=(189,147,93,182),width=1)
 d.line((mid+side*99,2189,mid+side*177,2189),fill=(189,147,93,117),width=1)
 diamond(mid+side*279,2180,4)
d.polygon([(mid,2174),(mid+19,2180),(mid,2186),(mid-19,2180)],fill=dim)
track(d,(mid,2251),'仙林  ·  杜厦图书馆',font('song',33),7.4,(212,192,158,255))
press.alpha_composite(glyphs)
press.save('previews/onesheet_type.png')
