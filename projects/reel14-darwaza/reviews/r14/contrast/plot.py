"""plot.png with PIL: per frame (5-frame smoothed) luma band p5..p95, p1, p99, mean; contrast p95-p5; saturation. Scene borders red."""
import json, numpy as np
from PIL import Image, ImageDraw, ImageFont
r=json.load(open('frames.json')); sh=json.load(open('shots.json')); N=len(r)
sm=lambda key: np.convolve([x[key] for x in r],np.ones(5)/5,'same')
Wd,L,P=1800,60,20; H1,H2,H3=300,160,160; Ht=H1+H2+H3+4*P+30
im=Image.new('RGB',(Wd+L+P,Ht),'white'); d=ImageDraw.Draw(im); f=ImageFont.truetype('/System/Library/Fonts/Helvetica.ttc',13)
X=lambda i: L+i*Wd/N
def panel(y0,h,series,lo,hi,title,band=None):
    d.rectangle([L,y0,L+Wd,y0+h],outline=(150,150,150)); d.text((L+4,y0+2),title,fill='black',font=f)
    Y=lambda v: y0+h-(np.clip(v,lo,hi)-lo)/(hi-lo)*h
    for v in np.linspace(lo,hi,5): d.text((4,Y(v)-7),f"{v:.0f}",fill='gray',font=f); d.line([L,Y(v),L+Wd,Y(v)],fill=(235,235,235))
    if band:
        a,b=band
        for i in range(N): d.line([X(i),Y(a[i]),X(i),Y(b[i])],fill=(200,215,240))
    for s,c in series: d.line([(X(i),Y(s[i])) for i in range(N)],fill=c,width=2)
y=P+20
d.text((L,4),'Darwaza r13 tone per frame. Red lines = scene borders. Top: blue band p5..p95, black p1, orange p99, green mean. Middle: contrast p95-p5. Bottom: saturation (HSV S mean).',fill='black',font=f)
panel(y,H1,[(sm('p1'),(0,0,0)),(sm('p99'),(230,130,0)),(sm('mean'),(0,150,0))],0,255,'luma',band=(sm('p5'),sm('p95')))
panel(y+H1+P,H2,[(sm('p95')-sm('p5'),(0,0,0))],50,230,'contrast p95-p5')
panel(y+H1+H2+2*P,H3,[(sm('sat'),(150,0,150))],30,170,'saturation')
prev=None
for s in sh:
    if s['scene']!=prev:
        x=X(s['fa']); d.line([x,y,x,y+H1+H2+H3+2*P],fill=(220,0,0)); d.text((x+3,y+H1-16),s['scene'].replace(' hook',''),fill=(220,0,0),font=f); prev=s['scene']
for sec in range(0,170,10): d.text((X(sec*30)-8,Ht-20),f"{sec}s",fill='black',font=f)
im.save('plot.png')
