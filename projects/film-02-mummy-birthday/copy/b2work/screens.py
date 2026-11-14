import numpy as np, json
from PIL import Image, ImageDraw
from scipy import ndimage as ndi
B='/Users/sourabh/Desktop/sourabh-anime/projects/film-02-mummy-birthday/copy/'
K=1920/1672
def detect(name, seed):
    im=np.asarray(Image.open(B+f'new/w/{name}.png').convert('RGB')).astype(int)
    r,g,b=im[...,0],im[...,1],im[...,2]
    m=(b>170)&(b-r>45)&(r<190)
    # keep only the component containing seed (art px x,y)
    lab,n=ndi.label(m)
    l=lab[seed[1],seed[0]]; assert l>0,(name,'seed not blue')
    c=lab==l
    c=ndi.binary_closing(c,iterations=3); c=ndi.binary_fill_holes(c)
    ys,xs=np.nonzero(c)
    pts=np.stack([xs,ys],1).astype(float)
    # corners by extremes
    s=pts[:,0]+pts[:,1]; d=pts[:,0]-pts[:,1]
    TL=pts[s.argmin()];BR=pts[s.argmax()];TR=pts[d.argmax()];BL=pts[d.argmin()]
    return c,[TL.tolist(),TR.tolist(),BR.tolist(),BL.tolist()],c.sum()
if __name__=='__main__':
    seeds={'s5r-ots-b':(1200,500),'s5r-angry-b':(1550,330),'s5r-hand':(1400,200),'s5r-door':(1250,540)}
    out={}
    for n,sd in seeds.items():
        c,q,a=detect(n,sd); out[n]=q; print(n,[[round(v) for v in p] for p in q],a)
        im=Image.open(B+f'new/w/{n}.png').convert('RGB'); d=ImageDraw.Draw(im); d.polygon([tuple(p) for p in q],outline=(255,0,0)); 
        for p in q: d.ellipse([p[0]-6,p[1]-6,p[0]+6,p[1]+6],outline=(0,255,0),width=2)
        im.resize((836,470)).save(f'/private/tmp/claude-501/b2/scr-{n}.png')
    json.dump(out,open('/private/tmp/claude-501/b2/quads.json','w'))
