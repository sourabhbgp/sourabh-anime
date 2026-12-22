"""plate painted out of the desk of S5-1b: a fitted grey (plus the desk's own fine grain) inside the plate's outline"""
import numpy as np
from PIL import Image, ImageDraw, ImageFilter
W5='../work-s5/film/'; L=lambda f:np.asarray(Image.open(f).convert('RGB')).astype(float)
def desk(a):
    yy,xx=np.mgrid[0:1672,0:941]; m=Image.new('L',(941,1672),0); ImageDraw.Draw(m).polygon([(0,1448),(40,1448),(110,1462),(180,1500),(222,1560),(236,1620),(236,1672),(0,1672)],fill=255)
    ma=np.asarray(m)>0; ok=np.zeros_like(ma); t=Image.new('L',(941,1672),0); ImageDraw.Draw(t).polygon([(0,1130),(330,1130),(440,1100),(275,1500),(262,1520),(0,1440)],fill=255); ok=(np.asarray(t)>0)&~ma
    sp=a.max(-1)-a.min(-1); lum=a.mean(-1); ok&=(lum>120)&(lum<165)
    A=np.stack([np.ones_like(xx),xx/941,yy/1672,(xx/941)**2,(yy/1672)**2,xx*yy/941/1672],-1).astype(float); fit=np.zeros_like(a)
    for c in range(3):
        k,*_=np.linalg.lstsq(A[ok],a[ok][:,c],rcond=None); fit[...,c]=A@k
    src=a[1170:1170+224,20:256]; f0=fit[1170:1170+224,20:256]; g=np.zeros_like(a); g[1448:1672,0:236]=(src-f0)
    w=np.asarray(m.filter(ImageFilter.GaussianBlur(2.5))).astype(float)[...,None]/255; w=np.maximum(w,ma[...,None]*1.0)
    print('desk fit err',np.abs(a[ok]-fit[ok]).mean().round(2)); return a*(1-w)+(fit+g)*w
if __name__=='__main__':
    Image.fromarray(desk(L(W5+'S5-1b-2.png')).clip(0,255).round().astype(np.uint8)).save('t-desk.png')
