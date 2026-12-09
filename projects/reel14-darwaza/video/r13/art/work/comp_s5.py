import numpy as np, cv2, scipy.ndimage as nd
from PIL import Image
from reg import ecc, warp
F='board/frames/'; W='video/r13/art/work/'
def L(p): return np.asarray(Image.open(p).convert('RGB'))
def fit(a,shape):
    if a.shape[1]==shape[1]: return a
    return np.ascontiguousarray(np.pad(a,((0,0),(0,max(0,shape[1]-a.shape[1])),(0,0)),mode='edge')[:, :shape[1]])
def changemask(new,old,box,thr=14):
    d=np.abs(new.astype(int)-old.astype(int)).max(2)>thr
    m=np.zeros_like(d); x0,y0,x1,y1=box; m[y0:y1,x0:x1]=d[y0:y1,x0:x1]
    m=nd.binary_closing(m,iterations=6); m=nd.binary_fill_holes(m); m=nd.binary_opening(m,iterations=2)
    return nd.binary_dilation(m,iterations=5)
def feather(m,s=3): return cv2.GaussianBlur(m.astype(np.float32),(0,0),s)[...,None]
def comp(base,top,m): return np.clip(base*(1-m)+top*m,0,255).astype(np.uint8)
def save(a,i): Image.fromarray(a).save(W+'out-'+i+'.png')
def transfer(base_old,base_new,M,target,facebox,ckey):
    """move the edit (base_old->base_new inside M) onto target where target agrees with base_old"""
    w,cc=ecc(base_old,target,facebox)
    bo=warp(base_old,w,target.shape); bn=warp(base_new,w,target.shape)
    Mw=warp((M*255).astype(np.uint8),w,target.shape)>127
    occ=np.abs(target.astype(int)-bo.astype(int)).max(2)>45
    occ=nd.binary_opening(occ,iterations=1); occ=nd.binary_dilation(occ,iterations=4)
    occ=nd.binary_closing(occ,iterations=3)
    m=Mw&~occ; m=nd.binary_opening(m,iterations=2)
    print(ckey,'cc',round(cc,4),'w',np.round(w,3).tolist(),'mask px',int(m.sum()))
    return comp(target,bn,feather(m,2.5)), m
if __name__=='__main__':
    # Scene 5 MCU
    a=L(F+'S5-03a.png'); ax=L(W+'S5-03a-x2.png')
    w,_=ecc(ax,a,(450,750,940,1400)); ax=warp(ax,w,a.shape)
    M3=changemask(ax,a,(0,120,600,820))
    a_new=comp(a,ax,feather(M3)); save(a_new,'S5-03a')
    b=L(F+'S5-03b.png'); mb=nd.binary_dilation(np.abs(b.astype(int)-a.astype(int)).max(2)>20,iterations=7)
    save(comp(a_new,b,feather(mb,2.5)),'S5-03b')
    fb=(160,420,470,760)
    for n in ['S5-03i','S5-03c']:
        out,_=transfer(a,a_new,M3,L(F+n+'.png'),fb,n); save(out,n)
    # Scene 5 medium
    b2=L(F+'S5-02b.png'); bx=fit(L(W+'S5-02b-x2.png'),b2.shape)
    w,_=ecc(bx,b2,(0,700,940,1500)); bx=warp(bx,w,b2.shape)
    # face only (skin, eyes, brows, stubble): keep the approved hair (the edit restyled it)
    skin=np.zeros(b2.shape[:2],bool)
    hsv=cv2.cvtColor(b2,cv2.COLOR_RGB2HSV)
    sk=(hsv[...,0]>=5)&(hsv[...,0]<=25)&(hsv[...,1]>60)&(hsv[...,2]>110)
    box=np.zeros_like(sk); box[440:760,300:600]=True
    sk=nd.binary_closing(sk&box,iterations=8); sk=nd.binary_fill_holes(sk)
    lab,n=nd.label(sk); sk=lab==1+int(np.argmax(nd.sum(sk,lab,range(1,n+1))))
    M2=changemask(bx,b2,(300,440,600,760))&nd.binary_dilation(sk,iterations=6)
    b2_new=comp(b2,bx,feather(M2,2.5)); save(b2_new,'S5-02b')
    fb2=(330,470,560,700)
    for n in ['S5-02a','S5-02c','S5-02c-w1','S5-02c-w2','S5-02c-w3']:
        t=L(F+n+'.png'); out,_=transfer(b2,fit(b2_new,b2.shape),M2,fit(t,b2.shape) if t.shape[1]<b2.shape[1] else t[:, :b2.shape[1]],fb2,n)
        if t.shape[1]!=out.shape[1]: out=np.concatenate([out,t[:,out.shape[1]:]],1)
        save(out,n)
