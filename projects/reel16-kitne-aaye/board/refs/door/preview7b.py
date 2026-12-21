"""preview7b.py <7b name>: ../../preview/shock-7b.png. Top row: step 5, step 6 at half of today's grey, then A = today's step 7 (untouched), B = 7b at a third, C = 7b at half. Second row: 5 and 6 at a third, and phone size of A, B, C. Never writes into frames/."""
import sys,numpy as np; sys.path.insert(0,'../../work-s2v5'); import comp as C, compose as K
from PIL import Image,ImageDraw,ImageFont; from grey import grey
n=sys.argv[1]; ref=C.load('s1-t2.png'); low=K.body('low-t1',ref,[(0.5,0.5,1,1)]); T,H=.5/3,.25
raw=lambda s:K.face(low,ref,s,0); s5,s6=raw('s5-t1'),raw('s6-t1'); b=Image.open(f'g/{n}-raw.png').convert('RGB'); A=Image.open('g/final-7.png').convert('RGB')
W=1800; g=10; w=(W-6*g)//5; box=(125,0,995,1000); h=round(w*1000/870); lab=44
f=lambda s:ImageFont.truetype('/System/Library/Fonts/Helvetica.ttc',s); c=Image.new('RGB',(W,2*(h+lab)+3*g),(250,249,247)); d=ImageDraw.Draw(c)
def put(im,col,row,t,s=20,small=False):
    x=g+col*(w+g); y=g+row*(h+lab+g); q=im.crop(box)
    if small: q=q.resize((round(870*130/630),round(1000*130/630)),Image.LANCZOS); c.paste(q,(x+(w-q.width)//2,y+(h-q.height)//2))
    else: c.paste(q.resize((w,h),Image.LANCZOS),(x,y))
    d.text((x+w/2,y+h+lab/2),t,fill=(30,30,30),font=f(s),anchor='mm')
put(grey(s5,H),0,0,'step 5, half grey'); put(grey(s6,H),1,0,'step 6, half grey')
for j,(i,t) in enumerate(((A,'A'),(grey(b,T),'B'),(grey(b,H),'C'))): put(i,2+j,0,t,36); put(i,2+j,1,t+', phone size',20,True)
put(grey(s5,T),0,1,'step 5, a third'); put(grey(s6,T),1,1,'step 6, a third')
c.save('../../preview/shock-7b.png'); print(c.size)
