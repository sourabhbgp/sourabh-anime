"""Height line-up of the five (check only). Real heights in cm, front figure of each sheet, feet on one line."""
from PIL import Image, ImageDraw
B="projects/film-03-maine-kha-liya/board/"
# name: crop box x0,x1, top of head y, sole y, cm  (Tuni: top of head without the tuft)
C={"kaka":(140,372,33,908,184),"babuji":(140,440,22,920,170),"maa":(170,435,15,925,156),"sourabh":(160,435,12,925,172),"tuni":(90,415,162,917,95)}
P=4.2; H=940; o=Image.new("RGB",(1500,H),(232,226,222)); x=20; G=H-30; d=ImageDraw.Draw(o)
for n,(a,b,t,s,cm) in C.items():
    im=Image.open(B+f"frames/S0-{n}.png").convert("RGB"); k=cm*P/(s-t); top=max(0,t-140)
    c=im.crop((a,top,b,s+6)); c=c.resize((round(c.width*k),round(c.height*k)),Image.LANCZOS)
    o.paste(c,(x,G-c.height+round(6*k))); x+=c.width+12
for cm in (50,100,150): d.line([(0,G-cm*P),(1500,G-cm*P)],fill=(150,150,200))
o.crop((0,0,min(1500,x),H)).save(B+"src/lineup-r2.png")
