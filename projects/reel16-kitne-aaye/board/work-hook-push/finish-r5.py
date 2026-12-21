import numpy as np, json
from PIL import Image, ImageDraw, ImageFilter
from scipy import ndimage as nd
L=lambda f:np.asarray(Image.open(f).convert('RGB')).astype(float)
f2,c=L('f2-r4.png'),L('n2c-c.png'); g=lambda a:a.sum(-1)/3
bx=(slice(350,860),slice(10,360)); best=min(((np.abs(g(f2)[bx]-np.roll(g(c),(dy,dx),(0,1))[bx]).mean(),dy,dx) for dy in range(-8,9) for dx in range(-8,9))); print('shift',best)
_,dy,dx=best
def wall(a,to=np.array([50,46,113.])):
    s=np.median(a[140:170,20:60].reshape(-1,3),0); dom=np.clip((a[...,2]-86)/14,0,1)*np.clip((a[...,2]-a[...,0]-35)/15,0,1); print('wall',s); return a*(1+dom[...,None]*(to/s-1))
c=wall(c)
# his head, hair, hand in the hair, forearm = picture 2, pixel for pixel
m=Image.new('L',(941,1672),0); ImageDraw.Draw(m).polygon([(0,330),(360,330),(360,570),(262,600),(300,660),(230,730),(130,660),(120,860),(0,860)],fill=255)
w=np.asarray(m.filter(ImageFilter.GaussianBlur(2))).astype(float)[...,None]/255
src=np.roll(f2,(-dy,-dx),(0,1)); o=c*(1-w)+src*w
Image.fromarray(o.clip(0,255).round().astype(np.uint8)).save('f2c-r5.png')
Image.fromarray(wall(L('n4-a.png')).clip(0,255).round().astype(np.uint8)).save('f4-r5.png')
