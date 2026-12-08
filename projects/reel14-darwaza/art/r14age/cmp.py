import sys
from PIL import Image,ImageDraw,ImageFont
# face-close panel crop of each sheet (16:9 1672x941): 48-layout right panel x 1080..1672
items=sys.argv[2:];out=sys.argv[1]
f=ImageFont.truetype('/System/Library/Fonts/Supplemental/Arial Bold.ttf',20)
cells=[]
for it in items:
    path,box,label=it.split('|');box=tuple(int(v) for v in box.split(','))
    im=Image.open(path).convert('RGB').crop(box).resize((400,int(400*(box[3]-box[1])/(box[2]-box[0]))),Image.LANCZOS)
    cells.append((im,label))
H=max(c[0].size[1] for c in cells)
S=Image.new('RGB',(400*len(cells),H+30),'white');d=ImageDraw.Draw(S)
for i,(im,l) in enumerate(cells): S.paste(im,(i*400,30)); d.text((i*400+6,4),l,fill='black',font=f)
S.save(out)
small=S.resize((S.size[0]//4,S.size[1]//4),Image.LANCZOS); small.save(out.replace('.png','-phone.png'))
