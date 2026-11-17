from PIL import Image
import numpy as np, os
im=Image.open('sheet-raw.png').convert('RGB'); a=np.asarray(im).astype(int)
w=(a.min(axis=2)>230)
def runs(v):
    idx=np.where(v>0.85)[0]; out=[];s=p=None
    for i in idx:
        if s is None: s=p=i
        elif i==p+1: p=i
        else: out.append((s,p)); s=p=i
    if s is not None: out.append((s,p))
    return out
rc=runs(w.mean(axis=0)); rr=runs(w.mean(axis=1)); print(rc); print(rr)
xs=[r[1]+1 for r in rc][:4]; xe=[r[0] for r in rc][1:5]
ys=[r[1]+1 for r in rr][:4]; ye=[r[0] for r in rr][1:5]
os.makedirs('cells',exist_ok=True); n=1
for r in range(4):
  for q in range(4):
    c=im.crop((xs[q],ys[r],xe[q],ye[r])); c.save(f'cells/c{n:02d}.png'); n+=1
print(c.size)
