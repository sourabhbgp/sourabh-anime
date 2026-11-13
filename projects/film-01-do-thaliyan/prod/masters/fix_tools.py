# Helpers for master fix rounds: register an edit to its master, paste back only the changed region.
import numpy as np
from PIL import Image, ImageFilter, ImageChops
def load(p): return Image.open(p).convert("RGB")
def _edges(im):
    g=np.asarray(im.convert("L").filter(ImageFilter.GaussianBlur(1)),float)
    e=np.hypot(np.gradient(g,axis=0),np.gradient(g,axis=1)); return e/(e.mean()+1e-6)
def shift_of(a,b,box=None,rng=6,edges=False):
    """integer (dx,dy) that best maps b onto a, measured OUTSIDE box (the changed region).
    edges=True compares outlines, for a night master against its morning edit."""
    if edges: A=_edges(a); B=_edges(b)
    else: A=np.asarray(a.convert("L"),float); B=np.asarray(b.convert("L"),float)
    m=np.ones(A.shape,bool)
    if box:
        for (x0,y0,x1,y1) in box: m[y0:y1,x0:x1]=False
    m[:rng+1]=m[-rng-1:]=False; m[:,:rng+1]=False; m[:,-rng-1:]=False
    best=None
    for dy in range(-rng,rng+1):
        for dx in range(-rng,rng+1):
            S=np.roll(np.roll(B,dy,0),dx,1); e=np.abs(A-S)[m].mean()
            if best is None or e<best[0]: best=(e,dx,dy)
    return best
def register(master,edit,boxes=None,edges=False):
    e=edit if edit.size==master.size else edit.resize(master.size,Image.LANCZOS)
    err,dx,dy=shift_of(master,e,boxes,edges=edges)
    if dx or dy: e=nudge(e,dx,dy)
    return e,(dx,dy,round(float(err),3))
def paste(master,edit,boxes,feather=10):
    """paste edit over master only inside boxes [(x0,y0,x1,y1)], feathered."""
    mask=Image.new("L",master.size,0)
    for b in boxes: mask.paste(255,b)
    mask=mask.filter(ImageFilter.GaussianBlur(feather))
    return Image.composite(edit,master,mask)
def outside_diff(a,b,boxes):
    A=np.asarray(a,float); B=np.asarray(b,float); d=np.abs(A-B).mean(2)
    for (x0,y0,x1,y1) in boxes: d[y0:y1,x0:x1]=0
    return round(float(d.mean()),2), round(float((d>40).mean()*100),2)
def nudge(im,dx,dy):
    """move by whole pixels, repeating the edge row/column instead of wrapping."""
    a=np.asarray(im); a=np.roll(np.roll(a,dy,0),dx,1).copy()
    if dx>0: a[:,:dx]=a[:,dx:dx+1]
    if dx<0: a[:,dx:]=a[:,dx-1:dx]
    if dy>0: a[:dy]=a[dy:dy+1]
    if dy<0: a[dy:]=a[dy-1:dy]
    return Image.fromarray(a)
def match_night(night,morning):
    """resize a morning edit to its night master's size and nudge it onto the night outlines."""
    m=morning if morning.size==night.size else morning.resize(night.size,Image.LANCZOS)
    err,dx,dy=shift_of(night,m,edges=True)
    return nudge(m,dx,dy),(dx,dy)
