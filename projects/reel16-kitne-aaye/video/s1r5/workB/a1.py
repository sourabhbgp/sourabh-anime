"""A1: far arm and sleeve of `hold` under the near arm of `slip`. The near arm = its skin area (one piece inside its ink) plus the ink line."""
from comp import *
def farback(hold,slip,seed=(590,1035),ink=2.5,y0=955):
    b,g,r=[ga(slip[...,k],.5) for k in range(3)]; k=((r>185)&(r-b>70)).astype(np.uint8); k=cv2.erode(k,EL(3)); n,l,_,_=cv2.connectedComponentsWithStats(k,connectivity=4); arm=(l==l[seed[1],seed[0]]).astype(np.uint8); assert l[seed[1],seed[0]]>0 and arm[1085,500]==0,'the two arms run into each other'
    d=cv2.distanceTransform(1-cv2.morphologyEx(arm,cv2.MORPH_CLOSE,EL(7)),cv2.DIST_L2,5); d=ga(d,1.); keep=np.clip(ink+1.8-d,0,1)          # 1 on the near arm and its ink
    low=np.zeros((H,Wd),np.float32); xs=np.arange(Wd); ed=np.array([np.where(arm[:1110,x])[0].max() if arm[:1110,x].any() else 0 for x in xs]); yy=np.arange(H)[:,None]; low=((yy>ed[None])&(yy>y0)&(yy<1130)&(xs[None]>=463)&(xs[None]<606)).astype(np.float32)
    m=(low*(1-keep))[:,:,None]; return slip*(1-m)+hold*m
if __name__=='__main__': S('out/F-slip-a1.png',farback(rd('out/F-hold.png'),rd('out/F-slip.png')))
