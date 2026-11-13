"""2x assets for the composite: Amma drawings (RGBA, fixed matte), eye and hem patches, steam frames, moth sprites."""
import numpy as np, os, subprocess, json
from PIL import Image
from scipy import ndimage as ndi
K=2; W,H=Image.open('work/N.png').size
OUT='/Users/sourabh/Desktop/sourabh-anime/projects/film-01-do-thaliyan/video/s1-prod/s1-06/assets'
BIN=os.path.expanduser('~/tools/realesrgan/realesrgan-ncnn-vulkan'); MOD=os.path.expanduser('~/tools/realesrgan/models')
names=['a','i1','i2','i3','i4h1','bh1','bh2','s','s_look','s_half','s_shut']
os.makedirs('work/up',exist_ok=True)
for n in names:
    if True:
        subprocess.run([BIN,'-i','work/f1x/%s.png'%n,'-o','work/up/%s.png'%n,'-m',MOD,'-n','realesr-animevideov3','-s','2'],check=True,capture_output=True)
def up(m): return np.asarray(Image.fromarray((np.clip(m,0,1)*255).astype(np.uint8)).resize((W*K,H*K),Image.BICUBIC))
EYE=up(np.load('work/EYE.npy'))
def save(n,mask,box,dst):
    x0,y0,x1,y1=[v*K for v in box]; im=np.asarray(Image.open('work/up/%s.png'%n).convert('RGB'))
    Image.fromarray(np.dstack([im[y0:y1,x0:x1],mask[y0:y1,x0:x1]]),'RGBA').save(OUT+'/'+dst)
MT=np.load('work/MATTES.npz'); AB=(860,160,1352,800); EB=(1000,284,1084,322); HB=(1200,640,1352,782)
for n in names[:8]: save(n,up(MT[n]),AB,'amma-%s.png'%n)
for n in ('look','half','shut'): save('s_'+n,np.minimum(EYE,up(MT['s'])),EB,'eye-%s.png'%n)
# steam and moth sprites: unchanged from the first pass (already in assets/)
json.dump({'AB':[v*K for v in AB],'EB':[v*K for v in EB],'HB':[v*K for v in HB]},open('work/boxes.json','w'))
print(sorted(os.listdir(OUT)))
