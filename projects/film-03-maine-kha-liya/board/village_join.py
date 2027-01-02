"""Village: original picture, only the turned stove from the edit, original pot on top."""
from PIL import Image, ImageDraw, ImageFilter
import os
B="projects/film-03-maine-kha-liya/board/"
a=Image.open(B+"src/r2a/S0-village.png").convert("RGB"); b=Image.open(B+"src/village-stove.png").convert("RGB").resize(a.size); o=a.copy()
def paste(src,box,r):
    m=Image.new("L",a.size,0); ImageDraw.Draw(m).rectangle(box,fill=255); o.paste(src,(0,0),m.filter(ImageFilter.GaussianBlur(r)))
paste(b,(443,612,503,664),1.5); paste(a,(458,590,495,625),.8)
o.save(B+"frames/.S0-village.tmp.png"); os.rename(B+"frames/.S0-village.tmp.png",B+"frames/S0-village.png")
o.crop((400,560,580,700)).resize((900,700),Image.LANCZOS).save("/private/tmp/claude-501/s/810116122838/scratchpad/st.png")
