import cv2,sys,numpy as np
# usage: sheet.py out w label=path ...
out=sys.argv[1]; w=int(sys.argv[2]); cells=[]
for a in sys.argv[3:]:
    lab,p=a.split('=',1); im=cv2.imread(p)
    if im is None: im=np.zeros((int(w*16/9),w,3),np.uint8)
    h=int(im.shape[0]*w/im.shape[1]); im=cv2.resize(im,(w,h),interpolation=cv2.INTER_AREA)
    c=np.full((h+30,w,3),255,np.uint8); c[30:]=im; cv2.putText(c,lab,(4,21),cv2.FONT_HERSHEY_SIMPLEX,0.6,(0,0,0),2); cells.append(c)
H=max(c.shape[0] for c in cells); cells=[np.vstack([c,np.full((H-c.shape[0],w,3),255,np.uint8)]) for c in cells]
per=int(sys.argv[0] and 8)
rows=[np.hstack(cells[i:i+per]+[np.full((H,w,3),255,np.uint8)]*(per-len(cells[i:i+per]))) for i in range(0,len(cells),per)]
cv2.imwrite(out,np.vstack(rows))
