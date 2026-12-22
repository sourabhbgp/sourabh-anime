"""Scene 4 r7 = r6 (../../s4r6/work/build.py) with one change: on the plate of 3a (frames 195 to 433 and 476 to 515) Mummy's forearm is work/arm-piece.png, one fixed piece.
build.py frames OUT a b (only those frames) ; build.py check CACHE : what may differ"""
import sys,os; sys.path.insert(0,'video/s4r6/work'); import importlib.util as iu, cv2, numpy as np
q=iu.spec_from_file_location('r6','video/s4r6/work/build.py'); r6=iu.module_from_spec(q); q.loader.exec_module(r6); r5=r6.r5
_p=cv2.imread('video/s4r7/work/arm-piece.png',-1).astype(np.float32); A=_p[...,3:]/255; C=_p[...,:3]; CH=[*range(195,434),*range(476,516)]
def join(p):                                                  # her moved hand (3l): its upper line starts a little higher; one even line from the wrist into it
    from scipy.interpolate import PchipInterpolator as I
    x0,x1,K=1497,1590,4; c=I([1497,1530,1552,1576,1590],[1732,1723.5,1712,1698,1691]); o=p.copy(); m=np.zeros((90*K,(x1-x0)*K),np.uint8); s=m.copy(); xs=np.linspace(x0,x1,400); P=np.stack([(xs-x0)*K,(c(xs)-1680)*K],1).round().astype(np.int32)
    cv2.fillPoly(s,[np.vstack([P,[(P[-1][0],60*K),(0,75*K)]])],255); cv2.polylines(m,[P.reshape(-1,1,2)],False,255,8*K)
    s,m=[cv2.resize(v,(x1-x0,90),interpolation=cv2.INTER_AREA)[...,None]/255. for v in (s,m)]; r=o[1680:1770,x0:x1].astype(float); r=r*(1-s)+np.float32([123,176,248])*s; r=r*(1-m)+np.float32([8,8,10])*m; o[1680:1770,x0:x1]=r.round().astype(np.uint8); return o
def frame(f,arm=True):
    p,z,x,y=r5.QS[max(k for k in range(7) if r5.CUT[k]<=f)](f)
    if arm and f in CH:
        p=(p*(1-A)+C*A).round().astype(np.uint8)
        if f<434 and r5.on(f,r5.NEEDLE): p=join(p)
    return r5.shoot(p,z,x,y,(1080,1920))
if __name__=='__main__':
    O=sys.argv[2]; os.makedirs(O,exist_ok=True)
    for f in range(int(sys.argv[3]),int(sys.argv[4])): cv2.imwrite(f'{O}/{f:04d}.png',frame(f),[cv2.IMWRITE_PNG_COMPRESSION,1])
