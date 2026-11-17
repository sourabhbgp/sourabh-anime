import numpy as np
from PIL import Image
def register(plate, edit_path, crop=(340,605), keepout=((560,830,900,1060),), region=(380,700,650,1550)):
    E=Image.open(edit_path).convert('RGB')
    x0,x1,y0,y1=region
    ys,xs=np.mgrid[y0:y1:3,x0:x1:3]
    keep=np.ones_like(xs,bool)
    for (a,b,c,d) in keepout: keep&=~((xs>a)&(xs<b)&(ys>c)&(ys<d))
    best=None
    for sx in np.linspace(0.630,0.648,10):
      for sy in np.linspace(0.630,0.648,10):
        W,H=round(940*sx),round(1672*sy)
        e=np.asarray(E.resize((W,H),Image.BILINEAR)).astype(np.float32)
        for dx in range(-6,7,2):
          for dy in range(-8,9,2):
            ex=xs-crop[0]-dx; ey=ys-crop[1]-dy
            ok=keep&(ex>=0)&(ey>=0)&(ex<W)&(ey<H)
            d=np.abs(plate[ys[ok],xs[ok]]-e[ey[ok],ex[ok]]).mean()
            if best is None or d<best[0]: best=(d,sx,sy,dx,dy)
    d,sx,sy,dx,dy=best
    reg=Image.fromarray(plate.astype(np.uint8)); reg.paste(E.resize((round(940*sx),round(1672*sy)),Image.LANCZOS),(crop[0]+dx,crop[1]+dy))
    return np.asarray(reg).astype(np.float32), best
