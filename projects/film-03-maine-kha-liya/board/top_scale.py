"""Top view: puts the stove, ladle and bundle at plan size (stove 0.8 m) and place (E 2.0, N 1.2). About 137 px per metre."""
from PIL import Image, ImageDraw, ImageFilter
import os
B="projects/film-03-maine-kha-liya/board/"
im=Image.open(B+"src/yard-top-v3.png").convert("RGB")
def soft(size,inset,r):
    m=Image.new("L",size,0); ImageDraw.Draw(m).rounded_rectangle([inset,inset,size[0]-inset,size[1]-inset],30,fill=255); return m.filter(ImageFilter.GaussianBlur(r))
g=im.crop((530,165,955,600)); k=.62
# clean earth over the old group: the same yard's lower middle and right, mirrored
p=im.crop((1000,165,1255,600)).transpose(Image.FLIP_LEFT_RIGHT).resize((440,451)); im.paste(p,(524,157),soft(p.size,8,7))
s=g.resize((round(g.width*k),round(g.height*k)),Image.LANCZOS)
x=round(603-(735-530)*k); y=round(308-(392-165)*k); im.paste(s,(x,y),soft(s.size,6,5))
im=im.resize((1672,941)) if im.size!=(1672,941) else im
im.save(B+"frames/.S0-yard-top.tmp.png"); os.rename(B+"frames/.S0-yard-top.tmp.png",B+"frames/S0-yard-top.png")
