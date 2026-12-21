import sys
from PIL import Image,ImageDraw,ImageFilter
r='board/refs/s7/'; a=Image.open(r+'photo-t1.png').convert('RGB')
def match(im,src,dst=(232,156,103)):
    k=[b/a for a,b in zip(src,dst)]; out=[]
    for q in im.getdata():
        w=min(1,max(0,(q[0]-q[2]-45)/40)) if q[1]<q[0]*.78 else 0
        out.append(tuple(min(255,int(c*(1+(g-1)*w)+.5)) for c,g in zip(q,k)))
    im.putdata(out); return im
SK={'A':(237,161,111),'B':(243,162,106)}
for v,n in (('A',sys.argv[1]),('B',sys.argv[2])):
    f=Image.open(r+n+'.png').convert('RGB').resize((510,510),Image.LANCZOS); f=match(f,SK[v]); m=Image.new('L',(510,510),0)
    ImageDraw.Draw(m).rounded_rectangle((60,95,450,440),60,fill=255); m=m.filter(ImageFilter.GaussianBlur(8))
    o=a.copy(); o.paste(f,(216,470),m); o.save(r+f'photo-smile-{v}.png')
A,B=[Image.open(r+f'photo-smile-{v}.png') for v in 'AB']; c=Image.new('RGB',(1600,1410),'white')
for k,i in enumerate((A,B)): c.paste(i.resize((793,1409),Image.LANCZOS),(k*807,0))
c.save(r+'photo-smile-AB.png')
