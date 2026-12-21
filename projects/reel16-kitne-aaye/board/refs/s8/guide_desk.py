"""S8-passage-day v3: v2 cropped 1.17x (no new drawing) -> v3-base.png; a rough interior in the opening -> guide-desk.png (the region 10,190,700,1225 enlarged)."""
from PIL import Image, ImageDraw
W,H=941,1672
v=Image.open('S8-passage-day-v2.png').convert('RGB')
x0,y0=W-W/1.17-.6,.08*H; b=v.transform((W,H),Image.AFFINE,(1/1.17,0,x0,0,1/1.17,y0),Image.BICUBIC); 
# v2's slanted tile lines run to a point at the LEFT; this camera stands right of the door: same floor, lines redrawn to 72,42
import numpy as np
from scipy.ndimage import median_filter
a=np.asarray(b).astype(float); f0=1226; m=np.stack([median_filter(a[f0:,:,c],size=(1,81),mode='nearest') for c in range(3)],-1)
box=a[f0:1244,:60].copy(); a[f0:]=m; a[f0:1244,:60]=box; b=Image.fromarray(a.round().astype('uint8'))
VP=(.72*W,.42*H); S=4; big=Image.new('L',(W*S,H*S),0); bd=ImageDraw.Draw(big)
LX=[-820,-598,-376,-154,68,290,512,734,956,1178]
def line(dr,x,ya,yb,s,**k): q=lambda y:(VP[0]+(x-VP[0])*(y-VP[1])/(1228-VP[1])); dr.line((q(ya)*s,ya*s,q(yb)*s,yb*s),**k)
for x in LX: line(bd,x,1226,H,S,fill=150,width=6)
al=np.asarray(big.resize((W,H),Image.LANCZOS)).astype(float)[...,None]/255; al[:1244,:60]=0
a=np.asarray(b)*(1-al)+np.array([70,60,56.])*al; b=Image.fromarray(a.round().clip(0,255).astype('uint8')); b.save('v3-base.png')
g=b.copy(); d=ImageDraw.Draw(g); K=(25,18,15)
X=lambda p:p*W/100; Y=lambda p:p*H/100
L,R,T,B=152,552,Y(12.3),Y(73.5)   # opening
wall=(228,214,201); fl=(186,171,161); wood=(150,86,42); dk=(110,62,32)
d.rectangle((L,T,R,Y(57)),fill=wall); d.rectangle((L,Y(55.6),R,Y(57)),fill=(120,108,100)); d.rectangle((L,Y(57),R,B),fill=fl)
vp=(X(72),Y(42))
for x in LX: line(d,x,Y(57),B,1,fill=(120,108,102),width=1)
d.rectangle((0,Y(55),117,Y(73)),fill=None)
for p in (59.6,62.8,67.2): d.line((L,Y(p),R,Y(p)),fill=(120,108,102),width=1)
# frame and passage back over the overdrawn lines
for bx in ((0,0,L,H),(R,0,W,H)): g.paste(b.crop(tuple(map(int,bx))),(int(bx[0]),0))
# shelf end with books
c=[(90,88,50),(150,60,50),(80,105,150),(50,70,110),(190,140,90),(120,50,60),(90,120,95)]
for i,cc in enumerate(c): d.rectangle((L+i*21,Y(32.9)+(i%3)*5,L+i*21+20,Y(35.6)),fill=cc,outline=K)
d.rectangle((L,Y(35.6),X(33),Y(36.3)),fill=wood,outline=K); d.polygon([(X(29.5),Y(36.3)),(X(31.5),Y(36.3)),(X(31),Y(38.6)),(X(30),Y(38.6))],fill=wood,outline=K)
# desk
d.rectangle((X(33),Y(48),X(34.6),Y(57.2)),fill=dk,outline=K); 
d.rectangle((L,Y(48.9),X(34.5),Y(51)),fill=wood,outline=K)
d.rectangle((X(33.4),Y(48.9),X(35.2),Y(58.6)),fill=wood,outline=K)
d.polygon([(L,Y(46.6)),(X(35),Y(46.6)),(X(35.6),Y(48.3)),(L,Y(48.3))],fill=(165,170,150),outline=K); d.rectangle((L,Y(48.3),X(35.6),Y(48.9)),fill=(140,146,128),outline=K)
# book, lamp, chair
d.polygon([(X(24.6),Y(45.9)),(X(29.4),Y(45.9)),(X(30.2),Y(46.9)),(X(24),Y(46.9))],fill=(70,120,45),outline=K); d.rectangle((X(24),Y(46.9),X(30.2),Y(47.7)),fill=(235,225,200),outline=K)
br=(190,140,60); d.ellipse((X(32.4),Y(46.6),X(35),Y(47.6)),fill=br,outline=K); d.rectangle((X(33.6),Y(43),X(33.9),Y(47)),fill=br,outline=K); d.polygon([(X(31.2),Y(41)),(X(32.6),Y(41)),(X(33.2),Y(43.4)),(X(29.9),Y(43))],fill=br,outline=K)
d.rectangle((L,Y(46.5),X(21.3),Y(50)),fill=(165,95,45),outline=K); d.rectangle((X(20.3),Y(49.5),X(21.2),Y(60.2)),fill=(165,95,45),outline=K); d.rectangle((L,Y(53),X(21.4),Y(54)),fill=(165,95,45),outline=K)
# right jamb: leaf out, clean
j=(150,88,42); d.rectangle((R,T,R+9,Y(73.4)),fill=dk); d.line((R,T,R,Y(73.4)),fill=K,width=2)
g.save('guide-desk-full.png'); g.crop((10,190,700,1225)).resize((1024,1536),3).save('guide-desk.png')
