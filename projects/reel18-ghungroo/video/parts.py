"""Extra still parts for the hook, built from the approved drawings only (no new art, no warps)."""
import cv2,numpy as np
from pathlib import Path
R=Path(__file__).resolve().parent.parent;F=R/'board/frames';L=R/'board/layers/H1-D'
def rd(n,d=F,f=cv2.IMREAD_UNCHANGED):
    i=cv2.imread(str(d/f'{n}.png'),f);assert i is not None,n;return i
def over(b,l,dx=0,dy=0,mask=None):
    if dx or dy: l=cv2.warpAffine(l.astype(np.float32),np.float32([[1,0,dx],[0,1,dy]]),(l.shape[1],l.shape[0]))
    a=l[...,3:].astype(np.float32)/255
    if mask is not None:a=a*mask[...,None]
    return np.clip(b*(1-a)+l[...,:3]*a+.5,0,255).astype(np.uint8)
def hem_fall():
    "her hands stay at the halfway height, the cloth falls from them over the bells"
    h=rd('hem-half',L)[...,:3];o=h.astype(np.float32);HH,WW=h.shape[:2];SS=4
    b,g,r=[h[...,k].astype(int) for k in range(3)]
    yy,xx=np.mgrid[:HH,:WW]
    skin=((b>.5*g)&(r>170)&(r-b>60)&(yy<1281)&(yy>1130)).astype(np.uint8)
    n,lab,st,_=cv2.connectedComponentsWithStats(skin,connectivity=4)   # the two hands, not the bells' shine
    big=1+np.argsort(-st[1:,4])[:6];skin=np.isin(lab,[k for k in big if st[k,4]>1500]).astype(np.uint8)
    hand=cv2.dilate(cv2.morphologyEx(skin,cv2.MORPH_CLOSE,np.ones((5,5),np.uint8)),np.ones((7,7),np.uint8))
    yel=((b<.5*g)&(g>28)&(yy>1222)&(yy<1292)&(((xx>106)&(xx<160))|((xx>346)&(xx<405))))
    base=np.array([124,150,114],np.float32)
    s=h[1225:1240,165:345].reshape(-1,3);base=np.median(s[s[:,1]>125],0).astype(np.float32)
    o[yel]=base*np.clip(g[yel]/186.,0,1.05)[:,None]
    # folds go on down from the row just above the old border, opening slightly
    cx=253.;y0=1240;xs=np.arange(WW,dtype=np.float32)
    row=np.median(h[y0-3:y0+1].astype(np.float32),0);row[:152]=base;row[354:]=base
    fill=o.copy()
    for y in range(y0,1372):
        sx=cx+(xs-cx)/(1+.16*(y-y0)/125)
        for k in range(3): fill[y,:,k]=np.interp(sx,xs,row[:,k])
    def curve(ye,yc,x0,x1,n=60):
        x=np.linspace(x0,x1,n);return np.stack([x,yc-(yc-ye)*((x-(x0+x1)/2)/((x1-x0)/2))**2],1)
    X0,X1=111,402
    top,bot=curve(1316,1333,117.5,395.5),curve(1345,1366,X0,X1)
    body=np.concatenate([[[126,1262],[152,1240],[354,1240],[384,1262]],bot[::-1]])
    def pm(p,line=0,closed=True):
        m=np.zeros((HH*SS//4+1,WW*SS),np.uint8);oy=1200
        q=[np.round((np.asarray(p)-[0,oy])*SS).astype(np.int32)]
        cv2.polylines(m,q,closed,255,int(line*SS),cv2.LINE_AA) if line else cv2.fillPoly(m,q,255)
        m=cv2.resize(m,(WW,m.shape[0]//SS),interpolation=cv2.INTER_AREA);z=np.zeros((HH,WW),np.float32)
        n=min(m.shape[0],HH-oy);z[oy:oy+n]=m[:n]/255.;return z
    ink=np.array([22,26,24],np.float32);gold=np.array([4,184,252],np.float32)
    mb=pm(body);mix=lambda d,c,m:d*(1-m[...,None])+c*m[...,None]
    c=mix(fill,gold,pm(np.concatenate([top,bot[::-1]])))
    c=mix(c,gold*.86,pm(np.concatenate([bot-[0,6],bot[::-1]]))) # soft shade at the fold of the border
    ln=np.maximum.reduce([pm(top,2.6,False),pm(bot,3.6,False),pm([[126,1262],[X0,1345]],3.6,False),pm([[384,1262],[X1,1345]],3.6,False)])
    keep=cv2.GaussianBlur((hand>0).astype(np.float32),(0,0),.7)
    m=np.maximum(mb,ln)*(1-keep);c=mix(c,ink,ln)
    # small contact shadow on the toes
    sh=cv2.GaussianBlur(pm(np.concatenate([bot,bot[::-1]+[0,9]])),(0,0),3)*.35*(1-mb)
    o=o*(1-sh[...,None]);o=o*(1-m[...,None])+c*m[...,None]
    return np.clip(o+.5,0,255).astype(np.uint8)
def boys_pass():
    "passing pose of the walk: legs of drawing 1, Sourabh's upper body and hanging arms of drawing 2"
    p1=rd('boys-1',L).astype(np.float32);p2=rd('boys-2',L).astype(np.float32);H,W=p1.shape[:2];yy,xx=np.mgrid[:H,:W]
    kill=((yy<860)&(xx>=718))|((yy>=860)&(yy<936)&(xx>=712))|((yy>=936)&(yy<972)&((xx>=712)&(xx<726)|(xx>794)))
    p1[kill]=0
    up=(xx>=725)&((yy<947)|((yy<984)&((xx<742)|(xx>804))))&~((xx<729)&(yy<868))
    q=np.where(up[...,None],p2,0);q=cv2.warpAffine(q,np.float32([[1,0,-14],[0,1,-10]]),(W,H))
    a=q[...,3:]/255;out=np.zeros_like(p1);A=a+p1[...,3:]/255*(1-a)
    out[...,:3]=(q[...,:3]*a+p1[...,:3]*(p1[...,3:]/255)*(1-a))/np.maximum(A,1e-4);out[...,3]=A[...,0]*255
    return np.clip(out,0,255).astype(np.uint8)
def boys_mouth(kind,src='H1-A-boys-2'):
    "shot A: Sourabh's shot-C mouth at the size of his face there, for the word Mummy"
    im=rd(src).copy();s=.36
    m=np.zeros(im.shape[:2],np.uint8);cv2.rectangle(m,(601,548),(623,557),255,-1)
    im[...,:3]=cv2.inpaint(im[...,:3],m,3,cv2.INPAINT_TELEA)
    c=rd(f'H1-C2-{kind}')[...,:3][703:762,258:350].astype(np.float32)
    skin=np.median(np.concatenate([c[:3].reshape(-1,3),c[-2:].reshape(-1,3)]),0)
    d=(np.abs(c-skin).max(2)>38).astype(np.uint8);d=cv2.morphologyEx(d,cv2.MORPH_CLOSE,np.ones((3,3),np.uint8))
    cs,_=cv2.findContours(d,cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_NONE);a=np.zeros(d.shape,np.float32)
    cv2.drawContours(a,[max(cs,key=cv2.contourArea)],-1,1,-1)
    M=np.float32([[s,0,612+(258-303)*s],[0,s,551+(703-723)*s]]);sz=(im.shape[1],im.shape[0])
    blur=lambda x:cv2.GaussianBlur(x,(0,0),.9)
    c=cv2.warpAffine(blur(c),M,sz,flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE);a=cv2.warpAffine(blur(a),M,sz)[...,None]
    im[...,:3]=np.clip(im[...,:3]*(1-a)+c*a+.5,0,255);return im
