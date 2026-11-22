import sys
from PIL import Image
# crop.py out scale name:x0,y0,x1,y1 [name:box ...]  -> side by side
out, sc = sys.argv[1], float(sys.argv[2])
ims=[]
for a in sys.argv[3:]:
    n,b=a.split(":"); b=[int(v) for v in b.split(",")]
    p = n if n.endswith(".png") else f"board/frames/{n}.png"
    im=Image.open(p).convert("RGB").crop(b); ims.append(im.resize((int(im.width*sc),int(im.height*sc)),Image.LANCZOS))
W=sum(i.width for i in ims)+6*(len(ims)-1); H=max(i.height for i in ims)
c=Image.new("RGB",(W,H),"white"); x=0
for i in ims: c.paste(i,(x,0)); x+=i.width+6
c.save(out)
