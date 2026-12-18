"""S1-07 r6: r2_07 with a Papa who moves (r4 frames 757 to 900, film = r4 + 6). Only the far layer changes; the boy is r5's, pixel for pixel. strip <out> <frames> [h] [box] | write"""
import sys; A_=sys.argv[:]; sys.argv=['x','none']; sys.path.insert(0,'video/s1r2/workB'); import r2_07 as o
from r2_07 import *
D='video/s1r6/workB/'; EL=lambda n:cv2.getStructuringElement(2,(n,n)); G=lambda m,s:cv2.GaussianBlur(m.astype(np.float32),(0,0),s); H,Wd=1672,941; PB=(60,330,760,1030)
far=rd(D+'in/p-far-P0.png'); base=rd('board/refs/s107-far.png'); soft0=rd('board/refs/s107-far-soft.png'); sg=min((np.abs(G(base,s)-soft0)[200:1300,50:560].mean(),s) for s in np.arange(.6,4,.2))[1]
P=lambda *p:cv2.fillPoly(np.zeros((H,Wd),np.uint8),[np.int32(p)],1)
ARMZ=P((112,368),(330,368),(330,420),(312,458),(352,520),(392,545),(392,960),(255,960),(232,800),(112,640)); HEADZ=P((330,372),(520,372),(520,580),(440,580),(392,552),(348,528),(336,470))
OLD=None
def drawn(n,zone,src=None):
    x,y,X,Y=PB; b=far[y:Y,x:X]; s=cv2.resize(rd(D+f'out/{n}.png'),(X-x,Y-y),interpolation=cv2.INTER_AREA); still=(1-zone[y:Y,x:X]).astype(np.uint8); g=lambda q:G(cv2.cvtColor(q.clip(0,255).astype(np.uint8),6),.8)
    cc,M=cv2.findTransformECC(g(b),g(s),np.eye(2,3,dtype=np.float32),cv2.MOTION_AFFINE,(3,300,1e-7),still,5); s=cv2.warpAffine(s,M,(X-x,Y-y),flags=cv2.INTER_CUBIC|cv2.WARP_INVERSE_MAP,borderMode=cv2.BORDER_REPLICATE)
    d=b-s; k=((np.abs(d).max(2)<24)&(still>0)).astype(np.float32); off=np.median(d[k>0],0); print(n,'ecc %.4f'%cc,M[:,2].round(2),off.round(1)); s=s+off; d=b-s
    # the green door: where the arm and its old shadow were, the drawing takes the plate's own green, carried in from beside it
    gr=lambda q:(np.abs(G(q,1.)-np.array([88,117,121.])).max(2)<30).astype(np.float32); lit=gr(b)*(b.sum(2)>300); lit=cv2.erode(lit,np.ones((5,5))); door=G(b*lit[:,:,None],26)/(G(lit,26)[:,:,None]+1e-3); gs=gr(s); own=G(s*gs[:,:,None],26)/(G(gs,26)[:,:,None]+1e-3); w=(G(gs,1.)*np.clip(G(lit,26)*8,0,1)*np.clip(G(gs,26)*8,0,1))[:,:,None]
    if n[0]=='p': s=s+(door-own).clip(-14,14)*w
    r=far.copy(); r[y:Y,x:X]=s; return r
def piece(r,zone,t=16,cl=11):
    d=G(np.abs(r-far).max(2),.8); c=((d>t)&(zone>0)).astype(np.uint8); c=cv2.morphologyEx(cv2.morphologyEx(c,cv2.MORPH_OPEN,np.ones((2,2),np.uint8)),cv2.MORPH_CLOSE,EL(cl)); n,l,s,_=cv2.connectedComponentsWithStats(c); c=np.isin(l,[i for i in range(1,n) if s[i,4]>120]).astype(np.uint8); q,_=cv2.findContours(c,cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_NONE); c=cv2.drawContours(np.zeros_like(c),q,-1,1,-1); return G(cv2.dilate(c,EL(5))*zone,1.)[:,:,None]
AR={n:(lambda r:(r,piece(r,ARMZ)))(drawn(n,ARMZ)) for n in ('p2','p3','p4','p5','p6')}; HD={n:(lambda r:(r,piece(r,HEADZ,14)))(drawn(n,HEADZ)) for n in ('t1','t2')}
def still(a,h):
    q=far.copy()
    for s in (AR.get(a),HD.get(h)):
        if s: q=q*(1-s[1])+s[0]*s[1]
    return q
CA={}
def softof(a,h):
    if (a,h) not in CA: CA[a,h]=o.SOFT0+G(still(a,h)-far,sg)
    return CA[a,h]
o.SOFT0=o.L['soft'].copy()
#      hand on the bat | leaves it | sinks, slow at the end ... down, listens | up again after his words | the pat stays at 852
ARMT=[(0,None),(769,'p2'),(773,'p3'),(776,'p4'),(780,'p5'),(785,'p6'),(836,'p5'),(840,'p4'),(843,'p3'),(846,'p2'),(849,None)]
HEADT=[(0,None),(789,'t1'),(793,'t2'),(838,'t1'),(842,None)]
def fn7(f):
    o.L['soft']=softof(st(ARMT,f),st(HEADT,f)); return o.fn(f)
if __name__=='__main__':
    for a in (None,*AR): cv2.imwrite(D+f'out/F-07-{a or "p1"}.png',still(a,None).clip(0,255))
    for h in HD: cv2.imwrite(D+f'out/F-07-{h}.png',still('p6',h).clip(0,255))
    if A_[1]=='strip': strip(fn7,[int(x) for x in A_[3].split(',')],A_[2],int(A_[4]) if len(A_)>4 else 640,eval(A_[5]) if len(A_)>5 else None)
    else: p='video/s1r6/S1-07-r6.mp4'; assert not os.path.exists(p); write(p,757,900,fn7)
