"""Replaces the hard smoke line of the yard by a soft straight plume. Only x 590..655 above the pot changes."""
from PIL import Image, ImageFilter, ImageDraw
B="projects/film-03-maine-kha-liya/board/"
im=Image.open(B+"src/yard-v2b.png").convert("RGB"); px=im.load(); Y=466
for y in range(Y):
    a=[px[x,y] for x in range(612,617)]; b=[px[x,y] for x in range(631,636)]
    a=[sum(c)/5 for c in zip(*a)]; b=[sum(c)/5 for c in zip(*b)]
    for x in range(616,632):
        t=(x-616)/15; px[x,y]=tuple(round(p*(1-t)+q*t) for p,q in zip(a,b))
m=Image.new("L",im.size,0); d=ImageDraw.Draw(m)
for y in range(Y):
    up=(Y-y)/Y; w=3.5+11*up; al=int(135*(1-up)**.6+18); d.line([(624-w,y),(624+w,y)],fill=al)
m=m.filter(ImageFilter.GaussianBlur(3.5)); d=ImageDraw.Draw(m); d.rectangle([0,Y+4,im.width,im.height],fill=0)
im.paste((250,249,250),(0,0),m); im.save(B+"frames/.S0-yard.tmp.png")
import os; os.rename(B+"frames/.S0-yard.tmp.png",B+"frames/S0-yard.png")
im.crop((480,0,860,620)).save("/private/tmp/claude-501/s/810116122838/scratchpad/smoke.png")
