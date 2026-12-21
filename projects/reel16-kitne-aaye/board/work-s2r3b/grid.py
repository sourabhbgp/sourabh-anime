"""grid.py out.jpg img1 [img2 ...]: side by side, each 470 wide, 10 % grid lines (labels) for checking the percent table."""
import sys
from PIL import Image, ImageDraw
out=sys.argv[1]; fs=sys.argv[2:]; w=int(__import__('os').environ.get('GW','470'))
ims=[]
for f in fs:
    im=Image.open(f).convert('RGB'); h=int(w*im.size[1]/im.size[0]); im=im.resize((w,h)); d=ImageDraw.Draw(im)
    for i in range(1,10):
        x=w*i//10; y=h*i//10
        d.line([(x,0),(x,h)],fill=(0,255,255),width=1); d.line([(0,y),(w,y)],fill=(0,255,255),width=1)
        d.text((x+2,2),str(i*10),fill=(255,0,0)); d.text((2,y+2),str(i*10),fill=(255,0,0))
    ims.append(im)
H=max(i.size[1] for i in ims); S=Image.new('RGB',(sum(i.size[0]+8 for i in ims),H),'white'); x=0
for i in ims: S.paste(i,(x,0)); x+=i.size[0]+8
S.save(out,quality=88)
