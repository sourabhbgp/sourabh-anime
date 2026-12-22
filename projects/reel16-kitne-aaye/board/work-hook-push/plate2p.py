# S0-push-2p = picture 2, only the plate area from the edit (p2-X.png)
import sys, numpy as np
from PIL import Image, ImageDraw, ImageFilter
src=sys.argv[1]; L=lambda f:np.asarray(Image.open(f).convert('RGB').resize((941,1672),3)).astype(float); a,b=L('f2-r4.png'),L(src); g=lambda x:x.mean(-1)
t=np.r_[0:860],; bx=[(slice(350,860),slice(20,440)),(slice(1230,1600),slice(100,480)),(slice(560,1000),slice(600,900))]
for q in bx: print('shift',min((round(np.abs(g(a)[q]-np.roll(g(b),(dy,dx),(0,1))[q]).mean(),2),dy,dx) for dy in range(-5,6) for dx in range(-5,6)))
P=[(262,985),(268,955),(292,925),(330,908),(480,908),(515,935),(556,960),(566,1000),(566,1080),(562,1130),(548,1165),(530,1215),(485,1222),(455,1205),(425,1165),(330,1130),(275,1070)]
m=Image.new('L',(941,1672),0); ImageDraw.Draw(m).polygon(P,fill=255); hard=np.asarray(m)>0
w=np.asarray(m.filter(ImageFilter.MinFilter(5)).filter(ImageFilter.GaussianBlur(2))).astype(float)/255
ring=(w>.02)&(w<.98); d=np.abs(a-b).max(-1); print('seam ring diff mean',d[ring].mean().round(1),'over 25:',int((d[ring]>25).sum()),'of',int(ring.sum()))
w=w*hard; o=(a*(1-w[...,None])+b*w[...,None]).clip(0,255).round().astype(np.uint8); Image.fromarray(o).save('f2p.png')
c=np.abs(o.astype(int)-a.astype(int)).max(-1)>0; ys,xs=np.where(c); print('changed box x',xs.min(),xs.max(),'y',ys.min(),ys.max(),'outside mask',int((c&~hard).sum()))
