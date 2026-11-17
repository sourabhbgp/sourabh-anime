import numpy as np
from PIL import Image
prev=None; rows=[]
for n in range(1526,2117):
    a=np.asarray(Image.open(f'f/{n:05d}.jpg').convert('L').resize((270,480)),dtype=np.float32)
    if prev is not None:
        d=np.abs(a-prev); rows.append((n,d.mean(),(d>12).mean()*100))
    prev=a
with open('diff.tsv','w') as f:
    f.write('frame\tfilm_t\ts3_t\tmeanabs\tpct_px_gt12\n')
    for n,m,p in rows: f.write(f'{n}\t{n/24:.3f}\t{n/24-64.417:.3f}\t{m:.2f}\t{p:.2f}\n')
