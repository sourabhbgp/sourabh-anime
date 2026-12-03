import sys, numpy as np
from PIL import Image
F=lambda n: np.asarray(Image.open(f'projects/reel13-story-copy/board/frames/{n}.png').convert('RGB'),np.float32)
a,b,out=sys.argv[1:4]
d=np.abs(F(a)-F(b)).max(2)
m=np.clip(d*4,0,255)
A=F(a)*0.5
A[...,0]=np.maximum(A[...,0],m)
Image.fromarray(np.uint8(A)).resize((470,836)).save(out)
