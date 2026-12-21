import cv2,sys,numpy as np
C=sys.argv[1];F=[0,33,60,104,125,158,171,185,205,222,234,247,265,284,288,296,308,325,339,362,390,404,425,438,447,453,470,486,492,502,506,516,524,548,560,571];I=[]
for f in F:
    i=cv2.resize(cv2.imread(f'{C}/{f:04d}.png'),(270,480),interpolation=cv2.INTER_AREA);cv2.rectangle(i,(0,0),(92,24),(0,0,0),-1);cv2.putText(i,f'{f/30:.2f} s',(5,18),0,.55,(255,255,255),1,cv2.LINE_AA);I.append(i)
cv2.imwrite('video/s2r3b/strip.jpg',np.vstack([np.hstack(I[k:k+9]) for k in range(0,36,9)]),[cv2.IMWRITE_JPEG_QUALITY,88])
