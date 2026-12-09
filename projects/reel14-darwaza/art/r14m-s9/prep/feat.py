import numpy as np, cv2, sys, json
from PIL import Image, ImageDraw
import scipy.ndimage as nd
S="/private/tmp/claude-501/s/226154553389/scratchpad/s9/"
A="/Users/sourabh/Desktop/sourabh-anime/projects/reel14-darwaza/art/r14m-s9/"
def load(p): return np.asarray(Image.open(p).convert("RGB"),np.float32)
def ecc(ref, img, box, excl=None):
    H,W=ref.shape[:2]
    x0,y0,x1,y1=box
    g0=cv2.cvtColor(np.clip(ref,0,255).astype(np.uint8),cv2.COLOR_RGB2GRAY).astype(np.float32)/255
    g1=cv2.cvtColor(np.clip(img,0,255).astype(np.uint8),cv2.COLOR_RGB2GRAY).astype(np.float32)/255
    m=np.zeros_like(g0,np.uint8); m[y0:y1,x0:x1]=1
    if excl:
        ex0,ey0,ex1,ey1=excl; m[ey0:ey1,ex0:ex1]=0
    warp=np.eye(2,3,dtype=np.float32)
    crit=(cv2.TERM_CRITERIA_EPS|cv2.TERM_CRITERIA_COUNT,300,1e-7)
    cc,warp=cv2.findTransformECC(g0,g1,warp,cv2.MOTION_AFFINE,crit,m,5)
    return cv2.warpAffine(img,warp,(W,H),flags=cv2.INTER_LINEAR+cv2.WARP_INVERSE_MAP,borderMode=cv2.BORDER_REPLICATE),warp,cc
SETS={
 "her": dict(plate=S+"plates/her-base.png", org=(520,520), size=760, fbox=(600,890,1070,1075), regbox=(520,520,1280,1280), excl=(600,890,1070,1075),
             names=["her-eyes-half","her-eyes-closed","her-eyes-left","her-eyes-half-left"], thr=16),
 "b04c": dict(plate=S+"plates/s9-4-k450.png", org=(250,520), size=800, fbox=(280,600,960,1010), regbox=(250,520,1050,1320), excl=(280,600,960,1010),
             names=["b04c-eyes-mid","b04c-eyes-wide","b04c-eyes-half","b04c-eyes-closed"], thr=16),
 "s01": dict(plate=S+"plates/s9-1-k50.png", org=(580,420), size=600, fbox=(690,640,1045,800), regbox=(580,420,1180,1020), excl=(690,640,1045,800),
             names=["s01-eyes-half","s01-eyes-closed"], thr=16),
}
which=sys.argv[1:] or list(SETS)
for key in which:
    c=SETS[key]; base=load(c["plate"]); H,W=base.shape[:2]
    ox,oy=c["org"]; n=c["size"]
    res={}
    union=np.zeros((H,W),bool)
    for nm in c["names"]:
        im=Image.open(A+"raw/"+nm+".png").convert("RGB").resize((n,n),Image.LANCZOS)
        big=base.copy(); big[oy:oy+n,ox:ox+n]=np.asarray(im,np.float32)
        r,w,cc=ecc(base,big,c["regbox"],c["excl"])
        print(key,nm,"cc %.4f"%cc,np.round(w,3).tolist())
        res[nm]=r
        d=cv2.GaussianBlur(np.abs(r-base).mean(2),(0,0),2)
        x0,y0,x1,y1=c["fbox"]; B=np.zeros((H,W),bool); B[y0:y1,x0:x1]=True
        m=(d>c["thr"])&B
        lab,k=nd.label(m); sz=nd.sum(m,lab,range(1,k+1))
        m=np.isin(lab,1+np.where(sz>150)[0])
        union|=m
    lumb=base.mean(2)
    hair=np.zeros((H,W),bool)
    for nm,r in res.items():
        pass
    union=nd.binary_closing(union,iterations=6); union=nd.binary_fill_holes(union)
    if key=="b04c":
        # the front hair strands: black in the base AND in every drawing, outside the brows: keep the base
        dark=(lumb<70)
        for r in res.values(): dark&=(r.mean(2)<70)
        brow=np.zeros((H,W),bool)
        for r in res.values():
            dd=cv2.GaussianBlur(np.abs(r-base).mean(2),(0,0),2)>40
            brow|=dd
        brow=nd.binary_dilation(brow,iterations=3)
        union&=~(dark&~brow)
    union=nd.binary_dilation(union,iterations=8)
    x0,y0,x1,y1=c["fbox"]; B=np.zeros((H,W),bool); B[y0:y1,x0:x1]=True
    union&=B
    mask=cv2.GaussianBlur(union.astype(np.float32),(0,0),4)
    np.save(S+f"feat-{key}-mask.npy",mask)
    for nm,r in res.items():
        np.save(S+f"feat-{nm}.npy",(base*(1-mask[...,None])+r*mask[...,None]).astype(np.float32))
    vis=base.copy(); vis[...,1]=vis[...,1]*(1-0.5*mask)+255*0.5*mask
    pad=60
    tiles=[vis]+[np.load(S+f"feat-{nm}.npy") for nm in c["names"]]
    crop=lambda a: Image.fromarray(np.clip(a,0,255).astype(np.uint8)).crop((x0-pad,y0-pad,x1+pad,y1+pad))
    t=[crop(a) for a in tiles]; w,h=t[0].size
    row=Image.new("RGB",(w,h*len(t)))
    for i,tt in enumerate(t): row.paste(tt,(0,i*h))
    row.save(S+f"featrow-{key}.png")
