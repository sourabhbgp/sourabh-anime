from PIL import Image, ImageFilter, ImageDraw
import numpy as np
BG=(221,217,216)
def flat_bg(im,thr=14):
    """plain grey behind a figure -> one exact grey: flood from the border, 1 px soft edge."""
    im=im.convert('RGB'); w,h=im.size
    a=np.asarray(im).astype(int); ref=np.median(np.concatenate([a[:8].reshape(-1,3),a[:,:8].reshape(-1,3),a[:,-8:].reshape(-1,3)]),0)
    near=(np.abs(a-ref).max(2)<thr)
    m=Image.fromarray((near*255).astype('uint8')).convert('L')
    p=Image.new('L',(w+2,h+2),255); p.paste(m,(1,1)); ImageDraw.floodfill(p,(0,0),128)
    bg=np.asarray(p.crop((1,1,w+1,h+1)))==128
    k=np.asarray(Image.fromarray((bg*255).astype('uint8')).filter(ImageFilter.GaussianBlur(0.8))).astype(float)[...,None]/255
    k=np.where(bg[...,None],1,k*0)  # only true background changes, ink edges stay
    return Image.fromarray((a*(1-k)+np.array(BG)*k).round().astype('uint8'))
def save(im,path):
    import os; d,f=os.path.split(path); t=os.path.join(d,'.'+f[:-4]+'.tmp.png'); im.save(t); os.replace(t,path)
