import sys; sys.path[:0]=['anim/A8/v4','anim']
from prep import *
S='/private/tmp/claude-501/s/131093220843/scratchpad/'
c8=cv2.resize(cv2.imread('anim/S2-03/crop-him.png'),(1254,1254)); c6=cv2.resize(cv2.imread('anim/A6/crop-him.png'),(1254,1254))
M8=em([(410,755,190,175),(770,750,215,180),(600,1090,225,112)],10); M6=em([(500,600,215,120),(525,800,150,85),(650,520,110,80)],10)
for c,r,m,o in((c8,'anim/A8/v4/reg-N4a.png',M8,'anim/A8/v4/N4-base.png'),(c6,'anim/A6/v4/reg-N3a.png',M6,'anim/A6/v4/N3-base.png')):
    q=np.clip(cv2.imread(r)*np.float32([1.0,1.047,1.066] if 'N3' in r else [1.050,1.065,1.091]),0,255); out=c*(1-m[...,None])+q*m[...,None]; cv2.imwrite(o,np.clip(out+.5,0,255).astype(np.uint8))
cv2.imwrite(S+'base.png',np.hstack([cv2.imread('anim/A8/v4/N4-base.png'),cv2.imread('anim/A6/v4/N3-base.png')]))
# 'oh': the small smiling 'ah' made narrower on clean skin, so the N4 smile corners and jaw line never show through
a=cv2.imread('anim/A8/v4/ah2.png').astype(np.float32); skin=np.median(a[1010:1030,480:720].reshape(-1,3),0)
m=em([(598,1112,135,78)],7)[...,None]; cl=a*(1-m)+skin*m
sc=cv2.warpAffine(a,np.float32([[.72,0,598*.28],[0,.80,1104*.20]]),(1254,1254),flags=cv2.INTER_CUBIC); m=em([(598,1108,92,62)],6)[...,None]
cv2.imwrite('anim/A8/v4/oo3.png',np.clip(cl*(1-m)+sc*m,0,255).astype(np.uint8)); cv2.imwrite(S+'oo3.png',np.clip(cl*(1-m)+sc*m,0,255).astype(np.uint8)[700:1254,250:950])
