"""A6: 12.4 to 14.5 + 8 frame handles = 79 frames. t_abs = 12.4+(f-8)/30; "kachre" starts f 5. v4: his approved N3 face (sheepish), one blink at 13.5 under which his eyes come to us."""
import sys; sys.path.insert(0,'anim')
from figlib import *
from air import Sway,Stream,noise
D='anim/A6/'; N=79; k=KW/941; yy,xx=np.mgrid[0:KH,0:KW].astype(np.float32); ky,kx=yy/k,xx/k
Lz=np.load(D+'layers.npz'); LY={n:Lz[n].astype(np.float32) for n in ('mu','hi','fist','L','R','bg')}
hz=LY['hi']; gz=(hz[...,1]>np.maximum(hz[...,0],hz[...,2])+6)&(ky<640); hz[...,1]=np.where(gz,np.maximum(hz[...,0],hz[...,2]),hz[...,1]); print('despill',int(gz.sum()))
sh=bgr(D+'raw/mouths.png')
for n,(r,c) in {'shut':(0,0),'half':(0,1),'ee':(1,0),'aa':(1,1)}.items(): cv2.imwrite(D+f'_{n}.png',cv2.resize(sh[r*627+1:(r+1)*627-1,c*627+1:(c+1)*627-1],(1254,1254),interpolation=cv2.INTER_CUBIC))
FM=Face(D+'crop-mum.png',(60,620,240,800)); BM=[(580,570,860,760)]; m1=[(712,658,134,96,-14)]
for n in ('shut','half','ee','aa'): FM.add(n,D+f'_{n}.png',BM,m1,9)
N3='anim/A6/v4/'; FH=Face(N3+'N3-base.png',(400,370,640,610)); BH=[(290,540,760,720)]
FH.add('n3',N3+'N3-base.png',[(0,0,1,1)],[(500,600,215,120),(525,800,150,85),(650,520,110,80)],10,tone=False)
for n in('lid','shut'): FH.add(n,N3+n+'.png',BH,[(385,632,72,76),(612,608,112,74,-8)],7)
FH.add('us',N3+'us.png',BH,[(385,645,66,58),(612,615,108,62,-8)],7)
MS=[(0,'shut'),(4,'aa'),(8,'half'),(10,'ee'),(13,None),(18,'half'),(20,'ee'),(23,'half'),(25,'aa'),(26,None),(29,'half'),(31,'ee'),(36,'half'),(38,None),(41,'half'),(43,None),(47,'ee'),(49,'half'),(51,'ee'),(55,'half'),(58,'shut')]
def eye(f): return 'lid' if f==41 else 'shut' if f in(42,43,44) else 'us' if f>44 else None   # film 13.5 = f 41
hue=((LY['bg'][...,1]>LY['bg'][...,0]*.80)&(LY['bg'][...,1]>LY['bg'][...,2]*1.25)&(LY['bg'].max(2)>40)).astype(np.float32); fol=nd.gaussian_filter(hue,8*k)*np.clip((520-ky)/120,0,1)
sway=Sway(LY['bg'],np.clip(fol,0,1).astype(np.float32),4,3.1); mot=Stream(22,8,1,24,(1.2,2.6),.45,avoid=(560,560,120,120))
ns=nd.gaussian_filter(noise(H//4+80,W//4*2+80,5,((5,1),(10,.6),(20,.3))),5)
def light(f):
    t=f/30; ox=40+30*np.sin(t*.42)+6*t; oy=40+12*np.sin(t*.6+1); a=nd.map_coordinates(ns,np.mgrid[0:H//4,0:W//4].astype(np.float32)+np.array([oy,ox])[:,None,None],order=1,mode='wrap'); a=cv2.resize(a.astype(np.float32),(W,H),interpolation=cv2.INTER_CUBIC); return (1+.12*(np.clip((a-.42)/.22,0,1)-.5))[...,None]
def A(m): return np.vstack([np.float32(m),[0,0,1]])
def rot(deg,px,py): c,s=np.cos(np.radians(deg)),np.sin(np.radians(deg)); return A([[c,-s,px-c*px+s*py],[s,c,py-s*px-c*py]])
def sc(sx,sy,px,py): return A([[sx,0,px*(1-sx)],[0,sy,py*(1-sy)]])
def put(bg,L,M): return over(bg,np.clip(cv2.warpAffine(L,M[:2].astype(np.float32),(W,H),flags=cv2.INTER_CUBIC,borderMode=cv2.BORDER_CONSTANT,borderValue=(0,0,0,0)),0,255))
PV={'L':(292*k,985*k),'R':(769*k,985*k)}
def swing(f,amp,T,ph): t=(f+4)/30; return amp*np.exp(-t/1.25)*np.cos(2*np.pi*t/T+ph)
def frame(f):
    t=f/30; z=1.0+.02*f/(N-1); s=W/KW*z; fx,fy=.54*KW,.50*KH; C=A([[s,0,W*.54-fx*s],[0,s,H*.50-fy*s]])
    bg=sway.at(t,1); bg=np.clip(cv2.warpAffine(bg,C[:2].astype(np.float32),(W,H),flags=cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE),0,255)
    br=np.sin(2*np.pi*(t-.3)/3.0); mb=.0026*np.sin(2*np.pi*t/.9)*(f<60)+.0018*np.sin(2*np.pi*t/2.8)
    mu=LY['mu'].copy(); a,b,tt=track(MS,f); FM.apply(mu,[FM.morph(a,b,tt)])
    hi=LY['hi']
    hi=hi.copy(); e=eye(f); FH.apply(hi,[FH.img(e)] if e else [])
    bg=put(bg,mu,C@sc(1,1+mb,130*k,1315*k))
    HM=C@sc(1,1+.0016*br,525*k,1450*k)
    bg=put(bg,hi,HM)
    for n,(am,T,ph) in {'L':(5.2,1.28,.2),'R':(-4.4,1.22,-.25)}.items(): bg=put(bg,LY[n],HM@rot(swing(f,am,T,ph),*PV[n]))
    bg=put(bg,LY['fist'],HM); bg=np.clip(bg*light(f),0,255); mot.draw(bg,t); return bg
if __name__=='__main__':
    if len(sys.argv)>1: strip([frame(int(x)) for x in sys.argv[1].split(',')],D+'v4/test.png',cols=4,w=540)
    else: encode(N,frame,'out/clips2/A6v4.mp4')
