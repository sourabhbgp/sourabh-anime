# layout guides for S4-hall-dusk (view 1 from S2-view, view 2 from a small 3D model of the approved hall, view 3 a crop of the approved hall)
import os, math
from PIL import Image, ImageDraw
os.chdir('/Users/sourabh/Desktop/sourabh-anime/projects/reel16-kitne-aaye/board')
W,H=941,1672; X=lambda p:round(p*W/100); Y=lambda p:round(p*H/100); O=(40,30,28)
# ---- view 1
s=Image.open('frames/S2-view.png').convert('RGB'); k=1.45; ox=56-62*k; oy=178
im=Image.new('RGB',(W,H),(214,160,140)); d=ImageDraw.Draw(im)
a=s.crop((0,0,560,835)); a=a.resize((round(560*k),round(835*k)),Image.LANCZOS)
d.rectangle((0,0,W,oy+round(850*k)),fill=s.getpixel((590,60)))
im.paste(a,(round(ox),oy))
d.rectangle((0,oy+round(822*k),W,H),fill=(150,110,100))            # tile floor
for p in ((-40,H,X(20),1370),(X(25),H,X(33),1370),(X(55),H,X(47),1370),(X(90),H,X(62),1370)): d.line(p,fill=(120,90,84),width=2)
for y in (1410,1470,1560): d.line((0,y,W,y),fill=(120,90,84),width=2)
def strip(box,dst): im.paste(s.crop(box).resize((dst[2]-dst[0],dst[3]-dst[1]),Image.LANCZOS),dst[:2])
strip((598,130,722,424),(X(84),Y(15),X(88),Y(33)))                  # framed picture, squeezed by perspective
strip((760,0,866,638),(X(89),0,X(96.5),Y(36))); strip((866,0,941,596),(X(96.5),0,W,Y(34)))
Q=lambda pts,c:(d.polygon([(X(x),Y(y)) for x,y in pts],fill=c),d.line([(X(x),Y(y)) for x,y in pts+pts[:1]],fill=O,width=4))
Q([(80,60),(86,56),(100,50),(100,78),(84,78)],(222,160,20)); Q([(72,73),(84,72),(100,80),(100,100),(84,100),(72,84)],(240,180,30)); Q([(72,84),(84,100),(74,100),(70,86)],(205,145,15)); Q([(71,66),(80,64),(83,72),(83,80),(72,82)],(232,170,25))
im.save('refs/s4/layout-v1.png')
# ---- view 2: x along the window wall (arch -, TV +), y up, z out of the wall, metres
def proj(cam,tgt,wid,hor):
    fx,fz=tgt[0]-cam[0],tgt[2]-cam[2]; n=math.hypot(fx,fz); fx/=n; fz/=n; rx,rz=-fz,fx; f=n/wid*W
    def P(x,y,z):
        dx,dz=x-cam[0],z-cam[2]; dep=dx*fx+dz*fz; r=dx*rx+dz*rz
        return (W/2+f*r/dep, hor*H/100-f*(y-cam[1])/dep)
    return P
cam=(-1.38,1.0,2.3); P=proj(cam,(0.33,0,0.6),1.12,24)
v=Image.new('RGB',(W,H),(196,190,186)); d=ImageDraw.Draw(v)
def F(pts,c,w=4):
    q=[P(*p) for p in pts]; d.polygon(q,fill=c); d.line(q+q[:1],fill=O,width=w)
F([(-3,0,0),(1.35,0,0),(1.35,2.7,0),(-3,2.7,0)],(200,194,190)); F([(1.35,0,0),(1.35,0,3),(1.35,2.7,3),(1.35,2.7,0)],(182,176,174))
F([(-3,0,0),(1.35,0,0),(1.35,0,1.6),(-1.0,0,1.6)],(150,140,138))
F([(.28,1.02,.01),(1.05,1.02,.01),(1.05,2.05,.01),(.28,2.05,.01)],(214,204,170)); 
for i in range(1,6): F([(.28+.77*i/6,1.02,.01),(.28+.77*i/6,2.05,.01)],(90,55,35),3)
for i in range(1,8): F([(.28,1.02+i*.128,.01),(1.05,1.02+i*.128,.01)],(90,55,35),3)
F([(.0,.9,.05),(.3,.9,.05),(.3,2.1,.05),(.0,2.1,.05)],(236,228,204)); F([(1.03,.9,.05),(1.3,.9,.05),(1.3,2.1,.05),(1.03,2.1,.05)],(236,228,204))
M=(222,162,34); L=(236,178,48); D=(196,138,22)
for a,b in ((.92,.36),(.34,-.22),(-.24,-.8)): # seats, far to near
    F([(b,.45,.35),(a,.45,.35),(a,.9,.2),(b,.9,.2)],M); F([(b,.9,.2),(a,.9,.2),(a,.9,.1),(b,.9,.1)],L); F([(b,.45,.35),(a,.45,.35),(a,.45,.92),(b,.45,.92)],L); F([(b,.45,.92),(a,.45,.92),(a,.3,.92),(b,.3,.92)],M); F([(b,.3,.92),(a,.3,.92),(a,.08,.9),(b,.08,.9)],D)
F([(.92,.62,.2),(1.1,.62,.2),(1.1,.62,.95),(.92,.62,.95)],L); F([(.92,.62,.2),(.92,.62,.95),(.92,.45,.95),(.92,.45,.2)],M); F([(.92,.62,.95),(1.1,.62,.95),(1.1,.08,.95),(.92,.08,.95)],M)
v.save('refs/s4/layout-v2.png')
# ---- view 3
def crop(src,out): Image.open(src).convert('RGB').crop((364,385,797,385+round(433*H/W))).resize((W,H),Image.LANCZOS).save(out)
crop('frames/S0-hall-sofa-day.png','refs/s4/layout-v3.png')
c=Image.new('RGB',(W*3+40,H),'white')
for i in (1,2,3): c.paste(Image.open(f'refs/s4/layout-v{i}.png'),((i-1)*(W+20),0))
c.resize((c.width//2,H//2)).save('/private/tmp/claude-501/s/297108560245/scratchpad/lay.png')
