import numpy as np; from PIL import Image, ImageDraw
W,H=941,1672; K=Image.open('2-K-t1.png').convert('RGB'); a=np.asarray(K).astype(int)
s=.68; X=lambda x:x*s+130; Y=lambda y:(y-605)*s+690
wall=(26,32,86); g=Image.new('RGB',(W,H),wall); sm=K.resize((round(W*s),round(H*s)),Image.LANCZOS)
nw=(np.abs(a-np.array([24,30,85])).max(2)>26).astype('uint8')*255; m=Image.fromarray(nw).resize(sm.size)
pap=Image.new('L',K.size,0); ImageDraw.Draw(pap).polygon([(0,0),(500,0),(500,420),(440,520),(400,650),(385,860),(385,960),(170,960),(170,1540),(0,1540)],fill=255); pap=pap.resize(sm.size)
from PIL import ImageChops
boy=ImageChops.multiply(m,ImageChops.invert(pap)); pm=ImageChops.multiply(m,pap)
g.paste(sm,(130-60,round(690-605*s)-110),pm); g.paste(sm,(130,round(690-605*s)),boy)
d=ImageDraw.Draw(g); d.rectangle((0,1105,W,H),fill=(150,158,140)); d.line((0,1105,W,1105),fill=(15,15,20),width=3)
bk=K.crop((255,1475,941,1660)); bw=round(.42*W); bk=bk.resize((bw,round(.125*H)),Image.LANCZOS); g.paste(bk,(round(.36*W),1125))
g.save('2-guide.png')
