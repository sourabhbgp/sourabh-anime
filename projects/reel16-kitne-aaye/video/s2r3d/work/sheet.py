import cv2,numpy as np,sys
C,out,cols,s,x0,y0,x1,y1=sys.argv[1],sys.argv[2],int(sys.argv[3]),float(sys.argv[4]),*map(int,sys.argv[5:9]); I=[]
for f in map(int,sys.argv[9:]):
    i=cv2.resize(cv2.imread(f'{C}/{f:04d}.png')[y0:y1,x0:x1],None,fx=s,fy=s,interpolation=cv2.INTER_AREA); cv2.putText(i,str(f),(6,24),0,.7,(0,0,0),4); cv2.putText(i,str(f),(6,24),0,.7,(255,255,255),2); I.append(i)
while len(I)%cols: I.append(I[0]*0)
cv2.imwrite(out,np.vstack([np.hstack(I[k:k+cols]) for k in range(0,len(I),cols)]))
