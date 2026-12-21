import cv2,numpy as np,sys
x0,y0,x1,y1,s,g=map(float,sys.argv[2:8]); o=[]
for n in sys.argv[8:]:
    i=cv2.imread(n)[int(y0*2):int(y1*2),int(x0*2):int(x1*2)]; b=cv2.resize(i,None,fx=s/2,fy=s/2,interpolation=cv2.INTER_AREA if s<2 else cv2.INTER_CUBIC)
    for k in np.arange(np.ceil(x0/g)*g,x1,g): X=int((k-x0)*s); cv2.line(b,(X,0),(X,b.shape[0]),(255,120,0),1); cv2.putText(b,str(int(k)),(X+1,10),0,.38,(200,0,0),1)
    for k in np.arange(np.ceil(y0/g)*g,y1,g): Y=int((k-y0)*s); cv2.line(b,(0,Y),(b.shape[1],Y),(255,120,0),1); cv2.putText(b,str(int(k)),(0,Y+11),0,.38,(200,0,0),1)
    o.append(b)
cv2.imwrite(sys.argv[1],np.vstack(o))
