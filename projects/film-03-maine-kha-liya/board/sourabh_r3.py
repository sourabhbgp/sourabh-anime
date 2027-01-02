"""Remove the two extra buttons in each small view: three places only, the middle one missing."""
from PIL import Image, ImageDraw, ImageFilter
import os
B="projects/film-03-maine-kha-liya/board/"; im=Image.open(B+"src/sourabh-r3a.png").convert("RGB"); src=im.copy()
for x,y,dx,dy in ((294,260,-2,-9),(301,269,0,10),(711,264,-3,-8),(717,269,0,9)):
    p=src.crop((x-6+dx,y-6+dy,x+7+dx,y+7+dy)); m=Image.new("L",(13,13),0); ImageDraw.Draw(m).ellipse((1,1,11,11),fill=255)
    im.paste(p,(x-6,y-6),m.filter(ImageFilter.GaussianBlur(.7)))
im.save(B+"frames/.S0-sourabh.tmp.png"); os.rename(B+"frames/.S0-sourabh.tmp.png",B+"frames/S0-sourabh.png")
