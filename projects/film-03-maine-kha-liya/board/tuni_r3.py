"""Lighten and warm only Tuni's frock; the mask is the old yellow cloth, so skin and hair stay untouched."""
from PIL import Image, ImageFilter
import os
B="projects/film-03-maine-kha-liya/board/"
o=Image.open(B+"src/r2/S0-tuni.png").convert("RGB"); n=Image.open(B+"src/tuni-r3a.png").convert("RGB")
m=Image.new("L",o.size); m.putdata([255 if r>120 and g>.78*r and r-b>45 else 0 for r,g,b in o.getdata()])
m.paste(0,(0,0,840,342)); m.paste(0,(840,0,1672,732))  # never the faces
m=m.filter(ImageFilter.MaxFilter(5)).filter(ImageFilter.MinFilter(3)).filter(ImageFilter.GaussianBlur(1))
l=Image.merge("RGB",[c.point(lambda v,k=k:min(255,round(v*k+2))) for c,k in zip(n.split(),(1.13,1.115,1.08))])
n.paste(l,(0,0),m); n.save(B+"frames/.S0-tuni.tmp.png"); os.rename(B+"frames/.S0-tuni.tmp.png",B+"frames/S0-tuni.png")
