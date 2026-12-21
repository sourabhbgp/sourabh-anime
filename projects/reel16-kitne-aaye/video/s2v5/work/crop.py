import sys, cv2, numpy as np
x,y,w,h=map(int,sys.argv[2].split(',')); sc=float(sys.argv[3]); ids=sys.argv[4:]
ims=[]
for i in ids:
    im=cv2.imread(f'board/frames/{i}.png')[y:y+h,x:x+w]
    im=cv2.resize(im,None,fx=sc,fy=sc,interpolation=cv2.INTER_AREA if sc<1 else cv2.INTER_CUBIC)
    cv2.putText(im,i.replace('S2-',''),(5,22),cv2.FONT_HERSHEY_SIMPLEX,0.7,(0,0,255),2); ims.append(im)
cols=min(4,len(ims)); rows=(len(ims)+cols-1)//cols
H,W=ims[0].shape[:2]; S=np.full((rows*H,cols*W,3),255,np.uint8)
for k,im in enumerate(ims): S[(k//cols)*H:(k//cols)*H+H,(k%cols)*W:(k%cols)*W+W]=im
cv2.imwrite(sys.argv[1],S)
