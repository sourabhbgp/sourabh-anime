import numpy as np
from PIL import Image, ImageDraw
from scipy import ndimage as nd
a=np.asarray(Image.open('../../../board/frames/S3-09.png').convert('RGB')).astype(np.float32)
b=np.load('_raw_aligned.npy')
H,W=a.shape[:2]
poly=[(0,1040),(200,1012),(300,972),(420,953),(500,944),(560,925),(650,912),(700,900),(722,862),(941,862),
      (941,1470),(760,1480),(735,1440),(700,1430),(560,1420),(425,1420),(415,1375),(330,1372),(250,1330),(140,1300),(0,1300)]
m=Image.new('L',(W,H),0); ImageDraw.Draw(m).polygon(poly,fill=255)
m=np.asarray(m).astype(np.float32)/255
f=nd.gaussian_filter(m,3)
np.save('_bedfeather.npy',f)
out=a*(1-f[...,None])+b*f[...,None]
Image.fromarray(out.clip(0,255).astype(np.uint8)).save('_bedtest.png')
# seam check: diff along the feather band
band=(f>0.05)&(f<0.95)
d=np.abs(a-b).max(2)
print('seam band mean diff',d[band].mean(),'p95',np.percentile(d[band],95))
