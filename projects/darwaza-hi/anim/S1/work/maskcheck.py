import sys, numpy as np, cv2
sys.path.insert(0,'.')
import s1lib as L, s1prep as prep
from PIL import Image
out=sys.argv[1]; names=sys.argv[2:]
tiles=[]
for n in names:
    src,key,zone,excl,thr=prep.JOBS[n]
    K=L.frame(key); E=L.rgb(f"r/{n}.png"); m=L.mask(f"m/{n}.png")
    C=L.comp(K,E,m).astype(np.uint8).copy()
    cs,_=cv2.findContours((m>0.5).astype(np.uint8),cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_NONE)
    cv2.drawContours(C,cs,-1,(0,255,0),2)
    x0,y0,x1,y1=zone; t=Image.fromarray(C[y0:y1,x0:x1]); s=330/max(t.size); tiles.append(t.resize((int(t.width*s),int(t.height*s))))
W=sum(t.width for t in tiles)+5*len(tiles); H=max(t.height for t in tiles)
c=Image.new("RGB",(W,H),"white"); x=0
for t in tiles: c.paste(t,(x,0)); x+=t.width+5
c.save(out)
