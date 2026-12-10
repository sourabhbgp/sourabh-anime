"""Register a Codex crop edit back onto its crop: affine ECC on the parts that must not change. Run with .venv-parler python."""
import cv2, numpy as np, sys
def register(raw, crop, boxes):
    """raw, crop: BGR same square size. boxes = changed regions (x0,y0,x1,y1) left out of the fit."""
    raw=cv2.resize(raw,(crop.shape[1],crop.shape[0]),interpolation=cv2.INTER_AREA)
    g=lambda i: cv2.GaussianBlur(cv2.cvtColor(i,cv2.COLOR_BGR2GRAY),(0,0),2).astype(np.float32)
    m=np.full(crop.shape[:2],255,np.uint8)
    for x0,y0,x1,y1 in boxes: m[y0:y1,x0:x1]=0
    W=np.eye(2,3,dtype=np.float32)
    try: cc,W=cv2.findTransformECC(g(crop),g(raw),W,cv2.MOTION_AFFINE,(3,200,1e-6),m,5)
    except cv2.error as e: cc=-1; print('ECC failed',e)
    out=cv2.warpAffine(raw,W,(crop.shape[1],crop.shape[0]),flags=cv2.INTER_CUBIC|cv2.WARP_INVERSE_MAP,borderMode=cv2.BORDER_REPLICATE)
    return out,cc,W
