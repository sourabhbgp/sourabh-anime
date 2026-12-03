import sys, numpy as np
from PIL import Image, ImageFilter
def composite(wide, close, s, x, y, feather, out=None, F=1.0):
    W=Image.open(wide).convert('RGB'); C=Image.open(close).convert('RGB')
    # F: wide upscale factor so the close is pasted at the scale s*F relative to the close file
    if F!=1.0: W=W.resize((round(W.width*F),round(W.height*F)),Image.LANCZOS)
    w,h=round(940*s*F*C.width/940),round(1672*s*F*C.width/940)
    cs=C.resize((w,h),Image.LANCZOS) if (w,h)!=C.size else C
    X,Y=round(x*F),round(y*F)
    m=np.zeros((h,w),np.float32)
    yy,xx=np.mgrid[0:h,0:w]
    d=np.minimum(np.minimum(xx,w-1-xx),np.minimum(yy,h-1-yy)).astype(np.float32)
    m=np.clip(d/feather,0,1); m=m*m*(3-2*m)
    base=np.asarray(W,np.float32).copy()
    reg=base[Y:Y+h,X:X+w]
    base[Y:Y+h,X:X+w]=reg*(1-m[...,None])+np.asarray(cs,np.float32)*m[...,None]
    o=Image.fromarray(np.clip(base+0.5,0,255).astype(np.uint8))
    if out: o.save(out)
    return o,(X,Y,w,h)
if __name__=='__main__':
    o,r=composite(sys.argv[1],'close61.png',float(sys.argv[2]),int(sys.argv[3]),int(sys.argv[4]),float(sys.argv[5]),sys.argv[6]); print(r)
