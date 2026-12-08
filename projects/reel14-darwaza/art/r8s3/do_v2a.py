import sys; sys.path.insert(0,'.')
from reg import *
F='../../board/frames/'
o=load(F+'S3-03a.png'); r=load('03a-v2-raw.png')
H,Wd=o.shape[:2]
static=boxes_mask(o.shape,[(0,0,941,160),(790,160,941,1400),(0,160,180,500),(480,1230,941,1672)])
W,n,e,_,_=sift_align(r,o,static,static); print('W',W.round(4).tolist(),n,round(e,2))
ra=warp_fwd(r,W,o.shape); save(ra,'03a-v2-al.png')
print('static after', check_pts(ra,o,static))
d=np.abs(cv2.GaussianBlur(ra,(0,0),1.5)-cv2.GaussianBlur(o,(0,0),1.5)).max(2)
cv2.imwrite('/private/tmp/claude-501/s/921023477763/scratchpad/v2diff.png',np.clip(d*3,0,255).astype(np.uint8))
