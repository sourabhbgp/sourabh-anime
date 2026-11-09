import cv2,numpy as np,glob,sys
fs=sorted(glob.glob('build/s78/strip/f*.png')); w=int(sys.argv[2]) if len(sys.argv)>2 else 216; h=w*16//9; per=int(sys.argv[3]) if len(sys.argv)>3 else 8
ims=[]
for p in fs:
    im=cv2.resize(cv2.imread(p),(w,h),interpolation=cv2.INTER_AREA); cv2.putText(im,p[-8:-4],(4,18),0,.5,(0,255,255),1); ims.append(im)
while len(ims)%per: ims.append(np.zeros_like(ims[0]))
cv2.imwrite(sys.argv[1],np.vstack([np.hstack(ims[i:i+per]) for i in range(0,len(ims),per)]))
