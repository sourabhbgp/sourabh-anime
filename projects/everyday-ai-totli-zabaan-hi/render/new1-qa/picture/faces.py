import subprocess
from PIL import Image, ImageDraw, ImageFont
F="/Users/sourabh/Desktop/sourabh-anime/projects/everyday-ai-totli-zabaan-hi/render/film-NEW1.mp4"
items=[("REF",None,(80,250,900,1070)),(90,"S1 D",(0,150,600,750)),(420,"S1 H",(0,200,800,1000)),(690,"S1 Q",(150,450,550,850)),
(1000,"S4 master",(120,620,420,920)),(1100,"S4 LOOK",(0,600,550,1150)),(1200,"S4 door",(180,620,480,920)),(1350,"S4 STR",(50,500,550,1000)),
(1530,"S4 swallow",(100,300,800,1000)),(1650,"S4 cry",(0,350,800,1150)),(3150,"S7 close",(0,100,700,800)),(3540,"S8 morning",(0,350,800,1150)),(3900,"S8 tear",(0,350,900,1250)),(2700,"S6 tape young",(150,250,850,950))]
S=300; sheet=Image.new("RGB",(S*7,(S+30)*2),(20,20,20)); d=ImageDraw.Draw(sheet); font=ImageFont.truetype("/System/Library/Fonts/Helvetica.ttc",20)
for i,(f,lab,box) in enumerate(items):
    if f=="REF": im=Image.open("/Users/sourabh/Desktop/sourabh-anime/projects/everyday-ai-totli-zabaan-hi/board/s1-light/refs/MUM-FACE-REF-S8-06.png").convert("RGB"); lab="REF S8-06"
    else:
        subprocess.run(["ffmpeg","-v","error","-y","-i",F,"-vf",f"select=eq(n\\,{f})","-vframes","1","/tmp/_f.png"]); im=Image.open("/tmp/_f.png").convert("RGB"); lab=f"{lab} {f/30:.1f}s"
    im=im.crop(box).resize((S,S))
    x,y=(i%7)*S,(i//7)*(S+30); sheet.paste(im,(x,y+30)); d.text((x+4,y+4),lab,fill=(255,255,0),font=font)
sheet.save("faces.jpg",quality=90)
