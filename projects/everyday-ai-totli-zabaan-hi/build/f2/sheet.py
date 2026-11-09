import sys, numpy as np, cv2
fr=[int(x) for x in sys.argv[1].split(',')]; w=int(sys.argv[3]) if len(sys.argv)>3 else 270
ims=[cv2.resize(cv2.imread('build/s78n2/f%04d.png'%f),(w,w*16//9),interpolation=cv2.INTER_AREA) for f in fr]
for im,f in zip(ims,fr): cv2.putText(im,str(f),(5,20),0,.6,(0,255,255),2)
cv2.imwrite(sys.argv[2], np.hstack(ims))
