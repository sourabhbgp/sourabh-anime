"""S1-07 r7: the camera has moved closer (Z), Papa's arm comes down once and stays, he listens and nods once (r4 frames 757 to 900, film = r4 + 6). The boy's drawing, mouth, eyes and breath are r5's. strip <out> <frames> [h] [box] | write"""
import sys; A_=sys.argv[:]; sys.argv=['x','none']; sys.path.insert(0,'video/s1r2/workB'); import r2_07 as o
from r2_07 import *
D='video/s1r6/workB/'; D7='video/s1r7/workB/'; DD=lambda n:(D7 if os.path.exists(D7+f'out/{n}.png') else D)+f'out/{n}.png'; EL=lambda n:cv2.getStructuringElement(2,(n,n)); G=lambda m,s:cv2.GaussianBlur(m.astype(np.float32),(0,0),s); H,Wd=1672,941; PB=(60,330,760,1030)
far=rd(D+'in/p-far-P0.png'); base=rd('board/refs/s107-far.png'); soft0=rd('board/refs/s107-far-soft.png'); sg=min((np.abs(G(base,s)-soft0)[200:1300,50:560].mean(),s) for s in np.arange(.6,4,.2))[1]
P=lambda *p:cv2.fillPoly(np.zeros((H,Wd),np.uint8),[np.int32(p)],1)
ARMZ=P((112,368),(330,368),(330,420),(312,458),(352,520),(392,545),(392,960),(255,960),(232,800),(112,640)); HEADZ=P((330,372),(520,372),(520,580),(440,580),(392,552),(348,528),(336,470))
OLD=None
def drawn(n,zone,src=None):
    x,y,X,Y=PB; b=far[y:Y,x:X]; s=cv2.resize(rd(DD(n)),(X-x,Y-y),interpolation=cv2.INTER_AREA); still=(1-zone[y:Y,x:X]).astype(np.uint8); g=lambda q:G(cv2.cvtColor(q.clip(0,255).astype(np.uint8),6),.8)
    cc,M=cv2.findTransformECC(g(b),g(s),np.eye(2,3,dtype=np.float32),cv2.MOTION_AFFINE,(3,300,1e-7),still,5); s=cv2.warpAffine(s,M,(X-x,Y-y),flags=cv2.INTER_CUBIC|cv2.WARP_INVERSE_MAP,borderMode=cv2.BORDER_REPLICATE)
    d=b-s; k=((np.abs(d).max(2)<24)&(still>0)).astype(np.float32); off=np.median(d[k>0],0); print(n,'ecc %.4f'%cc,M[:,2].round(2),off.round(1)); s=s+off; d=b-s
    # the green door: where the arm and its old shadow were, the drawing takes the plate's own green, carried in from beside it
    gr=lambda q:(np.abs(G(q,1.)-np.array([88,117,121.])).max(2)<30).astype(np.float32); lit=gr(b)*(b.sum(2)>300); lit=cv2.erode(lit,np.ones((5,5))); door=G(b*lit[:,:,None],26)/(G(lit,26)[:,:,None]+1e-3); gs=gr(s); own=G(s*gs[:,:,None],26)/(G(gs,26)[:,:,None]+1e-3); w=(G(gs,1.)*np.clip(G(lit,26)*8,0,1)*np.clip(G(gs,26)*8,0,1))[:,:,None]
    if n[0]=='p': s=s+(door-own).clip(-14,14)*w
    r=far.copy(); r[y:Y,x:X]=s; return r
def piece(r,zone,t=16,cl=11):
    d=G(np.abs(r-far).max(2),.8); c=((d>t)&(zone>0)).astype(np.uint8); c=cv2.morphologyEx(cv2.morphologyEx(c,cv2.MORPH_OPEN,np.ones((2,2),np.uint8)),cv2.MORPH_CLOSE,EL(cl)); n,l,s,_=cv2.connectedComponentsWithStats(c); c=np.isin(l,[i for i in range(1,n) if s[i,4]>120]).astype(np.uint8); q,_=cv2.findContours(c,cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_NONE); c=cv2.drawContours(np.zeros_like(c),q,-1,1,-1); return G(cv2.dilate(c,EL(5))*zone,1.)[:,:,None]
AR={n:(lambda r:(r,piece(r,ARMZ)))(drawn(n,ARMZ)) for n in ('p2','p3','p4','p5','p6')}; HEADN=P((330,372),(530,372),(530,612),(470,604),(392,560),(348,528),(336,470)); HD={n:(lambda r,z:(r,piece(r,z,14)))(drawn(n,HEADN if n[0]=='n' else HEADZ),HEADN if n[0]=='n' else HEADZ) for n in ('t1','t2','n1','n2')}
def still(a,h):
    q=far.copy()
    for s in (AR.get(a),HD.get(h)):
        if s: q=q*(1-s[1])+s[0]*s[1]
    if a: # the green of the door beside his shoulder: one tone
        dz=G(P((262,392),(345,392),(345,800),(262,800)),3)[:,:,None]; tone=np.median(far[640:760,268:290].reshape(-1,3),0); gs=(np.abs(G(q,1.)-tone).max(2)<16).astype(np.float32); gs=cv2.erode(gs,np.ones((3,3))); low=G(q*gs[:,:,None],9)/(G(gs,9)[:,:,None]+1e-3); q=q-(low-tone)*G(gs,1.)[:,:,None]*dz*np.clip(G(gs,9)*6,0,1)[:,:,None]
    return q
CA={}
def softof(a,h):
    if (a,h) not in CA: CA[a,h]=o.SOFT0+G(still(a,h)-far,sg)
    return CA[a,h]
o.SOFT0=o.L['soft'].copy()
#      hand on the bat | leaves it | sinks, slow at the end ... down, and stays down
ARMT=[(0,None),(769,'p2'),(773,'p3'),(776,'p4'),(780,'p5'),(785,'p6')]
#      listens ... one small nod where the pat was | looks at him again
HEADT=[(0,None),(789,'t1'),(793,'n1'),(851,'n2'),(858,'n1')]
Z,ZX,ZY=1.15,1080.,1250.          # the whole picture, boy and room together, from the first frame: the camera stands closer than in 06
SH={3:(78.,-6.),4:(0.,-78.)}          # far (3 channels) to the right: the taped toe stays 60 px inside; near (4 channels) up: the sleeve hem stays in the picture
def zoomed(im,s,fx,fy,dx=0.,dy=0.,border=cv2.BORDER_REPLICATE):
    """the old camera followed by the closer one, in one step, so nothing is scaled twice"""
    import common as c; AFF=SH[im.shape[2]]; M=np.vstack([c.mat(*im.shape[:2],s,fx,fy,dx,dy),[0,0,1]]); K=np.float64([[Z,0,2*(ZX-Z*ZX+AFF[0])],[0,Z,2*(ZY-Z*ZY+AFF[1])],[0,0,1]])
    big=cv2.warpAffine(im,(K@M)[:2],(c.OW*2,c.OH*2),flags=cv2.INTER_CUBIC,borderMode=border); return cv2.resize(big,(c.OW,c.OH),interpolation=cv2.INTER_AREA)
def fn7(f):
    o.HAND[:]=[(0,0)]; o.cam=zoomed; o.L['soft']=softof(st(ARMT,f),st(HEADT,f)); return o.fn(f)
if __name__=='__main__':
    for a in (None,*AR): cv2.imwrite(D7+f'out/F-07-{a or "p1"}.png',still(a,None).clip(0,255))
    for h in HD: cv2.imwrite(D7+f'out/F-07-{h}.png',still('p6',h).clip(0,255))
    if A_[1]=='strip': strip(fn7,[int(x) for x in A_[3].split(',')],A_[2],int(A_[4]) if len(A_)>4 else 640,eval(A_[5]) if len(A_)>5 else None)
    else: p='video/s1r7/S1-07-r7.mp4'; assert not os.path.exists(p); write(p,757,900,fn7)
