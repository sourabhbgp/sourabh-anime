import numpy as np
from PIL import Image
from scipy import ndimage as nd
X0,Y0,X1,Y1 = 380,300,720,640
o = np.asarray(Image.open('/Users/sourabh/Desktop/sourabh-anime/lab/poster-50k/S2.png').convert('RGB')).astype(np.float32)
c = o[Y0:Y1, X0:X1]; r,g,b = c[...,0],c[...,1],c[...,2]; L = c.mean(2)
H,W = L.shape
yy,xx = np.mgrid[0:H,0:W].astype(np.float32); xf, yf = xx+X0, yy+Y0
def build():
    cand = (L < 78) & ((b - r) < 16)
    cand &= (yf < 570)
    lab,n = nd.label(cand)
    seed = lab[380-Y0, 520-X0]
    hair = lab == seed
    hair = nd.binary_fill_holes(hair)
    return hair
if __name__ == '__main__':
    h = build()
    vis = c.copy(); vis[h] = vis[h]*0.3 + np.array([0,255,0])*0.7
    Image.fromarray(vis.astype(np.uint8)).resize((W*2,H*2),Image.NEAREST).save('/Users/sourabh/Desktop/sourabh-anime/lab/poster-50k/wind/mask_dbg.png')
    print(h.sum())
