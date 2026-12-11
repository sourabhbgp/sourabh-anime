"""A10x: the bag swing at the walk's own size (one bag, one arc, on ones), landing on f 29 (26.1), 12-frame dissolve f 40 to 51 (middle 26.65), then the whole model walk to f 187 (its frame 0 = f 42).
t_abs = 25.4+(f-8)/30. Run layers.py first."""
import sys, pickle; sys.path.insert(0,'anim')
ARGV=sys.argv[1:]
from figlib import *
from air import *
from scipy.interpolate import PchipInterpolator as PC
from PIL import ImageDraw, ImageFont, ImageFilter
D='anim/A10x/'; N=188; W0,D0,DL=42,40,12; HIT=29; WIND=-1; q=W/941
Z=np.load(D+'layers.npz'); L={k:Z[k] for k in Z.files}; JN=pickle.load(open(D+'joints.pkl','rb'))
MW=np.memmap('/private/tmp/claude-501/s/795538347887/scratchpad/w.raw',np.uint8,'r').reshape(-1,H,W,3)
# ---- light: one gentle curve per channel for the whole shot (A10's lane is brighter in the middle tones; blacks stay black)
X0=[0,16,60,110,145,185,220,255]
CUR=[PC(X0,[0,16,70,140,176,206,239,255]),PC(X0,[0,15,66,127,161,197,226,255]),PC(X0,[0,15,62,114,150,196,236,255])]
LUT=np.stack([c(np.arange(256)) for c in CUR],-1).astype(np.float32)
def grade(a):
    a=np.clip(a,0,255)
    i=a.astype(np.uint8) if a.dtype!=np.uint8 else a
    if a.dtype==np.uint8: return np.stack([LUT[:,c][i[...,c]] for c in range(3)],-1)
    j=np.minimum(i+1,255); fr=a-i; return np.stack([LUT[:,c][i[...,c]]*(1-fr[...,c])+LUT[:,c][j[...,c]]*fr[...,c] for c in range(3)],-1).astype(np.float32)
# ---- the arc
T_=dict(sw0=9,sw05=13.5,sw12=16.6,sw1=16.2,sw15=19.0,sw17=20.8,sw2=23.0,sw22=25.0,sw25=27.0)
if 'sw12' in JN: T_.update(sw1=15.6,sw12=17.4,sw15=19.2)
ks=sorted([k for k in JN],key=lambda k:T_[k]); tk=np.array([T_[k] for k in ks],float)
J=np.array([JN[k] for k in ks])                 # S,E,F per drawing, px
KN=np.array([557,606.])*q                         # the bag's neck when it rests on the shoulder
ang=lambda v: np.unwrap(np.arctan2(v[:,1],v[:,0])); ln=lambda v: np.hypot(v[:,0],v[:,1])
U=J[:,1]-J[:,0]; V=J[:,2]-J[:,1]; aU,aV=ang(U),ang(V); aV=aV+2*np.pi*np.round((aU[0]-aV[0])/(2*np.pi))
sp=lambda y: PC(np.r_[-50,tk,60],np.concatenate([[y[0]],y,[y[-1]]]),axis=0)
Sx,fU,fV,lU,lV=sp(J[:,0]),sp(aU),sp(aV),sp(ln(U)),sp(ln(V))
def joints(f):
    S=Sx(f); E=S+lU(f)*np.array([np.cos(fU(f)),np.sin(fU(f))]); F=E+lV(f)*np.array([np.cos(fV(f)),np.sin(fV(f))])
    d=8*q*np.sin(np.clip((f-5)/5,0,1)*np.pi)             # small dip before the swing
    u=float(ease((f-24.5)/3.)); F2=F*(1-u)+(KN+np.array([-6,-2])*q)*u
    return S,E+[0,d*.5],F2+[0,d]
# bag angle: 0 = hanging straight down, 90 = straight out to the right
REST=0.
PH=PC([-50,6,10,13,15,17,18.5,20,21.5,23,24.5,25.5,26.5,27.5,28.3,29,60],[4,4,1,-5,-3,9,24,44,68,92,108,108,100,82,60,27,27])
BASE=27.0
def phi(f):
    if f<HIT: return float(PH(f))
    g_=f-HIT; return 27+7*np.exp(-g_/4.2)*abs(np.sin(g_*np.pi/7.))
SW_IDLE=lambda f: 1.4*np.sin(f*.33)*(1-ease((f-28)/10))
def rigid(p0,p1,s0,s1):
    """affine taking segment p0,p1 to s0,s1 (rotation, length along it, width kept)"""
    p0,p1,s0,s1=map(np.asarray,(p0,p1,s0,s1)); a,b=p1-p0,s1-s0; la,lb=np.hypot(*a),np.hypot(*b); a,b=a/la,b/lb; Ra=np.array([a,[-a[1],a[0]]]); Rb=np.array([b,[-b[1],b[0]]]).T
    M=Rb@np.diag([lb/la,1.])@Ra; return M,s0-M@p0
yy,xx=np.mgrid[0:H,0:W].astype(np.float32)
def arm(f):
    """nearest drawing, bent a little at shoulder and elbow to the arc; returns layer and the fist"""
    S,E,F=joints(f); i=int(np.argmin(np.abs(tk-f))); n=ks[i]; s,e,fz=[np.asarray(v) for v in JN[n]]
    M1,t1=rigid(S,E,s,e); M2,t2=rigid(E,F,e,fz)
    x0,x1,y0,y1=440,W,400,1300; X_,Y_=xx[y0:y1,x0:x1],yy[y0:y1,x0:x1]
    u2=(F-E)/np.hypot(*(F-E)); u1=(E-S)/np.hypot(*(E-S)); bis=u1+u2; bis=bis/max(np.hypot(*bis),1e-3); dd=(X_-E[0])*bis[0]+(Y_-E[1])*bis[1]
    if np.dot(u1,u2)<-.2:          # sharply bent elbow: split by which bone is nearer
        def dist(p,r): 
            v=r-p; tt=np.clip(((X_-p[0])*v[0]+(Y_-p[1])*v[1])/(v@v),0,1); return np.hypot(X_-p[0]-tt*v[0],Y_-p[1]-tt*v[1])
        dd=dist(S,E)-dist(E,F)
    w=1/(1+np.exp(-dd/(9*q))); w=w.astype(np.float32)
    ax,ay=M1[0,0]*X_+M1[0,1]*Y_+t1[0],M1[1,0]*X_+M1[1,1]*Y_+t1[1]; bx,by=M2[0,0]*X_+M2[0,1]*Y_+t2[0],M2[1,0]*X_+M2[1,1]*Y_+t2[1]
    out=np.zeros((H,W,4),np.float32); out[y0:y1,x0:x1]=cv2.remap(L['arm_'+n],(ax*(1-w)+bx*w).astype(np.float32),(ay*(1-w)+by*w).astype(np.float32),cv2.INTER_CUBIC,borderMode=cv2.BORDER_CONSTANT,borderValue=(0,0,0,0)); return np.clip(out,0,255),F,n
def bag(f,at):
    ph=phi(f)+SW_IDLE(f); g_=f-HIT; sq=.05*np.exp(-g_/2.6)*np.cos(g_/1.5) if g_>=0 else 0
    th=np.radians(-(ph-BASE)); R=np.array([[np.cos(th),-np.sin(th)],[np.sin(th),np.cos(th)]])@np.diag([1+sq,1-sq]); t=at-R@KN
    return np.clip(cv2.warpAffine(L['BAG'],np.float32([[R[0,0],R[0,1],t[0]],[R[1,0],R[1,1],t[1]]]),(W,H),flags=cv2.INTER_CUBIC,borderMode=cv2.BORDER_CONSTANT,borderValue=(0,0,0,0)),0,255)
def man(f):
    if f<HIT:
        a,F,n=arm(f); B=bag(f,F); L_=over4(L['bodylo' if n in('sw0','sw05') else 'body'],B); L_=over4(L_,a)
    else:
        e=float(ease((f-HIT-8)/5)); L_=over4(L['kb'],bag(f,KN)); L_=L_*(1-e)+L['man']*e if e>0 else L_
    # weight: he leans a touch away from the flying bag, sinks when it lands; feet stay planted
    lean=-7*q*np.exp(-((f-21)/5.)**2)+5*q*np.exp(-((f-31)/3.5)**2); g_=f-HIT; dip=(9*q*np.exp(-g_/3.6)*np.sin(min(g_+1,9)*np.pi/6.) if g_>=0 else 2*q*np.sin(f*.22)*(1-ease((f-20)/8)))
    wy=np.clip((1500*q-yy)/(560*q),0,1); wy=wy*wy*(3-2*wy); wx=np.clip((1500*q-yy)/(1000*q),0,1.1)
    # left bag sways from his left fist
    th=np.radians(1.3*np.sin(f*.21)+(1.6*np.exp(-g_/9)*np.sin(g_*.55) if g_>0 else 0))*(1-ease((f-D0)/8)); wb=np.clip((250*q-xx)/(16*q),0,1)*np.clip((yy-1035*q)/(50*q),0,1)
    dx=lean*wx+wb*th*(yy-1035*q); dy=dip*wy-wb*th*(xx-240*q)*.0
    return np.clip(cv2.remap(L_,(xx-dx).astype(np.float32),(yy-dy).astype(np.float32),cv2.INTER_CUBIC,borderMode=cv2.BORDER_CONSTANT,borderValue=(0,0,0,0)),0,255)
def over4(a,b): k_=1-b[...,3:]/255; return a*k_+b
# ---- air, push, text
FX,FY=.49,.31
def push(img,f):
    s=1.0+.026*f/(N-1); return np.clip(cv2.warpAffine(img,np.float32([[s,0,W*FX*(1-s)],[0,s,H*FY*(1-s)]]),(W,H),flags=cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE),0,255)
back=Stream(80,3,WIND,110,(1.2,2.7),.75); midS=Stream(60,4,WIND,230,(1.5,3.8),.8); bok=Bokeh(8,5,WIND,230,(18,46),.10,y=(700,1900)); cur=Curls(11,WIND,1180,1800,150,.22); rays=Rays('left',.20)
lv=Leaves(np.load('anim/leaf.npy'),[('f',.35,1160,1080,-235,62,50,4,.3),('f',2.0,1160,1230,-200,62,62,5,2.),('f',.7,200,-60,-34,150,38,4,.7),('f',3.6,1160,1120,-230,70,52,4,1.1)])
TS,TX,TY=68,484,352
def text_layer():
    fo=ImageFont.truetype('anim/S2-05/baloo2-latin-800.woff2',TS); s='100K. Thank you.'; b=fo.getbbox(s); x=TX-(b[0]+b[2])/2; y=TY-(b[1]+b[3])/2
    sha=Image.new('RGBA',(W,H),(50,28,20,0)); ImageDraw.Draw(sha).text((x,y+2),s,font=fo,fill=(50,28,20,255),stroke_width=3,stroke_fill=(50,28,20,255)); sha=sha.filter(ImageFilter.GaussianBlur(5))
    im=Image.new('RGBA',(W,H),(0,0,0,0)); im.alpha_composite(sha); ImageDraw.Draw(im).text((x,y),s,font=fo,fill=(244,231,200,255)); t=Image.new('L',(W,H)); ImageDraw.Draw(t).text((x,y),s,font=fo,fill=255); return premul(np.asarray(im).astype(np.float32)),np.asarray(t)
TXT,TM=text_layer()
def pic(f):
    if f<D0: return over(L['bg'],man(f))
    a=MW[min(max(f-W0,0),145)].astype(np.float32)
    if f>=D0+DL: return a
    u=float(ease((f-D0+1)/(DL+1))); return over(L['bg'],man(f))*(1-u)+a*u
def frame(f,text=True):
    t=f/30; o=push(grade(pic(f)),f)
    rays.draw(o,t); back.draw(o,t); cur.draw(o,t,.8); midS.draw(o,t); lv.draw(o,t,'f'); bok.draw(o,t)
    a=float(ease((f-71)/12))
    if a>0 and text: o=over(o,TXT*a)
    return o
if __name__=='__main__':
    ys,xs=np.where(TM>0); print('text box',xs.min(),xs.max(),ys.min(),ys.max())
    if ARGV: strip([frame(int(x)) for x in ARGV[0].split(',')],ARGV[1] if len(ARGV)>1 else D+'test.png',cols=6,w=420)
    else: encode(N,frame,'out/clips2/A10x.mp4',3)
