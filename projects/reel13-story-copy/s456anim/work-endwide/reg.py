import sys, numpy as np
from PIL import Image
def g(im): return np.asarray(im.convert('L'),dtype=np.float32)
def register(close_path, wide_path, s0=1/1.7, x0=160, y0=300, mask_right=0.78):
    C=Image.open(close_path).convert('RGB'); Wd=Image.open(wide_path).convert('RGB')
    wg=g(Wd)
    best=None
    # close region used: left part (exclude the foreground arm strip) and top 80%
    for it,(srange,drange,step) in enumerate([(np.arange(0.52,0.66,0.004),60,4),(None,6,1)]):
        if it==1:
            s_c,xc,yc=best[1:]
            srange=np.arange(s_c-0.004,s_c+0.0041,0.0005)
        for s in srange:
            w,h=round(C.width*s),round(C.height*s)
            cs=g(C.resize((w,h),Image.LANCZOS))
            mw,mh=int(w*mask_right),int(h*0.95)
            patch=cs[:mh,:mw]; p=patch-patch.mean()
            cx,cy=(x0,y0) if it==0 else (xc,yc)
            for dy in range(-drange,drange+1,step):
                for dx in range(-drange,drange+1,step):
                    x,y=cx+dx,cy+dy
                    if x<0 or y<0 or x+mw>wg.shape[1] or y+mh>wg.shape[0]: continue
                    q=wg[y:y+mh,x:x+mw]; q=q-q.mean()
                    ncc=(p*q).sum()/np.sqrt((p*p).sum()*(q*q).sum())
                    if best is None or ncc>best[0]: best=(ncc,s,x,y)
        if it==0: x0,y0=best[2],best[3]
    return best
if __name__=='__main__':
    for wp in sys.argv[2:]:
        b=register(sys.argv[1],wp); print(wp, 'ncc %.3f scale %.4f x %d y %d'%b)
