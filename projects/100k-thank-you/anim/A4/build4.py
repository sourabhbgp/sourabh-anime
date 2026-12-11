"""A4 v4 (approved faces N1, N2): 5.6 to 10.6 + 8 frame handles = 166 frames. t_abs = 5.6+(f-8)/30."""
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
# face v4: the approved N1 (hero line) and N2 (caught), brought into crop space by prep4.py; only brows, eyes, mouth change
V4=D+'v4/'; POLY=[(225,215),(760,205),(960,235),(1040,330),(1040,480),(1010,620),(930,780),(870,1000),(410,1000),(330,780),(235,620),(215,450)]
pm=np.zeros((1254,1254),np.uint8); cv2.fillPoly(pm,[np.array(POLY)],255); pm=cv2.GaussianBlur(pm,(0,0),12).astype(np.float32)/255; ring=(pm>.05)&(pm<.6)
crop0=bgr(D+'crop.png')
def faced(n):
    i=bgr(V4+n+'-c.png').astype(np.float32); d=np.median(crop0[ring]-i[ring],axis=0); print(n,'tone',d.round(1)); i=np.clip(i+d,0,255); return crop0*(1-pm[...,None])+i*pm[...,None]
cv2.imwrite(V4+'base.png',faced('n1').astype(np.uint8)); n2=faced('n2')
Fc=Face(V4+'base.png',(240,330,720,810)); pms=cv2.resize(pm,Fc.sz)[...,None]
Fc.p['N2']=(rgbf(cv2.resize(n2.astype(np.float32),Fc.sz,interpolation=cv2.INTER_AREA)),np.clip(pms*50,0,1),None)
def put(n,ref,blobs,feather,fix=None):      # the -c drawings are already registered: no second ECC
    r=bgr(V4+n+'-c.png').astype(np.float32)
    if fix: cx,cy,sx,sy=fix; r=cv2.warpAffine(r,np.float32([[sx,0,cx-sx*cx],[0,sy,cy-sy*cy]]),(1254,1254),flags=cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE)
    m=emask(1254,blobs,feather); rg=(m>.02)&(m<.9)&(np.abs(ref-r).max(2)<26)&(ref[...,2]>215); d=np.median(ref[rg]-r[rg],axis=0); r=np.clip(r+d,0,255); print(n,'tone',d.round(1),'ring %.1f'%np.abs(ref[rg]-r[rg]).mean())
    Fc.p[n]=(rgbf(cv2.resize(r,Fc.sz,interpolation=cv2.INTER_AREA)),cv2.resize(m,Fc.sz)[...,None],blobs)
n1=bgr(V4+'base.png').astype(np.float32); M=[(642,880,180,112)]; EL=[(400,480,212,116),(862,480,182,116)]; EL2=[(405,495,202,108),(857,492,182,110)]
for n,fx in (('closed',None),('half',None),('oh',(642,812,1,.85)),('ee',None)): put(n,n1,M,10,fx)
put('ah',n1,[(642,860,168,68)],6,(642,812,.93,.70))
put('lid',n1,EL,7); put('shut',n1,EL,7); put('n2lid',n2,EL2,5)
Fc.p['shut2']=(Fc.p['shut'][0],cv2.resize(emask(1254,EL2,5),Fc.sz)[...,None],EL2)
def shutover(c,n='shut'): r,m,_=Fc.p[n]; return c*(1-m)+r*m
P4=lambda a: np.dstack([a,np.full(a.shape[:2],255)]).astype(np.float32)
SA,SB=P4(shutover(Fc.base)),P4(shutover(Fc.img('N2'),'shut2'))      # the change happens under the shut lids: clean drawings only
# 'Hundred K': both brows lift together and the eyes open a touch, one smooth warp of the approved drawing
gx,gy=np.meshgrid(np.arange(Fc.sz[0],dtype=np.float32),np.arange(Fc.sz[1],dtype=np.float32)); q=Fc.sz[0]/1254
def blob(cx,cy,rx,ry): return np.exp(-(((gx/q-cx)/rx)**4+((gy/q-cy)/ry)**4))
WB=sum(blob(cx,300,165,75) for cx in (434,857))*13*q; WE=sum(blob(cx,482,135,95) for cx in (424,857))*.075*(gy-482*q)
def wide(im,u): return im if u<=0 else cv2.remap(im,gx,(gy+u*(WB-WE)).astype(np.float32),cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE)
V=26      # frame where the line's file starts (6.20)
MS=[(0,'closed')]+[(V+a,m) for a,m in((3,'half'),(5,'oh'),(10,'half'),(11,'closed'),(12,'ah'),(15,'half'),(16,'ee'),(19,'half'),(20,'ee'),(23,'half'),(25,'closed'),
  (43,'half'),(45,'ah'),(48,'half'),(50,'ee'),(54,'half'),(56,'closed'),(58,'half'),(59,'ee'),(63,'half'),(65,'closed'),(66,'oh'),(70,'half'),(72,'oh'),(77,'half'),(79,'ee'),(82,'half'),(85,None))]
ES=[(0,None),(57,'lid'),(58,'shut'),(61,'lid'),(62,None),(132,'lid'),(133,'shut')]
SH0,OPEN=133,137   # shut 133-135, half open 136, open 137; N2 comes under the shut lids
def face_ims(f):
    if f>=SH0:
        if f==SH0: return [SA[...,:3]]
        if f<OPEN-1: return [SA[...,:3] if f<SH0+2 else SB[...,:3]]
        c=Fc.img('N2')
        if f==OPEN-1: r,m,_=Fc.p['n2lid']; c=c*(1-m)+r*m
        return [c]
    a,b,t=track(MS,f); u=ease((f-66)/5)*(1-ease((f-86)/10)); o=[Fc.img(b),wide(Fc.base,u)]      # clean mouth drawings, no see-through blends
    e=track(ES,f)[1]
    if e: o.append(Fc.img(e))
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
    if len(sys.argv)>1: strip([frame(int(x)) for x in sys.argv[1].split(',')],D+'v4/test.png',cols=5,w=420)
    else: encode(N,frame,'out/clips2/A4v4.mp4')
