"""S3 fix2a: paste candidate head (him-cN, model edit of the him-in crop) back onto s3h-give.
Crop box in the frame: (1180,100,1620,540). Candidate registered to the crop by phase correlation (body/background).
Mask = his head + neck + collar only (feathered), entirely inside x>=1180: her side untouched."""
import numpy as np, sys
from PIL import Image, ImageDraw
from scipy.ndimage import gaussian_filter, shift as nshift
N=int(sys.argv[1]); DX,DY=float(sys.argv[2]),float(sys.argv[3])
SRC='../../rejected/s3h-give-v5.png'  # the approved v5 file (identical to new/w/s3h-give.png before this fix)
fr=np.asarray(Image.open(SRC).convert('RGB'),float)
c=np.asarray(Image.open(f'him-c{N}.png').convert('RGB').resize((440,440),Image.LANCZOS),float)
c=np.stack([nshift(c[...,k],(-DY,-DX),order=1,mode='nearest') for k in range(3)],-1)
m=Image.new('L',(440,440),0); d=ImageDraw.Draw(m)
d.ellipse((118,18,312,222),fill=255)          # head + hair
d.polygon([(165,180),(265,180),(285,238),(150,238)],fill=255)  # neck + collar
m=gaussian_filter(np.asarray(m,float)/255,5)[...,None]
out=fr.copy(); reg=out[100:540,1180:1620]
out[100:540,1180:1620]=reg*(1-m)+c*m
Image.fromarray(np.clip(out+.5,0,255).astype(np.uint8)).save(f'give-c{N}.png')
Image.fromarray(np.clip(out[60:580,1140:1660]+.5,0,255).astype(np.uint8)).resize((1040,1040),Image.LANCZOS).save(f'give-c{N}-zoom.png')
