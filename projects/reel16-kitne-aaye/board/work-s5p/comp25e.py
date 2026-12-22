"""picture 2 (he hears it) and picture 5 (the rice): one locked drawing each, only the pasted parts change"""
import numpy as np
from PIL import Image
from scipy import ndimage as nd
from desk import L
from comp4 import mask
save=lambda a,n:Image.fromarray(a.clip(0,255).round().astype(np.uint8)).save(n)
mix=lambda a,b,m:a*(1-m)+b*m
def match(b,a):                                   # b's flat colours set to a's, blue areas and the rest apart
    same=np.abs(a-b).sum(-1)<45; blue=a[...,2]>a[...,0]+25; out=b.copy(); bl=b[...,2]>b[...,0]+25
    for t,u in((blue,bl),(~blue,~bl)): out[u]+=np.median((a-b)[same&t],0)
    return out
def face(b,a,bx):                                 # b moved so that its nose, mouth and jaw lie on a's
    g=lambda z:z.mean(-1); A=g(a)[bx]; sc=[(np.abs(A-np.roll(g(b),(y,x),(0,1))[bx]).mean(),y,x) for y in range(-12,13) for x in range(-12,13)]; print('face shift',min(sc)); return np.roll(b,min(sc)[1:],(0,1))
def wall(z,add):                                  # wall and floor blue set to the neighbouring pictures
    d=np.clip((z[...,2]-86)/14,0,1)*np.clip((z[...,2]-z[...,0]-35)/15,0,1); return z+d[...,None]*np.array(add,float)
# ---- picture 2
a=L('n1-a.png'); b=match(L('n1w-a.png'),a)
mouth=mask([(262,528),(285,518),(320,518),(340,532),(340,552),(318,562),(285,562),(262,548)],3)
eyes=mask([(186,400),(262,384),(300,376),(376,384),(380,440),(370,482),(300,500),(290,482),(262,482),(258,503),(214,503),(190,470)],3)
for z,n in() and((a,1),(mix(a,b,mouth),2),(mix(mix(a,b,mouth),b,eyes),3)): save(wall(z,(5,4,0)),f'p2-{n}.png')
# ---- picture 5
a=L('n4-a.png'); c=match(L('n5-a.png'),a); d=match(L('n4d-a.png'),a)
def clean(z):                                     # the light runs out softly; no yellow sliver under the door leaf
    yy,xx=np.mgrid[0:1672,0:941]; r,g,bl=z[...,0],z[...,1],z[...,2]
    pl=((xx-728)/119)**2+((yy-1192)/76)**2<1; w=((r-g>16)&(r<198)&(r-bl>-45)&(yy>1170)&(xx>300)&(xx<835)&~pl).astype(float); w=nd.binary_dilation(w>0,iterations=2)&~pl&(yy>1170)&~((r+g+bl<150)&(yy<1300)&(xx<492)); w|=(yy>1268)&(yy<1400)&(xx>280)&(xx<880)&((xx>500)|(yy>1312))&~pl; w=nd.gaussian_filter(w.astype(float),1.2)
    t=np.clip((yy-1200)/125,0,1); t=t*t*(3-2*t); floor=np.median(z[1440:1560,330:640].reshape(-1,3),0); lum=np.clip(z.mean(-1)/np.maximum(nd.median_filter(z.mean(-1)[::1],size=(9,9)),1),.4,1.05)
    z=mix(z,floor*lum[...,None],(w*t)[...,None]); return z
a=mix(a,np.array([36,32,84.])*np.ones_like(a),mask([(500,874),(557,836),(557,874)],.6))   # sliver under the leaf
fb=(slice(626,690),slice(300,410)); cf,df=face(c,a,fb),face(d,a,fb)
eye=np.maximum(mask([(300,584),(362,582),(366,606),(352,622),(314,622),(300,606)],2),mask([(378,582),(420,584),(423,604),(410,619),(384,618),(377,602)],2))
eyeC=np.maximum(mask([(300,584),(362,582),(366,606),(352,622),(314,622),(300,606)],2),mask([(379,582),(417,584),(417,603),(408,616),(396,617),(383,609),(379,600)],1.5))
c=mix(c,np.array([36,32,84.])*np.ones_like(c),mask([(546,844),(556,833),(557,849)],.5))
arm=mask([(350,684),(420,690),(470,770),(545,832),(640,890),(740,950),(800,1050),(800,1128),(700,1128),(606,1128),(606,1262),(484,1262),(478,1140),(415,1010),(385,945),(352,945),(352,860),(352,760)],1.6)
A=mix(a,df,eye); B=mix(mix(a,c,arm),df,eye); C=mix(mix(a,c,arm),cf,eyeC)
E1=mix(a,cf,eyeC)
for n,z in(('p5-1e',E1),('p5-1',A),('p5-2',B),('p5-3',C)): save(wall(clean(z),(7,8,-5)),n+'.png')
