"""A4: 5.6 to 10.6 + 8 frame handles = 166 frames. t_abs = 5.6+(f-8)/30."""
import sys; sys.path.insert(0,'anim')
from figlib import *; from air import *
D='anim/A4/'; S2='anim/S1-02/'; R=S2+'raw/'; N=166; k=KW/941
key=fitkey(load(S2+'key-hd.png')); pl=fitkey(load(up(R+'plate.png'))); yy,xx=np.mgrid[0:KH,0:KW].astype(np.float32); ky,kx=yy/k,xx/k
WV=[premul(np.asarray(Image.open(S2+f'wave/{i:02d}.png')).astype(np.float32)) for i in range(11)]
# rest drawing = the approved key, cut by its green twin
import cv2
gr=fitkey(load(up(R+'green.png'))); g2=affine_to(key,gr,(int(330*k),int(470*k),int(650*k),int(740*k))); q=matte(g2); Al=q[...,3:]
rest=premul(np.dstack([np.where(Al<250,q[...,:3],key),Al[...,0]])); WV.append(rest)
# one t-shirt colour in every wind drawing (they drift between two navies)
def tee(p):
    r,g,b=p[...,0],p[...,1],p[...,2]; z=(b>r+22)&(b<135)&(r<60)&(p[...,3]>250)&(ky>700)&(np.abs(kx-485)<190); return z
tc=np.median(rest[tee(rest)][:,:3],0)
for i in range(11):
    z=tee(WV[i]); z=nd.binary_opening(z,iterations=2); dt=tc-np.median(WV[i][z][:,:3],0); w=np.clip(nd.gaussian_filter(nd.binary_dilation(z,iterations=3).astype(np.float32),2),0,1)[...,None]; print('tee',i,dt.round(1),int(z.sum()))
    WV[i][...,:3]=np.clip(WV[i][...,:3]+dt*.9*w,0,255)
gm=Al[...,0]; hide=nd.gaussian_filter((nd.maximum_filter(gm,71)>60).astype(np.float32),7)[...,None]; bgk=key*(1-hide)+pl*hide
FL={i:flows(WV[i],WV[(i+1)%11]) for i in range(11)}; FL['r']=flows(WV[10],WV[11])
# face
Fc=Face(D+'crop.png',(240,330,720,810))
M=[(645,867,178,104)]; BM=[(430,740,860,1010)]; BE=[(200,300,1100,620)]
sh=bgr(R+'mouths.png')
for n,(r,c) in {'half':(0,0),'ah':(0,1),'oh':(1,0),'shut':(1,1)}.items(): cv2.imwrite(D+f'_{n}.png',cv2.resize(sh[r*627:(r+1)*627,c*627:(c+1)*627],(1254,1254),interpolation=cv2.INTER_CUBIC))
Fc.add('half',D+'_half.png',BM,M); Fc.add('ah',D+'_ah.png',BM,[(645,867,150,80)],8,fix=(640,838,.80,.55,0)); Fc.add('oh',D+'_oh.png',BM,M,10,fix=(640,848,1.35,1.2,0))
if os.path.exists(D+'ee.png'): Fc.add('ee',D+'ee.png',BM,M,10,fix=(645,855,.92,.72,0))
else: Fc.p['ee']=Fc.p['half']
EY=[(418,440,190,165),(870,440,200,165)]
Fc.add('lid',D+'half.png',BE,[(418,465,170,130),(870,465,180,130)],10); Fc.add('shut',D+'_shut.png',BE,[(392,497,150,84),(880,493,150,86)],10); Fc.add('left',D+'eyesL.png',BE,EY,12)
V=26      # frame where the line's file starts (6.20)
MS=[(0,None)]+[(V+a,m) for a,m in((3,'half'),(5,'oh'),(10,'half'),(11,None),(12,'ah'),(15,'half'),(16,'ee'),(19,'half'),(20,'ee'),(23,'half'),(25,None),
  (43,'half'),(45,'ah'),(48,'half'),(50,'ee'),(54,'half'),(56,None),(58,'half'),(59,'ee'),(63,'half'),(65,None),(66,'oh'),(70,'half'),(72,'oh'),(77,'half'),(79,'ee'),(82,'half'),(85,None))]
ES=[(0,None),(57,'lid'),(58,'shut'),(61,'lid'),(62,None),(132,'lid'),(133,'shut')]
SH0,OPEN=133,137   # shut 133-137; under the shut lids the brows lift and the eyes are already to picture left
def face_ims(f):
    a,b,t=track(MS,f); o=[Fc.morph(a,b,t)]
    if f>=SH0:
        tb=min(1,max(0,(f-SH0)/3)); c=Fc.img(None)*(1-tb)+Fc.img('left')*tb; r,m,_=Fc.p['shut']; q=1 if f<OPEN-1 else (1 if f==OPEN-1 else 0); o.append(c*(1-m*q)+r*m*q)
    else:
        o.append(Fc.img(track(ES,f)[1]))
    return o
# wind clock: full until 9.5 (f 125), dead at 10.0 (f 140)
w=np.array([1-ease((f-122)/18) for f in range(N)]); TW=np.concatenate([[0],np.cumsum(w)[:-1]])/30
STOP=120; P0=8.0-(.30*STOP)%11
def hair(f):
    if f<=STOP: p=(P0+.30*f)%11; i=int(p)%11; return mid(WV[i],WV[(i+1)%11],FL[i],p-int(p))
    u=ease((f-STOP)/25)*3.0                       # 8 > 9 > 10 > the approved rest drawing, slowing down
    if u>=3: return WV[11]
    if u<2: i=8+int(u); return mid(WV[i],WV[i+1],FL[i],u-int(u))
    return mid(WV[10],WV[11],FL['r'],u-2)
EYE=(520,640,400,190)
back=Stream(110,3,1,120,(1.2,2.8),.75); midS=Stream(70,4,1,250,(1.6,3.8),.75,avoid=EYE); bok=Bokeh(6,5,1,210,(16,40),.16,avoid=EYE,y=(900,1900)); cur=Curls(11,1,760,1500,150,.34); rays=Rays('right',.28)
for s_ in (back,midS): s_.y00=s_.y.copy()
by=bok.y.copy()
hue=((pl[...,1]>pl[...,2]*1.15)).astype(np.float32); fol=np.clip((330*k-yy)/(160*k),0,1)*np.clip((760*k-xx)/(80*k),0,1)*nd.gaussian_filter(hue,10*k)
sway=Sway(bgk,fol.astype(np.float32),6,2.4)
def frame(f):
    t=f/30; tw=TW[f]; fall=max(0,f-122)/30; drop=34*fall*fall/(.5+fall)*2; kd=1-.45*ease((f-130)/36)
    walk=1-ease((f-100)/23); u=(f)/(N-1)
    bg=cam(sway.at(tw+.25*(t-tw),1),1.03+.022*u,.60,.48)
    rays.draw(bg,t)
    for s_ in(back,midS): s_.y=s_.y00+drop
    bok.y=by+drop*1.3; a0,b0=back.a.copy(),midS.a.copy(); back.a=a0*kd; midS.a=b0*kd
    back.draw(bg,tw); cur.draw(bg,tw,kd)
    L=hair(f).copy(); Fc.apply(L,face_ims(f))
    z=1.085+.04*u; b=W/KW*z; bob=-5.5*np.cos(2*np.pi*f/34)*walk-1.6*np.sin(2*np.pi*t/3.2); sw=3.0*np.sin(2*np.pi*f/68)*walk
    bg=over(bg,warp(L,b,b,W*.5-KW*.5*b+sw,H*.37-KH*.36*b+bob+30))
    midS.draw(bg,tw); back.a,midS.a=a0,b0
    return bg
if __name__=='__main__':
    if len(sys.argv)>1: strip([frame(int(x)) for x in sys.argv[1].split(',')],D+'test.png',cols=5,w=420)
    else: encode(N,frame,'out/clips2/A4.mp4')
