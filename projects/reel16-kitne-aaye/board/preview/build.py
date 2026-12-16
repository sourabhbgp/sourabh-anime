# Hook previews: sets "Result" on the blank phone card of frames/H1-01.png and H2-01.png (the frames stay blank).
# Run from board/ with any python that has pillow + numpy.
from PIL import Image, ImageDraw, ImageFont
import numpy as np
def card(im, box):
    a=np.asarray(im.crop(box)).astype(int); m=(a.min(2)>205)
    ys=np.where(m.sum(1)>m.sum(1).max()*.6)[0]; y0,y1=ys.min(),ys.max(); h=y1-y0
    def edge(y):
        xs=np.where(m[int(y)])[0]; return xs.min(),xs.max()
    ya,yb=y0+h*.35,y0+h*.65; (la,ra),(lb,rb)=edge(ya),edge(yb); k=lambda p,q,y:p+(q-p)*(y-ya)/(yb-ya)
    x,y=box[:2]
    return [(x+k(la,lb,y0),y+y0),(x+k(ra,rb,y0),y+y0),(x+k(ra,rb,y1),y+y1),(x+k(la,lb,y1),y+y1)]
def warp(im,quad,size):
    w,h=im.size;A=[];B=[]
    for (x,y),(u,v) in zip(quad,[(0,0),(w,0),(w,h),(0,h)]):
        A+=[[x,y,1,0,0,0,-u*x,-u*y],[0,0,0,x,y,1,-v*x,-v*y]];B+=[u,v]
    return im.transform(size,Image.PERSPECTIVE,np.linalg.solve(np.array(A,float),np.array(B,float)),Image.BICUBIC)
for n,box,asp in (('H1',(530,1025,745,1105),1.75),('H2',(370,1030,630,1180),1.75)):
    im=Image.open(f'frames/{n}-01.png').convert('RGB'); q=card(im,box); print(n,[tuple(map(round,p)) for p in q])
    S=4; big=im.resize((im.width*S,im.height*S),Image.BICUBIC)
    t=Image.new('RGBA',(1400,int(1400/asp)),(24,28,36,0)); d=ImageDraw.Draw(t)
    f=ImageFont.truetype('/System/Library/Fonts/Avenir Next.ttc',370,index=2)
    d.text((700,t.height/2),'Result',font=f,fill=(24,28,36,255),anchor='mm')
    l=warp(t,[(x*S,y*S) for x,y in q],big.size); big.paste(l,(0,0),l)
    out=big.resize(im.size,Image.LANCZOS); out.save(f'preview/{n}.png')
