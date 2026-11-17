import numpy as np
from PIL import Image
D='/Users/sourabh/Desktop/sourabh-anime/projects/thoda-waqt-hi/anim/JOIN/work/qa15/S3b/f/'
prev=None; rows=[]
for n in range(2082,2661):
    a=np.asarray(Image.open(D+'%04d.jpg'%n).convert('L').resize((270,480)),dtype=np.float32)
    if prev is not None:
        d=np.abs(a-prev); rows.append((n,d.mean(),np.percentile(d,99)))
    prev=a
import json
open('/Users/sourabh/Desktop/sourabh-anime/projects/thoda-waqt-hi/anim/JOIN/work/qa15/S3b/diff.tsv','w').write('\n'.join('%d\t%.3f\t%.3f\t%.3f'%(n,n/24,m,p) for n,m,p in rows))
