"""Paste only the face-features region of an edited frame onto the locked plate.
usage: paste_face.py plate.png edit.png out.png x0,y0,x1,y1 [feather]
Finds the best integer shift (+-8 px) of edit vs plate on a ring around the box, pastes the shifted
edit inside a feathered ellipse inscribed in the box. Prints shift, ring error and changed bbox."""
import sys, numpy as np
from PIL import Image, ImageDraw, ImageFilter
plate=np.asarray(Image.open(sys.argv[1]).convert('RGB')).astype(np.float32)
edit=np.asarray(Image.open(sys.argv[2]).convert('RGB').resize((plate.shape[1],plate.shape[0]),Image.LANCZOS)).astype(np.float32)
x0,y0,x1,y1=map(int,sys.argv[4].split(',')); fe=int(sys.argv[5]) if len(sys.argv)>5 else 10
H,W=plate.shape[:2]
ring=np.zeros((H,W),bool); ring[y0-40:y1+40,x0-40:x1+40]=True; ring[y0:y1,x0:x1]=False
best=None
for dy in range(-8,9):
  for dx in range(-8,9):
    sh=np.roll(np.roll(edit,dy,0),dx,1)
    e=np.abs(sh[ring]-plate[ring]).mean()
    if best is None or e<best[0]: best=(e,dx,dy)
e,dx,dy=best; sh=np.roll(np.roll(edit,dy,0),dx,1)
m=Image.new('L',(W,H),0); ImageDraw.Draw(m).ellipse((x0+fe,y0+fe,x1-fe,y1-fe),fill=255)
m=np.asarray(m.filter(ImageFilter.GaussianBlur(fe)),np.float32)[...,None]/255
out=plate*(1-m)+sh*m
Image.fromarray(np.clip(out,0,255).astype(np.uint8)).save(sys.argv[3])
d=np.abs(out-plate).max(2)>8; ys,xs=np.nonzero(d)
print(f"shift dx={dx} dy={dy} ring_err={e:.2f} changed_bbox={(xs.min(),ys.min(),xs.max(),ys.max()) if len(xs) else None}")
