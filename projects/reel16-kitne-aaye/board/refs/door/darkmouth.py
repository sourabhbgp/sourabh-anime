"""darkmouth.py <in> <out>: the inside of the mouth nearly black (only the red-brown opening under the moustache)."""
import sys,numpy as np,cv2
from PIL import Image
a=np.asarray(Image.open(sys.argv[1]).convert('RGB')).astype(np.float32); R,G,B=a[...,0],a[...,1],a[...,2]
m=((R-G>18)&(R<120)&(G<60)).astype(np.uint8); z=np.zeros_like(m); z[600:700,590:745]=1; m=cv2.morphologyEx(m*z,cv2.MORPH_OPEN,np.ones((5,5)))
n,l,s,_=cv2.connectedComponentsWithStats(m); m=(l==1+np.argmax(s[1:,4])).astype(np.uint8); m=cv2.morphologyEx(m,cv2.MORPH_CLOSE,np.ones((9,9))); print('mouth box',s[1+np.argmax(s[1:,4])])
w=cv2.GaussianBlur(m.astype(np.float32),(0,0),1)[...,None]; d=a*.35+np.array([14,8,7])*.65; Image.fromarray(np.clip(a*(1-w)+d*w,0,255).astype(np.uint8)).save(sys.argv[2])
