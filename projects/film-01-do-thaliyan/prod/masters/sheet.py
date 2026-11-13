from PIL import Image, ImageDraw, ImageFont
import os
M="prod/masters/"
night=["WIDE-N","SIDE-N","DOOR-N","LOW-N","TOP-N","P2-N","LAP-N","FACE-N","POV-N","HIGH-N","HAND-N","BULB-N","DOG-N","LATCH-N"]
morn=["END-M","DOOR-M","TOP-M","P2-M","POV-M","HAND-M","CU-M","ROOSTER","PUMP","ARRIVE","WHEEL","OTS","V-FACE"]
src={"SIDE-N":"prod/pilots/s1-06/SIDE-N.png","END-M":"prod/pilots/s1-42/END-M-mw2-raw.png","CU-M":"prod/pilots/s1-38-40/CU-M.png"}
names=night+morn; W,H=560,315; cols=4; g=12; lab=40
rows=(len(names)+cols-1)//cols
im=Image.new("RGB",(cols*(W+g)+g,rows*(H+lab+g)+g),(20,20,20)); d=ImageDraw.Draw(im)
f=ImageFont.truetype("/System/Library/Fonts/Supplemental/Arial.ttf",24)
for i,n in enumerate(names):
    p=src.get(n,M+n+".png"); x=g+(i%cols)*(W+g); y=g+(i//cols)*(H+lab+g)
    im.paste(Image.open(p).convert("RGB").resize((W,H)),(x,y+lab))
    d.text((x+4,y+8),n+("  (night)" if n in night else "  (morning)"),font=f,fill=(235,230,220))
im.save(M+"MASTERS-sheet.jpg",quality=88); print("ok",len(names))
