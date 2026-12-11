"""A1 v4 (v3 slam untouched to frame 23; cloud4 after; frames 54 to 61 are A2 under the gust, for dust12v4): was A1 v3: the SLAM. Foot hangs high, 3-frame accelerating fall, sole flat on f 18 (0.6 s), hit stop, dust ring, billows swallow the picture (cloud: anim/cloud3.py)."""
import sys; sys.path.insert(0,'anim')
from figlib import *
from air import *
from cloud4 import cloud, tau, ss, GY
D='anim/A1/'; R=D+'raw/'; N=62; H1=18; k=KW/941; yy,xx=np.mgrid[0:KH,0:KW].astype(np.float32); ky,kx=yy/k,xx/k
def g(n):
    return fitkey(load(up(R+n+'.png')))
def leg(p):
    p=p.copy(); r,g_,b=p[...,0],p[...,1],p[...,2]; gm=(g_>r*.80)&(r<150)&(g_>b*1.15)&(p[...,3]>200); p[...,1]=np.minimum(g_,np.maximum(r,b)); p[gm,:3]=p[gm,:3].max(1,keepdims=True)*np.array([1,.52,.32]); return p
key=fitkey(load(up(D+'key.png'))); gr=g('green'); z0=matte(gr)[...,3]>250; gr=affine_to(key,gr,nd.binary_erosion(z0,iterations=4).astype(np.float32)); qg=matte(gr); Ag=qg[...,3]
flat=premul(np.dstack([np.where(nd.minimum_filter(Ag,7)[...,None]<250,qg[...,:3],key),Ag]))
pl=affine_to(key,g('raw/plate') if False else g('plate'),((ky<900)&(kx>400)|(kx>860)).astype(np.float32))
# heel registration of each pose: lowest back corner of the sole
def heel(p):
    a=p[...,3]>128; ys,xs=np.where(a&(ky>1000)); return xs[ys>ys.max()-6].min(),ys.max()
h0=heel(flat); L={'flat':leg(flat)}
for n in ('air','heel','t16','t8'):
    p=premul(matte(g(n))); a=p[...,3]>128; ys,xs=np.where(a); bot=ys.max(); lo=xs[ys>bot-8*k]; hx=np.sort(xs[(ys>bot-60*k)])[:200].mean()
    hf=np.sort(np.where((flat[...,3]>128)&(yy>h0[1]-60*k))[1])[:200].mean()
    dx,dy=hf-hx,h0[1]-bot; print(n,'dx %.1f dy %.1f'%(dx,dy)); L[n]=warp(leg(p),1,1,dx if n!='air' else 0,dy,KW,KH)
Y1=np.mgrid[0:H,0:W].astype(np.float32)
# the key's own long shadow: ratio key / plate on the road
road=(ky>1150)&(Ag<30); rat=np.where(road[...,None],np.clip((key+3)/(pl+3),.3,1.05),1.0).mean(2); fillm=road.astype(np.float32); rat=nd.gaussian_filter(rat*fillm,8)/(nd.gaussian_filter(fillm,8)+1e-3); rat=np.where(ky>1150,rat,1); edge=np.clip((ky-1180)/40,0,1); rat=1-(1-np.clip(rat,.35,1))*edge
fol=np.clip((820-ky)/200,0,1)*((pl[...,1]>pl[...,2]*1.12)&(pl[...,0]<235)).astype(np.float32); fol=nd.gaussian_filter(fol,14); sway=Sway(pl,fol.astype(np.float32),6,2.4)
back=Stream(70,3,-1,120,(1.2,2.6),.7); midS=Stream(60,4,-1,240,(1.5,3.6),.8); bok=Bokeh(8,5,-1,240,(16,42),.2); cur=Curls(11,-1,1010,1420,170,.36); rays=Rays('right',.10)

CX,CY=.44*W,1378.
# grass: whips away from the foot and comes back. weight 0 at the roots, 1 at the tips
gr_m=((pl[...,1]>pl[...,2]*1.10)&(ky>640)&(ky<850)).astype(np.float32); gr_m*=1-((kx<96)|((kx>838)&(kx<892))); gr_m=nd.gaussian_filter(gr_m,5)*np.clip((848-ky)/150,0,1); tr_m=fol*np.clip((690-ky)/60,0,1)
po=1-nd.gaussian_filter((((kx>22)&(kx<112))|((kx>818)&(kx<912))).astype(np.float32),4); gr_m*=po*np.clip((ky-692)/40,0,1); tr_m*=po*np.clip((600-ky)/60,0,1)
def gust(im,f):
    if f<H1+1: return im
    x_=(kx-505)/380; u=(f-H1-1)/30-.10*np.abs(x_); u=np.maximum(u,0); w=np.where(u>0,np.clip(u/.07,0,1)*np.exp(-2.4*u)*np.cos(2*np.pi*1.25*u),0)*np.tanh(x_*1.6)
    dx=((64*gr_m+26*tr_m)*w).astype(np.float32); dy=(16*gr_m*np.abs(w)).astype(np.float32); return cv2.remap(im,xx-dx,yy-dy,cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE)
# calf and strap: one small jolt after the hit stop
def jolt(p,f):
    u=f-20; a=1. if u<=0 else np.exp(-u/2.6)*np.cos(u*1.25)
    if f<H1 or abs(a)<.03: return p
    c=np.exp(-(((kx-110)/120)**2+((ky-330)/190)**2)); st=np.exp(-(((kx-570)/110)**2+((ky-1095)/55)**2))
    dy=a*(17*c+7*st); dx=a*(-7*c); return cv2.remap(p,(xx-dx).astype(np.float32),(yy-dy).astype(np.float32),cv2.INTER_CUBIC,borderMode=cv2.BORDER_CONSTANT,borderValue=(0,0,0,0))
def A3(m): return np.vstack([np.float32(m),[0,0,1]])
def put(bg,Lp,M): return over(bg,np.clip(cv2.warpAffine(Lp,M[:2].astype(np.float32),(W,H),flags=cv2.INTER_CUBIC,borderMode=cv2.BORDER_CONSTANT,borderValue=(0,0,0,0)),0,255))
TOP=-425.; FALL={15:-395.,16:-322.,17:-192.}
def pose(f):
    """drawing, x px, height px (out px, up is minus), turn degrees (toe up +)"""
    if f<12: u=f/11; return 'air',-104+30*u,-372-22*ss(0,1,u)+5*np.sin(u*3.1),-2+2.5*u
    if f<15: u=(f-11)/3; return 'air',-74,-394+(TOP+394)*ss(0,1,u),.5+2.5*u
    if f in FALL: return {15:'air',16:'t16',17:'t8'}[f],{15:-60,16:-20,17:0}[f],FALL[f],{15:2,16:2,17:1}[f]
    return 'flat',0,0,0
heel_x=h0[0]+40.
def legM(C,x,y,deg,sq=1.):
    a=np.radians(-deg); c,s_=np.cos(a),np.sin(a); px,py=heel_x,float(h0[1]); q=W/KW
    return C@A3([[c,-s_,px-c*px+s_*py+x/q],[s_*sq,c*sq,py-s_*px*sq-c*sq*py+y/q]])
r_=np.random.default_rng(77); ST=[((-1 if i%2 else 1)*r_.uniform(60,900),r_.uniform(.0,.96),r_.uniform(350,1550),3+9*r_.random()**2.2,r_.uniform(0,6.28),r_.uniform(-14,14),r_.random(6)) for i in range(24)]
def stones(bg,t,back):
    for i,(vx,st,vy,r,ph,sp,rr) in enumerate(ST):
        if (i%3==0)!=back or t<=0: continue
        sd=np.sign(vx); x=CX+107+sd*(300+190*st)+vx*t; y=GY-2+12*rr[0]-vy*t+.5*3300*t*t
        if y>GY+90*rr[1]+6: continue
        a=ph+sp*t; pts=np.array([[x+r*(.7+.5*rr[j])*np.cos(a+j*1.047),y+r*(.6+.4*rr[j])*np.sin(a+j*1.047)] for j in range(6)]); v=np.array([vx,-vy+3300*t])/30*.35
        ov=bg.astype(np.float32); cv2.fillConvexPoly(ov,cv2.convexHull(np.round(np.vstack([pts,pts-v])*8).astype(np.int32)),(112,74,52),cv2.LINE_AA,3) if np.hypot(*v)>r*2 else None
        cv2.fillPoly(ov,[np.round(pts*8).astype(np.int32)],(88,58,42),cv2.LINE_AA,3); cv2.polylines(ov,[np.round((pts+[0,-1])[2:5]*8).astype(np.int32)],False,(255,214,132),2,cv2.LINE_AA,3); bg[:]=ov
def zoom(f): return 1.014+.006*f/(N-1)+.026*eout((f-H1+1)/11 if f>=H1 else 0)
A2F=None
def frame(f):
    global A2F
    if f>=54:
        if A2F is None: A2F=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i','out/clips2/A2.mp4','-frames:v','16','-vf','scale=in_color_matrix=bt709:in_range=tv','-f','rawvideo','-pix_fmt','rgb24','-'],capture_output=True).stdout,np.uint8).reshape(-1,H,W,3)
        return over(A2F[f-46].astype(np.float32),cloud.layer(f,'front'))
    t=f/30; z=zoom(f); s=W/KW*z; C=A3([[s,0,W*.46-.46*KW*s],[0,s,H*.66-.66*KH*s]])
    n,px,py,deg=pose(f); near=float(np.clip(1+py/430,0,1)); kl=1. if f>=H1 else .10+.30*near**2
    bg=cam(gust(sway.at(t,-1),f),z,.46,.66)
    rr=nd.gaussian_filter(rat,14*(1-near)) if f<H1 else rat
    r=cv2.warpAffine(rr.astype(np.float32),(C@A3([[1,0,px],[0,1,-py*.30]]))[:2].astype(np.float32),(W,H),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE); bg=bg*(1-(1-r)*kl)[...,None]
    rays.draw(bg,t); back.draw(bg,t); cur.draw(bg,t,1.)
    # shadow right under the sole: small and soft while he hangs, snaps dark and wide on the hit
    sw,sh_,sa=(345,17,.62) if f>=H1 else (190+120*near,34-12*near,.26+.26*near); cs=sa*np.exp(-(((Y1[1]-(582+px))/sw)**4+((Y1[0]-GY+10)/sh_)**2)); bg=bg*(1-cs[...,None])
    T_=tau(f)
    if f>=H1: L_=cloud.layer(f,'back'); bg=over(bg,L_); stones(bg,(f-H1+.4)/30,True)
    if f in (16,17):                                       # the smear: the fall drawn as a streak behind the sharp foot
        ln={16:130,17:300}[f]; k_=64; acc=np.zeros((H,W,4),np.float32); wt=0
        for i in range(k_): w_=1-.95*i/k_; acc+=w_*np.clip(cv2.warpAffine(L[n],legM(C,px,py-ln*i/(k_-1),deg)[:2].astype(np.float32),(W,H),flags=cv2.INTER_LINEAR),0,255); wt+=w_
        acc/=wt; acc[...,:]=np.clip(acc*1.25,0,255); lead=np.clip(cv2.warpAffine(L[n],legM(C,px,py,deg)[:2].astype(np.float32),(W,H),flags=cv2.INTER_CUBIC),0,255); bg=over(bg,acc); bg=over(bg,lead*{16:.92,17:.80}[f])
    else:
        sq=1.
        if f>=H1: u=f-20; sq=1-.016*(1 if u<=0 else np.exp(-u/2.6)*np.cos(u*.9))
        bg=put(bg,jolt(L[n],f),legM(C,px,py,deg,sq))
    if f>=H1: bg=over(bg,cloud.layer(f,'front')); stones(bg,(f-H1+.4)/30,False)
    midS.draw(bg,t); bok.draw(bg,t)
    return bg
if __name__=='__main__':
    if len(sys.argv)>1: strip([frame(int(x)) for x in sys.argv[1].split(',')],D+(sys.argv[2] if len(sys.argv)>2 else 'test4.png'),cols=7,w=300)
    else: encode(N,frame,'out/clips2/A1v4.mp4',4)
