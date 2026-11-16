import sys, numpy as np
from PIL import Image
from scipy import ndimage as nd
def hb(im, thr=45, ymax=0.5):
    a=np.asarray(im.convert('L')).astype(float)
    H,Wd=a.shape
    m=(a<thr); m[int(H*ymax):]=False
    lab,n=nd.label(m); sizes=nd.sum(m,lab,range(1,n+1)); k=np.argmax(sizes)+1
    ys,xs=np.nonzero(lab==k)
    return dict(top=ys.min()/H*100, bottom=ys.max()/H*100, left=xs.min()/Wd*100, right=xs.max()/Wd*100, cx=xs.mean()/Wd*100, cy=ys.mean()/H*100, area=len(xs)/(H*Wd)*100)
