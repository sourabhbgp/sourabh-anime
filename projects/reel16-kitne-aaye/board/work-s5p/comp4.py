"""picture 4: approved S5-1b stills, pixel for pixel, + bare desk + spill (from n2-a, 14 px right) + her on the floor (n2-a) / getting up (n3-a); ball in the hook's green"""
import numpy as np, colorsys
from concurrent.futures import ProcessPoolExecutor
from PIL import Image, ImageDraw, ImageFilter
from scipy import ndimage as nd
from desk import desk, L, W5
def mask(poly,f):
    m=Image.new('L',(941,1672),0); ImageDraw.Draw(m).polygon(poly,fill=255); return np.asarray(m.filter(ImageFilter.GaussianBlur(f))).astype(float)[...,None]/255
def food():                                    # only the food and its dark outlines, keyed against the clean floor
    n,b=L('n2-a.png'),L('t-base.png'); z=(slice(1380,1660),slice(500,935)); d=n[z]-b[z]; d-=np.median(d.reshape(-1,3),0); g=n[z]
    blue=(g[...,2]-g[...,0]>28); m=(~blue)&(np.abs(d).sum(-1)>45); m[:,:7]=0
    m[:100,:22]=0; m[185:,:22]=0; m=nd.binary_closing(m,iterations=2); m=nd.binary_fill_holes(m); l,k=nd.label(m); sz=nd.sum(m,l,range(1,k+1)); m=np.isin(l,[i+1 for i,v in enumerate(sz) if v>=14]); m=nd.binary_dilation(m)
    w=np.zeros((1672,941)); w[z]=nd.gaussian_filter(m.astype(float),.7); return np.roll(n,1,1),np.roll(w,1,1)[...,None]
def spill(a):
    n,w=food(); w[:,:523]=0; sh=np.roll(np.roll(nd.gaussian_filter(w[...,0],3),5,0),3,1)[...,None]*.35; sh[:,:523]=0; return (a*(1-sh))*(1-w)+n*w   # the plate goes behind the desk side (ends at x 521)
G={'n2':[(617,860),(850,860),(850,1120),(900,1160),(905,1226),(560,1238),(575,1180),(612,1090),(617,1000)],
   'n3':[(614,780),(890,780),(890,1230),(563,1230),(575,1180),(612,1090),(617,1000)]}
def girl(a,k):
    m=mask(G[k],3); g=nd.gaussian_filter(L(k+'-a.png'),(.9,.9,0)); return a*(1-m)+g*m   # as soft as her approved stills
def ball(a,cx,cy,ra):                          # olive ball of the old stills > the hook's yellow green; the fingers are redder and stay
    yy,xx=np.mgrid[0:1672,0:941]; r,g=a[...,0],a[...,1]; hue=(r-g)/np.maximum(r,1); w=np.clip((.30-hue)/.05,0,1)*np.clip(ra-np.hypot(xx-cx,yy-cy)+.5,0,1)
    return a*(1+nd.gaussian_filter(w,.5)[...,None]*(np.array([.90,1.10,.93])-1))
def empty(f):                                  # his face of still f, door empty
    a,e=L(W5+f'S5-1b-{f}.png'),L(W5+'S5-1b-6.png'); m=mask([(602,600),(816,600),(816,1238),(545,1238),(575,1170),(612,1090)],2); return a*(1-m)+e*m
JOBS={'4-1':('1','n2'),'4-2':('2','n2'),'4-3':('2','n3'),'4-4':('4',None),'4-4b':('4b',None),'4-5':('5',None),'4-6':('6',None),'4-7':('7',None),'4-9':('9',None)}
BALL={'4-4':(646.5,971,13),'4-4b':(682,969,13.5),'4-5':(726,935,13)}
def one(k):
    f,g=JOBS[k]; a=girl(empty(f),g) if g else L(W5+f'S5-1b-{f}.png'); a=spill(desk(a))
    if k in BALL: a=ball(a,*BALL[k])
    Image.fromarray(a.clip(0,255).round().astype(np.uint8)).save(f'p{k}.png'); return k
if __name__=='__main__':
    with ProcessPoolExecutor(3) as p: print(list(p.map(one,JOBS)))
