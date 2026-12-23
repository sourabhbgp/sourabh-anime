"""Where may the watermark sit? Builds one mask per frame of things it must not touch (skin, page, address, Mummy's skin),
from the same camera and layers as the film. usage: wmtest.py [X Y]   (else: searches)"""
import sys; A=sys.argv[1:]; sys.argv=['x']; sys.path.insert(0,'build/work')
import render as r, cv2, numpy as np
D=4; oh,ow=480,270; BEZ=635              # top edge of the monitor's frame on the plate
def skin(bgr):
    h=cv2.cvtColor(np.clip(bgr,0,255).astype(np.uint8),cv2.COLOR_BGR2HSV); H,S,V=[h[...,i].astype(int) for i in range(3)]
    return ((H>=6)&(H<=19)&(S>85)&(S<200)&(V>105)).astype(np.uint8)
wm=cv2.imread('../../brand/watermark/watermark.png',-1); print('png',wm.shape); ys,xs=np.where(wm[...,3]>8); 
wm=wm[ys.min():ys.max()+1,xs.min():xs.max()+1]; w=int(round(ow*0+190)); h=int(round(wm.shape[0]*w/wm.shape[1])); print('size',w,h)
film=cv2.VideoCapture('screen/film-full.mp4'); ff=[]
while True:
    ok,a=film.read()
    if not ok: break
    ff.append(a)
f17=r.film17; cache={}; M=np.zeros((684,oh,ow),bool); HM=np.zeros((684,oh,ow),bool)
al=r.addr[...,3]>20
def put(m,c,src=1.,off=(0,0)):
    z,tx,ty=c; return cv2.warpAffine(m,np.float32([[z/src/D,0,(z*off[0]+tx)/D],[0,z/src/D,(z*off[1]+ty)/D]]),(ow,oh),flags=cv2.INTER_AREA)
for f in range(684):
    room,him=r.cam(f/30); m=np.zeros((oh,ow),np.float32)
    if him[0]<9:
        k=str(r.HIMJ['frames'][f]['layers'])
        if k not in cache:
            p=r.himpic(f); a=p[...,3]>60; s=(skin(p)&a).astype(np.uint8); s=cv2.morphologyEx(s,cv2.MORPH_OPEN,np.ones((13,13),np.uint8))
            cache={k:(cv2.GaussianBlur(s.astype(np.float32),(0,0),2),a.astype(np.float32))}
        hj=r.HIMJ['frames'][f]['him']; q=hj['pivot']; o=(hj['scale'],q[0]*(1-hj['scale'])+(0 if f>118 else hj['x']),q[1]*(1-hj['scale'])+hj['y'])
        g=r.mul(him,o); m=np.maximum(m,put(cache[k][0],g)); HM[f]=put(cache[k][1],g)>.3
    if 319<=f<660:
        z,tx,ty=room
        if room[0]<6: x0,y0,x1,y1=[int(v/D) for v in (z*r.SCR[0]+tx,z*r.SCR[1]+ty,z*r.SCR[2]+tx,z*r.SCR[3]+ty)]; m[max(0,y0):max(0,y1),max(0,x0):max(0,x1)]=1
    if 545<=f<=652: m=np.maximum(m,cv2.resize(al.astype(np.float32),(ow,oh),interpolation=cv2.INTER_AREA)*9)
    if f<103 or f>=660:
        a=ff[f] if f<103 else f17; s=skin(a); s=cv2.morphologyEx(s,cv2.MORPH_OPEN,np.ones((15,15),np.uint8)).astype(np.float32)
        m=np.maximum(m,put(s,room,1080/r.FILM[2],r.FILM[:2]))
    if 84<=f<=656:                      # v2: visible frames only; the whole monitor with its frame counts as untouchable
        z,tx,ty=room; m[max(0,int((z*BEZ+ty)/D)):max(0,int((z*925+ty)/D)),max(0,int((z*20+tx)/D)):max(0,int((z*500+tx)/D))]=1
    else: m[:]=0
    M[f]=m>.12
k=np.ones((7,7),np.uint8); G=np.stack([cv2.dilate(m.astype(np.uint8),k) for m in M]).astype(bool)      # 12 px margin
def hits(x,y): return np.where(G[:,y//D:(y+h)//D+1,x//D:(x+w)//D+1].any((1,2)))[0], np.where(HM[:,y//D:(y+h)//D+1,x//D:(x+w)//D+1].any((1,2)))[0]
def runs(a):
    o=[]; 
    for v in a:
        if o and v==o[-1][1]+1: o[-1][1]=v
        else: o.append([v,v])
    return [f'{a}-{b}' for a,b in o]
if A: 
  for p in A:
    X,Y=map(int,p.split(',')); a,b=hits(X,Y); print(p,'touch',runs(a),'| over his clothes or chair',runs(b))
else:
    c=[]
    for y in range(232,1500-h,12):
        for x in range(64,1016-w,12):
            if y+h>900 and x+w>940: continue
            a,b=hits(x,y); c.append((len(a),len(b),x,y))
    c.sort(); print(c[:12]); 
    for y0 in range(232,1500,120): 
        q=[v for v in c if y0<=v[3]<y0+120]; q and print(y0,q[:2],runs(hits(q[0][2],q[0][3])[0]))
    for x,y in ((66,1440),(66,1460),(66,1400)): print(x,y,*map(runs,hits(x,y)))
heat=(G.mean(0)*255*3).clip(0,255).astype(np.uint8); cv2.imwrite('build/work/wm-heat.png',cv2.resize(heat,None,fx=2,fy=2))
