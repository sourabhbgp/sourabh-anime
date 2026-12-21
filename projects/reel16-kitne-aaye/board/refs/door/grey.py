"""grey.py <in.png> <out.png> <k>: the blood leaves his skin. Only skin pixels: saturation down by k (0.33 at the end of step 4, 0.5 from step 5), a little cooler, never lighter."""
import sys,numpy as np
from PIL import Image,ImageFilter
def grey(im,k):
    a=np.asarray(im.convert('RGB')).astype(np.float32); R,G,B=a[...,0],a[...,1],a[...,2]
    m=np.clip((R-B-35)/40,0,1)*np.clip((R-140)/40,0,1)*np.clip((G-85)/25,0,1)
    m[:0]=0; m=np.asarray(Image.fromarray((m*255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(.8))).astype(np.float32)/255
    L=(a@np.array([.299,.587,.114],np.float32))[...,None]
    g=L+(a-L)*(1-k); g=g*(1-.10*k)+np.array([-3,0,5],np.float32)*k*1.5
    g=np.minimum(g,np.maximum(L+(a-L),L)+0) if 0 else g
    return Image.fromarray(np.clip(a+(g-a)*m[...,None],0,255).astype(np.uint8))
if __name__=='__main__': grey(Image.open(sys.argv[1]),float(sys.argv[3])).save(sys.argv[2])
