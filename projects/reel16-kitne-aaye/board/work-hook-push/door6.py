# picture 6: the open door leaf behind him, painted only on the blue wall left of the frame
import numpy as np
from PIL import Image, ImageDraw, ImageFilter
from scipy import ndimage as nd
a=np.asarray(Image.open('f6-b.png').convert('RGB')).astype(float); H,W=a.shape[:2]; K=3
R,G,B=a[...,0],a[...,1],a[...,2]
box=np.zeros((H,W),bool); box[300:872,600:757]=True
wall=np.array([44,41,101.])
al=np.clip((B-24)/(101-24),0,1)*np.clip((B-R-12)/18,0,1)*box      # how much wall shows in a pixel (line edges are half)
lab,n=nd.label((al>.5)); ok=np.zeros_like(box)
for s in range(1,n+1):
    c=lab==s
    if c.sum()>60 and abs(np.median(B[c])-101)<14 and abs(np.median(R[c])-44)<10: ok|=c
al*=nd.binary_dilation(ok,iterations=2)
L=Image.new('RGB',(W*K,H*K),(152,82,37)); d=ImageDraw.Draw(L); k=lambda *p:[(x*K,y*K) for x,y in p]
d.polygon(k((559,300),(708,330),(708,H),(559,H)),fill=(134,71,32))                      # recessed panel
d.line(k((721,300),(721,H)),fill=(62,30,14),width=3*K); d.line(k((708,300),(708,H)),fill=(40,20,10),width=4*K); d.line(k((700,300),(700,H)),fill=(108,55,25),width=5*K)
leaf=np.asarray(L.resize((W,H),Image.LANCZOS)).astype(float)
top=np.array([438+(757-x)*(-227/335) for x in range(W)]); yy=np.arange(H)[:,None]; below=np.clip(yy-top[None,:],0,1); edge=np.clip(2.6-abs(yy-top[None,:]),0,1)
leaf=leaf*(1-edge[...,None])+np.array([14,8,8])*edge[...,None]
w=(al*np.maximum(below,edge))[...,None]; out=a+w*(leaf-wall)
Image.fromarray(out.clip(0,255).round().astype(np.uint8)).save('f6-r5.png'); ch=np.argwhere(w[...,0]>.02); print('changed box y,x',ch.min(0),ch.max(0))
