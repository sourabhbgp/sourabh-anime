import sys; sys.path.insert(0,'.')
from reg import *
import os
o=load('../../board/frames/S3-01a.png'); H,Wd=o.shape[:2]
# static: her (left), door + right jamb, top lintel, hall floor below sill
static=boxes_mask(o.shape,[(0,0,250,1672),(780,0,941,1672),(0,0,941,70),(250,1380,941,1672)])
static[1150:1672,540:800]=0   # her hand/arm differs? keep out
names=[a for a in sys.argv[1:]]
for nm in names:
    r=load(nm+'.png')
    W,n,e,_,_=sift_align(r,o,static,static); ra=warp_fwd(r,W,o.shape)
    s=np.hypot(W[0,0],W[1,0])
    print(nm,'scale',round(s,4),'t',W[:,2].round(1),'inl',n,'err',round(e,2),'check',check_pts(ra,o,static))
    save(ra,nm+'-al.png')
