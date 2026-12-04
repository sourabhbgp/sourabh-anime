"""paste_eyes.py plate.png src.png out.png cx,cy,a,b cx,cy,a,b [feather]: paste src inside two feathered ellipses (eyes only)."""
import sys, numpy as np
from PIL import Image, ImageDraw, ImageFilter
plate=np.asarray(Image.open(sys.argv[1]).convert('RGB')).astype(np.float32)
src=np.asarray(Image.open(sys.argv[2]).convert('RGB').resize((plate.shape[1],plate.shape[0]),Image.LANCZOS)).astype(np.float32)
fe=int(sys.argv[6]) if len(sys.argv)>6 else 4
H,W=plate.shape[:2]; m=Image.new('L',(W,H),0); d=ImageDraw.Draw(m); boxes=[]
for e in sys.argv[4:6]:
  cx,cy,a,b=map(int,e.split(',')); d.ellipse((cx-a,cy-b,cx+a,cy+b),fill=255); boxes.append((cx-a-30,cy-b-30,cx+a+30,cy+b+30))
ring=np.zeros((H,W),bool)
for x0,y0,x1,y1 in boxes: ring[y0:y1,x0:x1]=True
best=None
for dy in range(-6,7):
  for dx in range(-6,7):
    sh=np.roll(np.roll(src,dy,0),dx,1); e=np.abs(sh[ring]-plate[ring]).mean()
    if best is None or e<best[0]: best=(e,dx,dy)
e,dx,dy=best; sh=np.roll(np.roll(src,dy,0),dx,1)
m=np.asarray(m.filter(ImageFilter.GaussianBlur(fe)),np.float32)[...,None]/255
Image.fromarray(np.clip(plate*(1-m)+sh*m,0,255).astype(np.uint8)).save(sys.argv[3]); print(f"shift {dx},{dy} err {e:.2f}")
