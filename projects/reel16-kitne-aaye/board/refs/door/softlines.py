"""softlines.py <in> <out>: the rust-red thin lines on his cheeks and neck become plain brown (same darkness, less colour), so they do not glow on grey skin."""
import sys,numpy as np,cv2,compose as K
from PIL import Image
a=np.asarray(Image.open(sys.argv[1]).convert('RGB')).astype(np.float32); R,G,B=a[...,0],a[...,1],a[...,2]; L=(a@np.array([.299,.587,.114],np.float32))[...,None]
z=np.zeros(R.shape,np.float32); z[480:900,380:800]=1; z[570:625,600:740]=0; m=np.clip((225-R)/40,0,1)*np.clip((R-B-55)/30,0,1)*z*(K.mask(R.shape,K.FACE,0)>0); m=cv2.GaussianBlur(m.astype(np.float32),(0,0),.7)[...,None]
o=a*(1-m)+(L+(a-L)*.45+4)*m; Image.fromarray(np.clip(o,0,255).astype(np.uint8)).save(sys.argv[2])
