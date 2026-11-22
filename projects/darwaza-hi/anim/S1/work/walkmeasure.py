import numpy as np, cv2, sys
sys.path.insert(0,'.')
import s1lib as L
from rembg import remove, new_session
S=new_session("isnet-anime")
from PIL import Image
def alpha(a): return np.asarray(remove(Image.fromarray(a.astype(np.uint8)),session=S))[...,3]/255.
K=L.frame("S1-07a")
for nm,p in [("07a",None),("W1","walk/W1.png"),("W2","walk/W2.png"),("W3","walk/W3.png"),("07b",None),("R1","walk/R1.png"),("R2","walk/R2.png"),("R3","walk/R3.png")]:
    A=L.frame("S1-"+nm) if p is None else L.rgb(p)
    if p and nm.startswith("W"): A=L.register(A,K,(0,850,941,1672))
    if p and nm.startswith("R"): A=L.register(A,L.frame("S1-07b"),(0,850,941,1672))
    m=alpha(A)>0.5
    m[:900]=0; m[:985,140:340]=0
    m=m.astype(np.uint8)
    n,lab,st,_=cv2.connectedComponentsWithStats(m)
    i=1+np.argmax(st[1:,4]); m=(lab==i)
    ys,xs=np.nonzero(m)
    top=ys.min()
    # head: rows top..top+60 width
    hw=[ (xs[ys==y].min(),xs[ys==y].max()) for y in range(top+40,top+120,20)]
    print(nm,"top",top,"x",xs.min(),xs.max(),"headrows",hw)
    L.save(A,f"r/{nm}.png") if p else None
    L.save_mask(m.astype(np.float32),f"m/fig-{nm}.png")
