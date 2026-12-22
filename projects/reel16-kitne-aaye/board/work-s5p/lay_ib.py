import numpy as np
from PIL import Image, ImageDraw
from desk import L
from comp4 import mask, empty, desk, spill
O=(15,10,10); K=(238,160,112); Y=(250,220,130); Y2=(236,205,115); NV=(33,36,88)
im=lambda a:Image.fromarray(a.clip(0,255).round().astype(np.uint8))
def limb(d,p,w,c): d.line(p,fill=O,width=w+8,joint='curve'); d.line(p,fill=c,width=w,joint='curve')
a,b=L('p5-1.png'),L('p5-2.png'); low=mask([(352,945),(404,925),(470,905),(500,1000),(606,1128),(606,1262),(484,1262),(478,1140),(415,1010)],1)
def arm(el,wr,hd,out):
    i=im(a*(1-low)+b*low); d=ImageDraw.Draw(i); limb(d,[(425,905),el,wr],50,K)
    x,y=hd; d.polygon([(wr[0]-22,wr[1]-8),(wr[0]+30,wr[1]-14),(x+26,y+4),(x+14,y+44),(x-4,y+50),(x-20,y+34)],fill=K,outline=O); d.ellipse((x+1,y+48,x+8,y+58),fill=(250,250,245),outline=(90,80,80)); i.save(out)
arm((475,985),(560,1055),(590,1105),'layout-i1.png'); arm((500,955),(610,1010),(650,1062),'layout-i2.png')
z=im(spill(desk(empty('2')))); d=ImageDraw.Draw(z); d.ellipse((610,1165,780,1205),fill=(110,72,75))
limb(d,[(712,1010),(765,1080),(715,1175)],50,Y); d.polygon([(695,1165),(735,1165),(762,1192),(695,1192)],fill=K,outline=O); limb(d,[(690,1010),(712,1095),(645,1165)],52,Y2); d.polygon([(625,1155),(665,1160),(662,1188),(618,1186)],fill=K,outline=O)
bgr=lambda f:Image.merge('RGBA',(lambda c:(c[2],c[1],c[0],c[3]))(Image.open('../work-s5/layers/'+f).convert('RGBA').split())); u=bgr('s51b-turn.png').crop((600,610,800,946)).rotate(-13,resample=3,expand=True); z.paste(u,(622,705),u); d=ImageDraw.Draw(z)
limb(d,[(775,850),(800,930),(790,1005)],28,Y); d.ellipse((774,1000,806,1036),fill=K,outline=O,width=3); d.ellipse((622,985,654,1017),fill=(200,206,98),outline=O,width=4); z.save('layout-i3.png')
