# layout guide for S6-5-01: percent of 941x1672. Floor line 36 (left) to 40 (right) down; cupboard 0-39 across, its right foot 31-39
from PIL import Image, ImageDraw, ImageFilter
W,H=941,1672; X=lambda p:p/100*W; Y=lambda p:p/100*H
im=Image.new('RGB',(W,H),(246,238,226)); D=ImageDraw.Draw(im); K=(20,20,20)
wl=lambda x:36.4+3.4*x/100                                   # wall / floor line
D.polygon([(0,Y(wl(0))),(W,Y(wl(100))),(W,H),(0,H)],fill=(196,172,160))
D.polygon([(0,Y(wl(0)-3.6)),(W,Y(wl(100)-4)),(W,Y(wl(100))),(0,Y(wl(0)))],fill=(150,130,124),outline=K)
hy=6.                                                          # horizon, percent down
def L(x0,vx):                                                  # tile line through (x0 at 100 down) to a vanishing point vx on the horizon
    a=(x0,100.); p=[]
    for t in range(0,1000):
        y=100-t*.1; x=x0+(vx-x0)*(100-y)/(100-hy)
        if y<wl(x): break
        p.append((X(x),Y(y)))
    if len(p)>1: D.line(p,fill=(120,100,92),width=2)
for x in range(-700,900,92): L(x,-260)
for y0,s in ((43.5,4.2),(52.5,6.2),(66,9.2),(88,14)): D.line([(0,Y(y0)),(W,Y(y0+s))],fill=(120,100,92),width=2)
D.polygon([(0,0),(X(37),0),(X(37),Y(34.6)),(0,Y(33))],fill=(107,114,86),outline=K)
D.polygon([(X(28),Y(34.2)),(X(37),Y(34.6)),(X(37),Y(39)),(X(28),Y(38.6))],fill=(112,128,96),outline=K)
im.save('guide.png')
