"""Original score and effects. No model or sample-library downloads. Regenerate with .venv/bin/python scripts/sound.py."""
import json,math,wave,random
from pathlib import Path
import numpy as np
SR=48000;N=SR*40;TAU=np.float32(2*math.pi)
rng=np.random.default_rng(78593);random.seed(2341)
def sec(v):return int(round(v*SR))
def clock(d):return np.arange(sec(d),dtype=np.float32)/SR
def smooth(x):return .5-.5*np.cos(np.clip(x,0,1)*np.pi)
def arc(t,a,r):return smooth(t/max(a,.0005))*smooth((len(t)/SR-t)/max(r,.0005))
def db(x):return 10**(x/20)
def rms(x):return float(np.sqrt(np.mean(x*x)))
def peak(x):return float(np.max(abs(x)))+1e-12
def norm(x):return np.asarray(x/peak(x),np.float32)
def mono(x):return np.column_stack([x,x])
def sine(cycles):return np.sin(TAU*cycles)
def load(name):
 with wave.open('assets/audio/'+name+'.wav') as w:
  assert w.getframerate()==SR and w.getnchannels()==1 and w.getsampwidth()==2
  return np.frombuffer(w.readframes(w.getnframes()),'<i2').astype('float32')/32768
def wav(path,x):
 a=np.round(x*32767).clip(-32768,32767).astype('<i2')
 with wave.open(path,'wb') as w:
  w.setframerate(SR);w.setnchannels(1 if a.ndim==1 else a.shape[1]);w.setsampwidth(2);w.writeframes(a.tobytes())
def fftfilter(x,lo,hi,slope=3):
 n=len(x);f=np.fft.rfftfreq(n,1/SR)
 shape=(1+(f/hi)**(2*slope))**-.5
 if lo:shape*=1/np.sqrt(1+(lo/np.maximum(f,.001))**(2*slope))
 return np.fft.irfft(np.fft.rfft(x)*shape,n=n).astype(np.float32)
def noise(d,lo,hi):
 return norm(fftfilter(rng.standard_normal(sec(d),dtype=np.float32),lo,hi))
def sample(x,speed):
 p=np.arange(0,len(x)-1,speed)
 return np.interp(p,np.arange(len(x)),x).astype('float32')
def ir(rt,channel):
 # early discrete returns plus dark diffuse decay
 t=clock(rt);tail=noise(rt,133,4100)*(1-np.exp(-9*t))*np.exp(-6*t/rt)
 tail=tail/(np.sum(tail*tail)**.5+1e-7)
 tail[:sec(.026)]=0
 for i,d in enumerate([.032,.052,.073,.104,.197,.311]):
  tail[sec(d+.0021*channel*(1+i))]+=(.74**i)*(-1)**(i+channel)*.48
 return tail
def space(x,rt,level):
 # use a single FFT per side
 z=mono(x) if x.ndim==1 else x
 n=len(z)+sec(rt);p=2**(n-1).bit_length();y=np.zeros((n,2),'float32');y[:len(z)]=z
 for i in [0,1]:
  s=np.fft.irfft(np.fft.rfft(z[:,i],p)*np.fft.rfft(ir(rt,i),p),p)[:n]
  y[:,i]+=s*db(level)
 return y
def bowed(freq,dur,color=.72,voices=3):
 t=clock(dur);st=np.zeros((len(t),2),'float32')
 for j in range(voices):
  z=random.random()
  # Slow pitch beats, bow changes, slight harmonic stretch
  phi=t*freq*[.9968,1.0004,1.003,1.0018][j]+.014*sine((4.48+z*.8)*t)+.09*sine(.352*t+z)
  a=0
  for h in range(1,12):
   a=a+np.float32(color**(h-1)/h**.72)*sine(h*phi+h*h*.000049*t*freq+random.random())*(.88+.12*sine((.19+.03*h)*t+z*.8))
  a+=noise(dur,790,3700)*.083
  st[:,j%2]+=a;st[:,1-j%2]+=a*.39
 return norm(st*(arc(t,min(1.28,dur*.24),min(1.26,dur*.28))*(.755+.17*sine(.295*t+.29)+.09*sine(.52*t)))[:,None])
def chorus(freq,dur,form):
 t=clock(dur);result=np.zeros((len(t),2),'float32')
 for i in range(4):
  a=0;phi=t*freq*(1+(i-1.5)*.0031)+.017*sine(t*4.76+i*.16)+.021*sine(t*.9)
  for h in range(1,19):
   f=h*freq;aa=.53/h+1.08*math.exp(-.5*((f-form)/91)**2)+.31*math.exp(-.5*((f-1190)/155)**2)+.076*math.exp(-.5*((f-2530)/175)**2)
   a=a+np.float32(aa)*sine(phi*h+random.random())
  result[:,i%2]+=a*(.91+.08*sine(t*.179+i*.41))
 return norm(result*(arc(t,dur*.31,dur*.44))[:,None])
def bell(freq,dur,hardness=1):
 t=clock(dur);x=0
 for i,(ratio,w) in enumerate([(.502,.45),(1,1),(1.198,.364),(1.505,.19),(1.999,.657),(2.522,.35),(2.973,.24),(4.157,.14),(5.432,.12),(6.73,.053)]):
  x=x+np.float32(w*hardness**(i*.22))*sine(t*freq*ratio+.003*ratio*sine(t*4.1))*np.exp(-(2.61+.141*i*i)*t/dur)*(.94+.06*sine(t*3+ratio))
 x+=noise(dur,190,3800)*np.exp(-40*t)*.54
 return norm(x*arc(t,.005,dur*.22))
def boom(base,dur,strike=1):
 t=clock(dur)
 a=sine(t*base+2.38*(1-np.exp(-43*t))+.66*(1-np.exp(-3*t)))
 a=a*np.exp(-4.7*t/dur)+noise(dur,39,218)*np.exp(-3.9*t/dur)*.91
 a+=.219*strike*noise(dur,460,5100)*np.exp(-22*t)+.43*sine(t*base*1.503)*np.exp(-5*t/dur)
 return norm(np.tanh(a*1.21)*arc(t,.004,.3))
def rush(d,f,grain=0):
 t=clock(d)
 a=noise(d,60,f)*.79+noise(d,450,f*5)*.49
 return norm(a*arc(t,d*.92,.049)*(.87+.13*sine(5*t))*(1-grain*.5+grain*.5*np.sign(sine(t*22))))
def page(d):
 t=clock(d);a=noise(d,240,9100);g=arc(t,d*.23,d*.69)*(.68+.19*sine(t*47)+.05*sine(t*256))
 for j in range(20):
  at=random.uniform(.015,d*.84);g+=np.exp(-((t-at)/.0034)**2)*random.uniform(.1,.8)
 return norm(a*g+noise(d,285,1900)*arc(t,.21,.3))
def data(d,f):
 t=clock(d);stepped=np.floor(t*5500)/5500
 v=sine(stepped*f+2*sine(stepped*93))+.42*sine(stepped*f*.533)+noise(d,620,6000)*.48
 return norm(v*arc(t,.002,.04)*np.sign(sine(t*17.2))*np.exp(-2*t/d))
buses={k:np.zeros((N,2),'float32') for k in ['score','atmos','effects','voices']};events=[]
def place(bus,label,at,x,gain,pan=0,fade=(.004,.026),source='Original synthesis | sound.py',src=None):
 start=sec(at);end=min(start+len(x),N);y=x[:end-start].copy()
 t=clock(len(y)/SR)
 if y.ndim==1:y=mono(y)
 if pan:y*=np.array([math.sqrt(1-pan),math.sqrt(1+pan)],np.float32)
 y*=arc(t,*fade)[:,None]*db(gain)
 buses[bus][start:end]+=y
 events.append(dict(bus=bus,cue=label,start_sec=at,end_sec=round(end/SR,4),gain_db=gain,fade=fade,pan=pan,ducking=bus!='voices',file=src or 'assets/audio/'+bus+'.wav',source=source))
def score():
 for t,d,hz,vol,pan in [
 (0,9.6,36.708,-17,.04),(.3,6.1,73.416,-22,-.37),(1.3,6.5,110,-26,.2),(3.94,6.8,77.782,-25,-.26),
 (6.39,5.3,55,-24,-.3),(8.92,6.4,48.999,-20,.1),(9.53,5.1,146.83,-27,.376),
 (10.11,5.3,174.61,-27,-.34),(12.04,4,164.81,-29,.35),(14.6,5.9,36.708,-19,.08),
 (16.99,4.8,69.296,-26,.07),(19.35,6.25,41.203,-20,.2),(19.81,6.87,123.47,-25,-.35),
 (21.62,5.24,58.27,-23,.2),(23.2,5.58,73.416,-19,-.096),(24.1,5.32,110,-23,-.23),
 (25.48,5.61,55,-22,.32),(27.49,4.07,77.78,-19,.33),(28.06,3.21,155.56,-22,-.28),
 (28.104,3.2,146.832,-22,.21),(34.83,5.17,36.708,-16,0),(35.01,4.94,73.416,-21,.2),(35.24,4.7,110,-23,-.23)]:
  place('score',f'Viols {hz}',t,bowed(hz,d,.809 if hz<100 else .758),vol,pan)
 for t,d,hz,f0,vol,pan in [(1.95,7.3,220,590,-28,.36),(8.866,6.92,196,509,-25,-.33),(10.12,5.7,293.67,700,-29,.28),(17.78,6.89,123.472,448,-26,.31),(21.81,7.54,233.08,510,-24,-.21),(24.01,7.42,220,640,-22,.21),(26.11,5.23,293.67,778,-21,-.2),(28.162,3.2,311.13,722,-20,.41),(34.5,5.4,293.67,440,-26,-.24),(35.7,4.3,220,485,-26,.23)]:
  place('score',f'Vowel chord {hz}',t,chorus(hz,d,f0),vol,pan)
 for t,hz,gain in [(.51,146.83,-13.5),(4.75,110,-18),(9.974,587.33,-19),(11.81,698.455,-25),(13.4,622.25,-23),(15.0,440,-21),(22.14,293.66,-22),(24.2,233.08,-19),(28.52,110,-16),(30.517,146.83,-16),(34.97,73.416,-13),(36.21,587.33,-21),(37.45,554.36,-28)]:
  place('score','Iron and glass',t,bell(hz,7 if hz<200 else 4),gain,random.uniform(-.37,.37))
def effects():
 for k in range(2):
  t=clock(40)
  w=noise(40,85,440)*(.56+.22*sine(.174*t+.46*k)+.18*sine(.319*t))+.12*noise(40,1496,5104)*(.68+.3*sine(.45*t+.11*k))
  place('atmos','Highland wind',0,norm(w),-24,-.84+k*1.68,(.66,1.9))
  place('atmos','Ripples',0,norm(noise(7,388,1936)*arc(clock(7),.76,3.8)), -30,k*1.44-.72)
 for t in (2.32,3.687,5.04,7.38,9.869,14.969,19.984,24.336,25.107,28.49,30.34,31.095,34.989,36.612):
  g=-20 if t<9 else (-8.4 if t in [31.095,34.989] else -13.7)
  place('effects','Seismic accent',t,boom(36.72 if t<25 else 41.21,1.28 if t<9 else 2.29),g)
 for at,d,cut,v,p in [(4.92,1,490,-19,.28),(10,.92,660,-20,-.42),(15,1.12,1167,-17,.41),(20,.78,670,-19,-.2),(23.59,1.24,270,-18,.34),(24.95,.81,540,-15,-.35),(28.51,2.28,580,-13,.4),(30.017,1.318,960,-16,-.32),(31.108,1.249,630,-10,.32),(35,.611,560,-24,-.25)]:
  place('effects','Air displacement',at-d,rush(d,cut,.54 if at==15 else 0),v,p)
 for at in (9.91,10.289,11.083,12.238,13.19,14.459):
  place('effects','Dry vellum',at,page(random.uniform(.225,.61)),random.uniform(-24,-16),random.uniform(-.5,.5))
 for at,freq in [(14.641,147),(14.781,311),(15.047,1174),(18.91,98),(19.733,293),(23.224,880),(23.512,440),(30.039,138),(31.15,147),(36.872,110)]:
  place('effects','Clock mutation',at,data(.173,freq),-21,random.uniform(-.396,.396))
 for j,h in enumerate([293.66,440,311.13,587.33,698.46,932.33,880,1174.66]):
  t=20+j*11/24
  place('effects','Glyph %d'%j,t,bell(h,1.39,.52),-21+j*.45,math.sin(j*math.pi/4)*.54)
  place('effects','Pulse',t,boom(h/8,.36,.625),-15)
 for i in range(16):
  at=23.64+i*.463
  place('score','Heartbeat',at,boom([55,55,41.2,49][i%4],.437,.19),-23+i*.502)
  if i>7:place('score','Heartbeat return',at+.221,boom(73.416,.244,.43),-23+i*.32)
 place('effects','The hinge',28.744,bell(110,2.13,.93)[::-1],-14)
 place('effects','Glitch stop',31.189,data(.111,690),-16)
 place('effects','Token',36.63,bell(880,1.6,.535),-25)
 for j,t in enumerate([36.81,37.086,37.394,37.554,37.6,37.67,38.139]):
  place('effects','Terminal key',t,data(.051,150+j*55),-30)
def build():
 score();effects()
 # Stereo room return and sample-accurate sidechain envelopes
 t=clock(40)
 duck=np.ones(N,np.float32)
 for p,q,g in [(5.151,9.843,-5.77),(15.372,18.934,-6.42),(25.267,27.908,-8.2),(31.94,34.80,-16)]:
  duck*=1-(1-db(g))*smooth((t-p+.207)/.21)*smooth((q-t+.401)/.399)
 vacuum=(1-smooth((t-31.22)/.223))+smooth((t-32.863)/1.64)
 master=np.zeros((N,2),np.float32)
 for b,y in buses.items():
  if b=='score':y=space(y,2.98,-13.5)[:N]
  if b=='effects':y=space(y,1.74,-18.5)[:N]
  if b!='voices':y=y*(vacuum*duck)[:,None]
  y=y*arc(t,.017,1.043)[:,None]
  print(b,'true sample peak / rms dB',round(20*math.log10(peak(y)),3),round(20*math.log10(rms(y)),3))
  wav('assets/audio/'+b+'.wav',y/max(1,peak(y)*1.01))
  master+=y
 master=np.tanh(master*.861)
 wav('assets/audio/premaster.wav',norm(master)*db(-2.38))
 Path('config/audio_timeline.json').write_text(json.dumps(dict(sample_rate=SR,channels=2,seed=78593,seconds=40,automation='Sidechain under voices, drop to silence 31.443–32.863 on accompaniment, input gains before room and output normalization.',events=sorted(events,key=lambda x:x['start_sec'])),ensure_ascii=False,indent=2))
if __name__=='__main__':build()
