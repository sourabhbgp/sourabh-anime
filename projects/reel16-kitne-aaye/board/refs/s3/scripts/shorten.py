"""Shorter book and sheet by taking out printed rows, so lines and rims are not squashed. 1254 px pictures: rows 838 to 1095 out; sheet: rows 867 to 1395 out."""
from PIL import Image; import numpy as np
cut=lambda a,y0,y1:np.concatenate([a[:y0],a[y1:]],0)
for n in ('book-open-t2','book-shut-t1'):
    a=np.asarray(Image.open(n+'.png').convert('RGB')); Image.fromarray(cut(a,838,1095)).save(n+'-short.png')
a=np.asarray(Image.open('book-half-t1.png').convert('RGB')); L=cut(a,838,1095)
r=Image.fromarray(a[120:1095,612:]).resize((a.shape[1]-612,975-257),Image.LANCZOS)      # the standing half: its long slanted edges are compressed, not cut
o=L.copy(); o[120:120+718,612:]=np.asarray(r); Image.fromarray(o).save('book-half-t1-short.png')
a=np.asarray(Image.open('sheet-t1f.png').convert('RGB')); Image.fromarray(cut(a,867,1395)).save('sheet-t1f-short.png')
