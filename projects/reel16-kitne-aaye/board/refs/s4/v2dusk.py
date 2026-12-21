# view 2: the leaves were day green; darken only green pixels inside the window glass (code, no redraw)
import numpy as np, cv2, os
os.chdir('/Users/sourabh/Desktop/sourabh-anime/projects/reel16-kitne-aaye/board')
a=cv2.imread('refs/s4/v2-t1.png').astype(np.float32); m=np.zeros(a.shape[:2],np.uint8)
cv2.fillPoly(m,[np.array([(276,0),(604,14),(604,500),(281,490)])],1)
b,g,r=a[...,0],a[...,1],a[...,2]; w=np.clip((g-b-22)/18,0,1)*np.clip((g-r+10)/9,0,1)*m; w=cv2.GaussianBlur(w,(0,0),.8)[...,None]
gray=a.mean(2,keepdims=True); t=(a*.55+gray*.45)*.62+np.array([10,6,2])
cv2.imwrite('refs/s4/v2-t1b.png',np.clip(a*(1-w)+t*w,0,255).astype(np.uint8))
# view 1: the window slice was orange and blue; pull it to the same grey-gold
a=cv2.imread('refs/s4/v1-t1.png').astype(np.float32); s=a[0:578,908:941]; gray=s.mean(2,keepdims=True)
sat=s.max(2)-s.min(2); wood=((s[...,2]-s[...,0]>45)&(s.mean(2)<135))[...,None]
a[0:578,908:941]=np.where(wood,s*.9,(s*.42+gray*.58)*.92+np.array([0,3,6])); cv2.imwrite('refs/s4/v1-t1b.png',np.clip(a,0,255).astype(np.uint8))
