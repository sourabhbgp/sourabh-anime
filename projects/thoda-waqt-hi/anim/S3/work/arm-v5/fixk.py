from comp import *
from regf import register
pc_=load(B+'S3-07c.png')[:1672]
k=load('k1-reg.png')
# c1 placed with the same transform as k1 (both registered 0.638/0.644/0/0 on the c/b plates)
E=Image.open('edit-c1.png').convert('RGB').resize((round(940*0.638),round(1672*0.644)),Image.LANCZOS)
c1=Image.fromarray(pc_.astype('uint8')); c1.paste(E,(340,605)); c1=np.asarray(c1).astype(np.float32)
h,w=k.shape[:2]
band=Image.new('L',(w,h),0); ImageDraw.Draw(band).polygon([(652,900),(850,895),(850,1000),(800,990),(760,958),(720,946),(690,943),(660,958),(652,958)],fill=255)
band=np.asarray(band.filter(ImageFilter.GaussianBlur(3))).astype(np.float32)/255
k=k*(1-band[...,None])+c1*band[...,None]
Image.fromarray(np.clip(k,0,255).astype('uint8')).save('k1-reg.png')
