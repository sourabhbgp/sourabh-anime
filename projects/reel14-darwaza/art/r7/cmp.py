"""cmp.py out.png crop(x0,y0,x1,y1|full) img1 img2 ... : side by side, each crop at same height; mask files drawn as red outline over the previous image"""
import sys, cv2, numpy as np
out=sys.argv[1]; crop=sys.argv[2]; files=sys.argv[3:]
ims=[]
for f in files:
    im=cv2.imread(f)
    if f.endswith('-mask.png'):
        prev=ims[-1].copy() if ims else None
        m=(cv2.imread(f,0)>40).astype(np.uint8)
        cs,_=cv2.findContours(m,cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_SIMPLE)
        base=cv2.imread(files[files.index(f)-1]); cv2.drawContours(base,cs,-1,(0,0,255),2); im=base
    if crop!='full':
        x0,y0,x1,y1=map(int,crop.split(',')); im=im[y0:y1,x0:x1]
    ims.append(im)
h=min(1000,max(i.shape[0] for i in ims))
ims=[cv2.resize(i,(int(i.shape[1]*h/i.shape[0]),h)) for i in ims]
cv2.imwrite(out,np.hstack(ims))
