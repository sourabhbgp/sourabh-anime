# H1-01 fix 1: grey irises -> dark brown like S0-sister. Only iris and glassy-rim pixels change; luminance is kept.
from PIL import Image, ImageDraw, ImageFilter
import numpy as np, sys
src,dst=sys.argv[1:3]
im=Image.open(src).convert('RGB'); a=np.asarray(im).astype(float)
S=8; m=Image.new('L',(im.width*S,im.height*S),0); d=ImageDraw.Draw(m)
# eye openings traced on the 6x zoom of box (310,540)
P=lambda pts:[((310+x/6)*S,(540+y/6)*S) for x,y in pts]
d.polygon(P([(355,440),(362,375),(400,310),(460,275),(525,265),(580,290),(604,340),(604,400),(592,470),(540,510),(440,528),(370,522),(270,490),(258,474),(330,490),(372,496)]),fill=255)
d.polygon(P([(1104,400),(1110,330),(1140,260),(1190,210),(1240,194),(1275,215),(1284,270),(1278,350),(1276,375),(1235,420),(1170,440),(1110,432),(1083,405)]),fill=255)
m=np.asarray(m.resize(im.size,Image.LANCZOS))/255.
L=a@[.299,.587,.114]
xs=[0,18,45,75,110,150,200,235,255]
ramp=np.array([[0,0,0],[20,15,14],[58,37,30],[100,64,50],[142,96,78],[182,138,120],[222,192,180],[243,228,222],[255,252,250]],float)
new=np.stack([np.interp(L,xs,ramp[:,c]) for c in range(3)],2)
sclera=(a[...,0]>a[...,2]+16)&(L>150)      # warm eye white stays
w=(m*(~sclera))[...,None]
out=np.clip(a*(1-w)+new*w,0,255).round().astype('uint8'); Image.fromarray(out).save(dst)
ch=np.where((out!=np.asarray(im)).any(2)); print('changed box',ch[1].min(),ch[0].min(),ch[1].max(),ch[0].max(),len(ch[0]),'px')
