import sys; sys.path.insert(0,'video/r13/art/work')
import numpy as np, cv2, scipy.ndimage as nd
from comp_s5 import L, feather, comp, save, F, W
a=L(F+'S5-03a.png').astype(np.float32); an=L(W+'out-S5-03a.png').astype(np.float32); b=L(F+'S5-03b.png').astype(np.float32)
mb=nd.binary_dilation(np.abs(b-a).max(2)>20,iterations=7)
delta=cv2.GaussianBlur(an-a,(0,0),7)            # tone and stubble shading only, no lines
bpatch=np.clip(b+delta,0,255)
out=comp(an,bpatch,feather(mb,2.5)); save(out,'S5-03b')
