from core import *
# (slug, first frame, last frame, lens, f-stop or 0, action, sound, camera paths)
cuts=[
('The flood',1,120,31,0,'Waterline dolly left. A cold moon over the open book.','Iron chime, contrabass, water',[
 ((23,-179,7.1),(0,13,14)),((16,-168,8.8),(0,15,15.1)),((9,-157,10.6),(0,17,17.5))]),
('The keeper',121,240,37,2.45,'Rise behind the Warden at the final step.','Warden, staff chime',[
 ((-1.14,-13.8,7.54),(-.05,-7.59,8.33)),((-.49,-12.66,7.89),(.044,-7.52,8.425)),((.363,-11.62,8.11),(.018,-7.44,8.391))]),
('The theft',241,360,58,2.65,'Arc around the raised leather binding. The glyphs have been stolen.','Leaves, brass, susurration',[
 ((1.901,-3.524,9.567),(0,-.48,8.39)),((1.23,-3.253,9.89),(0,-.48,8.469)),((.29,-3.063,10.08),(0,-.48,8.556))]),
('The claimant',361,480,41,3.2,'Over Eli’s shoulder as the cipher changes colour.','Claimant, data interference',[
 ((-.356,-4.954,8.742),(.258,-1.618,8.379)),((-.794,-4.624,8.704),(.227,-1.649,8.471)),((-.997,-4.27,8.86),(.21,-1.647,8.453))]),
('Semantics',481,600,72,4.25,'The cipher wakes in eight groups. Push into the embossed eye.','Pulses and confirmation tone',[
 ((-.568,-2.04,10.14),(0,-.48,8.622)),((-.357,-1.747,10.16),(0,-.48,8.683)),((-.029,-1.349,10.035),(0,-.48,8.704))]),
('The bargain',601,684,29,0,'Tilt over the claimant as the first halo rises.','Claimant, rising harmonic',[
 ((1.458,-6.428,7.275),(.025,-1.232,8.875)),((1.313,-6.772,7.401),(.037,-.81,9.59)),((1.16,-7.145,7.408),(.0,-.86,10.663))]),
('Ascension',685,720,29,0,'Cut to the roofline, where the glyph overtakes the building.','Reverse chime',[
 ((-54,-177,31),(0,13,28)),((-49,-190,45),(0,16,40)),((-41,-206,59),(0,19,50))]),
('The first reader',721,840,31,0,'High orbit. The library goes dark and the eye opens.','Impact, vacuum, machine',[
 ((76,-217,162),(0,25,49)),((48,-237,164),(0,28,51)),((13,-251,153),(0,30,53))])]
def direct():
 out=[]
 for i,(name,first,last,lens,fstop,action,audio,pts) in enumerate(cuts,1):
  sn='shot%02d'%i
  o=cam(sn+' | '+name,*pts[0],lens);o.data.dof.use_dof=bool(fstop)
  if fstop:
   o.data.dof.aperture_fstop=fstop;o.data.dof.aperture_blades=8
  for j,(pos,look) in enumerate(pts):
   f=first+(last-first)*j/2
   o.location=pos;aim(o,look)
   o.keyframe_insert('location',frame=f);o.keyframe_insert('rotation_euler',frame=f)
   target=look if i not in [2,4] else [(-.28,-7.6,8.4),(.23,-1.52,8.4)][i==4]
   o.data.dof.focus_distance=(V(target)-V(pos)).length;o.data.dof.keyframe_insert('focus_distance',frame=f)
  mark=S.timeline_markers.new(name,frame=first);mark.camera=o
  if i==1:S.camera=o
  out.append(dict(shot_id=sn,title=name,start_sec=(first-1)/24,end_sec=last/24,camera=o.name,lens=lens,focus='deep' if not fstop else dict(fstop=fstop,animated=True),action=action,audio_cues=audio,is_3d=True,first=first,last=last,path=pts))
 out.append(dict(shot_id='end',title='THE SOURCE CODE OF GOD',start_sec=35,end_sec=40,camera=None,lens=None,focus=None,action='Typeset emblem / terminal',audio_cues='Resonance',is_3d=False,first=841,last=960))
 return out
