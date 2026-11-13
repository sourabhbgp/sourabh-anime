import sys, numpy as np
from PIL import Image
a=np.asarray(Image.open(sys.argv[1]).convert('RGB')).astype(int); b=np.asarray(Image.open(sys.argv[2]).convert('RGB')).astype(int)
d=np.abs(a-b).sum(2)
x0,y0,x1,y1=[int(v) for v in sys.argv[3].split(',')]
m=np.ones(d.shape,bool); m[y0:y1,x0:x1]=False
print('inside mean',d[~m].mean(),'outside mean',d[m].mean(),'outside p99',np.percentile(d[m],99),'outside >90:',(d[m]>90).sum())
ys,xs=np.where((d>90)); print('bbox of big change',xs.min(),xs.max(),ys.min(),ys.max())
Image.fromarray(np.clip(d*3,0,255).astype('uint8')).save(sys.argv[4])
