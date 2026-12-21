"""In-between drawings where one person moves and the room must not: the person is cut out of each approved still (matte), moved part way
by a smooth field fitted on matching lines, and laid over the still room. Below half way A's lines only, above only B's: never two drawings mixed.
  unit.py matte NAMES | unit.py mid A B t t t"""
import cv2, numpy as np, os, sys
from scipy.interpolate import RBFInterpolator
cv2.setNumThreads(3); F='board/frames/S4-'; W='video/s4r2/work/'; os.makedirs(W+'mid',exist_ok=True); os.makedirs(W+'matte',exist_ok=True)
him2d=[(19,43),(22,37),(27,33),(38,32.5),(46,34.5),(50,38),(53.5,43),(52.5,47),(47,50),(41,53.5),(39.5,56),(37.5,62),(40.4,63),(40.7,66.6),(39,70),(40,76),(48,77),(57,82),(60.5,86),(59.5,92),(57,100),(40.5,100),(42.5,95),(43,91.5),(26,95),(26,100),(9,100),(8,90),(3,82),(4,76),(6,71),(9,64),(9,56),(12,49),(18,46.8),(24,47)]
him2e=[(20,44.5),(22,39),(27,35.5),(38,34.7),(46,37),(50,41),(53.5,45),(52.5,49),(47,52.5),(41,55.5),(39.5,57),(37.5,62),(38.7,64.5),(40.4,65.5),(40.7,69),(39,71),(40.5,76),(48,77.5),(57,82),(60.5,86),(59.5,92),(57,100),(40.5,100),(42.5,95),(43,91.5),(26,95),(26,100),(9,100),(8,92),(4,87),(0,83),(0,64),(3,57.5),(9,52),(17,49.3),(26,49)]
him3g=[(3.5,21),(6,15),(6.5,10.5),(12,5),(20,3),(20,0),(63,0),(69,5),(73.5,9.5),(76,14),(75.5,19),(71,26),(64,31),(58,36),(50,40),(45,43),(42,47),(41.5,53),(44,57),(49,58.5),(47,66),(46.5,72),(44,78),(43.5,84),(48,86),(55,89),(63,93),(76,100),(0,100),(0,33.5),(9,32),(17,32.5),(15,28),(9,25)]
him3h=[(3,22),(2,14.5),(5,8),(12,4.5),(18,0),(53,0),(59,4),(70,9),(70.5,15),(67,21),(63,28),(57,33),(52,37),(46,40.3),(39,40),(44,43),(46.5,48),(46.5,60),(46,72),(44,78),(43.5,84),(48,86),(55,89),(63,93),(76,100),(0,100),(0,38),(10,36.5),(20,35),(18,30),(8,25)]
him4a=[(3,33),(6,28),(11,22),(25,20.5),(35,22),(44,27),(48.5,35),(45,38),(42,42),(36,46),(36,47.5),(46,49.5),(49,57),(49,67),(46.5,70),(46,80),(47,84),(50,90),(49,100),(0,100),(0,87),(2.2,82),(3,74),(1.2,66),(1,58),(2,50),(8,46.5),(18,46),(18,43),(8,39)]
him4b=[(2,32),(5,27),(11,21.5),(25,20.5),(35,22),(43,27),(48,34),(45,38),(42,42),(36,45),(32,47),(40,49),(47,51),(48.5,59),(49.5,67),(46.5,70),(46,80),(47,84),(50,90),(49,100),(0,100),(0,51),(9,49),(17,48),(18,44),(8,39)]
P={'2d':him2d,'2e':him2e,'3g':him3g,'3h':him3h,'4a':him4a,'4b':him4b}
PAIR={'2d':'2e','2e':'2d','3g':'3h','3h':'3g','4a':'4b','4b':'4a'}
rd=lambda n:cv2.imread(F+n+'.png')
def matte(n):
    A=rd(n); H,Wd=A.shape[:2]; a=cv2.resize(A,(941,1672),interpolation=cv2.INTER_AREA); p=np.zeros((1672,941),np.uint8)
    cv2.fillPoly(p,[np.int32([(x*9.41,y*16.72) for x,y in P[n]])],1); k=lambda r:cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(2*r+1,2*r+1))
    q=cv2.copyMakeBorder(p,60,60,60,60,cv2.BORDER_REPLICATE); s=cv2.erode(q,k(26))[60:-60,60:-60]; o=cv2.dilate(p,k(14))
    g=np.where(s,1,np.where(p,3,np.where(o,2,0))).astype(np.uint8); cv2.grabCut(a,g,None,np.zeros((1,65)),np.zeros((1,65)),4,cv2.GC_INIT_WITH_MASK)
    m=((g==1)|(g==3)).astype(np.uint8)
    hs=cv2.cvtColor(a,cv2.COLOR_BGR2HSV); top=int({'2d':46,'2e':48.5,'3g':31.5,'3h':34.5,'4a':45,'4b':45.5}[n]*16.72)   # above the collar: no wall, curtain, window or sofa between the hair tips
    off=((hs[...,1]<128)&(hs[...,2]>88))|((hs[...,0]>14)&(hs[...,0]<45)&(hs[...,2]>60)&(hs[...,1]>60)); off[top:]=False; m[off&(s==0)]=0
    o3=cv2.morphologyEx(m,cv2.MORPH_OPEN,k(1)); m&=cv2.dilate(o3,k(6))|s   # no stray curtain or sofa lines
    b=cv2.resize(rd(PAIR[n]),(941,1672),interpolation=cv2.INTER_AREA); dk=(a.max(2)<(56 if n[0]=='2' else 78)); thick=cv2.morphologyEx(dk.astype(np.uint8),cv2.MORPH_OPEN,k(3))>0; tip=dk&((np.abs(a.astype(int)-b).max(2)>22)|thick)&(cv2.dilate(p,k(22))>0)   # hair tips: dark here, not in the other still
    tip[top:]=False; tip=tip.astype(np.uint8)|m; c,l,st,_=cv2.connectedComponentsWithStats(tip,connectivity=8); m=np.where(np.isin(l,np.unique(l[(s>0)&(m>0)])) & (tip>0),1,0).astype(np.uint8)
    big=cv2.dilate(cv2.morphologyEx(dk.astype(np.uint8),cv2.MORPH_OPEN,k(5)),k(3))>0; line=(a.max(2)<110)&(b.max(2)<110)&(np.abs(a.astype(int)-b).max(2)<=22)&~big&(s==0); line[top:]=False; line&=(n[0]!='2'); m[line]=0   # curtain, window and sofa lines belong to the room
    o4=cv2.connectedComponentsWithStats(m); m=(o4[1]==1+np.argmax(o4[2][1:,4])).astype(np.uint8)
    c,l,st,_=cv2.connectedComponentsWithStats(m); m=np.isin(l,[i for i in range(1,c) if st[i,4]>400]).astype(np.uint8)
    c,l,st,_=cv2.connectedComponentsWithStats(1-m); m[np.isin(l,[i for i in range(1,c) if st[i,4]<250])]=1
    M=cv2.resize(m.astype(np.float32),(Wd,H),interpolation=cv2.INTER_CUBIC); M=(cv2.GaussianBlur(M,(0,0),1.6)>.42).astype(np.uint8)*255; cv2.imwrite(W+f'matte/{n}.png',M)
    v=cv2.resize(A,(480,853),interpolation=cv2.INTER_AREA); w=cv2.resize(M,(480,853))[...,None]/255.; return np.hstack([v,(v*w+np.float32([255,0,255])*(1-w)).astype(np.uint8)])
def dis(a,b):
    g=lambda i:cv2.GaussianBlur(cv2.cvtColor(cv2.resize(i,None,fx=.5,fy=.5,interpolation=cv2.INTER_AREA),6),(0,0),1.2)
    d=cv2.DISOpticalFlow_create(cv2.DISOPTICAL_FLOW_PRESET_MEDIUM); d.setFinestScale(0); d.setPatchSize(16); d.setPatchStride(4); return d.calc(g(a),g(b),None)
def field(A,B,mA,mB,lim=140,smooth=30.):
    """smooth field A > B on the person, from points that agree both ways; returned at full size"""
    grey=np.uint8([128,60,200]); a=np.where(mA[...,None]>0,A,grey); b=np.where(mB[...,None]>0,B,grey); f=dis(a,b); r=dis(b,a); h,w=f.shape[:2]
    yy,xx=np.mgrid[0:h,0:w].astype(np.float32); rb=cv2.remap(r,xx+f[...,0],yy+f[...,1],cv2.INTER_LINEAR,borderMode=1); e=np.hypot(*(f+rb).transpose(2,0,1))
    g=cv2.cvtColor(cv2.resize(a,(w,h),interpolation=cv2.INTER_AREA),6); tex=cv2.GaussianBlur(np.abs(cv2.Laplacian(g.astype(np.float32),cv2.CV_32F)),(0,0),2)
    ok=(e<1.2)&(tex>6)&(cv2.erode(cv2.resize(mA,(w,h)),np.ones((5,5),np.uint8))>128)&(np.hypot(f[...,0],f[...,1])<lim/2)
    ys,xs=np.nonzero(ok); rng=np.random.default_rng(1); i=rng.permutation(len(ys))[:1400]; X=np.c_[xs[i],ys[i]].astype(float); V=f[ys[i],xs[i]].astype(float)
    for _ in range(4):
        q=RBFInterpolator(X/100,V,kernel='thin_plate_spline',smoothing=smooth,neighbors=None); d=np.hypot(*(q(X/100)-V).T); k=d<max(1.5,2.2*np.median(d))
        if k.all(): break
        X,V=X[k],V[k]
    gy,gx=np.mgrid[0:h+16:16,0:w+16:16]; G=q(np.c_[gx.ravel(),gy.ravel()]/100).reshape(*gx.shape,2).astype(np.float32)
    full=cv2.remap(G,(np.mgrid[0:2*h,0:2*w][1]/32).astype(np.float32),(np.mgrid[0:2*h,0:2*w][0]/32).astype(np.float32),cv2.INTER_CUBIC)*2
    e=np.minimum(np.arange(2*w),1e9)/(.03*2*w); v=np.minimum(np.arange(2*h),np.arange(2*h)[::-1])/(.02*2*h); full*=(np.clip(e,0,1)[None]*np.clip(v,0,1)[:,None]).astype(np.float32)[...,None]   # pinned where the picture edge cuts him
    print('  points',len(X),'median misfit px',round(float(np.median(d))*2,2),'move median/99%',[round(float(np.percentile(np.hypot(full[...,0],full[...,1])[mA>0],p)),1) for p in (50,99)],flush=True); return full
def back(f,t):       # inverse of x > x + t f(x), three fixed point steps
    h,w=f.shape[:2]; yy,xx=np.mgrid[0:h,0:w].astype(np.float32); u,v=xx.copy(),yy.copy()
    for _ in range(4):
        g=cv2.remap(f,u,v,cv2.INTER_LINEAR,borderMode=1); u,v=xx-t*g[...,0],yy-t*g[...,1]
    return u,v
def along(img,hole,axis):      # hidden room filled along the way its lines run, from the nearest room pixels on both sides
    if axis==0: return along(img.transpose(1,0,2),hole.T,1).transpose(1,0,2)
    h,w=hole.shape; x=np.arange(w)[None].repeat(h,0); ok=~hole; l=np.maximum.accumulate(np.where(ok,x,-1),1); r=np.minimum.accumulate(np.where(ok,x,w)[:,::-1],1)[:,::-1]
    y=np.arange(h)[:,None]; dl=np.where(l>=0,x-l,10**6).astype(np.float32); dr=np.where(r<w,r-x,10**6).astype(np.float32); t=np.clip((dl/(dl+dr+1e-3)-.5)*3+.5,0,1)[...,None]
    L,Q=img[y,l.clip(0)],img[y,r.clip(0,w-1)]; return (L*(1-t)+Q*t).round().astype(np.uint8)
def mid(a,b,ts,**kw):
    A,B=rd(a),rd(b); mA,mB=(cv2.imread(W+f'matte/{n}.png',0) for n in (a,b)); print(a,b); fA,fB=field(A,B,mA,mB,**kw),field(B,A,mB,mA,**kw); K=np.ones((5,5),np.uint8)
    dA,dB=cv2.dilate(mA,K)>0,cv2.dilate(mB,K)>0; un=cv2.dilate(((mA>0)|(mB>0)).astype(np.uint8),K)
    both=(dA&dB).astype(np.uint8); top=int({'2':48.5,'3':34.5,'4':45.5}[a[0]]/100*A.shape[0]); un[:top]=1      # hair tips travel freely; below the collar he stays inside his two drawn places
    near=cv2.dilate(((mA>0)|(mB>0)).astype(np.uint8),np.ones((61,61),np.uint8))>0; df=(np.abs(A.astype(int)-B).max(2)>14)&near; df[top:]=False; lim=60 if a[0]=='2' else 90
    fat=lambda x:cv2.dilate(x.astype(np.uint8),np.ones((5,5),np.uint8))>0; dA|=fat(df&(A.max(2)<lim)); dB|=fat(df&(B.max(2)<lim)); hole=(dA&dB).astype(np.uint8)
    plate=np.where((dA&~dB)[...,None],B,A); small=cv2.inpaint(cv2.resize(plate,None,fx=.25,fy=.25,interpolation=cv2.INTER_AREA),cv2.dilate(cv2.resize(hole,None,fx=.25,fy=.25,interpolation=cv2.INTER_NEAREST),np.ones((3,3),np.uint8)),4,cv2.INPAINT_TELEA)
    k3=np.ones((3,3),np.uint8); same=(np.abs(A.astype(int)-B).max(2)<=16)&(cv2.dilate(mA,k3)==0)&(cv2.dilate(mB,k3)==0)      # the room, alike in both stills: never touched
    fill=cv2.resize(small,(A.shape[1],A.shape[0]),interpolation=cv2.INTER_CUBIC)
    H0,W0=hole.shape; h0=cv2.dilate(hole,np.ones((7,7),np.uint8))>0; hx=along(plate,h0,1)
    if a[0]=='4': vx=along(plate,h0,0); c0=int(.185*W0); hx[:int(.455*H0),:c0]=vx[:int(.455*H0),:c0]
    fill=np.where((np.arange(H0)<top)[:,None,None],hx,fill)
    for t in ts:
        S,f,m,s,room,other,hid=(A,fA,mA,t,A,B,dA) if t<=.5 else (B,fB,mB,1-t,B,A,dB)
        bg=np.where((hid&(dB if t<=.5 else dA))[...,None],fill,np.where(hid[...,None],other,room)).astype(np.uint8); bg[same]=room[same]                   # behind him: the room as the other still shows it
        core=both.copy(); core[:top]=cv2.erode(both,np.ones((41,41),np.uint8))[:top]; bg=np.where(core[...,None]>0,B if a=='2d' else S,bg)   # hidden in both: his own colour, always covered
        u,v=back(f,s); w=cv2.remap(S,u,v,cv2.INTER_CUBIC,borderMode=1).astype(np.float32); q=cv2.remap(cv2.GaussianBlur(m,(0,0),1.),u,v,cv2.INTER_LINEAR,borderMode=0).astype(np.float32)/255
        q=q*cv2.GaussianBlur(un.astype(np.float32),(0,0),1.); o=bg*(1-q[...,None])+w*q[...,None]; cv2.imwrite(W+f'mid/{a}-{b}-{round(t*100):02d}.png',o.clip(0,255).round().astype(np.uint8))
if __name__=='__main__':
    if sys.argv[1]=='matte': cv2.imwrite(sys.argv[2],np.vstack([matte(n) for n in sys.argv[3:]]),[1,90])
    else: mid(sys.argv[2],sys.argv[3],[float(x) for x in sys.argv[4:]])
