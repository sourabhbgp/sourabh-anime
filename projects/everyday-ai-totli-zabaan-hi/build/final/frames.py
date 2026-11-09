import sys, cv2, numpy as np
# frames.py video out sc cols f1,f2,...
v,out,sc,cols=sys.argv[1],sys.argv[2],float(sys.argv[3]),int(sys.argv[4]); fs=[int(x) for x in sys.argv[5].split(',')]
cap=cv2.VideoCapture(v); want=set(fs); got={}; i=0
while i<=max(fs):
    ok,im=cap.read()
    if not ok: break
    if i in want:
        im=cv2.resize(im,None,fx=sc,fy=sc,interpolation=cv2.INTER_AREA); cv2.putText(im,str(i),(3,16),0,0.5,(0,255,255),2); got[i]=im
    i+=1
ims=[got[f] for f in fs]; rows=[np.hstack(ims[r:r+cols]) for r in range(0,len(ims),cols)]
w=max(r.shape[1] for r in rows); rows=[np.pad(r,((0,0),(0,w-r.shape[1]),(0,0))) for r in rows]
cv2.imwrite(out,np.vstack(rows))
