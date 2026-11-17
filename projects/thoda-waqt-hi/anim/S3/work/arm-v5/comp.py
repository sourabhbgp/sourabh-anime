import numpy as np, sys
from PIL import Image, ImageDraw, ImageFilter
from scipy import ndimage as ndi
B='../../../../board/frames/'
def load(p): return np.asarray(Image.open(p).convert('RGB')).astype(np.float32)
def make_mask(plate, reg, allow_poly, thr=22, extra_polys=(), blur=5, grow=6):
    h,w=plate.shape[:2]
    d=np.abs(plate-reg).max(2)
    al=Image.new('L',(w,h),0); ImageDraw.Draw(al).polygon(allow_poly,fill=255); al=np.asarray(al)>0
    m=(d>thr)&al
    m=ndi.binary_opening(m,iterations=1)
    m=ndi.binary_closing(m,iterations=8)
    m=ndi.binary_fill_holes(m)
    lab,n=ndi.label(m); sizes=ndi.sum(m,lab,range(1,n+1))
    m=np.isin(lab,1+np.where(sizes>800)[0])
    ex=Image.new('L',(w,h),0); dr=ImageDraw.Draw(ex)
    for p in extra_polys: dr.polygon(p,fill=255)
    m=m|(np.asarray(ex)>0)
    m=ndi.binary_fill_holes(ndi.binary_closing(m,iterations=10))|m
    m=ndi.binary_dilation(m,iterations=grow)&al
    pad=blur*4
    mp=np.pad((m*255).astype(np.uint8),pad,mode='edge')
    alp=np.pad(al,pad,mode='edge')
    M=np.asarray(Image.fromarray(mp).filter(ImageFilter.GaussianBlur(blur))).astype(np.float32)/255
    M=M[pad:-pad,pad:-pad]
    # inside allow, keep the blur only on edges that face kept plate pixels; at the frame border keep full strength
    M=M*al  # nothing outside allow
    return M
def comp(plate,reg,M):
    out=plate*(1-M[...,None])+reg*M[...,None]
    out=np.clip(np.round(out),0,255).astype(np.uint8)
    o=out.astype(np.float32)
    outside=M==0
    assert np.abs(o-plate)[outside].max()==0, 'diff outside mask'
    return out

BODY=[(775,930),(745,1030),(697,1280),(675,1430),(625,1480),(610,1672),(940,1672),(940,930)]
