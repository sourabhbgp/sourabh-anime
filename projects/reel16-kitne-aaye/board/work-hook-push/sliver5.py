# picture 5: the stray yellow piece right of her sleeve -> the dark ground beside it
import sys, numpy as np
from PIL import Image, ImageDraw, ImageFilter
i=Image.open('f5-final.png').convert('RGB'); K=8; bx=(760,1480,941,1672)
m=Image.new('L',((bx[2]-bx[0])*K,(bx[3]-bx[1])*K),0); d=ImageDraw.Draw(m)
P=[(799.3,1560),(796,1580),(790,1608),(784.5,1636),(779,1662),(777.2,1674),(841,1674),(828,1650),(817,1622),(812.5,1614),(812.5,1604),(806,1580)]
d.polygon([((x-bx[0])*K,(y-bx[1])*K) for x,y in P],fill=255)
m=m.resize((bx[2]-bx[0],bx[3]-bx[1]),Image.LANCZOS); fill=Image.new('RGB',m.size,(27,26,46))
c=i.crop(bx); c.paste(fill,(0,0),m); i.paste(c,bx[:2]); i.save('f5-final-r2.png')
