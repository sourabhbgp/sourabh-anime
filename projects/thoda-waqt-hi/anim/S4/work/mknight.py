import numpy as np
from PIL import Image, ImageDraw
from scipy import ndimage as nd
a=np.asarray(Image.open('../../../board/frames/S3-09.png').convert('RGB')).astype(np.float32)
g=np.load('_glass_full.npy'); b=np.load('_raw_aligned.npy')
H,W=a.shape[:2]
cur=[(355,300),(353,340),(348,380),(343,420),(338,460),(331,500),(323,540),(315,580),(305,620),(292,660),(276,700),(268,740),(271,780),(279,820),(285,860),(290,900),(295,935)]
win=cur+[(645,928),(648,392),(560,345),(365,295)]
m=Image.new('L',(W,H),0); ImageDraw.Draw(m).polygon(win,fill=255)
mg=np.asarray(m).astype(np.float32)/255
fg=nd.gaussian_filter(mg,1.5)
fb=np.load('_bedfeather.npy')
out=a*(1-fg[...,None])+g*fg[...,None]
out=out*(1-fb[...,None])+b*fb[...,None]
out=out.clip(0,255).round().astype(np.uint8)
Image.fromarray(out).save('night-base.png')
np.save('_winfeather.npy',fg)
band=(fg>0.05)&(fg<0.95); d=np.abs(a-g).max(2)
print('window seam mean',d[band].mean(),'p95',np.percentile(d[band],95))
# outside both masks identical?
outside=(fg==0)&(fb==0)
print('max diff outside masks',np.abs(out.astype(float)-a)[outside].max(), 'outside px', outside.sum())
