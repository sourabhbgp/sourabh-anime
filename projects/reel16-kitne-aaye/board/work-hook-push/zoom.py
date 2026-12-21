# python3 zoom.py out height file:x0,y0,x1,y1 (fractions of the picture) ...
import sys
from PIL import Image
o,h=sys.argv[1],int(sys.argv[2]); c=[]
for a in sys.argv[3:]:
    f,b=a.split(':'); i=Image.open(f).convert('RGB'); b=[float(v) for v in b.split(',')]
    i=i.crop((int(b[0]*i.width),int(b[1]*i.height),int(b[2]*i.width),int(b[3]*i.height))); c.append(i.resize((int(i.width*h/i.height),h),3))
W=Image.new('RGB',(sum(i.width+6 for i in c),h),'white'); x=0
for i in c: W.paste(i,(x,0)); x+=i.width+6
W.save(o); print(W.size)
