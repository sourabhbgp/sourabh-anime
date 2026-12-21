# clean face (f5-f) + the wet eyes (f5-i) mixed in lightly, only inside the eyes
import numpy as np, sys
from PIL import Image, ImageDraw, ImageFilter
a=np.asarray(Image.open('f5-f.png').convert('RGB')).astype(float); b=np.asarray(Image.open('f5-i.png').convert('RGB')).astype(float)
# registration of the eye zone
y0,y1,x0,x1=640,880,200,680; A=a[y0:y1,x0:x1].mean(2); best=None
for dy in range(-6,7):
    for dx in range(-6,7):
        e=np.abs(A-b[y0+dy:y1+dy,x0+dx:x1+dx].mean(2)); e=np.median(np.sort(e.ravel())[-20000:])
        if best is None or e<best[0]: best=(e,dy,dx)
print(best); b=np.roll(b,(-best[1],-best[2]),(0,1))
alpha=float(sys.argv[1])
m=Image.new('L',(a.shape[1],a.shape[0]),0); d=ImageDraw.Draw(m)
d.ellipse((205,640,360,815),fill=255); d.ellipse((465,690,660,862),fill=255)
m=np.asarray(m.filter(ImageFilter.GaussianBlur(5)))/255.
lum=a.mean(2); keep=np.clip((lum-60)/60,0,1)          # the lash lines stay from the clean drawing
skin=(a[...,0]-a[...,2]>70)&(lum>150); s=np.asarray(Image.fromarray((skin*255).astype('uint8')).filter(ImageFilter.GaussianBlur(2)))/255.
hi=np.clip((b.min(2)-238)/12,0,1)                      # the small bright highlights come in stronger
w=(alpha+(.92-alpha)*hi)*m*(1-s); lashes=(lum<45); 
iris=1
w=np.where(lashes & (b.mean(2)>150), w*.35, w)
o=a*(1-w[...,None])+b*w[...,None]
Image.fromarray(o.clip(0,255).astype('uint8')).save(sys.argv[2])
