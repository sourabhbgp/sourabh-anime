# Layout test only, never a film frame: him (sheet views 3 and 4) on the room, settle and closest.
from PIL import Image,ImageDraw,ImageFont,ImageFilter
import sys
B='projects/reel17-website/board/'
room=Image.open(B+'frames/S0-room.png').convert('RGB').resize((1080,1920),3)
sh=Image.open(B+'frames/S0-lead-desk.png').convert('RGB')
def cut(x0,x1):
    c=sh.crop((x0,60,x1,941)); w,h=c.size
    m=c.copy()
    for p in [(0,0),(w-1,0),(0,h//3),(w-1,h//3),(0,h//2)]:
        ImageDraw.floodfill(m,p,(255,0,255),thresh=26)
    a=Image.new('L',c.size,255); a.putdata([0 if q==(255,0,255) else 255 for q in m.getdata()])
    return c,a.filter(ImageFilter.MinFilter(3))
CX,CY=0,730
def scene(x0,x1,headx,face,ex,ey,Z,eyey=225):
    """face = ear to ear px on screen, ex/ey = head centre and eye line on screen, Z = camera push on the room"""
    w,h=1080/Z,1920/Z; l,t=CX-CX/Z,CY-CY/Z
    r=room.transform((1080,1920),Image.AFFINE,(1/Z,0,l,0,1/Z,t),Image.BICUBIC)
    c,a=cut(x0,x1); S=face/144; z=(int(c.width*S),int(c.height*S))
    r.paste(c.resize(z,3),(int(ex-(headx-x0)*S),int(ey-(eyey-60)*S)),a.resize(z,3))
    d=ImageDraw.Draw(r); g=lambda x,y:((x-CX)*Z+CX,(y-CY)*Z+CY)
    d.rectangle(g(31,655)+g(487,902),outline='lime',width=3); print(Z,'screen',g(31,655),g(487,902),'hair',ex-110*S,ex+107*S,'top',ey-141*S,'chin',ey+78*S)
    return r
f=ImageFont.truetype('/System/Library/Fonts/Supplemental/Arial Bold.ttf',92)
A=scene(5,408,210,350,757,730,1.0)          # settle, from behind
Bv=scene(1262,1672,1472,360,772,732,1.05)   # thumb
C=scene(826,1240,1040,424,790,750,1.10)     # closest, after the lean
ImageDraw.Draw(C).text((500,270),'sourabhanime.com',font=f,fill='white',anchor='mm')
print('text',ImageDraw.Draw(C).textbbox((500,270),'sourabhanime.com',font=f,anchor='mm'))
out=Image.new('RGB',(2160,1280))
for i,im in enumerate([A,Bv,C]): out.paste(im.resize((720,1280),3),(i*720,0))
out.save(sys.argv[1],quality=90)
