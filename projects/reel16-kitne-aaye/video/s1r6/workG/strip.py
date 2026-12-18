"""strip.py video out cols width frames... : numbered strip from the finished file (film frame = file frame + 120); 119 and 204 come from r5"""
import sys,cv2,numpy as np
v,out,cols,w=sys.argv[1],sys.argv[2],int(sys.argv[3]),int(sys.argv[4]); fs=[int(x) for x in sys.argv[5:]]; t=[]
def get(p,n): c=cv2.VideoCapture(p); c.set(cv2.CAP_PROP_POS_FRAMES,n); ok,i=c.read(); assert ok,(p,n); return i
R='video/s1r5/hook-plus-s1-r5-m1.mp4'
for f in fs:
    i=get(R,119) if f==119 else get(R,228) if f==204 else get(v,f-120); q=cv2.resize(i,(w,w*16//9),interpolation=cv2.INTER_AREA); s=str(f)+(' hook' if f==119 else ' S1-01' if f==204 else '')
    [cv2.putText(q,s,(8,30),0,.8,c,k,cv2.LINE_AA) for c,k in(((0,0,0),5),((255,255,255),2))]; t.append(q)
while len(t)%cols: t.append(t[0]*0)
cv2.imwrite(out,np.vstack([np.hstack(t[i:i+cols]) for i in range(0,len(t),cols)]),[cv2.IMWRITE_JPEG_QUALITY,90])
