"""overlay.py plate patched drawing out [--thr 20] [--feather 4]
patched = plate + a pasted local change (e.g. a new face). drawing = plate + another change (e.g. a hand/cloth).
out = drawing, with patched's change laid in only where drawing still equals the plate (the cloth stays on top)."""
import sys,cv2,numpy as np
P,Q,D=[cv2.imread(x).astype(np.float32) for x in sys.argv[1:4]]; out=sys.argv[4]
thr=float(sys.argv[sys.argv.index('--thr')+1]) if '--thr' in sys.argv else 20
fe=float(sys.argv[sys.argv.index('--feather')+1]) if '--feather' in sys.argv else 4
ch=np.abs(Q-P).max(2)          # where the face patch changed the plate (soft already)
same=cv2.GaussianBlur(np.abs(D-P).max(2),(0,0),2)<thr   # where the drawing still shows the plate
same=cv2.erode(same.astype(np.uint8),np.ones((7,7),np.uint8))
m=cv2.GaussianBlur(same.astype(np.float32),(0,0),fe)
# alpha of the face patch: (Q-P) added on the drawing where the drawing = plate
O=D+(Q-P)*m[...,None]
cv2.imwrite(out,np.clip(O.round(),0,255).astype(np.uint8))
print(out,'face px laid',int(((ch>8)&(m>0.5)).sum()),'face px under cloth',int(((ch>8)&(m<0.5)).sum()))
