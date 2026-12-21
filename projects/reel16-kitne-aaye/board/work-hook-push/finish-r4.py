import numpy as np
from PIL import Image
def wall(a,frm,to=(50,46,113)):   # wall blue of picture 1, only on blue wall and floor
    dom=np.clip((a[...,2]-86)/14,0,1)*np.clip((a[...,2]-a[...,0]-35)/15,0,1)
    return a*(1+dom[...,None]*(np.array(to)/np.array(frm)-1))
a=np.asarray(Image.open('m2-b.png').convert('RGB')).astype(float); b=wall(a,(48,41,119))
r=(slice(592,602),slice(206,224)); p=a[r]; sat=np.clip((p[...,0]-p[...,2]-40)/50,0,1)[...,None]     # his brown eye
lum=p.max(-1,keepdims=True)/255; b[r]=p*(1-sat)+(lum*np.array([150,84,50]))*sat
Image.fromarray(b.clip(0,255).round().astype(np.uint8)).save('f2-r4.png')
a=np.asarray(Image.open('f4-r4.png').convert('RGB')).astype(float); Image.fromarray(wall(a,(49,43,109)).clip(0,255).round().astype(np.uint8)).save('f4-r4w.png')
