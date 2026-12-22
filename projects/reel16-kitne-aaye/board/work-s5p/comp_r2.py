"""round 2: 5-1b (new plate), 5-0 (hand open just before), 5-1e (eyes to the door), 4-3b (she is half standing)"""
import sys, numpy as np
from PIL import Image, ImageDraw, ImageFilter
from scipy import ndimage as nd
from desk import desk, L
from comp4 import mask, empty, spill, girl, G
save=lambda a,n:Image.fromarray(a.clip(0,255).round().astype(np.uint8)).save(n)
mix=lambda a,b,m:a*(1-m)+b*m
def match(b,a):
    same=np.abs(a-b).sum(-1)<45; blue=a[...,2]>a[...,0]+25; bl=b[...,2]>b[...,0]+25; out=b.copy()
    for t,u in((blue,bl),(~blue,~bl)): out[u]+=np.median((a-b)[same&t],0)
    return out
def rice():
    a=L('p5-1.png'); p=match(L('i-plate.png'),a); h=match(L('i-hand.png'),a)
    e=Image.new('L',(941,1672),0); q=ImageDraw.Draw(e); q.ellipse((608,1114,848,1267),fill=255); q.rectangle((700,1108,830,1140),fill=255); plate=np.asarray(e.filter(ImageFilter.GaussianBlur(1))).astype(float)[...,None]/255
    gr=mask([(783,1121),(801,1125),(799,1138),(782,1134)],1)
    b=mix(mix(a,p,plate),a,gr); yy,xx=np.mgrid[0:1672,0:941].astype(float); sh=3.5*np.clip((1000-yy)/75,0,1)     # the forearm eased onto the sleeve
    h=np.stack([nd.map_coordinates(h[...,c],[yy,xx+sh],order=1,mode='nearest') for c in range(3)],-1)
    hand=mask([(396,936),(430,926),(482,903),(520,1000),(600,1080),(607,1120),(607,1246),(480,1246),(470,1130),(425,1020)],1.2); hand[:,610:]=0
    save(b,'p5-1b.png'); save(mix(b,h,hand),'p5-0.png')
    ey=mask([(292,574),(430,574),(430,630),(292,630)],1); save(mix(b,L('p5-1e.png'),ey),'p5-1e2.png')
def half():
    G['i-half']=[(614,700),(890,700)]+G['n3'][2:]; import shutil, os
    if not os.path.exists('i-half-a.png'): shutil.copy2('i-half.png','i-half-a.png')
    save(spill(desk(girl(empty('2'),'i-half'))),'p4-3b.png')
if __name__=='__main__': {'rice':rice,'half':half}[sys.argv[1]]()
