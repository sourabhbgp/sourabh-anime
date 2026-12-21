from PIL import Image, ImageDraw
import numpy as np
im=Image.open('roomC-t2.png').convert('RGB'); a=np.asarray(im).copy(); s=a.copy(); D=150
wall=s[:,215:224].mean(1)                                      # side wall colour, row by row
for x in range(225,395):
    a[:975,x]=wall[:975]*(1-.06*(x-225)/170)
a[:975,225+D:392+D]=s[:975,225:392]                             # corner, leaf, hinges, left post
im=Image.fromarray(a.astype('uint8')); d=ImageDraw.Draw(im)
line=lambda x:1160-(x-150)*.34
w=tuple(int(v) for v in s[960,220]); sk=tuple(int(v) for v in s[1130,175]); 
for x in range(150,337):
    y=line(x); top=975 if x>=240 else 1000
    d.line([(x,top),(x,y-24)],fill=w); d.line([(x,y-24),(x,y)],fill=sk)
d.line([(150,1160),(337,line(337))],fill=(15,12,20),width=2); d.line([(150,1136),(337,line(337)-24)],fill=(15,12,20),width=2)
im.save('roomC-guide.png')
