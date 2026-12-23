"""key.py <id> <raw.png> [scale dx dy]: green -> alpha, no halo; writes work/<id>-him.png (1080x1920) and frames/<id>.png over the plate"""
from PIL import Image,ImageChops,ImageFilter
import numpy as np,json,os,sys
B='projects/reel17-website/board/'; W=B+'work/src/'
def key(raw):
    c=np.asarray(Image.open(raw).convert('RGB')).astype(float)
    bg=np.median(np.concatenate([c[:60,:60].reshape(-1,3),c[:60,-60:].reshape(-1,3)]),0)
    ex=c[...,1]-np.maximum(c[...,0],c[...,2]); full=bg[1]-max(bg[0],bg[2])
    a=np.clip(1-ex/full,0,1); a=np.clip((a-.10)/.84,0,1)
    core=Image.fromarray(((a>.85)*255).astype('uint8')).filter(ImageFilter.MedianFilter(3)).filter(ImageFilter.MaxFilter(9)); a=a*(np.asarray(core)>0)   # drop specks in the green
    f=(c-(1-a[...,None])*bg)/np.maximum(a[...,None],.05); f=np.clip(f,0,255)
    f[...,1]=np.minimum(f[...,1],np.maximum(f[...,0],f[...,2]))      # despill
    return a,f
def measure(a,f,top=700):
    ys,xs=np.where(a[:top]>.5); R,G,Bl=f[...,0],f[...,1],f[...,2]
    g=(R>190)&(G>130)&(G<215)&(Bl<90)&(a>.9); g[:540]=0; g[760:]=0; gy,gx=np.where(g)
    return dict(hair=(int(xs.min()),int(ys.min()),int(xs.max())),gold=(float(np.median(gx)),float(np.median(gy)),len(gx)) if len(gx) else None)
def layer(a,f,s=1,dx=0,dy=0,piv=(659.6,636)):
    """scale about piv then shift, native px, to a 1080x1920 premultiplied-safe RGBA"""
    k=1080/941; p=np.pad(np.dstack([f*a[...,None],a*255]).astype('uint8'),((8,8),(8,8),(0,0)),'edge'); q=1/(s*k)
    cx=piv[0]-(piv[0]+dx)/s; cy=piv[1]-(piv[1]+dy)/s
    ch=[Image.fromarray(p[...,i]).transform((1080,1920),Image.AFFINE,(q,0,cx+8,0,q,cy+8),Image.BICUBIC) for i in range(4)]
    P=np.dstack([np.asarray(x) for x in ch]).astype(float); A=P[...,3:]
    rgb=np.where(A>0,P[...,:3]*255/np.maximum(A,1),0).clip(0,255)
    return Image.fromarray(np.dstack([rgb,A]).astype('uint8'),'RGBA')
def publish(i,im,note):
    json.dump({"by":"refs-drawer","note":note,"source":"Codex image_gen, on the fixed plate"},open(B+f'frames/{i}.json','w'))
    im.save(B+f'frames/.{i}.tmp.png'); os.rename(B+f'frames/.{i}.tmp.png',B+f'frames/{i}.png')
if __name__=='__main__':
    a,f=key(sys.argv[2]); print(measure(a,f))
