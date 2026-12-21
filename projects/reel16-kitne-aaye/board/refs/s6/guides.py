import math as np
from PIL import Image,ImageDraw
W,H=941,1672; th=np.radians(40); cx=W/2
H0=2.1; w=0.95
def z(s,o,d): return (d-o)*np.cos(th)+s*np.sin(th)
def X(s,o,d,f): return cx-f*(s*np.cos(th)-(d-o)*np.sin(th))/z(s,o,d)
# solved by hand: door outer 0.95 x 2.1 m, near edge 94 % across and 93 % high, far edge 40 %
c,sn=np.cos(th),np.sin(th); x1=(cx-.94*W)*H0/(.93*H); x2=x1+w*c; q=.10*W; k=.93*H/H0
a=q*w*sn/(k*x2-q); f=k*a; d=a*c-x1*sn; s0=a*sn+x1*c; best=(f,d,s0); print(best)
f,d,s0=best
hy=.97*H-f*1.45/z(s0,0,d); print('horizon %',hy/H*100)
def P(s,h,o=0): return (X(s,o,d,f), hy+f*(1.45-h)/z(s,o,d))
im=Image.new('RGB',(W,H),(236,226,212)); D=ImageDraw.Draw(im)
def poly(pts,c): D.polygon(pts,fill=c,outline=(20,20,20))
far=30
D.polygon([P(-.2+s0,0),P(far,0),(0,hy),(0,H),(W,H)],fill=(190,165,150))
poly([P(s0-.6,0),P(far,0),P(far,.09),P(s0-.6,.09)],(150,120,110))
poly([P(s0,0),P(s0+w,0),P(s0+w,H0),P(s0,H0)],(110,55,20))
b=.075
poly([P(s0+b,.01),P(s0+w-b,.01),P(s0+w-b,H0-b),P(s0+b,H0-b)],(176,92,40))
for (u0,u1) in ((.16,.42),(.53,.79)):
  for (h0,h1) in ((.25,.85),(1.05,1.85)):
    poly([P(s0+u0,h0),P(s0+u1,h0),P(s0+u1,h1),P(s0+u0,h1)],(150,75,30))
s1=s0+w+.13; aw=1.06; ah=1.9; ad=.62
poly([P(s1,.08),P(s1,ah),P(s1,ah,ad),P(s1,.08,ad)],(100,100,78))
poly([P(s1,.08,ad),P(s1+aw,.08,ad),P(s1+aw,ah,ad),P(s1,ah,ad)],(125,125,98))
D.line([P(s1+aw/2,.12,ad),P(s1+aw/2,ah-.04,ad)],fill=(20,20,20),width=3)
for n,p in dict(near_top=P(s0,H0),near_foot=P(s0,0),far_top=P(s0+w,H0),far_foot=P(s0+w,0),alm_wall_top=P(s1,ah),alm_front_top=P(s1,ah,ad),alm_far=P(s1+aw,ah,ad)).items(): print(n,round(p[0]/W*100),round(p[1]/H*100))
im.save('board/refs/s6/guide-door.png')
# bed
g=Image.new('RGB',(W,H),(200,150,115)); D=ImageDraw.Draw(g)
Y=lambda p:p/100*H; Q=lambda p:p/100*W
D.rectangle([0,Y(34),W,Y(36)],fill=(110,75,60)); D.rectangle([0,Y(36),W,H],fill=(160,115,95))
D.rectangle([0,Y(50),W,Y(82)],fill=(150,165,190),outline=(20,20,20),width=3)
D.rectangle([0,Y(82),W,Y(88)],fill=(150,90,45),outline=(20,20,20),width=3)
D.rounded_rectangle([Q(68),Y(50),Q(99),Y(68)],60,fill=(230,215,195),outline=(20,20,20),width=3)
D.ellipse([Q(14),Y(52.5),Q(38),Y(59.5)],fill=(110,125,150),outline=(20,20,20),width=3)
g.save('board/refs/s6/guide-bed.png')
c=Image.new('RGB',(W*2+20,H)); c.paste(im,(0,0)); c.paste(g,(W+20,0)); c.save('/private/tmp/claude-501/s/807839410223/scratchpad/g.png')
