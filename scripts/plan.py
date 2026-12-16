import os
"""Outline traced by proportion from the NJU 2F plan, simplified into ruled surfaces."""
from math import *
from pathlib import Path
def linear(a,b,n=1):
 return [tuple(x+(y-x)*i/n for x,y in zip(a,b)) for i in range(n+1)]
def bez(a,b,c,d,n):
 return [tuple((1-t)**3*x+3*t*(1-t)**2*y+3*t*t*(1-t)*z+t**3*w for x,y,z,w in zip(a,b,c,d)) for t in [i/n for i in range(n+1)]]
def span(a,b,n):return linear((*a,0),(*b,0),n)
# x,y, horizontal shift at the top
SW=[('folios',linear((-70,0,0),(-26,0,-7.4),11)),
    ('inclined',bez((-26,0,-7.4),(-11,6,-6.6),(-5,19,-2),(-5,32,0),15)),
    ('cloister',bez((-5,32,0),(-3,58,0),(-42,60,0),(-70,54,0),16)),
    ('folios',span((-70,54),(-70,0),13))]
NE=[('upright',bez((8,30,0),(12,4,0),(38,0,0),(70,0,0),22)),
    ('folios',span((70,0),(70,47),11)),('joint',span((70,47),(64,47),2)),
    ('joint',span((64,47),(64,65),5)),('joint',span((64,65),(70,65),2)),
    ('folios',span((70,65),(70,104),9)),('folios',span((70,104),(35,104),8)),
    ('cloister',bez((35,104,0),(23,83,0),(5,58,0),(8,30,0),18))]
NW=[('cloister',bez((-70,72,0),(-7,51,0),(13,71,0),(14,104,0),22)),
    ('folios',span((14,104),(-70,104),18)),('folios',span((-70,104),(-70,72),8))]
wings=[('II | West leaf',SW,29),('III | Eastern stacks',NE,29),('I | North archive',NW,27)]
def outline(wing):return [p for style,pts in wing for p in pts[:-1]]
if __name__=='__main__':
 from PIL import Image,ImageDraw,ImageFont
 im=Image.new('RGB',(1450,810),'#172233');dr=ImageDraw.Draw(im)
 f=ImageFont.truetype(os.environ.get('FONT_DIR', 'fonts') + '/Helvetica.ttc',19)
 def poly(pts,fill):dr.polygon([(390+x*4,512-y*4) for x,y in pts],fill)
 def rect(x,y,w,h,fill):poly([(x,y),(x+w,y),(x+w,y+h),(x,y+h)],fill)
 bone='#dcc598';slate='#5b7b89';line='#efe3c6';ink='#263b4a'
 rect(-79,-29,158,143,ink)
 for title,wing,h in wings:poly([(x,y) for x,y,a in outline(wing)],slate)
 for x,y,w,h in [(-14,8,28,36),(-12,-23,24,31),(-60,53,9,24),(8,84,27,10),(-25,-55,8,26),(17,-55,8,26)]:rect(x,y,w,h,bone)
 for i in range(30):rect(-12,-23+i*.5,24,.15,ink)
 for j,points in [(0,[(-70,2),(-26,2),(-33.4,29),(-70,29)]),(1,[(-26,2),(-5,2),(-5,29),(-33.4,29)]),(1,[(8,2),(70,2),(70,29),(8,29)]),(2,[(-12,7),(12,7),(13.5,20),(-13.5,20)])]:
  dr.polygon([(1080+x*4.4,425-y*4.4) for x,y in points],[slate,'#7e99a5',bone][j])
 for x,y,t in [(75,34,'DUXIA     /     02F     +     APPROACH'),(779,247,'SOUTH    /    ELEVATION STUDY'),(220,155,'I'),(192,414,'II'),(572,307,'III'),(783,490,'-7.4 m     /     upper shift, left joint'),(783,536,'140 × 104 m     /     estimated footprint'),(783,582,'N up      /     01 unit = 1 m     /     interpretive model')]:dr.text((x,y),t,fill=line,font=f)
 im.save('references/outline.png')
