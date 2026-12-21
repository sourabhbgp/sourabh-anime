import cv2,sys,numpy as np
out,cols,w=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]);ims=[]
for f in sys.argv[4:]:
    i=cv2.imread(f);i=cv2.resize(i,(w,round(i.shape[0]*w/i.shape[1])),interpolation=cv2.INTER_AREA)
    cv2.putText(i,f.split('/')[-1][:-4],(6,22),0,.6,(0,0,255),2);ims.append(i)
h=min(i.shape[0] for i in ims);ims=[i[:h] for i in ims]
while len(ims)%cols:ims.append(np.zeros_like(ims[0]))
cv2.imwrite(out,np.vstack([np.hstack(ims[k:k+cols]) for k in range(0,len(ims),cols)]))
