import sys, numpy as np
from PIL import Image, ImageDraw, ImageFilter
W='s1-recut/work/quietcry/'
JOBS={
 'S1-08c4q':('board/frames/S1-08c.png',[(262,628),(300,668),(345,688),(400,694),(462,700),(478,742),(440,790),(380,812),(320,800),(282,760),(255,700)]),
 'S1-08b4q':('board/frames/S1-08b.png',[(300,610),(330,640),(380,648),(440,650),(462,670),(445,705),(395,725),(345,722),(315,700),(298,660)]),
}
FEATHER=int(sys.argv[1]) if len(sys.argv)>1 else 8
for fid,(base,poly) in JOBS.items():
    b=Image.open(base).convert('RGB'); r=Image.open(W+fid+'-raw.png').convert('RGB').resize(b.size,Image.LANCZOS)
    m=Image.new('L',b.size,0); ImageDraw.Draw(m).polygon(poly,fill=255); m=m.filter(ImageFilter.GaussianBlur(FEATHER))
    out=Image.composite(r,b,m); out.save(W+fid+'-comp.png')
    box=(200,500,560,860)
    vis=out.copy(); ImageDraw.Draw(vis).polygon(poly,outline=(255,0,0))
    s=Image.new('RGB',(1440*3//2,720)); 
    s=Image.new('RGB',(2160,720)); s.paste(b.crop(box).resize((720,720),Image.LANCZOS),(0,0)); s.paste(out.crop(box).resize((720,720),Image.LANCZOS),(720,0)); s.paste(vis.crop(box).resize((720,720),Image.LANCZOS),(1440,0)); s.save(W+fid+'-comp-cmp.png')
    d=np.abs(np.asarray(out).astype(int)-np.asarray(b).astype(int)).sum(2); ys,xs=np.nonzero(d>3)
    print(fid,'changed bbox',xs.min(),ys.min(),xs.max(),ys.max(),'px',len(xs))
