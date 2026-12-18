"""Reel 16 scene 1 round 5, S1-00: one virtual camera over a true flat table. Film frames 119 (check) to 227. Run from the project root.
glide.py block|final  sheet out.jpg f f f ...  |  video out.mp4  |  still out.png f
World in cm: X right, Y away from us, Z up from the wood. Everything flat is one homography, the laps and the cup are upright."""
import cv2,numpy as np,subprocess,sys,os
from scipy.interpolate import PchipInterpolator,CubicHermiteSpline
W,H,F=1080,1920,1844.; G='video/s1r7/workG/'; O5='video/s1r5/workG/'; R=60.   # R = px per cm of the wood canvas
X0,X1,Y0,Y1=-50.,22.,-25.,34.9                          # canvas of the table top, cm
SH=24; DX,DY=17.,6.                                     # r6 frame = r5 frame - 24 from 174 on; the evening end of the table lies 17 cm nearer to the phone and 6 cm further up
KEYS=np.array([(119,0,0,30.1,39.4,0),(125,-.2,-.6,28.3,44,0),(134,-1,-4.5,22.2,55,2),(148,-12.5,-9.5,17.7,57.5,14),(165,-24.5,-14.5,20,59.5,11),(184,-30.5,-18.5,28,62,3),(206,-31.8,-20,33,62.5,0),(227,-32.1,-20,32,62.5,0)],float)
def _path():
    t=KEYS[:,0]; o=[]
    for c in range(1,6):
        y=KEYS[:,c]; d=PchipInterpolator(t,y).derivative()(t); d[0]=0.; o.append(CubicHermiteSpline(t,y,d))   # the hook's push has just come to rest: leave from standstill
    return o
PATH=_path(); ss=lambda a,b,x:(lambda t:t*t*(3-2*t))(np.clip((x-a)/(b-a),0,1))
def cam5(t):
    t=min(max(t,119.),227.); return np.array([float(c(t)) for c in PATH])
def rest(t): v=cam5(t+SH); v[:2]+=(DX,DY); return v
NK=np.array([  # frame, look-at point on the wood x,y, height, looks down, turned left
(119,0,30.1/np.tan(np.radians(39.4)),30.1,39.4,0),
(128,-3.5,26.6,25.6,54.6,2.3),
(136,-10.6,18.2,22.6,68.2,6.5),
(143,-16.1,13.7,25.2,68.8,6),
(150,-16.0,6.7,29.3,65.4,2.8),
(160,-15.2,3.9,30.7,63.2,.6)],float)
def gaze(v): x,y,h,p,q=v; d=h/np.tan(np.radians(p)); q=np.radians(q); return np.array([x-d*np.sin(q),y+d*np.cos(q),h,p,np.degrees(q)])
def ungaze(v): x,y,h,p,q=v; d=h/np.tan(np.radians(p)); q=np.radians(q); return np.array([x+d*np.sin(q),y-d*np.cos(q),h,p,np.degrees(q)])
T1=174.
# r7 (QA B3): the path bends only between 137 and 174: the camera stays a little further right and draws back a little sooner, so the whole line is clear of x 940 from 149 on
BX=((137,0),(143,.75),(149,1.4),(155,1.05),(161,.6),(167,.2),(174,0)); BH=((139,0),(143,.45),(149,1.9),(155,1.5),(161,.9),(167,.3),(174,0))    # cm right, cm up
def bend(t): return [float(CubicHermiteSpline([p[0] for p in B],[p[1] for p in B],PchipInterpolator([p[0] for p in B],[p[1] for p in B]).derivative()([p[0] for p in B]))(t)) if B[0][0]<t<174 else 0. for B in(BX,BH)]
def _new():
    e=gaze(rest(T1)); e1=(gaze(rest(T1+.5))-gaze(rest(T1-.5))); t=np.append(NK[:,0],T1); o=[]
    for c in range(5):
        y=np.append(NK[:,c+1],e[c]); d=PchipInterpolator(t,y).derivative()(t); d[0]=0.; d[-1]=e1[c]; o.append(CubicHermiteSpline(t,y,d))
    return o
NEW=_new()
def cam(t):
    t=min(max(t,119.),203.)
    if t>=T1: x,y,h,p,yaw=rest(t)
    else:
        q=(t-119)/8; t=119+8*(2*q*q-q**3) if q<1 else t; v=[float(c(t)) for c in NEW]; b=bend(t); v[0]+=b[0]; v[2]+=b[1]; x,y,h,p,yaw=ungaze(v)
    p,q=np.radians(p),np.radians(yaw)
    fw=np.array([-np.sin(q)*np.cos(p),np.cos(q)*np.cos(p),-np.sin(p)]); r=np.array([np.cos(q),np.sin(q),0]); return np.array([x,y,h]),fw,r,np.cross(r,fw)
def P34(t):
    C,fw,r,u=cam(t); K=np.array([[F,0,W/2],[0,F,H/2],[0,0,1.]]); Rm=np.stack([r,-u,fw]); return K@np.hstack([Rm,(-Rm@C)[:,None]])
Hz=lambda t,z=0.:(lambda P:np.stack([P[:,0],P[:,1],P[:,3]+P[:,2]*z],1))(P34(t))           # (X,Y,1) on the plane Z=z -> screen
Hy=lambda t,y:(lambda P:np.stack([P[:,0],P[:,2],P[:,3]+P[:,1]*y],1))(P34(t))                 # (X,Z,1) on the upright plane Y=y -> screen
def proj(t,X): q=P34(t)@np.append(np.asarray(X,float),1.); return q[:2]/q[2],q[2]
def back(t,x,y): q=np.linalg.inv(Hz(t))@np.array([x,y,1.]); return q[:2]/q[2]
K119=(lambda b:(lambda k:np.array([[k,0,585*b+(W-941*b)/2-585*k],[0,k,560*b+(H-1672*b)/2-560*k],[0,0,1.]]))(b*1.05))(max(W/941,H/1672)*1.0005)   # hook picture (941 px) -> film frame 119
N2W=np.linalg.inv(Hz(119))@K119                         # hook picture -> table plane
LAPY=37.8; N2L=np.linalg.inv(Hy(119,LAPY))@K119         # hook picture -> upright plane of the laps
C2W=np.array([[1/R,0,X0],[0,-1/R,Y1],[0,0,1.]])         # wood canvas px -> cm
WORDS=(-31.+DX,-2.5+DY,12.8,2.1)
CUP=(-40.2+DX,10.9+DY,6.2,4.9)      # middle x,y, height, radius of the rim, cm
def rect(x,y,w,h,ih,iw): return np.array([[w/iw,0,x-w/2],[0,-h/ih,y+h/2],[0,0,1.]])   # image px -> cm, middle at x,y
def words():
    from PIL import Image,ImageDraw,ImageFont
    f=ImageFont.truetype('/System/Library/Fonts/Avenir Next.ttc',300,index=2); b=f.getbbox('100 din pehle'); m=20; i=Image.new('L',(b[2]-b[0]+2*m,b[3]-b[1]+2*m)); ImageDraw.Draw(i).text((m-b[0],m-b[1]),'100 din pehle',font=f,fill=255); a=np.asarray(i).astype(np.float32)/255
    k=WORDS[2]/(b[2]-b[0]); return a,np.array([[k,0,WORDS[0]-k*a.shape[1]/2],[0,-k,WORDS[1]+k*a.shape[0]/2],[0,0,1.]])
# ---------------- light: colour of the wood as RGB; base 120,84,67 -> gain
BASE=np.array([120,84,67.]); g=lambda *c:(np.array(c)/BASE)[::-1].astype(np.float32)     # BGR gain
W0,N1,D1,N2,D2,N3,EV=g(120,84,67),g(80,66,72),g(140,104,80),g(82,64,66),g(148,100,66),g(96,66,56),g(137,74,47)
TR=[(125,135),(135,146),(146,156),(156,171)]                          # rises and falls, each travels right to left
def travel(v):   # leftward way of a patch on the screen, px, at frame f
    c=np.cumsum([v(i) for i in range(119,229)]); return lambda f:float(np.interp(f,np.arange(119,229),c))
S2,S4=travel(lambda i:30),travel(lambda i:34*(1-ss(156,171,i)))
def grille(X,Y,off,deg):
    """squares 12 cm, bars 1.2 cm, edges 1 cm soft; 1 = light, 0 = in the shadow of a bar"""
    x=X+off+np.tan(np.radians(deg))*Y; y=Y+3.; b=lambda q:ss(.1,1.1,np.abs((q+6.6)%13.2-6.6)); return b(x)*b(y)
def light(f):
    """gain map at a quarter of the size"""
    h,w=H//4,W//4; yy,xx=np.mgrid[0:h,0:w]; px,py=xx*4+2.,yy*4+2.; Hi=np.linalg.inv(Hz(f)); d=Hi[2,0]*px+Hi[2,1]*py+Hi[2,2]; d=np.where(d*np.sign(d[-1,w//2])<1e-4,np.nan,d)
    c=back(f,W/2,H/2); X=np.nan_to_num((Hi[0,0]*px+Hi[0,1]*py+Hi[0,2])/d-c[0],nan=0.); Y=np.nan_to_num((Hi[1,0]*px+Hi[1,1]*py+Hi[1,2])/d-c[1],nan=0.); X=np.clip(X,-60,60); Y=np.clip(Y,-40,80)
    C,fw,_,_=cam(f); ppc=F*abs(fw[2])/C[2]                    # px per cm in the middle of the frame
    u=1-(px/W); u=np.clip(u+.10*(py/H-.5),-.05,1.05)          # 0 at the right edge, 1 at the left: the order in which light reaches the wood
    def st(col,off,deg,k): q=grille(X,Y,off/ppc,deg)[:,:,None]; return col*(1-k*(1-q)*np.array([.80,.94,1.05]))   # shadow slightly cool
    L=np.broadcast_to(W0,(h,w,3)).astype(np.float32)
    pool=np.clip(1.07-.00055*np.hypot(X*31+20,(Y-2)*22),.80,1.07)[:,:,None]
    new=[lambda:np.broadcast_to(N1,(h,w,3)),lambda:st(D1,S2(f),35,.27),lambda:np.broadcast_to(N2,(h,w,3)),lambda:st(EV*pool,S4(f),-30,.15*(1-ss(159,171,f)))]
    for (a,b),n in zip(TR,new):
        if f>a:
            sw=.55*(b-a); k=ss(0,1,(f-a-u*sw)/(b-a-sw))[:,:,None]; L=L*(1-k)+n()*k
            if f>=b: L=np.array(n(),np.float32)
    return cv2.resize(cv2.GaussianBlur(L.astype(np.float32),(0,0),2),(W,H),interpolation=cv2.INTER_CUBIC)
halton=lambda i,b:(lambda s:s(s,i,1/b))(lambda s,n,fr:0. if n==0 else (n%b)*fr+s(s,n//b,fr/b))
def speed(t): a,_=proj(t,[*back(t,W/2,H/2),0]); b,_=proj(t+1,[*back(t,W/2,H/2),0]); return float(np.hypot(*(b-a)))
def warp(a,M,inter=cv2.INTER_CUBIC): return cv2.warpPerspective(a,M,(W,H),flags=inter,borderMode=cv2.BORDER_CONSTANT,borderValue=0)
SLIDE={183.5:-22.,184:-19.,185:-15.4,186:-8.8,187:-3.8,188:-.9,188.74:0.}    # cm left of rest; 189 = the slap
def slide(t): return float(np.interp(t,list(SLIDE)+[189],list(SLIDE.values())+[0.])) if t>183.4 else None
class Block:
    def __init__(s):
        n=3.; c=np.zeros((int((Y1-Y0)*20),int((X1-X0)*20),3),np.uint8); yy,xx=np.mgrid[0:c.shape[0],0:c.shape[1]]; k=((xx/20//n+yy/20//n)%2)[:,:,None]; c[:]=np.where(k,(62,78,112),(74,92,130)); s.wood=c; s.wM=np.array([[1/20,0,X0],[0,-1/20,Y1],[0,0,1.]])
        q=lambda x,y:(int((x-X0)*20),int((Y1-y)*20)); cv2.circle(c,q(-12,17),26,(30,40,60),-1,cv2.LINE_AA); cv2.line(c,q(-2,12),q(-16,22),(150,170,200),3,cv2.LINE_AA); cv2.circle(c,q(-4,-3),80,(140,160,190),6,cv2.LINE_AA)
        s.txt,s.tM=words(); P=np.zeros((1672,941,4),np.float32); cv2.fillConvexPoly(P,np.array([[362,912],[638,912],[696,1440],[320,1440]]),(150,80,50,1)); cv2.fillConvexPoly(P,np.array([[385,1040],[612,1040],[622,1170],[382,1170]]),(250,240,235,1)); s.phone=P
        L=np.full((1672,941,3),(95,110,90),np.uint8); L[:,340:]=(130,110,100); L[:430,600:]=(45,55,75); cv2.circle(L,(590,470),120,(100,140,190),-1); cv2.circle(L,(100,470),120,(100,140,190),-1); s.laps=L
        s.sheet=np.zeros((213,148,4),np.float32); s.sheet[:]=(225,235,245,1); cv2.circle(s.sheet,(112,40),26,(40,30,210,1),4,cv2.LINE_AA); cv2.ellipse(s.sheet,(45,90),(48,30),0,0,360,(105,150,205,1),-1); s.sM=rect(-31+DX,-5.6+DY,14.8,21.3,213,148)
    def sample(s,t,jx,jy):
        J=np.array([[1,0,jx],[0,1,jy],[0,0,1.]]); T=J@Hz(t); lit=np.zeros((H,W,3),np.float32)
        if t<141: lit=warp(s.laps,J@Hy(t,LAPY)@N2L).astype(np.float32)
        one=warp(np.full(s.wood.shape[:2],255,np.uint8),T@s.wM,cv2.INTER_LINEAR).astype(np.float32)[:,:,None]/255; lit=lit*(1-one)+warp(s.wood,T@s.wM).astype(np.float32)*one
        wd=np.zeros((H,W),np.float32); em=np.zeros((H,W,3),np.float32)
        if t>136: wd=warp(s.txt,T@s.tM)*.92; lit*=(1-wd[:,:,None])
        if t<139: p=warp(s.phone,T@N2W); lit*=1-p[:,:,3:]; em=p[:,:,:3]*p[:,:,3:]
        if t>131:
            b,_=proj(t,[CUP[0],CUP[1],0]); r,d=proj(t,[CUP[0],CUP[1],CUP[2]]); w=CUP[3]*F/d; m=np.zeros((H,W),np.uint8); q=np.array([b+(-w*.47,0),b+(w*.47,0),r+(w*.97,0),r+(-w*.97,0)])+(jx,jy); cv2.fillConvexPoly(m,q.astype(np.int32),1); cv2.ellipse(m,tuple(int(v) for v in r),(int(w),int(w*.74)),0,0,360,2,-1); cv2.ellipse(m,tuple(int(v) for v in r),(int(w*.88),int(w*.63)),0,0,360,3,-1)
            for i,c in((1,(190,215,235)),(2,(190,190,190)),(3,(80,130,190))): lit[m==i]=c; wd[m==i]=0
        o=slide(t)
        if o is not None: p=warp(s.sheet,T@np.array([[1,0,o],[0,1,0],[0,0,1.]])@s.sM); a=p[:,:,3:]; lit*=1-a; wd*=1-a[:,:,0]; em=em*(1-a)+p[:,:,:3]*a
        return lit,wd,em,np.zeros_like(em)
def samples(f):
    if f==119: return 1
    if 183<f<189: return 44
    P=[(-3.3,32.6),(4.7,32.6),(4.6,16.4),(-3.2,16.4)] if f<138 else [(WORDS[0]-6.4,WORDS[1]),(WORDS[0]+6.4,WORDS[1]),(CUP[0]+CUP[3],CUP[1])]
    v=max([float(np.hypot(*(proj(f+.25,(*p,0))[0]-proj(f-.25,(*p,0))[0]))) for p in P]+[speed(f)/2 if f<203 else 1]); return int(np.clip(v*1.1,24 if 121<f<152 else 10,56))
WCOL=np.array([215,232,240],np.float32)
def render(S,f,n=None):
    n=n or samples(f); B=None
    for i in range(n):
        t=f if f==119 else f+((i+.5)/n-.5)*(.5 if f<122 or f>=183 else .25); s=S.sample(max(t,119.),halton(i+1,2)-.5 if n>1 else 0,halton(i+1,3)-.5 if n>1 else 0); B=list(s) if B is None else [a+b for a,b in zip(B,s)]
    lit,wd,em,ob=[b/n for b in B]; L=light(f); lw=L/np.maximum(EV,1e-3); lw=.85+.15*np.clip(L.mean(2,keepdims=True)/EV.mean(),0,1)+0*lw; tint=(L/L.mean(2,keepdims=True)); tint=1+(tint-1)*.25
    ref=W0 if f<137 else EV; q=L/ref; m=q.mean(2,keepdims=True); ob=ob*np.clip(m*(1+(q/m-1)*(.35 if f<137 else .10)),0,1.05 if f<137 else .97)      # things on the table: they get lighter and darker, the colour of the light is milder than on the wood
    im=lit*L+ob+wd[:,:,None]*WCOL*np.clip(lw*tint,.85,1.04)+em
    return S.post(im,f) if hasattr(S,'post') else im
def grid(S,fs,out,cols=5,w=300,n=None):
    t=[]
    for f in fs: q=cv2.resize(np.clip(render(S,f,n),0,255).astype(np.uint8),(w,w*16//9),interpolation=cv2.INTER_AREA); [cv2.putText(q,str(f),(8,30),0,.9,c,k,cv2.LINE_AA) for c,k in(((0,0,0),5),((255,255,255),2))]; t.append(q)
    while len(t)%cols: t.append(t[0]*0)
    cv2.imwrite(out,np.vstack([np.hstack(t[i:i+cols]) for i in range(0,len(t),cols)]),[cv2.IMWRITE_JPEG_QUALITY,90])
def video(S,out,a=120,b=204,crf='8',vf=''):
    p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','bgr24','-s',f'{W}x{H}','-r','30','-i','-','-vf',vf+'scale=out_color_matrix=bt709:in_range=pc:out_range=tv:flags=lanczos+accurate_rnd+full_chroma_int+full_chroma_inp','-c:v','libx264','-preset','medium','-crf',crf,'-pix_fmt','yuv420p','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709',out],stdin=subprocess.PIPE)
    for f in range(a,b): p.stdin.write(np.clip(render(S,f),0,255).round().astype(np.uint8).tobytes())
    p.stdin.close(); assert p.wait()==0
if __name__=='__main__':
    mode,what,out=sys.argv[1:4]
    if mode=='block': S=Block()
    else: from final import Final; S=Final()
    fs=[int(x) for x in sys.argv[4:]]
    if what=='sheet': grid(S,fs,out)
    elif what=='still': cv2.imwrite(out,np.clip(render(S,fs[0]),0,255).round().astype(np.uint8))
    else: video(S,out,*(fs or ()))
