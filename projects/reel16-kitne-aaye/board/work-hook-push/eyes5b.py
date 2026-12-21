# wet shine painted on the clean face f5-f: second highlights in the irises, a thin line of water inside the lower lids
import sys, numpy as np
from PIL import Image, ImageDraw, ImageFilter
K=4; im=Image.open('f5-f.png').convert('RGB'); W,H=im.size; a=np.asarray(im).astype(float)
X=lambda x:(141.2+x*1.1166)*K; Y=lambda y:(501.6+y*1.1166)*K
def layer(): i=Image.new('L',(W*K,H*K),0); return i,ImageDraw.Draw(i)
def arr(i,b=0): 
    i=i.resize((W,H),Image.LANCZOS); i=i.filter(ImageFilter.GaussianBlur(b)) if b else i
    return np.asarray(i).astype(float)/255
def spline(p,n=24):
    p=[p[0]]+p+[p[-1]]; o=[]
    for i in range(1,len(p)-2):
        p0,p1,p2,p3=map(np.array,p[i-1:i+3])
        for t in np.linspace(0,1,n,endpoint=False): o.append(tuple(.5*((2*p1)+(p2-p0)*t+(2*p0-5*p1+4*p2-p3)*t*t+(3*p1-p0-3*p2+p3)*t**3)))
    return o+[p[-2]]
L=[(80,228),(98,240),(118,241),(136,250),(152,251),(172,252)]           # upper edge of the water
R=[(309,277),(328,281),(346,289),(368,287),(394,293),(418,287),(438,280)]
Lb=[(168,280),(120,276),(74,256)]; Rb=[(438,322),(380,322),(306,300)]
fill,d=layer(); line,e=layer(); hi,h=layer()
for t,b in((L,Lb),(R,Rb)):
    s=[(X(x),Y(y)) for x,y in spline(t)]
    d.polygon(s+[(X(x),Y(y)) for x,y in b],fill=255); e.line(s,fill=255,width=int(2.0*K),joint='curve')
def el(x,y,rx,ry): h.ellipse((X(x-rx),Y(y-ry),X(x+rx),Y(y+ry)),fill=255)
el(162,235,6.5,8); el(153,249,3,3.6); el(364,260,8,9.5); el(352,274,3.6,4.2)      # irises
el(92,249,6,2.6); el(420,300,8,3); 
lum=a.mean(2); r,g,b=a[...,0],a[...,1],a[...,2]
yy,xx=np.mgrid[0:H,0:W]; zx=(xx-141.2)/1.1166; zy=(yy-501.6)/1.1166
iris=(((zx-150)/31)**2+((zy-215)/44)**2<1)|(((zx-345)/34)**2+((zy-238)/46)**2<1)
skin=(r-b>62)&(lum>130)&~iris; lash=(lum<70)&~iris
ok=np.asarray(Image.fromarray((~(skin|lash)*255).astype('uint8')).filter(ImageFilter.MinFilter(3)).filter(ImageFilter.GaussianBlur(.8))).astype(float)/255
o=a.copy()
f=arr(fill,.6)*ok
o=o*(1-(f*np.where(iris,.34,.5))[...,None])+np.where(iris[...,None],[255,226,196],[196,208,228])*(f*np.where(iris,.34,.5))[...,None]
for m,s in((arr(line,.4)*ok,.95),(arr(hi,.4)*ok,1.)): o=o*(1-(m*s)[...,None])+255*(m*s)[...,None]
Image.fromarray(o.clip(0,255).astype('uint8')).save(sys.argv[1])
