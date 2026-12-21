"""lastface.py <D name> <k>: g/D.png (k), g/D-light.png (k .375), g/strip-D.png (approved cells 0, 2, 5 + D), S6-papa-lastface.png (16:9), ../../preview/lastface-A-D.png. Does NOT write into frames/."""
import sys
from PIL import Image,ImageDraw,ImageFont; from grey import grey
n,k=sys.argv[1],float(sys.argv[2]); L=Image.LANCZOS; raw=Image.open(f'g/{n}-raw.png').convert('RGB'); D=grey(raw,k); D.save('g/D.png'); grey(raw,.375).save('g/D-light.png')
sh=Image.open('../../frames/S6-papa-shock.png').convert('RGB'); G,w,h=14,787,(1882-3*14)//2
cell=lambda j:sh.crop((G+(j%3)*(w+G),G+(j//3)*(h+G),G+(j%3)*(w+G)+w,G+(j//3)*(h+G)+h))          # taken from the approved sheet itself
box=(125,0,125+round(850*787/920),850); Dc=D.crop(box).resize((w,h),L)
BG=(250,249,247); st=Image.new('RGB',(4*w+3*G,h),BG)
for i,c in enumerate((cell(0),cell(1),cell(3),Dc)): st.paste(c,(i*(w+G),0))
st.save('g/strip-D.png')
W,H=3344,1882; s=Image.new('RGB',(W,H),BG); big=H-2*G; s.paste(D.resize((big,big),L),(G,G)); x=2*G+big; cw=W-x-G
q=st.resize((cw,round(st.height*cw/st.width)),L); ph=D.resize((round(130/.48*W/1080),)*2,L)          # phone size: head 130 px on a 1080 px wide view of this sheet
y=(H-ph.height-q.height-160)//2; s.paste(ph,(x+(cw-ph.width)//2,y)); s.paste(q,(x,y+ph.height+160)); s.save('S6-papa-lastface.png')
A=Image.open('g/final-7.png').convert('RGB'); b=(60,0,1060,1000); p=Image.new('RGB',(1600,790+60),BG); d=ImageDraw.Draw(p); f=ImageFont.truetype('/System/Library/Fonts/Helvetica.ttc',40)
for i,(im,t) in enumerate(((A,'A'),(D,'D'))): p.paste(im.crop(b).resize((790,790),L),(5+i*800,5)); d.text((400+i*800,822),t,fill=(30,30,30),font=f,anchor='mm')
p.save('../../preview/lastface-A-D.png'); print(s.size,p.size)
