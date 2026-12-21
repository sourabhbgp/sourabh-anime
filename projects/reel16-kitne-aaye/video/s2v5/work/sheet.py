import sys
from PIL import Image, ImageDraw
ids=sys.argv[2:]; out=sys.argv[1]
ims=[Image.open(f'board/frames/{i}.png').resize((376,668)) for i in ids]
cols=min(6,len(ims)); rows=(len(ims)+cols-1)//cols
S=Image.new('RGB',(cols*376,rows*690),'white'); d=ImageDraw.Draw(S)
for k,(i,im) in enumerate(zip(ids,ims)):
  x=(k%cols)*376;y=(k//cols)*690;S.paste(im,(x,y+22));d.text((x+4,y+4),i,fill='black')
S.save(out)
