from PIL import Image, ImageDraw, ImageFilter
import os
B="projects/film-03-maine-kha-liya/board/"; a=Image.open(B+"src/kaka-r2c.png").convert("RGB"); n=Image.open(B+"src/kaka-neck-out.png").convert("RGB").resize((1600,900),Image.LANCZOS)
for i,(x,box) in enumerate([(180,(232,122,291,158)),(605,(658,110,722,160))]):
    t=a.copy(); t.paste(n.crop((i*800,0,i*800+800,900)).resize((170,191),Image.LANCZOS),(x,20)); m=Image.new("L",a.size,0); ImageDraw.Draw(m).rectangle(box,fill=255); a.paste(t,(0,0),m.filter(ImageFilter.GaussianBlur(1.5)))
a.save(B+"frames/.S0-kaka.tmp.png"); os.rename(B+"frames/.S0-kaka.tmp.png",B+"frames/S0-kaka.png")
