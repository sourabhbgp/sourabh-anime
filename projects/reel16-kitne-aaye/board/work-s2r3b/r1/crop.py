"""crop.py out.jpg height file:x0,y0,x1,y1 ... ('/' starts a new row)"""
import sys; from PIL import Image
o,h=sys.argv[1],int(sys.argv[2]); rows=[[]]
for a in sys.argv[3:]:
    if a=='/': rows.append([]); continue
    f,b=a.split(':'); b=[float(v) for v in b.split(',')]; i=Image.open(f).convert('RGB'); W,H=i.size
    c=i.crop((int(b[0]*W),int(b[1]*H),int(b[2]*W),int(b[3]*H))); rows[-1].append(c.resize((int(h*c.size[0]/c.size[1]),h),3))
W=max(sum(c.size[0]+6 for c in r) for r in rows); I=Image.new('RGB',(W,(h+6)*len(rows)),'white')
for j,r in enumerate(rows):
    x=0
    for c in r: I.paste(c,(x,j*(h+6))); x+=c.size[0]+6
I.save(o,quality=90)
