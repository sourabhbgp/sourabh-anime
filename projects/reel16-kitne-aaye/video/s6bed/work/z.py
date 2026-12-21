"""z.py OUT x0 y0 x1 y1 scale file... : zoom crops with rulers, stacked"""
import cv2,sys,numpy as np
o=sys.argv[1]; x0,y0,x1,y1,k=map(int,sys.argv[2:7]); r=[]
for f in sys.argv[7:]:
    c=cv2.resize(cv2.imread(f)[y0:y1,x0:x1],None,fx=k,fy=k,interpolation=cv2.INTER_CUBIC)
    for x in range((x0+19)//20*20,x1,20): X=(x-x0)*k; cv2.line(c,(X,0),(X,12 if x%100 else 24),(0,0,255),1); cv2.putText(c,str(x),(X+2,24),0,.4,(0,0,255),1)
    for y in range((y0+19)//20*20,y1,20): Y=(y-y0)*k; cv2.line(c,(0,Y),(12,Y),(0,0,255),1); cv2.putText(c,str(y),(14,Y+4),0,.4,(0,0,255),1)
    r.append(c)
cv2.imwrite(o,np.vstack(r))
