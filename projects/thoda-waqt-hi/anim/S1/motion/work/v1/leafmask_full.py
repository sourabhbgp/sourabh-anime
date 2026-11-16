import sys
sys.argv=["x"]; sys.path.insert(0,'.')
import numpy as np
from PIL import Image
import build_motion_v1 as B
for name in sys.argv_names if False else __import__('os').environ['NAMES'].split():
    c=B.cfg(name); p=c["plate"]/255.
    lm=c.get("leaf_mask")
    o=p.copy()
    if lm is not None:
        o=o*(1-0.55*lm[...,None])+np.array([0,1,0])*0.55*lm[...,None]
    im=Image.fromarray((o*255).astype(np.uint8))
    from PIL import ImageDraw
    d=ImageDraw.Draw(im)
    for x in range(0,941,50): d.line([(x,0),(x,1672)],fill=(255,0,255) if x%100==0 else (90,0,90))
    for y in range(0,1672,50): d.line([(0,y),(941,y)],fill=(255,0,255) if y%100==0 else (90,0,90))
    for x in range(0,941,100):
        for y in range(0,1672,100): d.text((x+2,y+2),f"{x},{y}",fill=(255,255,0))
    im.save(f"work/v1/lm_{name}.png")
