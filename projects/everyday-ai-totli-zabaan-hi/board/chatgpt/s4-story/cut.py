# Cut each board into panels by finding white gutters, rows first, then columns inside each row.
from PIL import Image
import numpy as np
def runs(mask,minlen):
    out=[];s=None
    for i,v in enumerate(list(mask)+[False]):
        if v and s is None:s=i
        if not v and s is not None:
            if i-s>=minlen:out.append((s,i))
            s=None
    return out
for b in "ABC":
    im=Image.open(f"{b}-1.png").convert("RGB");a=np.asarray(im).astype(int)
    white=(a.min(axis=2)>235)
    rows=runs(white.mean(axis=1)<0.93,40)
    n=0
    for (y0,y1) in rows:
        cols=runs(white[y0:y1].mean(axis=0)<0.93,40)
        for (x0,x1) in cols:
            n+=1
            c=im.crop((x0,y0,x1,y1));c=c.resize((c.width*2,c.height*2),Image.LANCZOS)
            c.save(f"cells/{b}{n:02d}.png")
        print(b,(y0,y1),[x1-x0 for x0,x1 in cols])
    print(b,"panels",n)
