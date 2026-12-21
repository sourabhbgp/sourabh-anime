"""hall-t1 is drawn too near: shrink .84 so the seats land on 33/55/77, arch moved to the left edge, bare edges filled roughly."""
from PIL import Image, ImageDraw
W,H=941,1672; k=.84
a=Image.open('hall-t1.png').convert('RGB'); s=a.resize((round(W*k),round(H*k)),3)
X=lambda x:round(.55*W+(x-.54*W)*k); Y=lambda y:round(.48*H+(y-.545*H)*k)
wall=a.getpixel((250,400)); g=Image.new('RGB',(W,H),wall); d=ImageDraw.Draw(g)
d.rectangle((0,Y(945),W,H),fill=a.getpixel((250,1500)))
g.paste(s,(X(0),Y(0)))
rug=a.crop((0,1095,941,1385)).resize((W,round(290*k)),3)
# sides: rug and floor go on
g.paste(rug.crop((0,0,X(0)+2,rug.height)),(0,Y(1095))); g.paste(rug.crop((W-(W-X(W))-1,0,W,rug.height)),(X(W)-1,Y(1095)))
# arch strip to the left edge, plain wall where it was
arch=s.crop((0,0,round(116*k),round(940*k))); d.rectangle((0,0,X(66),Y(850)),fill=wall); d.rectangle((0,0,X(116),Y(735)),fill=wall)
g.paste(arch,(0,Y(0)))
row=g.crop((0,690,97,694)).resize((97,190)); g.paste(row,(0,690)); d.rectangle((97,640,144,830),fill=wall); d.rectangle((97,830,144,850),fill=a.getpixel((250,1500)))
d.rectangle((881,1000-45,900,985),fill=(214,180,140)); g.save('guide-hall2.png')
Image.open('n1-t1.png').convert('RGB').crop((240,20,740,520)).resize((1000,1000),3).save('n1-face.png')
Image.open('p1-t1.png').convert('RGB').crop((190,0,850,660)).resize((1254,1254),3).save('p1-head.png')
