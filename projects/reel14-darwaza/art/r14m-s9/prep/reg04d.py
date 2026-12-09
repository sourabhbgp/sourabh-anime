import numpy as np, cv2
from PIL import Image
import scipy.ndimage as nd
from feat import ecc, load
S="/private/tmp/claude-501/s/226154553389/scratchpad/s9/"
c=load(S+"plates/s9-4-k450.png"); d=load(S+"plates/s9-4-k550.png"); H,W=c.shape[:2]
r,w,cc=ecc(c,d,(150,300,1300,1500),(280,600,960,1350))
print("04d->04c",cc,np.round(w,3).tolist())
diff=cv2.GaussianBlur(np.abs(r-c).mean(2),(0,0),2)
ys,xs=np.where(diff>16); print("diff>16 bbox",xs.min(),xs.max(),ys.min(),ys.max(),len(xs))
for nm,box in [("eyes",(280,600,960,1010)),("mouth",(460,1170,770,1350))]:
    x0,y0,x1,y1=box; B=np.zeros((H,W),bool); B[y0:y1,x0:x1]=True
    m=(diff>14)&B
    lab,k=nd.label(m); sz=nd.sum(m,lab,range(1,k+1)); m=np.isin(lab,1+np.where(sz>100)[0])
    m=nd.binary_closing(m,iterations=8); m=nd.binary_fill_holes(m); m=nd.binary_dilation(m,iterations=8)&B
    mk=cv2.GaussianBlur(m.astype(np.float32),(0,0),4)
    np.save(S+f"feat-b04d-{nm}-mask.npy",mk)
    print(nm, mk.sum())
np.save(S+"feat-b04d-reg.npy",r)
vis=np.abs(r-c).mean(2)*4
Image.fromarray(np.clip(vis,0,255).astype(np.uint8)).crop((150,300,1300,1700)).resize((575,700)).save(S+"diff04d.png")
