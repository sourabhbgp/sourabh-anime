# Builds every still layer from the two approved pictures: wood plates without the phone, phone layers with "Result", eye and mouth states.
import cv2, numpy as np
from PIL import Image, ImageDraw, ImageFont
W='video/hook/work/'
rd=lambda p:cv2.imread(p).astype(np.float32)
def wood_fill(im,zone,top,wl,wr,glow):
    """wood under the phone: grain (high band) mirrored along the row, light (low band) grown in from outside. glow: scales the baked phone glow"""
    H,Wd=zone.shape; out=(~zone).astype(np.float32); out[:top]=0
    den=cv2.GaussianBlur(out,(0,0),9); low=cv2.GaussianBlur(im*out[:,:,None],(0,0),9)/np.maximum(den,1e-4)[:,:,None]
    for sg in (18,40,90):
        o2=cv2.GaussianBlur(out,(0,0),sg); l2=cv2.GaussianBlur(im*out[:,:,None],(0,0),sg)/np.maximum(o2,1e-4)[:,:,None]; k=np.clip(den/.25,0,1)[:,:,None]; low=low*k+l2*(1-k); den=np.maximum(den,o2)
    hi=im-low; o=im.copy(); pp=lambda d,w:np.where((d//w)%2==0,d%w,w-1-d%w)
    for y in range(top,H):
        xs=np.where(zone[y])[0]
        if not len(xs): continue
        L,R=xs.min(),xs.max(); dl=xs-L; dr=R-xs; a=hi[y,L-1-pp(dl,wl)]; b=hi[y,np.minimum(R+1+pp(dr,wr),Wd-1)]
        w=np.clip((dl/(R-L+1)-wl/(wl+wr))*12+.5,0,1)[:,None]; o[y,xs]=low[y,xs]+a*(1-w)+b*w
    if glow<1:
        med=np.median(low[top+200:,30:200].reshape(-1,3),0); ex=np.maximum(low-med,0)*(1-glow); ex[:top]=0; o=o-ex*np.clip((np.arange(H)-top)/6.,0,1)[:,None,None]
    return o
def warp_text(size,quad,asp,fs):
    tw,th=1400,int(1400/asp); t=Image.new('L',(tw,th),0); f=ImageFont.truetype('/System/Library/Fonts/Avenir Next.ttc',fs,index=2)
    ImageDraw.Draw(t).text((tw/2,th/2),'Result',font=f,fill=255,anchor='mm')
    M=cv2.getPerspectiveTransform(np.float32([[0,0],[tw,0],[tw,th],[0,th]]),np.float32(quad)*4)
    b=cv2.warpPerspective(np.asarray(t),M,(size[0]*4,size[1]*4),flags=cv2.INTER_AREA); return cv2.resize(b,size,interpolation=cv2.INTER_AREA).astype(np.float32)/255
def card_quad(im,box):
    x,y,X,Y=box; m=im[y:Y,x:X].min(2)>205; ys=np.where(m.sum(1)>m.sum(1).max()*.6)[0]; y0,y1=ys.min(),ys.max(); h=y1-y0
    e=lambda r:(np.where(m[int(r)])[0].min(),np.where(m[int(r)])[0].max()); ya,yb=y0+h*.35,y0+h*.65; (la,ra),(lb,rb)=e(ya),e(yb); k=lambda p,q,r:p+(q-p)*(r-ya)/(yb-ya)
    return [(x+k(la,lb,y0),y+y0),(x+k(ra,rb,y0),y+y0),(x+k(ra,rb,y1),y+y1),(x+k(la,lb,y1),y+y1)]
def phone(src,tag,box,grow,gap,fs,top,wl,wr,glow):
    im=rd(src); a=cv2.imread(W+tag+'-phone-a.png',0); k=lambda n:cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(n,n))
    a=cv2.dilate(a,k(grow)); zone=cv2.dilate((a>0).astype(np.uint8),k(gap))>0
    plate=wood_fill(im,zone,top,wl,wr,glow)
    q=card_quad(im,box); t=warp_text((im.shape[1],im.shape[0]),q,1.75,fs)[:,:,None]; ph=im*(1-t)+np.array([36,28,24],np.float32)*t
    card=np.zeros(a.shape,np.float32); x,y,X,Y=box; y-=14; Y+=14; x-=14; X+=14; card[y:Y,x:X]=np.clip((im[y:Y,x:X].min(2)-120)/80,0,1)      # the card's own rounded shape
    np.savez_compressed(W+tag+'-layers.npz',plate=plate,phone=ph,a=a.astype(np.float32)/255,card=card); cv2.imwrite(W+tag+'-plate.png',plate)
phone(W+'H1-brown.png','H1',(530,1025,745,1105),3,17,370,950,42,150,1); phone(W+'H2-closer.png','H2',(370,1030,630,1180),7,21,370,866,240,230,.6)
# --- features on the locked head
base=rd(W+'H1-brown.png')
def patch(name,crop,shapes,feather,ref_name):
    """aligned crop -> native size; skin matched to the base in a ring round the mask; returns full-frame image and mask"""
    x,y,X,Y=crop; st=cv2.resize(rd(W+name+'.png'),(X-x,Y-y),interpolation=cv2.INTER_AREA); bs=base[y:Y,x:X]
    core=np.zeros(bs.shape[:2],np.float32)
    for (cx,cy,rx,ry,ang) in shapes: yy,xx=np.mgrid[0:Y-y,0:X-x].astype(np.float32); t=np.deg2rad(ang); u=(xx+x-cx)*np.cos(t)+(yy+y-cy)*np.sin(t); v=-(xx+x-cx)*np.sin(t)+(yy+y-cy)*np.cos(t); e=2 if ang else 6; core=np.maximum(core,((np.abs(u/rx)**e+np.abs(v/ry)**e)<1).astype(np.float32))
    # sub-pixel register on what must not move
    g1=cv2.cvtColor(bs.astype(np.uint8),cv2.COLOR_BGR2GRAY); g2=cv2.cvtColor(st.astype(np.uint8),cv2.COLOR_BGR2GRAY); still=(cv2.dilate(core,np.ones((9,9)))==0).astype(np.uint8)
    M=np.eye(2,3,dtype=np.float32); cc,M=cv2.findTransformECC(g1,g2,M,cv2.MOTION_AFFINE,(3,200,1e-6),still,5)
    st=cv2.warpAffine(st,M,(X-x,Y-y),flags=cv2.INTER_CUBIC|cv2.WARP_INVERSE_MAP,borderMode=cv2.BORDER_REPLICATE)
    ring=(cv2.dilate(core,np.ones((7,7)))>0)&(core==0); d=st[ring]-bs[ring]; off=np.median(bs[ring],0)/np.median(st[ring],0); sk=np.clip(((st[...,2]-st[...,0])/np.maximum(st[...,2],1)-.2)/.2,0,1)[:,:,None]*(st[...,2:3]>150); sk=cv2.GaussianBlur(sk.astype(np.float32),(0,0),.8)[:,:,None]; st=st*(1+(off-1)*sk)      # skin only: eye whites and irises keep their own colour
    rest=np.abs(st-bs).max(2)[ring]; print(name,'ecc %.4f'%cc,'shift',M[:,2].round(2),'skin off',off.round(3),'ring resid p90 %.1f max %.1f'%(np.percentile(rest,90),rest.max()))
    m=cv2.GaussianBlur(cv2.erode(core,np.ones((2,2))),(0,0),feather)*(cv2.dilate(core,np.ones((5,5)))>0)
    return dict(box=np.array(crop),img=st,m=m)
F=(280,430,580,730); P=(690,170,870,350)
mouth=[(452,706,33,21,-8)]
eyes=[(367,592,57,55,0),(518,579,38,53,0)]
pap=[(733,297,17.5,10,4),(779,293,20,11,-4)]
out={}
for n in ('M1','M2','M3','M4'): out[n]=patch(n,F,mouth,1.5,None)
for n,g in (('M2',.80),('M3',.88)):                # mouth insides toward one dark maroon
    i=out[n]['img']; r=(i[...,2]>i[...,1]*1.75)&(i[...,2]>90); i[r]*=g
for n in ('EM','EU2','EC','EH'): out[n]=patch(n,F,eyes,1.5,None)
out['PC']=patch('PC',P,pap,1.0,None)
np.savez_compressed(W+'features.npz',**{f'{n}_{k}':v for n,d in out.items() for k,v in d.items()})
# check sheet
def app(im,n):
    d=out[n]; x,y,X,Y=d['box']; o=im.copy(); m=d['m'][:,:,None]; o[y:Y,x:X]=o[y:Y,x:X]*(1-m)+d['img']*m; return o
import os; S=os.environ.get('S','.')
c=lambda i:cv2.resize(i[430:745,290:590],None,fx=2,fy=2,interpolation=cv2.INTER_CUBIC)
r1=np.hstack([c(base)]+[c(app(base,n)) for n in ('M1','M2','M3')]); r2=np.hstack([c(app(base,n)) for n in ('M4','EM','EU2','EC')]); p=lambda i:cv2.resize(i[190:505-0,690:990][:180,:171],(600,630)); r3=np.hstack([c(app(base,'EH')),p(base),p(app(base,'PC')),c(base)*0])
cv2.imwrite(S+'/feat.png',np.vstack([r1,r2,r3])); 
cv2.imwrite(S+'/plates.png',np.hstack([rd(W+'H1-plate.png')[900:1400,350:941]]))
cv2.imwrite(S+'/plates2.png',rd(W+'H2-plate.png'))
