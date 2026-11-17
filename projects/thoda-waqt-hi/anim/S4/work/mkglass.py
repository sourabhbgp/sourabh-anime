import sys; sys.path.insert(0,'.')
from reg import phase, gray
import numpy as np
from PIL import Image
from scipy import ndimage as nd
a=np.asarray(Image.open('../../../board/frames/S3-09.png').convert('RGB')).astype(np.float32)
X0,Y0,X1,Y1=265,320,665,920
g=np.asarray(Image.open('glass-dry-raw.png').convert('RGB').resize((X1-X0,Y1-Y0),Image.LANCZOS)).astype(np.float32)
ac=a[Y0:Y1,X0:X1]
# register on the frame/grille structure: use edges (gradient magnitude) to ignore rain
def edges(x):
    gx=nd.sobel(nd.gaussian_filter(gray(x),1.5),1); gy=nd.sobel(nd.gaussian_filter(gray(x),1.5),0); return np.hypot(gx,gy)
dx,dy=phase(edges(ac),edges(g)); print('glass shift',dx,dy)
g=nd.shift(g,(-dy,-dx,0),order=1,mode='nearest')
print('after',phase(edges(ac),edges(g)))
full=a.copy(); full[Y0:Y1,X0:X1]=g
np.save('_glass_full.npy',full)
