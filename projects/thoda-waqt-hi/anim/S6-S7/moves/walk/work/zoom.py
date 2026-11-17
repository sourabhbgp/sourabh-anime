import sys
from PIL import Image, ImageDraw
S='../../../board/frames/'
cx=[534,533,528,519,506,484,461,441,423,404,386,367,347,324,295,270,250,235,225,215,215]
ty=[605,607,608,608,608,606,604,601,600,600,601,600,596,586,581,569,559,545,560,575,590]
src=sys.argv[1]; out=sys.argv[2]
ims=[('A',Image.open(S+'S6-01a.png').resize((941,1672)),534,605)]+[(str(i),Image.open(f'{src}/walk-{i:02d}.png'),cx[i],ty[i]) for i in range(21)]+[('B',Image.open(S+'S6-01b.png').resize((941,1672)),215,590)]
tiles=[]
for lab,im,x,y in ims:
  t=im.crop((x-80,y-30,x+80,y+130)).resize((240,240),Image.LANCZOS); ImageDraw.Draw(t).text((4,4),lab,fill=(255,0,0)); tiles.append(t)
cols=8; rows=(len(tiles)+cols-1)//cols
sh=Image.new('RGB',(240*cols,240*rows))
for k,t in enumerate(tiles): sh.paste(t,((k%cols)*240,(k//cols)*240))
sh.save(out)
