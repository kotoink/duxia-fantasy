"""Local title design, subtitle plates and assembly frames. 3D rushes stay untouched."""
from pathlib import Path
from PIL import Image, ImageFont, ImageDraw,ImageFilter,ImageChops,ImageOps
from functools import lru_cache
from math import *
import json,os,random,sys
import numpy as np
W,H=1920,1080
subs=json.loads(Path('config/dialogue.json').read_text())
def sm(x):
 x=min(1,max(x,0))
 return x*x*(3-2*x)
def timecode(t):
 t=int(round(t*1000))
 return f'{t//3600000:02d}:{(t//60000)%60:02d}:{(t//1000)%60:02d},{t%1000:03d}'
def srt():
 Path('submission/subtitles_zh.srt').write_text('\n\n'.join(f'{j+1}\n{timecode(a)} --> {timecode(b)}\n{t}' for j,(a,b,t,en) in enumerate(subs))+'\n',encoding='utf-8-sig')
@lru_cache(None)
def font(k,size):
 path,i={'zh':('Supplemental/Songti.ttc',1),'song':('Supplemental/Songti.ttc',6),'rome':('Supplemental/Baskerville.ttc',0),'caps':('Supplemental/Copperplate.ttc',1),'code':('Menlo.ttc',0),'small':('STHeiti Light.ttc',0)}[k]
 return ImageFont.truetype(os.environ.get('FONT_DIR', 'fonts') + '/'+path,size,index=i)
def track(draw,p,text,f,spacing,col,anchor='center',stroke=0,edge=None):
 x,y=p;size=sum(f.getlength(c) for c in text)+max(len(text)-1,0)*spacing
 if anchor=='center':x-=size/2
 elif anchor=='right':x-=size
 for c in text:
  draw.text((round(x),y),c,font=f,anchor='lm',fill=col,stroke_width=stroke,stroke_fill=edge);x+=f.getlength(c)+spacing
def plate(x,y):return Image.new('RGBA',(x,y),(0,0,0,0))
def fade(layer,a):
 if a>=.999:return layer
 out=layer.copy();out.putalpha(layer.getchannel('A').point(lambda v:int(v*a)));return out
def shine(im,mask,col,r,amount):
 c=Image.new('RGBA',im.size,col)
 c.putalpha(mask.filter(ImageFilter.GaussianBlur(r)).point(lambda a:min(255,round(a*amount))))
 im.alpha_composite(c)
def vignette():
 y,x=np.ogrid[-1:1:complex(H),-1:1:complex(W)]
 a=np.minimum(51,19*(x*x+y*y)**1.53)+9*np.clip((y-.63)*3,0,1)
 return Image.fromarray(np.clip(255-a,0,255).astype('uint8')).convert('RGB')
@lru_cache(maxsize=12)
def subtitle(j):
 a,b,text,en=subs[j]
 if j==0:
  bg=plate(860,161);d=ImageDraw.Draw(bg)
  d.line((11,16,11,110),fill=(197,151,87,235),width=2)
  d.polygon([(11,4),(17,14),(11,24),(5,14)],fill=(242,199,132,255))
  track(d,(44,48),text,font('song',43),4,(252,241,213,255),'left',1,(5,10,16,169))
  track(d,(47,102),en,font('rome',22),3,(230,190,130,255),'left',1,(11,10,9,145))
  return bg,(142,846)
 bg=plate(1480,114);ink=Image.new('L',bg.size,0)
 f=font('zh',47);coord=(740,52)
 track(ImageDraw.Draw(ink),coord,text,f,2,255,stroke=2,edge=255)
 shine(bg,ink,(0,0,0,200),8,2.33);shine(bg,ink,(0,0,0,196),2,1.36)
 track(ImageDraw.Draw(bg),coord,text,f,2,(252,247,235,255),'center',1,(21,19,18,220))
 return bg,(220,916)
def terminal(label,elapsed,stage=0):
 p=plate(681,101);d=ImageDraw.Draw(p)
 if stage:d.rectangle((2,23,422,80),fill=(2,15,16,192));d.rectangle((2,23,5,80),fill=(150,209,174,233))
 cursor='_' if int(elapsed*3.2)%2==0 else ''
 tint=(167,230,199,254);shadow=(2,18,14,233)
 msg=label[:int(56*elapsed)+1]
 track(d,(19,52),msg+cursor,font('code',26),3,tint,'left',2,shadow)
 under=plate(681,101);shine(under,p.getchannel('A'),(12,129,88,160),11,1.27);under.alpha_composite(p)
 return under
vign=vignette()
def develop(im,t):
 im=ImageChops.multiply(im.convert('RGB'),vign)
 for j,(a,b,txt,en) in enumerate(subs[:9]):
  if a<=t<b:
   layer,pos=subtitle(j);dt=t-a
   opacity=sm(dt/.16)*sm((b-t)/.15)
   if j==5:
    mark=terminal(en,dt,1)
    im.paste(mark,(115,63),fade(mark,opacity))
   layer=fade(layer,opacity);im.paste(layer,pos,layer)
 if 15.44<=t<19.69:
  elapsed=t-15.44;phrase='AI  /  GRIMOIRE' if elapsed<2.36 else 'PARSE  /  '+str(int(12+27*(elapsed-2.36))).zfill(2)+' %'
  mark=terminal(phrase,elapsed);im.paste(mark,(115,63),fade(mark,sm(elapsed/.21)*sm((19.69-t)/.28)))
 if t<.65:im=im.point([round(i*(.76+.24*sm(t/.65))) for i in range(256)]*3)
 return im
def title_house():
 rng=np.random.default_rng(323)
 y,x=np.ogrid[-1:1:complex(H),-1:1:complex(W)]
 fog=np.asarray(Image.fromarray(rng.integers(0,255,(17,29),dtype='uint8')).resize((W,H),Image.Resampling.BICUBIC))/255
 rad=np.clip(1-.69*(2.21*x*x+(y+.32)**2),0,1)
 val=(.42+.58*fog)*rad
 image=np.stack([3+val*14,5+val*21,9+val*24],axis=2)
 image+=rng.normal(0,1.3,(H,W,1))
 bg=Image.fromarray(np.clip(image,0,255).astype('uint8')).convert('RGBA')
 # Tarnished foil clipped to outlines of the four Song characters
 mask=Image.new('L',(1140,256),0);d=ImageDraw.Draw(mask)
 track(d,(570,136),'神之源码',font('song',165),42,255)
 sheen=Image.fromarray(rng.integers(0,255,(23,56),dtype='uint8')).resize(mask.size,Image.Resampling.BICUBIC)
 fy,fx=np.ogrid[0:1:256j,0:1:1140j]
 metallic=np.array(sheen)*.146+rng.normal(0,10,fy.shape[:1]+fx.shape[1:])+191-48*fy+39*np.sin(fy*11+fx*2.6)+37*np.cos(fx*21+fy*6)
 metallic=np.maximum(metallic,102)
 brass=ImageOps.colorize(Image.fromarray(np.clip(metallic,0,255).astype('uint8')),'#2e1b10','#ffebbc',mid='#a97a42')
 gold=plate(*mask.size);shine(gold,mask,(217,131,57,255),16,.207);gold.paste(brass,(0,0),mask)
 return bg,gold
@lru_cache(maxsize=1)
def art():return title_house()
def emblem(q):
 sc=3;n=480*sc;im=plate(n,n);d=ImageDraw.Draw(im)
 C=(229,184,111,233);D=(137,97,54,215);P=(244,217,160,254);R=(182,58,50,255)
 def xy(x,y):return (n/2+x*sc,n/2+y*sc)
 def polar(a,r):return xy(r*cos(a),r*sin(a))
 def line(points,col,w):d.line(points,fill=col,width=max(1,round(w*sc)),joint='curve')
 def ring(rad,col,w):d.ellipse([xy(-rad,-rad),xy(rad,rad)],outline=col,width=max(1,round(sc*w)))
 for r,col,w in [(185,D,.52),(169,D,.65),(161,C,1.25),(138,C,.6),(134,D,.69),(121,D,.41),(47,C,1.5),(42,P,.67),(31,R,1.23),(28,C,.63)]:ring(r,col,w)
 for i in range(144):
  a=i*tau/144+q*.09
  line([polar(a,142 if i%3 else 139),polar(a,159 if i%12==0 else 154 if i%3==0 else 149)],C if i%3==0 else D,.83)
 for i in range(12):
  a=tau*i/12-q*.056
  d.polygon([polar(a,174),polar(a-.014,180),polar(a,191),polar(a+.014,180)],C)
  line([polar(a,185),polar(a+pi*.33333,185)],(142,107,71,114),.52)
 for j in [1,-1]:
  path=[xy(113*u,j*50*(1-u*u)) for u in [i/60 for i in range(-60,61)]]
  line(path,P,3.34)
  for i in range(1,38):
   a=i*pi/38;u=cos(a);v=sin(a)
   offset=24 if i%3==1 else 4 if i%2==1 else 11
   if i==19:offset=63
   line([xy(u*114,j*v*55),xy(u*(122+offset),j*v*(59+offset))],C,.9 if i!=19 else 1.7)
 for k in range(87):
  a=k*tau/87;line([polar(a,31.86),polar(a,39.6)],P if k%3==0 else D,.89)
 d.polygon([xy(0,-29),xy(6,0),xy(0,29),xy(-6,0)],fill=R);line([xy(0,-16),xy(0,16)],P,1.24)
 for a in range(4):
  line([polar(pi/2*a,169),polar(pi/2*a,212)],C,.7);line([polar(pi/2*a,211),polar(pi/2*a,216)],P,1.6)
 return im.resize((480,480),Image.Resampling.LANCZOS)
def title(i):
 t=i/24
 base,gold=art();im=base.copy()
 rr=random.Random(173)
 for k in range(270):
  x=rr.uniform(111,1810);y=rr.uniform(0,1110)-rr.uniform(3,25)*t;sz=rr.choice([1,1,1,1,2]);c=int(rr.uniform(49,176)*(.67+.28*sin(rr.uniform(1,6)+t)))
  ImageDraw.Draw(im).ellipse((x,y,x+sz,y+sz),fill=(c,int(c*.74),int(c*.53)))
 sig=emblem(t);side=int(410+22*t/5);sig=sig.resize((side,side),Image.Resampling.LANCZOS)
 light=plate(side,side);shine(light,sig.getchannel('A'),(246,137,49,255),8,.96);light.alpha_composite(sig)
 im.alpha_composite(fade(light,sm((t+.12)/.56)),(960-side//2,264-side//2))
 im.alpha_composite(fade(gold,sm((t-.085)/.82)),(390,419))
 roman=plate(1400,130);d=ImageDraw.Draw(roman)
 track(d,(700,46),'THE SOURCE CODE OF GOD',font('rome',46),10.7,(232,203,152,255))
 for side in (-1,1):
  d.line([(700+side*31,106),(700+side*266,106)],fill=(139,103,61,210),width=1)
 d.polygon([(700,100),(719,106),(700,112),(681,106)],fill=(175,123,59,255))
 im.alpha_composite(fade(roman,sm((t-.385)/.705)),(260,650))
 term=plate(1390,210);d=ImageDraw.Draw(term)
 for j,(msg,st) in enumerate([('ROOT ACCESS GRANTED',1.55),('USER: UNKNOWN INTELLIGENCE',2.03)]):
  count=max(0,round((t-st)*35))
  track(d,(int(695-(font('code',25).getlength(msg)+3.5*(len(msg)-1))/2),32+j*46),msg[:count],font('code',25),3.5,(165,202,177,255) if j==0 else (232,220,188,255),'left')
 if t>2.51:
  ch=plate(1390,74)
  track(ImageDraw.Draw(ch),(695,38),subs[-1][2],font('song',31),3,(213,197,168,255))
  term.alpha_composite(fade(ch,sm((t-2.5)/.35)),(0,101))
 im.alpha_composite(term,(265,815))
 if t>4.54:im=im.point([int(i*sm((5.04-t)/.5)) for i in range(256)]*3+list(range(256)))
 return im.convert('RGB')
if __name__=='__main__':
 srt()
 for k in (9,46,95,114):title(k).save(f'previews/title{k}.png')
 for shot,i in [('shot01',53),('shot02',177),('shot03',302),('shot04',412),('shot05',549),('shot08',776)]:
  im=Image.open(f'previews/timing_H32/{shot}/rgb/{i:04d}.png')
  develop(im,(i-1)/24 if shot!='shot05' else 23.72).save(f'previews/sub{i}.png')
