# Map the GIF (lab/gif-test/B-raw.gif, frames 7-16, registered in C-refs) hand motion onto S-G1's hand.
# GIF numbers below were measured on lab/gif-test/C-refs/rNN.png (skin mask, fingertip y and back-of-forearm top edge),
# in GIF hand lengths (170 px), relative to each cycle's contact frame (10 and 15). Down frames = our resting pose.
import json, numpy as np
from PIL import Image, ImageFilter
from scipy import ndimage
PL=np.asarray(Image.open('../S-G1.png').convert('RGB')).astype(np.float32)
H,W_=PL.shape[:2]
skin=np.load('work/skin.npy')
WR=np.array([640.,1205.]); TIP=np.array([465.,1448.])          # wrist centre, middle fingertip (x,y)
L=np.linalg.norm(TIP-WR); u=(TIP-WR)/L
GIF={7:(0.535,0.37),8:(0.676,0.418),9:(0.388,0.20),10:(0,0),11:(0,0),
     12:(0.835,0.61),13:(0.79,0.57),14:(0.47,0.435),15:(0,0),16:(0,0)}
GT,GW=0.20,0.10            # gentle: sick woman, a few cm at the fingertips, forearm stays on the blanket
yy,xx=np.mgrid[0:H,0:W_].astype(np.float32)
s=((xx-WR[0])*u[0]+(yy-WR[1])*u[1])/L                         # 0 at wrist, 1 at fingertip, <0 up the forearm
hand=skin&(s>-0.02)
fg=ndimage.binary_dilation(skin,iterations=4)&(s>-0.7)       # hand + forearm with its outline (no motion above s=-0.45)
er=ndimage.binary_dilation(hand,iterations=14)&(s>-0.45)
er|=ndimage.binary_dilation(skin,iterations=6)&(s>-0.45)
valid=~er&~ndimage.binary_dilation(skin,iterations=6)
# fill erased blanket from blanket-only pixels (normalised blur, coarse to fine)
bg=PL.copy(); fill=np.zeros_like(PL); have=np.zeros(er.shape,bool)
for sg in (4,8,16,32,64):
    wgt=ndimage.gaussian_filter(valid.astype(np.float32),sg)
    num=np.stack([ndimage.gaussian_filter(PL[...,c]*valid,sg) for c in range(3)],-1)
    ok=(wgt>0.15)&~have
    fill[ok]=num[ok]/wgt[ok,None]; have|=ok
bg[er]=fill[er]
# add back fine blanket grain so the patch is not plastic
grain=PL-np.stack([ndimage.gaussian_filter(PL[...,c],3) for c in range(3)],-1)
gr=np.roll(grain,(0,-260),(0,1)); bg[er]+=gr[er]*0.8
def warp(img,mask,dw,dt):
    # displacement field: forearm (s<-0.45) 0 -> wrist dw -> fingertip dt (both straight up the screen)
    a=np.clip((s+0.45)/0.45,0,1); b=np.clip(s,0,1.2)
    dy=-(dw*a+(dt-dw)*b)
    cy=yy-dy                                                 # backward map (field is smooth and small)
    out=np.stack([ndimage.map_coordinates(img[...,c],[cy,xx],order=1) for c in range(3)],-1)
    m=ndimage.map_coordinates(mask.astype(np.float32),[cy,xx],order=1)
    return out,m
jobs=[];meta={}
for i,(lt,lw) in GIF.items():
    dt,dw=GT*lt*L,GW*lw*L
    im=bg.copy()
    if dt>0:   # soft shadow where the hand rested, softer and lighter the higher it is
        sh=ndimage.gaussian_filter(ndimage.binary_dilation(hand,iterations=2).astype(np.float32),2+dt*0.25)
        sh=np.roll(sh,(int(dt*0.15),int(-dt*0.1)),(0,1))
        im*=1-sh[...,None]*(0.30-0.002*dt)
    else:
        im=PL.copy()
    if dt>0:
        f,m=warp(PL,fg,dw,dt)
        m=ndimage.gaussian_filter(m,1.0)[...,None]
        im=im*(1-m)+f*m
    Image.fromarray(np.clip(im,0,255).astype(np.uint8)).save(f'refs/r{i:02d}.png')
    meta[i]=dict(tip_lift_px=round(dt,1),wrist_lift_px=round(dw,1))
json.dump(meta,open('refs/lift.json','w'),indent=1); print(meta)
tiles=[Image.open(f'refs/r{i:02d}.png').crop((360,1000,860,1500)).resize((250,250)) for i in GIF]
sh=Image.new('RGB',(250*5,500))
for k,t in enumerate(tiles): sh.paste(t,((k%5)*250,(k//5)*250))
sh.save('work/refs-sheet.png')
