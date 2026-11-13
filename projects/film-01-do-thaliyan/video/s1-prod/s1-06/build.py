#!/usr/bin/env python3
"""PILOT S1-06 (night side wide): HyperFrames composite. Approach of video/s1-ek (one pure function of time), but the
picture is ONE flat plate (its own outdoors, post included) with the Amma cel drawings and the kit on it; no parallax. Each layer group has its own
camera factor (parallax). Drawn states are swapped on frame numbers; nothing is warped, rotated or skewed.
Run: python3 build.py ; npx --yes hyperframes@0.9.20 render --fps 24 --quality high --workers 1 --output <mp4> ."""
import json, os
HERE=os.path.dirname(os.path.abspath(__file__))
PIL=os.path.join(HERE,'../../../prod/pilots/s1-06/work')
L=json.load(open(os.path.join(PIL,'layers.json'))); B=json.load(open(os.path.join(PIL,'boxes.json')))
FPS,DUR=24,4.5
IW,IH=L['W'],L['H']
CFG={
'fps':FPS,'dur':DUR,'iw':IW,'ih':IH,'s0':1080/IH,
# camera: NO sideways track and NO parallax in this cut (Sourabh, 2026-11-13: the track with a half-rate far layer read as
# the house moving). One flat picture, one slow centred push 1.00 to 1.05 (x1.012 safe), linear over the whole cut.
'cam':{'z':[1.00*1.012,1.05*1.012],'cx':[0.50,0.50],'cy':[0.50,0.50]},
'f':{'mid':{'x':1.0,'y':1.0,'z':1.0}},
'ref':{},
'amma':[[0,'a'],[6,'i1'],[11,'i2'],[13,'i3'],[15,'i4h1'],[17,'bh1'],[18,'bh2'],[21,'s']],
# eyes: frame 25 the half-lid drawing, 26 the look (the 2 f eye move); blink half, shut, shut, half
'eyes':{'lookHalf':25,'look':26,'blink':[[65,'half'],[66,'shut'],[67,'shut'],[68,'half']]},
# no saree or hem movement without wind (Sourabh, 2026-11-13): the hem loop is removed
'hem':[],
'breath':{'from':21/24,'period':4.2,'amp':1.5},      # image px (2x): peak 3 px = 1.7 px on screen
'AB':B['AB'],'EB':B['EB'],'HB':B['HB'],
'glow':[2236,224,620],'steam':[[1360,1146,-0.0],[1652,1258,1.9]],'steamSize':[160,350],
'moths':[[2200,300,95,60,0.0,30],[2290,270,70,80,2.4,24]],
'mshadow':[1500,470,1820,760,0.35],'dust':[1500,300,2700,1100,7],
}
def img(src,x,y,w=None,h=None,cls='',extra=''):
    size=('width:%dpx;height:%dpx;'%(w,h)) if w else ''
    return '<img class="%s" src="%s" decoding="sync" alt="" style="left:%dpx;top:%dpx;%s" %s/>'%(cls,src,x,y,size,extra)
AB,EB,HB=CFG['AB'],CFG['EB'],CFG['HB']
amma=''.join(img('assets/amma-%s.png'%n,0,0,cls='am',extra='data-am="%s"'%n) for _,n in CFG['amma'])
eyes=''.join(img('assets/eye-%s.png'%n,EB[0]-AB[0],EB[1]-AB[1],cls='am',extra='data-eye="%s"'%n) for n in ('look','half','shut'))
hem=''
sw,sh=CFG['steamSize']
steam=''.join('<div class="steam" data-steam="%d" style="left:%dpx;top:%dpx;width:%dpx;height:%dpx">%s</div>'%(i,x-sw/2,y-sh,sw,sh,
      ''.join('<img src="assets/steam-%d.png" decoding="sync" alt="" data-s="%d"/>'%(k,k) for k in range(4))) for i,(x,y,_) in enumerate(CFG['steam']))
moths=''.join('<div class="moth" data-moth="%d" style="width:%dpx"><img src="assets/moth-0.png" decoding="sync" alt=""/><img src="assets/moth-1.png" decoding="sync" alt=""/></div>'%(i,m[5]) for i,m in enumerate(CFG['moths']))
gx,gy,gr=CFG['glow']
body=f'''
<div class="grp" data-g="mid">{img('assets/plate.jpg',0,0)}
  <div class="mshadow" data-mshadow></div>
  <div class="amma" data-amma style="left:{AB[0]}px;top:{AB[1]}px;width:{AB[2]-AB[0]}px;height:{AB[3]-AB[1]}px">{amma}{eyes}{hem}</div>
  {steam}
  <div class="glow" data-glow style="left:{gx-gr}px;top:{gy-gr}px;width:{2*gr}px;height:{2*gr}px"></div>
  {moths}
  <div class="dustw" data-dust>{'<i></i>'*CFG['dust'][4]}</div>
</div>'''
CORE=open(os.path.join(HERE,'core.js')).read().replace('if (typeof module !== "undefined") module.exports = Core;','')
comp=open(os.path.join(HERE,'tpl','comp.tpl.html')).read().replace('__BODY__',body).replace('__CORE__',CORE).replace('__CFG__',json.dumps(CFG)).replace('__DUR__','%.4f'%DUR).replace('__IW__',str(IW)).replace('__IH__',str(IH))
open(os.path.join(HERE,'compositions','s106.html'),'w').write(comp)
open(os.path.join(HERE,'index.html'),'w').write(open(os.path.join(HERE,'tpl','index.tpl.html')).read().replace('__DUR__','%.4f'%DUR))
json.dump(CFG,open(os.path.join(HERE,'data.json'),'w'),indent=1)
print('built s1-06: %.1f s, %d frames'%(DUR,round(DUR*FPS)))
