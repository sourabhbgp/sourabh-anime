"""Reel 16 hook: 5.0 s at 30 fps from still layers and held drawings. Run from projects/reel16-kitne-aaye: python video/hook/work/build_hook.py hook-r1.mp4
H1 f0-54, H2 f55-119, black + text f120-149. Audio: sound/hook/hook-C.wav, untouched. Buzz motion reads the buzz stem of that mix."""
import cv2, numpy as np, subprocess, sys
from PIL import Image, ImageDraw, ImageFont
W='video/hook/work/'; FPS=30; CUT=55; END=120; N=150; OW,OH=1080,1920
def wav(p): return np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',p,'-ac','1','-ar','48000','-f','f32le','-'],capture_output=True,check=True).stdout,np.float32)
bz=wav('sound/hook/stems/C-buzz.wav'); e=np.array([np.sqrt(np.mean(bz[i*1600:(i+1)*1600]**2)+1e-12) for i in range(N)]); lvl=np.clip((20*np.log10(e)+34)/18,0,1)
buzz=[(0,14),(53,66),(106,120)]; on=np.zeros(N)
for a,b in buzz: on[a:b]=np.maximum(lvl[a:b],.35)*(np.arange(a,b)<b)
on[10:14]*=[.8,.6,.35,.15]; on[63:66]*=[.8,.5,.2]
glow=np.zeros(N); g=0.
for i in range(N): g=max(on[i],g*.80); glow[i]=g
glow=np.convolve(np.pad(glow,1,mode='edge'),[.2,.6,.2],'valid')
creep=np.zeros(N)                                       # 0..1 per buzz, only while it buzzes
for a,b in buzz: c=np.cumsum(on[a:b]); creep[a:b]=creep[a-1]*(a>0)+c/on[a:b].sum(); creep[b:]=creep[b-1]
ease=lambda t:t*t*(3-2*t)
F=np.load(W+'features.npz'); base1=None
def feat(im,n,k=1.):
    x,y,X,Y=F[n+'_box']; m=F[n+'_m'][:,:,None]*k; im[y:Y,x:X]=im[y:Y,x:X]*(1-m)+F[n+'_img']*m
def seq(pts,n): # [(frame,state)] held
    o=[]; 
    for i in range(n): o.append([s for f,s in pts if f<=i][-1])
    return o
MOUTH=seq([(0,0),(6,'M1'),(7,'M2'),(10,0),(13,'M2'),(18,'M1'),(20,'M4'),(22,0),(40,'M1'),(42,'M3'),(46,'M2'),(50,'M1'),(52,'M2')],CUT)
EYES=seq([(0,0),(8,'EM'),(10,'EU2'),(29,'EH'),(30,'EC'),(33,'EH'),(34,0)],CUT)
PAPA=np.interp(np.arange(CUT),[20,23,27,31],[0,1,1,0])
A={t:dict(np.load(W+t+'-layers.npz')) for t in ('H1','H2')}
JX=[1,-1,.75,-.6,1,-.9,.5,-1,.8,-.7]; JY=[.3,-.5,.6,-.2,-.6,.5,.2,-.4,.5,-.3]; JR=[.5,-1,.8,-.3,.9,-.7,1,-.5,.3,-.9]
def phone(im,t,f,amp,rot,creepxy,gain):
    L=A[t]; a=L['a']; H,Wd=a.shape; ys,xs=np.where(a>.5); c=(float(xs.mean()),float(ys.max()*.5+ys.min()*.5)); c0=creep[CUT-1] if t=='H2' else 0.
    k=f%10; dx=creepxy[0]*(creep[f]-c0)+amp*on[f]*JX[k]; dy=creepxy[1]*(creep[f]-c0)+amp*.5*on[f]*JY[k]
    M=cv2.getRotationMatrix2D(c,rot*on[f]*JR[k],1.); M[:,2]+=[dx,dy]; w=lambda x:cv2.warpAffine(x,M,(Wd,H),flags=cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE)
    if 'halo' not in L:
        s=cv2.GaussianBlur(a,(0,0),30)*.65+cv2.GaussianBlur(a,(0,0),70)*.5; top={'H1':950,'H2':866}[t]; s[:top]=0
        if t=='H1': # light only on the table top
            tm=np.zeros_like(a); cv2.fillConvexPoly(tm,np.array([[470,948],[941,948],[941,1290],[366,1290]]),1); s*=tm
        L['halo']=s; L['cg']=cv2.GaussianBlur(L['card'],(0,0),16); L['sh']=cv2.GaussianBlur(np.roll(a,5 if t=='H1' else 7,0),(0,0),3.5 if t=='H1' else 5)
    G=glow[f]; col=np.array([1.,.80,.60],np.float32)
    sh=w(L['sh']); 
    if t=='H2': sh[:866]=0
    im=im*(1-.42*sh[:,:,None])+L['halo'][:,:,None]*col*gain*G
    aw=np.clip(w(a),0,1)[:,:,None]; p=w(L['phone']+L['cg'][:,:,None]*col*(26*G)*(1-L['card'][:,:,None])-L['card'][:,:,None]*np.array([6,14,18],np.float32)*(1-G))
    return im*(1-aw)+p*aw
# --- Papa's breath in H2: the sweater layer rides up behind the sleeve, the kurta waits under the hem. Rigid slide, no warp.
P2=A['H2']['plate']; HH,WW=P2.shape[:2]
def breath_layers():
    """M: where the sweater may be repainted (3 px clear of the sleeve's and hand's ink). S: sweater grown past its left edge.
    BA: 1 above the hem's lower ink edge. Kp: the kurta grown up under the hem."""
    b,g,r=[P2[...,i] for i in range(3)]; K=lambda n:cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(n,n))
    m=((r>b*1.25)&(r>26)&(r<130)&(g<85)).astype(np.uint8); m[470:]=0; m[:,:578]=0
    m=cv2.morphologyEx(cv2.morphologyEx(m,cv2.MORPH_OPEN,K(3)),cv2.MORPH_CLOSE,K(11)); n,l,st,_=cv2.connectedComponentsWithStats(m); m=(l==1+st[1:,4].argmax()).astype(np.uint8)
    m=cv2.morphologyEx(m,cv2.MORPH_OPEN,K(13)); X0=711; xs=np.arange(X0,WW); L=P2.mean(2); hb=[]
    for x in xs:                                             # lower edge of the hem's ink, per column
        y=np.where(m[:,x])[0].max()-2
        while L[y,x]>30 and y<475: y+=1
        while L[y,x]<60 and y<475: y+=1
        hb.append(y)
    hb=np.array(hb,float); keep=np.ones(len(xs),bool)
    for _ in range(4): c=np.polyfit(xs[keep]-800,hb[keep],5); d=hb-np.polyval(c,xs-800); keep=np.abs(d)<max(1.2,1.5*d[keep].std())
    hem=np.polyval(c,xs-800)+.4; print('hem fit',keep.mean().round(2),hem[[0,60,120,-1]].round(1))
    M=cv2.erode(m,K(7)); S=P2.copy(); er=cv2.erode(m,K(9)); yy=np.arange(HH)[:,None]
    M[:,X0:]=(yy[:]<hem[None,:]+1)&((M[:,X0:]>0)|(yy>380)); M[:,:X0]*=(yy<400).astype(np.uint8)|1
    _,lab=cv2.distanceTransformWithLabels((1-er).astype(np.uint8),cv2.DIST_L2,5,labelType=cv2.DIST_LABEL_PIXEL); ys,xx=np.where(er>0); ly=np.zeros(lab.max()+1,int); lx=ly.copy(); ly[lab[ys,xx]]=ys; lx[lab[ys,xx]]=xx
    z=(er==0); z[:,X0:]&=(yy<370); S[z]=P2[ly[lab[z]],lx[lab[z]]]
    al=np.ones((HH,WW),np.float32); Kp=P2.copy(); al[:,X0:]=np.clip(hem[None,:]-yy,0,1)
    for i,x in enumerate(range(X0,WW)):
        h=int(np.ceil(hem[i])); k=h+1
        while L[k:k+2,x].min()<84 and k<h+25: k+=1              # first clean cloth below the ink
        Kp[h-12:h+1,x]=np.median(P2[458:462,825:855].reshape(-1,3),0) if 767<x<909 else P2[k:k+2,x].mean(0)   # the small shadow pocket under the hem
    Kp[:,X0:]=np.where((yy>int(hem.min())-12)[:,:,None]&(yy<hem[None,:]+1)[:,:,None],cv2.GaussianBlur(Kp,(5,1),1.2)[:,X0:],Kp[:,X0:])
    return cv2.GaussianBlur(M.astype(np.float32),(0,0),.6),S,al,Kp
BM,BS,BA,BK=breath_layers()
def breathe(im,d):
    T=np.float32([[1,0,0],[0,1,-d]]); w=lambda x:cv2.warpAffine(x,T,(WW,HH),flags=cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE); a=np.clip(w(BA),0,1)[:,:,None]; m=BM[:,:,None]*min(1.,d/.5)
    return im*(1-m)+(BK*(1-a)+w(BS)*a)*m
rng=np.random.default_rng(16); DU=[(rng.uniform(330,930),rng.uniform(20,620),rng.uniform(-9,9),rng.uniform(-14,-4),rng.uniform(.8,1.7),rng.uniform(.10,.26),rng.uniform(0,6.28)) for _ in range(16)]
def dust(im,f):
    t=(f-CUT)/FPS; l=np.zeros(im.shape[:2],np.float32)
    for x,y,vx,vy,r,o,ph in DU:
        cx,cy=x+vx*t+2*np.sin(t*1.3+ph),y+vy*t; x0,y0=int(cx)-7,int(cy)-7
        if x0<0 or y0<0 or x0+15>WW or y0+15>858: continue
        yy,xx=np.mgrid[y0:y0+15,x0:x0+15]; l[y0:y0+15,x0:x0+15]+=o*(.7+.3*np.sin(t*2+ph))*np.exp(-((xx-cx)**2+(yy-cy)**2)/(2*r*r))
    l=l[:,:,None]; return im*(1-l)+np.array([232,238,240],np.float32)*l
def camera(im,s,fx,fy):
    """push by s about the native point (fx,fy); base fit fills 1080x1920; 2x supersampled"""
    H,Wd=im.shape[:2]; b=max(OW/Wd,OH/H)*1.0005; ox,oy=(OW-Wd*b)/2,(OH-H*b)/2; k=b*s; px,py=fx*b+ox,fy*b+oy
    M=np.float32([[k,0,px-fx*k],[0,k,py-fy*k]]); M2=M*2; M2[:,2]+=.5; big=cv2.warpAffine(im,M2,(OW*2,OH*2),flags=cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE); o=cv2.resize(big,(OW,OH),interpolation=cv2.INTER_AREA)
    return o+(o-cv2.GaussianBlur(o,(0,0),1.1))*.35
def tail():
    i=Image.new('RGB',(OW,OH)); ImageDraw.Draw(i).text((OW/2,870),'100 din pehle',font=ImageFont.truetype('/System/Library/Fonts/Avenir Next.ttc',92,index=2),fill=(255,255,255),anchor='mm'); return np.asarray(i)[:,:,::-1].astype(np.float32)
TAIL=tail()
def frame(f):
    if f>=END: return TAIL
    if f<CUT:
        im=A['H1']['plate'].copy()
        if MOUTH[f]: feat(im,MOUTH[f])
        if EYES[f]: feat(im,EYES[f])
        if PAPA[f]>0: feat(im,'PC',float(PAPA[f]))
        im=phone(im,'H1',f,2.6,.35,(8.6,-2.6),46); return camera(im,1+.04*ease((f+.0)/(CUT-1)),560,800)
    t=(f-CUT)/(END-1-CUT); im=P2.copy(); d=5.*np.sin(np.pi*np.clip((t-.08)/.86,0,1))**2
    if d>.02: im=breathe(im,d)
    im=dust(im,f); im=phone(im,'H2',f,4.2,.4,(9.,-10.),58); return camera(im,1+.05*ease(t),585,560)
if __name__=='__main__':
    out='video/hook/'+sys.argv[1]; import os; assert not os.path.exists(out),'never overwrite a render: new name'
    p=subprocess.Popen(['ffmpeg','-v','error','-f','rawvideo','-pix_fmt','bgr24','-s',f'{OW}x{OH}','-r',str(FPS),'-i','-','-i','sound/hook/hook-C.wav','-map','0:v','-map','1:a','-vf','scale=out_color_matrix=bt709:out_range=tv','-c:v','libx264','-preset','slow','-crf','14','-pix_fmt','yuv420p','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-c:a','aac','-b:a','320k','-ar','48000','-t','5','-movflags','+faststart',out],stdin=subprocess.PIPE)
    for f in range(N): p.stdin.write(np.clip(frame(f),0,255).round().astype(np.uint8).tobytes())
    p.stdin.close(); assert p.wait()==0; print(out)
