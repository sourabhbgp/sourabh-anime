"""Kaka round 2: head 22 % larger, staff level with the head top, stray marks out, silhouette from the front figure."""
from PIL import Image, ImageDraw, ImageFilter
import os
B="projects/film-03-maine-kha-liya/board/"; im=Image.open(B+"src/kaka-r2b.png").convert("RGB")
def clean(b): im.paste(im.getpixel((450,500)),b)
clean((193,64,221,80)); clean((616,64,642,80))
def matte(c,seeds,th=40):
    g=c.copy(); M=(255,0,255)
    for s in seeds:
        if g.getpixel(s)!=M: ImageDraw.floodfill(g,s,M,thresh=th)
    m=Image.new("L",c.size); m.putdata([0 if p==M else 255 for p in g.getdata()]); return m
K=1.22
for x0,x1,cy,cx in [(208,318,138,261),(636,732,138,697)]:
    c=im.crop((x0,44,x1,cy)); m=matte(c,[(1,1),(c.width-2,1),(1,c.height-2),(c.width-2,c.height-2)])
    s=(round(c.width*K),round(c.height*K)); im.paste(c.resize(s,Image.LANCZOS),(round(cx-(cx-x0)*K),cy+2-s[1]),m.resize(s,Image.LANCZOS))
for a,b in [(173,193),(595,616)]:
    t=im.crop((a,62,b,125)); im.paste(t,(a,62-31))
box=(140,20,370,920); f=im.crop(box); m=matte(f,[(2,2),(f.width-3,2),(2,f.height-3),(f.width-3,f.height-3),(258-140,860-20),(200-140,700-20)],60).filter(ImageFilter.MedianFilter(5))
k=.46; m=m.resize((round(f.width*k),round(f.height*k)),Image.LANCZOS); im.paste((14,14,14),(842,round(908-(908-20)*k)),m)
im.save(B+"frames/.S0-kaka.tmp.png"); os.rename(B+"frames/.S0-kaka.tmp.png",B+"frames/S0-kaka.png")
