"""Kaka sheet: removes the floor line, adds a true black silhouette cut from the front figure."""
from PIL import Image, ImageDraw, ImageFilter
import os
B="projects/film-03-maine-kha-liya/board/"
im=Image.open(B+"src/kaka-v3.png").convert("RGB"); px=im.load()
for a,b in [(112,163),(179,200),(336,546),(562,599),(742,858)]:
    for x in range(a,b):
        for y in range(892,903): px[x,y]=px[x,y-14] if y<902 else px[x,y]
bg=px[450,880]
for x0,x1,y0,y1 in [(248,287,891,903),(244,292,896,900),(649,659,891,900),(649,695,896,900),(198,202,895,900),(336,341,895,900),(596,600,895,900),(741,746,895,900)]:
    for x in range(x0,x1):
        for y in range(y0,y1): px[x,y]=bg
box=(130,15,385,915); f=im.crop(box); W,H=f.size
mark=(255,0,255); g=f.copy()
for s in [(2,2),(W-3,2),(2,H-3),(W-3,H-3),(258-130,800-15),(200-130,600-15),(200-130,250-15),(340-130,570-15)]:
    if g.getpixel(s)!=mark: ImageDraw.floodfill(g,s,mark,thresh=60)
m=Image.new("L",(W,H)); m.putdata([0 if p==mark else 255 for p in g.getdata()])
m=m.filter(ImageFilter.MedianFilter(5)).resize((round(W*.46),round(H*.46)),Image.LANCZOS)
im.paste((14,14,14),(858,round(899-(899-15)*.46)),m)
im.save(B+"frames/.S0-kaka.tmp.png"); os.rename(B+"frames/.S0-kaka.tmp.png",B+"frames/S0-kaka.png")
