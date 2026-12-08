import sys; sys.path.insert(0,'.')
from reg import *
F='../../board/frames/'
b1=load(F+'S2S3-b1.png'); b3=load(F+'S2S3-b3.png')
Ms=boxes_mask(b1.shape,[(700,0,941,430),(110,0,235,300)])   # door + garden (static, legs excluded)
Mb=boxes_mask(b1.shape,[(700,0,941,430),(0,0,235,300)])
print('before', check_pts(b3,b1,Ms))
W,n,e,_,_=sift_align(b3,b1,Ms,Mb); print('W',W.round(4).tolist(),'inl',n,'med',round(e,2))
b3r=warp_fwd(b3,W,b1.shape)
print('after', check_pts(b3r,b1,Ms))
save(b3r,'b3r.png'); np.save('W_b3.npy',W)
