import sys, cv2, numpy as np
# grid.py video out f0 f1 step [scale] [cols]
v,out,f0,f1,st=sys.argv[1],sys.argv[2],int(sys.argv[3]),int(sys.argv[4]),int(sys.argv[5])
sc=float(sys.argv[6]) if len(sys.argv)>6 else 0.13; cols=int(sys.argv[7]) if len(sys.argv)>7 else 9
want=set(range(f0,f1+1,st)); cap=cv2.VideoCapture(v); cap.set(cv2.CAP_PROP_POS_FRAMES,max(f0-1,0)); i=max(f0-1,0); ims=[]
while i<=f1:
    ok,im=cap.read()
    if not ok: break
    if i in want:
        im=cv2.resize(im,None,fx=sc,fy=sc,interpolation=cv2.INTER_AREA); cv2.putText(im,str(i),(3,16),0,0.5,(0,255,255),2); ims.append(im)
    i+=1
rows=[np.hstack(ims[r:r+cols]) for r in range(0,len(ims),cols)]
w=max(r.shape[1] for r in rows); rows=[np.pad(r,((0,0),(0,w-r.shape[1]),(0,0))) for r in rows]
cv2.imwrite(out,np.vstack(rows))
