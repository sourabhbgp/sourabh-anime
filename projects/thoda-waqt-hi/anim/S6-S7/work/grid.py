import sys
from PIL import Image, ImageDraw
def grid(name, box, out, k=2):
    im=Image.open('board/frames/'+name).convert('RGB').crop(box)
    im=im.resize((im.width*k, im.height*k), Image.LANCZOS)
    d=ImageDraw.Draw(im)
    for x in range(box[0]-box[0]%50+50, box[2], 50):
        X=(x-box[0])*k; d.line([(X,0),(X,im.height)],fill=(255,0,0) if x%100==0 else (255,160,160))
        if x%100==0: d.text((X+2,2),str(x),fill=(255,255,0))
    for y in range(box[1]-box[1]%50+50, box[3], 50):
        Y=(y-box[1])*k; d.line([(0,Y),(im.width,Y)],fill=(255,0,0) if y%100==0 else (255,160,160))
        if y%100==0: d.text((2,Y+2),str(y),fill=(255,255,0))
    im.save('anim/S6-S7/work/'+out)
a=sys.argv
grid(a[1], tuple(map(int,a[2:6])), a[6], int(a[7]) if len(a)>7 else 2)
