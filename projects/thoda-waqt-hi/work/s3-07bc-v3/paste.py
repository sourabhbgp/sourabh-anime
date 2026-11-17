import sys
from PIL import Image, ImageDraw, ImageFilter
import numpy as np
def paste(base, src, box, feather, out, ellipse=True):
    B=Image.open(base).convert('RGB'); S=Image.open(src).convert('RGB')
    m=Image.new('L',B.size,0); d=ImageDraw.Draw(m)
    (d.ellipse if ellipse else d.rectangle)(box,fill=255)
    m=m.filter(ImageFilter.GaussianBlur(feather))
    R=Image.composite(S,B,m); R.save(out)
    a=np.asarray(B).astype(int); r=np.asarray(R).astype(int); mm=np.asarray(m)
    diff=np.abs(a-r).sum(2)
    print(out,'diff outside mask:',int(diff[mm==0].sum()),'changed px:',int((diff>0).sum()))
if __name__=='__main__':
    base,src,x0,y0,x1,y1,f,out=sys.argv[1:9]
    paste(base,src,(int(x0),int(y0),int(x1),int(y1)),float(f),out, ellipse=(len(sys.argv)<10))
