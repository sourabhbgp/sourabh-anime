# raw 05 plates (no push) with the bat 9 and 19 px higher and Papa's arm for it; run from the project root
import sys,cv2,numpy as np; sys.argv=['x','none']; sys.path.insert(0,'video/s1r2/workB'); import importlib
m=importlib.import_module('r4_05'); m.cam=lambda im,*a,**k:im; m.sharp=lambda im,*a,**k:im
for d in (150,141,131):
    m.BAT[:]=[(0,d)]; cv2.imwrite(f'video/s1r6/workB/in/q{d}.png',np.asarray(m.fn(552)).clip(0,255).round().astype(np.uint8)); print(d)
