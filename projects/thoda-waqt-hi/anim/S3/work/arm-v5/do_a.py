from comp import *
plate=load(B+'S3-07a.png'); reg=load('c1-reg.png')
# allowed: A's body/arm zone, right side below his head; keep lead (x<600 top) and left half of the glass
allow=[(640,880),(760,875),(860,850),(940,840),(940,1672),(560,1672),(600,1200),(645,1100),(608,1092),(600,1000),(590,958),(620,915)]
M=make_mask(plate,reg,allow,extra_polys=[BODY,[(596,960),(640,925),(845,905),(845,1012),(705,1090),(610,1090),(604,1000)]])
out=comp(plate,reg,M)
Image.fromarray((M*255).astype('uint8')).save('mask-S3-07a.png')
Image.fromarray(out).save('S3-07a-v5.png')
Image.fromarray(out).crop((540,780,940,1672)).save('zoom-v5a.png')
import numpy as np
ov=out.astype(np.float32).copy(); ov[...,0]=ov[...,0]*(1-0.5*M)+255*0.5*M
Image.fromarray(ov.astype('uint8')).crop((440,700,940,1672)).save('mask-ov-a.png')
print('mask px',(M>0).sum())
