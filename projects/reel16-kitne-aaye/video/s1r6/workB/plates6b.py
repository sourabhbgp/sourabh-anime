# plates without his hands layer (05), the far room of 07 with Papa's closed smile, 05h: old still + bat piece as layers. Run from the project root
import sys,cv2,numpy as np; sys.argv=['x','none']; sys.path.insert(0,'video/s1r2/workB'); import importlib
I='video/s1r6/workB/in/'; S=lambda n,i:cv2.imwrite(I+n+'.png',np.asarray(i).clip(0,255).round().astype(np.uint8))
if 1:
    m=importlib.import_module('r4_05'); m.cam=lambda im,*a,**k:im; m.sharp=lambda im,*a,**k:im
    for k in m.R: m.R[k]=dict(m.R[k],m=m.R[k]['m']*0)
    for d in (150,141,131): m.BAT[:]=[(0,d)]; S(f'n{d}',m.fn(552))
    h=importlib.import_module('r3_05h'); np.savez_compressed(I+'h-layers.npz',A=h.A.clip(0,255).astype(np.uint8),R0=h.R0.astype(np.float32),BM=h.BM,wood=h.wood.clip(0,255).astype(np.uint8)); s=importlib.import_module('r2_07'); S('p-far-P0',s.lay07(s.rd('board/refs/s107-far.png')))
