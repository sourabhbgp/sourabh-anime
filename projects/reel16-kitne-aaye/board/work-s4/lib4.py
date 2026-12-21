"""Scene 4 compositing: every still = a base with only named regions taken from a registered edit (comp.py of round v5)."""
import sys,os,cv2,numpy as np
os.chdir('/Users/sourabh/Desktop/sourabh-anime/projects/reel16-kitne-aaye/board'); sys.path.insert(0,'work-s2v5')
from comp import load,save,align,box_mask,paste,outside_diff
D='work-s4/'; SP='/private/tmp/claude-501/s/297108560245/scratchpad/'
def L(n): return load(D+n+'.png')
def fill(m):
    ff=np.pad(m,1).astype(np.uint8); fm=np.zeros((ff.shape[0]+2,ff.shape[1]+2),np.uint8); cv2.floodFill(ff,fm,(0,0),1); return m|(1-ff[1:-1,1:-1])
def solid(m,close=25,opn=5,grow=5,feather=5,minpx=150):
    m=m.astype(np.uint8)
    if opn: m=cv2.morphologyEx(m,cv2.MORPH_OPEN,np.ones((opn,opn),np.uint8))
    m=cv2.morphologyEx(m,cv2.MORPH_CLOSE,np.ones((close,close),np.uint8)); m=fill(m)
    n,l,s,_=cv2.connectedComponentsWithStats(m,8); m=np.isin(l,[i for i in range(1,n) if s[i,4]>=minpx]).astype(np.uint8)
    m=cv2.dilate(m,np.ones((2*grow+1,)*2,np.uint8)).astype(np.float32); k=feather*2+1; return cv2.GaussianBlur(m,(k,k),feather/2)
def boxpx(shape,b):  # boxes in pixels -> fractions
    h,w=shape[:2]; return [[x0/w,y0/h,x1/w,y1/h] for x0,y0,x1,y1 in b]
def gain(base,edit,m):
    near=cv2.dilate((m>.02).astype(np.uint8),np.ones((15,15),np.uint8)).astype(bool)&~(m>.9); s=near&(np.abs(base-edit).max(2)<40)
    return edit if s.sum()<50 else np.clip(edit*((base[s].mean(0)+1)/(edit[s].mean(0)+1)),0,255)
def reg(base,name,change):
    e=L(name) if isinstance(name,str) else name
    if e.shape!=base.shape: e=cv2.resize(e,(base.shape[1],base.shape[0]),interpolation=cv2.INTER_LANCZOS4)
    o,w=align(base,e,boxpx(base.shape,change)); r=1-box_mask(base.shape,boxpx(base.shape,change),0); print('  reg',name if isinstance(name,str) else '', 'shift',w[:,2].round(2),'residual outside',round(float((np.abs(base-o).max(2)*r).sum()/r.sum()),2)); return o
def take(base,edit,boxes,thr=36,excl=None,**k):
    """edit already registered; mask = where it differs, solid, inside boxes (px)"""
    bm=box_mask(base.shape,boxpx(base.shape,boxes),0); d=(np.abs(base-edit).max(2)>thr)&(bm>0)
    if excl: d&=box_mask(base.shape,boxpx(base.shape,excl),0)==0
    m=solid(d,**k)*cv2.GaussianBlur(bm,(9,9),2)*bm
    if excl: m*=1-box_mask(base.shape,boxpx(base.shape,excl),0)
    e=gain(base,edit,m); return paste(base,e,m),m
def sheet(items,out,h=836):
    r=[]
    for a in items:
        a=np.clip(a,0,255).astype(np.uint8)[...,::-1]; r.append(cv2.resize(a,(round(a.shape[1]*h/a.shape[0]),h),interpolation=cv2.INTER_AREA))
    cv2.imwrite(SP+out,cv2.hconcat(r))
def cells(name,nx=3,ny=2):
    """cut a face grid into its cells (white gutters found from the picture)"""
    a=L(name); w=(a.min(2)>232); cx=np.where(w.mean(0)>.85)[0]; cy=np.where(w.mean(1)>.85)[0]
    def spans(ix,n,N):
        g=np.ones(n,bool); g[ix]=False; s=[]; i=0
        while i<n:
            if g[i]:
                j=i
                while j<n and g[j]: j+=1
                if j-i>n/N*.6: s.append((i,j))
                i=j
            else: i+=1
        return s
    X=spans(cx,a.shape[1],nx); Y=spans(cy,a.shape[0],ny); assert len(X)==nx and len(Y)==ny,(X,Y); return [a[y0:y1,x0:x1] for y0,y1 in Y for x0,x1 in X]
def lowmatch(base,img,hole,s=110,q=8):
    """img with its broad colour made equal to base (measured outside hole); worked out at 1/8 size, it is only a slow gradient"""
    k=1-box_mask(base.shape,boxpx(base.shape,hole),0); k*=(np.abs(base-img).max(2)<40); k3=k[...,None]; h,w=base.shape[:2]
    lo=lambda a:cv2.GaussianBlur(cv2.resize(a,(max(1,w//q),max(1,h//q)),interpolation=cv2.INTER_AREA),(0,0),s/q)
    n,d,c=lo((base+8)*k3),lo((img+8)*k3),lo(k)
    v=np.clip(c[...,None]/.25,0,1); r=(1+(np.clip(n/np.maximum(d,1e-3),.9,1.1)-1)*v*v*(3-2*v)).astype(np.float32); return np.clip((img+8)*cv2.resize(r,(w,h),interpolation=cv2.INTER_LINEAR)-8,0,255)
LAST={}
def fit(b,e,inner,feats,key=None):
    """line the cell up on the face itself (jaw, nose, ears, fringe), not on the redrawn hair: affine, features left out"""
    g=lambda a:cv2.GaussianBlur(cv2.cvtColor(np.clip(a,0,255).astype(np.uint8),cv2.COLOR_RGB2GRAY),(0,0),1.2).astype(np.float32)
    m=np.zeros(b.shape[:2],np.uint8); x0,y0,x1,y1=inner; m[y0:y1,x0:x1]=255
    for x0,y0,x1,y1 in feats: m[y0:y1,x0:x1]=0
    M=np.eye(2,3,dtype=np.float32); best=None
    for dy in (-8,-4,0,4,8):
        W0=np.eye(2,3,dtype=np.float32); W0[1,2]=dy
        try: c,W1=cv2.findTransformECC(g(b),g(e),W0,cv2.MOTION_AFFINE,(3,60,1e-5),m,5)
        except cv2.error: continue
        if best is None or c>best[0]: best=(c,W1)
    c,M=best
    if c>=.95 and key: LAST[key]=M
    if c<.9 and key in LAST: M=LAST[key]
    o=cv2.warpAffine(e.astype(np.float32),M,(b.shape[1],b.shape[0]),flags=cv2.INTER_LANCZOS4|cv2.WARP_INVERSE_MAP,borderMode=cv2.BORDER_REPLICATE); print('  fit',round(c,4),M.round(3).tolist()); return np.clip(o,0,255)
def faces(base,grid,crop,picks,inner,feats,fe=3):
    """picks {name:[(cell,[boxes in crop px]),...]}: whole feature patches (eyes with their shadow, brows, mouth) of a grid cell on the locked head"""
    x,y,w=crop; C=cells(grid); b=base[y:y+w,x:x+w]; out={}; al={}
    for n,ps in picks.items():
        o=b.copy()
        for c,boxes in ps:
            if c not in al: al[c]=fit(b,cv2.resize(C[c],(w,w),interpolation=cv2.INTER_AREA),inner,feats,grid)
            for bx in boxes:
                m=np.zeros((w,w),np.float32); x0,y0,x1,y1=bx; m[y0:y1,x0:x1]=1; m=cv2.GaussianBlur(m,(0,0),fe); r=al[c]
                rim=(m>.05)&(m<.6)&(np.abs(b-r).max(2)<30); r=np.clip(r*((b[rim].mean(0)+1)/(r[rim].mean(0)+1)),0,255) if rim.sum()>50 else r; o=o*(1-m[...,None])+r*m[...,None]
        f=base.copy(); f[y:y+w,x:x+w]=o; out[n]=f
    return out,al
def brown(a,c,r=11):
    """his left iris: gold drawn by mistake turned to the brown of the approved face"""
    x,y=c; p=a[y-r:y+r,x-r-3:x+r+3]; R,G,Bl=p[...,0],p[...,1],p[...,2]; g=((R-Bl)>70)&(R>120)&((R-G)>18)&(G<185)&(Bl<62); w=cv2.GaussianBlur(g.astype(np.float32),(3,3),.6)[...,None]
    l=p.mean(2,keepdims=True)/125; p[:]=p*(1-w)+np.clip(l*np.array([112,72,56],np.float32),0,255)*w; return a
def bags(a,eyes,k=.8):
    """tired shadow under each eye (x, y of the lower lid's middle, half width, height, slope in degrees): skin only"""
    H,W=a.shape[:2]; m=np.zeros((H*4,W*4),np.uint8)
    for x,y,w,h,s in eyes: cv2.ellipse(m,(int(x*4),int(y*4)),(int(w*4),int(h*4)),s,0,180,255,-1)
    m=cv2.resize(m,(W,H),interpolation=cv2.INTER_AREA).astype(np.float32)/255; skin=(a[...,0]>205)&(a[...,1]>135)&(a[...,1]<200)&(a[...,2]>75)&(a[...,2]<160); m*=cv2.GaussianBlur(skin.astype(np.float32),(3,3),.6)
    return a*(1-m[...,None])+a*np.array([k,k*.93,k*.92],np.float32)*m[...,None]
