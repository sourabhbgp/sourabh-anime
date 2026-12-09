import sys; sys.path.insert(0,'video/r13/art/work')
import numpy as np, cv2
from PIL import Image
from reg import ecc, warp
from comp_s5 import L, changemask, feather, comp, save, F, W
for n in ['S5-03i','S5-03c']:
    t=L(F+n+'.png'); x=L(W+n+'-x.png')
    if x.shape!=t.shape: x=cv2.resize(x,(t.shape[1],t.shape[0]),interpolation=cv2.INTER_CUBIC)
    w,cc=ecc(x,t,(0,900,941,1500)); x=warp(x,w,t.shape)
    M=changemask(x,t,(0,120,640,830))
    # never take the hand/phone or the colleague from the edit
    out=comp(t,x,feather(M)); save(out,n)
    print(n,'cc',round(cc,4),np.round(w,3).tolist(),'mask',int(M.sum()))
