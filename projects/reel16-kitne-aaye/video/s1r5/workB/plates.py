# raw plate pictures (941 x 1672, no push, no sharpening) of r4 frames, from the layers
import sys,cv2,numpy as np; sys.argv=['x','none']; sys.path.insert(0,'video/s1r2/workB')
import importlib
for mod,fs in (('r4_04',(465,489,515,530)),('r4_05',(537,545,552,558,562,570))):
    m=importlib.import_module(mod); m.cam=lambda im,*a,**k:im; m.sharp=lambda im,*a,**k:im
    for f in fs: cv2.imwrite(f'video/s1r5/workB/in/p{f}.png',np.asarray(m.fn(f)).clip(0,255).astype(np.uint8)); print(f)
