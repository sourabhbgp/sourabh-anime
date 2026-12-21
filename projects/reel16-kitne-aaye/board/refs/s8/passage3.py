"""S8-passage-day v3 = v3-base (v2 cropped 1.17x, floor lines to 72,42) + the inside of the doorway from desk-t1, same wall tone 4 % brighter."""
import numpy as np
from PIL import Image, ImageDraw
b=Image.open('v3-base.png').convert('RGB'); W,H=b.size
d=Image.open('desk-t1.png').convert('RGB')
# the book: green lower cover and spine edge under the pages (it read as a white box)
dr=ImageDraw.Draw(d); G=d.getpixel((362,870)); dk=tuple(int(c*.72) for c in G)
dr.rectangle((320,894,406,901),fill=dk); dr.line((320,894,406,894),fill=(20,16,14),width=1); dr.line((320,902,407,902),fill=(20,16,14),width=2)
for x in (888,): dr.line((324,x,403,x),fill=(206,190,166),width=1)
r=d.resize((690,1035),Image.LANCZOS); a=np.asarray(b).astype(float); n=np.asarray(r).astype(float)
ox,oy=10,190; X0,X1,Y0,Y1=152,553,204,1225
i=n[Y0-oy:Y1-oy,X0-ox:X1-ox].copy()
wall=np.median(n[400:560,360:520].reshape(-1,3),0); floor=np.median(n[900:930,250:400].reshape(-1,3),0)
WT=np.array([219,206,193.])*1.04; FT=np.median(a[1236:1270,300:480].reshape(-1,3),0)*1.02
print('wall',wall,'floor',floor,'passage floor',FT)
fy=round(.57*H)-Y0; g=np.ones(i.shape); g[:fy]=WT/wall; g[fy:]=FT/floor
i=np.clip(i*g,0,255)
a[Y0:Y1,X0:X1]=i
# right jamb: the leaf is out; plain inner edge
jamb=np.asarray(b)[600:601,565:580].mean((0,1)); 
a[204:1225,553:563]=jamb*.55; a[204:1225,552:554]=(28,18,12); a[204:1225,562:564]=jamb*.8
# threshold: soften the joint of the two floors
for k in range(10):
    y=Y1-1+k-5; 
a[1425:1455,930:]=np.median(a[1425:1455,900:928],axis=1,keepdims=True)
Image.fromarray(a.round().clip(0,255).astype('uint8')).save('S8-passage-day.png')
