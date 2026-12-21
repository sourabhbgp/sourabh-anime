# true 3D layout for S6-5-01 (941x1672): camera 56 cm up, horizon 8 % down, f 2000 px, wall turned 5 deg; tiles 60 cm along the wall; cupboard 45 cm deep on 8 cm feet
import numpy as np
from PIL import Image, ImageDraw
W,H=941,1672; SS=3; F=2000.; h=56.; hy=.08*H; Zw=223.; th=np.radians(6); K=(25,22,20)
def P(s,o,z=0):                                # s cm along the wall to the right (0 = picture middle), o cm out from the wall toward us, z cm up
    X=s*np.cos(th)-o*np.sin(th); Z=Zw-s*np.sin(th)-o*np.cos(th); return (W/2+F*X/Z, hy+F*(h-z)/Z)
if __name__=='__main__':
    im=Image.new('RGB',(W*SS,H*SS),(246,238,226)); D=ImageDraw.Draw(im); q=lambda p:[(x*SS,y*SS) for x,y in p]
    pg=lambda p,c:(D.polygon(q(p),fill=c),D.line(q(p+[p[0]]),fill=K,width=5))
    A,B=-300,300
    pg([P(A,0),P(B,0),P(90,190),P(-90,190)],(196,172,160)); pg([P(A,0),P(B,0),P(B,0,7),P(A,0,7)],(150,130,124))
    T=60.
    for i in range(-6,7): D.line(q([P(i*T+23,0),P(i*T+23,180)]),fill=(100,84,78),width=5)
    for o in (22,82,142): D.line(q([P(A if o<50 else -90,o),P(B if o<50 else 90,o)]),fill=(100,84,78),width=5)
    r=-13.; dp=45.                                # cupboard: right side at r
    pg([P(-200,2),P(r,2),P(r,dp),P(-200,dp)],(140,118,110))
    pg([P(r,0,8),P(r,dp,8),P(r,dp,120),P(r,0,120)],(92,100,76))
    pg([P(-200,dp,8),P(r,dp,8),P(r,dp,120),P(-200,dp,120)],(112,119,90))
    for a in (r-9,): pg([P(a+9,dp-9),P(a+9,dp),P(a+9,dp,8),P(a+9,dp-9,8)],(92,108,80)); pg([P(a,dp),P(a+9,dp),P(a+9,dp,8),P(a,dp,8)],(118,134,100))
    pg([P(r,2),P(r,11),P(r,11,8),P(r,2,8)],(92,108,80))
    im=im.resize((W,H),Image.LANCZOS); im.save('guide2.png')
    for n,p in dict(wallL=P(-40,0),wallR=P(50,0),block=P(r,dp),cupbottom=P(r,dp,8),cupback=P(r,0)).items(): print(n,round(p[0]/W*100,1),round(p[1]/H*100,1))
    for y in (52,55,64): print(y,'px/cm',(y/100*H-hy)/h)
