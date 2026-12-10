import sys; sys.path.insert(0,__file__.rsplit('/',2)[0])
import os; os.chdir(__file__.rsplit('/',3)[0])
from fxb import *; from air import *
D='anim/S1-02/'; R=D+'raw/'; N=121; k=KW/941; WIND=1
key=fitkey(load(D+'key-hd.png')); pl=fitkey(load(up(R+'plate.png'))); yy,xx=np.mgrid[0:KH,0:KW].astype(np.float32); ky,kx=yy/k,xx/k
WV=[premul(np.asarray(Image.open(D+f'wave/{i:02d}.png')).astype(np.float32)) for i in range(11)]
Al=nd.maximum_filter(np.asarray(Image.open(D+'wave/00.png'))[...,3],9)
gm=matte(fitkey(load(up(R+'green.png'))))[...,3]; hide=nd.gaussian_filter((nd.maximum_filter(gm,71)>60).astype(np.float32),7)[...,None]
bgk=key*(1-hide)+pl*hide
# mouths and blink: cells of the sheet pasted on the locked face only
sh=load(R+'mouths.png'); q=627; fs=round(480*k)
def cell(i):
    c=sh[(i//2)*q:(i//2+1)*q,(i%2)*q:(i%2+1)*q]; return np.asarray(Image.fromarray(c.astype(np.uint8)).resize((fs,fs),Image.LANCZOS)).astype(np.float32)
X0,Y0=round(240*k),round(330*k)
def ell(cx,cy,rx,ry,f=.22): d=np.hypot((kx-cx)/rx,(ky-cy)/ry); return np.clip((1-d)/f,0,1)
Mm=ell(487,662,72,40); Me=np.maximum(ell(400,508,78,62,.10),ell(572,508,84,62,.10))
def reg(c,box):
    x0,y0,x1,y1=[round(v*k) for v in box]; ref=key[y0:y1,x0:x1].mean(2); best=None
    for dy in range(-18,19):
        for dx in range(-18,19):
            if (dx%2 or dy%2) and False: continue
            a=c[y0-Y0+dy:y1-Y0+dy,x0-X0+dx:x1-X0+dx].mean(2); e=np.abs(a-ref).mean()
            if best is None or e<best[0]: best=(e,dx,dy)
    return best
def face(i,mask,box,sy=1,sx=1,tone=True):
    c=cell(i); e,dx,dy=reg(c,box); can=key.copy(); s=nd.shift(c,(-dy,-dx,0),order=1,mode='nearest'); can[Y0:Y0+fs,X0:X0+fs]=s
    if sy!=1 or sx!=1:
        cy,cx=657*k,487*k; yv,xv=np.mgrid[0:KH,0:KW].astype(np.float32); can=np.stack([nd.map_coordinates(can[...,j],[cy+(yv-cy)/sy,cx+(xv-cx)/sx],order=1,mode='nearest') for j in range(3)],-1)
    g=mask>.5; ring=(mask>0)&(mask<.35); off=(np.median(key[ring],0)-np.median(can[ring],0))*(1 if tone else 0); print('patch',i,'err %.1f'%e,dx,dy,'tone',off.round(1))
    ys,xs=np.where(mask>0); b=(ys.min(),ys.max()+1,xs.min(),xs.max()+1); return np.clip(can+off,0,255)[b[0]:b[1],b[2]:b[3]],mask[b[0]:b[1],b[2]:b[3],None],b
BOXM=(420,560,560,640); BOXE=(440,560,540,640)
MO={1:face(0,Mm,BOXM),2:face(1,ell(487,662,64,29,.14),BOXM,.62,.8),3:face(2,Mm,BOXM,1.2,1.3)}; BL=face(3,Me,BOXE,tone=False)
# "aa" is a calm half-size mouth: squeeze it toward the lip line
def squeeze(p,sy,sx=1.0,cy=.5):
    c,m,b=p; h,w=c.shape[:2]; y,x=np.mgrid[0:h,0:w]; cy=h*.42; cx=w*.5
    o=np.stack([nd.map_coordinates(c[...,j],[cy+(y-cy)/sy,cx+(x-cx)/sx],order=1,mode='nearest') for j in range(3)],-1); return o,m,b
def patch(L,p):
    c,m,b=p; z=L[b[0]:b[1],b[2]:b[3]]; z[...,:3]=z[...,:3]*(1-m)+c*m; return L
#  Two(18-21) months(22-38)   Hun-dred(56-66) K(70-73) fol-lo-wers(74-92)
SEG=[(18,1),(19,3),(22,0),(23,1),(24,2),(27,1),(31,0),(32,1),(36,0),(56,1),(58,2),(61,1),(64,2),(66,1),(68,0),(70,1),(71,2),(73,1),(74,0),(77,2),(79,1),(81,3),(85,1),(89,0)]
def mouth(f):
    m=0
    for a,v in SEG:
        if f>=a: m=v
    return m
leaf=np.load('anim/leaf.npy'); EYE=(560,600,330,170)
back=Stream(170,3,WIND,170,(1.4,3.4),.95,y0=0,y1=H); mid=Stream(150,4,WIND,360,(1.8,5.2),1.0,y0=0,y1=H,avoid=EYE); bok=Bokeh(12,5,WIND,330,(18,50),.24,avoid=EYE,y=(100,1900))
cur=Curls(11,WIND,640,1500,210,.72); cur2=Curls(31,WIND,1250,1920,380,.16); rays=Rays('right',.30)
lv=Leaves(leaf,[('back',-.4,-100,420,300,70,44,5,.3),('back',.9,-120,240,330,90,52,4,1.5),('front',.1,-140,1180,560,70,96,6,2),('front',1.5,-140,1020,520,110,74,5,.8),('back',2.1,-110,520,300,60,40,6,2.6),('front',2.7,-140,1300,600,40,110,6,1.2)])
hue=((pl[...,1]>pl[...,2]*1.15)).astype(np.float32); fol=np.clip((330*k-yy)/(160*k),0,1)*np.clip((760*k-xx)/(80*k),0,1)*nd.gaussian_filter(hue,10*k)
sway=Sway(bgk,fol.astype(np.float32),8,2.2)
bst=Burst(61,540,1250,430,1.5,wind=110,n=260); bst.k=.8
def frame(f):
    t=f/30; u=ease(f/(N-1)*.94+.03); gust=.35*(1-np.exp(-t*3)); sx,sy=shake(f,[0],2.5); dx,dy=sx+4*np.sin(t*1.1),sy+3*np.sin(t*1.5)
    bg=cam(sway.at(t,WIND),1.03+.045*u,.60,.48,dx*.6,dy*.6)
    rays.draw(bg,t); back.draw(bg,t,gust); cur.draw(bg,t,1,gust); lv.draw(bg,t,'back'); bst.draw(bg,t+.12)
    L=WV[(f//3+2)%11].copy()
    m=mouth(f)
    if m: L=patch(L,MO[m])
    if 46<=f<50: L=patch(L,BL)
    z=1.012+.088*u; b=W/KW*z; bob=-6*np.cos(2*np.pi*f/33)
    bg=over(bg,warp(L,b,b,W*.5-KW*.5*b+dx,H*.36-KH*.36*b+dy+bob+5))
    cur2.draw(bg,t,1,gust); mid.draw(bg,t,gust); lv.draw(bg,t,'front'); bok.draw(bg,t,gust)
    return bg
if __name__=='__main__':
    if len(sys.argv)>1: strip([frame(int(x)) for x in sys.argv[1].split(',')],D+'test.png',cols=5,w=420)
    else: render(N,frame,'out/clips/S1-02.mp4',(0,3,6,9,12,15,18,20,23,25,28,33,40,47,52,59,62,65,69,72,74,78,82,87,92,100,110,120),D+'strip.png')
