# Cut each board into panels on white gutters, rows then columns. A-1-alt is board D.
from PIL import Image
import numpy as np
def runs(m,l):
    o=[];s=None
    for i,v in enumerate(list(m)+[False]):
        if v and s is None:s=i
        if not v and s is not None:
            if i-s>=l:o.append((s,i))
            s=None
    return o
for b,f in (("A","A-1.png"),("B","B-1.png"),("C","C-1.png"),("D","A-1-alt.png")):
    im=Image.open(f).convert("RGB");a=np.asarray(im).astype(int);w=a.min(axis=2)>235;n=0;rows=[]
    for y0,y1 in runs(w.mean(1)<.93,40):
        cs=runs(w[y0:y1].mean(0)<.93,40);rows.append(len(cs))
        for x0,x1 in cs:
            n+=1;c=im.crop((x0,y0,x1,y1));c.resize((c.width*2,c.height*2),Image.LANCZOS).save(f"cells/{b}{n:02d}.png")
    print(b,n,rows)
