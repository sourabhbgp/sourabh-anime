import numpy as np, cv2
from PIL import Image
import scipy.ndimage as nd
S="/private/tmp/claude-501/s/226154553389/scratchpad/s9/"
base=np.asarray(Image.open(S+"plates/her-base.png").convert("RGB"),np.float32)
H,W=base.shape[:2]
def ecc(img, box, mode=cv2.MOTION_AFFINE, ref=None):
    ref = base if ref is None else ref
    x0,y0,x1,y1=box
    g0=cv2.cvtColor(np.clip(ref,0,255).astype(np.uint8),cv2.COLOR_RGB2GRAY).astype(np.float32)/255
    g1=cv2.cvtColor(np.clip(img,0,255).astype(np.uint8),cv2.COLOR_RGB2GRAY).astype(np.float32)/255
    m=np.zeros_like(g0,np.uint8); m[y0:y1,x0:x1]=1
    warp=np.eye(2,3,dtype=np.float32)
    crit=(cv2.TERM_CRITERIA_EPS|cv2.TERM_CRITERIA_COUNT,300,1e-7)
    _,warp=cv2.findTransformECC(g0,g1,warp,mode,crit,m,5)
    return cv2.warpAffine(img,warp,(W,H),flags=cv2.INTER_LINEAR+cv2.WARP_INVERSE_MAP,borderMode=cv2.BORDER_REPLICATE),warp
out={}
for n in ["m1","m2"]:
    im=np.asarray(Image.open(S+f"up/{n}-hd.png").convert("RGB"),np.float32)
    r,w=ecc(im,(600,560,1250,1080))   # eyes, nose, cheeks, hair above the mouth
    out[n]=r
    print(n,np.round(w,4).tolist())
    np.save(S+f"up/{n}-reg.npy",r)
# common mask: where either drawing differs, inside the lower face
LOW=np.zeros((H,W),bool); LOW[1060:1480,600:1300]=True
d=np.maximum(np.abs(out["m1"]-base).mean(2),np.abs(out["m2"]-base).mean(2))
d=cv2.GaussianBlur(d,(0,0),2)
m=(d>14)&LOW
m=nd.binary_opening(m,iterations=1)
lab,n=nd.label(m); sizes=nd.sum(m,lab,range(1,n+1))
keep=np.isin(lab,1+np.where(sizes>400)[0])
keep=nd.binary_closing(keep,iterations=12)
keep=nd.binary_fill_holes(keep)
keep=nd.binary_dilation(keep,iterations=10)
mask=cv2.GaussianBlur(keep.astype(np.float32),(0,0),5)
np.save(S+"up/mouthmask.npy",mask)
ys,xs=np.where(keep); print("mask bbox",xs.min(),xs.max(),ys.min(),ys.max(), keep.sum())
vis=base.copy(); vis[...,1]=vis[...,1]*(1-0.5*mask)+255*0.5*mask
Image.fromarray(np.clip(vis,0,255).astype(np.uint8)).crop((520,900,1300,1560)).save(S+"maskvis.png")
for n in ["m1","m2"]:
    c=base*(1-mask[...,None])+out[n]*mask[...,None]
    np.save(S+f"up/{n}-comp.npy",c)
    Image.fromarray(np.clip(c,0,255).astype(np.uint8)).crop((520,900,1300,1560)).save(S+f"comp-{n}.png")
Image.fromarray(np.clip(base,0,255).astype(np.uint8)).crop((520,900,1300,1560)).save(S+"comp-open.png")
row=Image.new("RGB",(3*780,660))
for i,n in enumerate(["comp-m1","comp-m2","comp-open"]):
    row.paste(Image.open(S+n+".png"),(i*780,0))
row.save(S+"mouthrow.png")
