"""A1: 0 to 1.8 + 8 frames tail handle = 62 frames (no head handle). One foot: low over the road, heel f 18 (0.6, the drum), flat f 33 (1.1), toes settle. Dust bursts, climbs and fills upward into A2."""
import sys; sys.path.insert(0,'anim')
from figlib import *
from air import *
D='anim/A1/'; R=D+'raw/'; N=62; H1,H2=18,31; k=KW/941; yy,xx=np.mgrid[0:KH,0:KW].astype(np.float32); ky,kx=yy/k,xx/k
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
CX,CY=.44*W,1378.; b1=Burst(21,CX-150,CY,130,1.0,wind=-60,n=170); b2=Burst(22,CX+30,CY,330,1.15,wind=-80,n=330); b1.k=.8
class Rise:
    """dust thrown up by the stamp: soft gold clouds and grains that climb the whole picture"""
    def __init__(s,seed):
        r=np.random.default_rng(seed); s.c=[(r.uniform(.05,.98)*W,r.uniform(0,.5),r.uniform(620,1700),r.uniform(140,320),r.uniform(0,.35),i%6,r.uniform(-60,10)) for i in range(26)]; s.sp=b2.sp
        s.g=[(r.uniform(.1,.95)*W,r.uniform(500,1900),r.uniform(1.4,3.6),r.uniform(0,.35),r.uniform(0,6)) for i in range(240)]
    def draw(s,f,t,ka=1,gr=True):
        if t<0: return
        for x0,d,v,R0,dl,i,wx in s.c:
            u=t-dl
            if u<=0: continue
            q=1-np.exp(-1.5*u); x=x0+wx*u*1.6; y=CY+10-v*q*.95; R=R0*(.45+.8*q); a=ka*.46*min(1,u/.18)*np.exp(-max(0,u-.6)*.6)
            W2,H2=int(R*2),int(R*1.7); m=np.asarray(Image.fromarray((s.sp[i]*255).astype(np.uint8)).resize((W2,H2),Image.BILINEAR)).astype(np.float32)/255*a
            X0,Y0=int(x-W2/2),int(y-H2/2); a0,a1,c0,c1=max(0,-Y0),min(H2,H-Y0),max(0,-X0),min(W2,W-X0)
            if a0>=a1 or c0>=c1: continue
            m=m[a0:a1,c0:c1,None]; z=f[Y0+a0:Y0+a1,X0+c0:X0+c1]; f[Y0+a0:Y0+a1,X0+c0:X0+c1]=z*(1-m)+np.array([250,206,132])*m
        for x0,v,r,dl,ph in (s.g if gr else ()):
            u=t-dl
            if u<=0: continue
            q=1-np.exp(-1.6*u); x=x0+(x0-CX)*.15*q-40*u+8*np.sin(ph+2*u); y=CY-v*q; spot(f,x,y,r,.85*min(1,u/.1)*np.exp(-max(0,u-.8)),np.array([255,220,140]))
rise=Rise(5)
def A3(m): return np.vstack([np.float32(m),[0,0,1]])
def put(bg,Lp,M): return over(bg,np.clip(cv2.warpAffine(Lp,M[:2].astype(np.float32),(W,H),flags=cv2.INTER_CUBIC,borderMode=cv2.BORDER_CONSTANT,borderValue=(0,0,0,0)),0,255))
def pose(f):
    """drawing, x, y offset in 941 px"""
    if f<H1: u=f/H1; e=1-(1-u)**1.25; return 'air' if f<H1-2 else 'heel',-235*(1-e),-58*(1-u)**1.0*(1+.25*np.sin(np.pi*u))
    for a,n in((23,'heel'),(27,'t16'),(H2,'t8')):
        if f<a: return n,0,0
    return 'flat',0,0
def frame(f):
    t=f/30; z=1.014+.02*f/(N-1); sx,sy=shake(f,[H1],2.2); sx*=.0; sy*=.0      # his note: no shakes
    s=W/KW*z; C=A3([[s,0,W*.46-.46*KW*s],[0,s,H*.66-.66*KH*s]])
    n,px,py=pose(f); kx_=float(np.clip(1+py/70,.15,1))
    bg=cam(sway.at(t,-1),z,.46,.66); r=cv2.warpAffine(rat.astype(np.float32),(C@A3([[1,0,px*k],[0,1,0]]))[:2].astype(np.float32),(W,H),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE); bg=bg*(1-(1-r)*kx_)[...,None]
    rays.draw(bg,t); back.draw(bg,t); cur.draw(bg,t,1+.5*np.exp(-max(0,f-H1)/14)*(f>=H1))
    cs=.5*kx_*np.exp(-(((Y1[1]-(CX-20+px*W/941))/(330))**4+((Y1[0]-CY-4)/(16+20*(1-kx_)))**2)); bg=bg*(1-cs[...,None])
    if f>=H1: b1.draw(bg,(f-H1)/30,0,0,'back')
    if f>=H2: b2.draw(bg,(f-H2)/30,0,0,'back')
    rise.draw(bg,(f-H1-2)/30,1,False)
    sq=1
    if f>=H2 and f<H2+6: sq=1-.006*np.exp(-(f-H2)/2.0)
    M=C@A3([[1,0,px*k],[0,sq,py*k+h0[1]*(1-sq)]]); bg=put(bg,L[n],M)
    if f>=H1: k0=b1.k; b1.k=.3; b1.draw(bg,(f-H1)/30,0,0,'front'); b1.k=k0
    if f>=H2: b2.k=.3; b2.draw(bg,(f-H2)/30,0,0,'front'); b2.k=1
    rise.draw(bg,(f-H1-2)/30,.45); midS.draw(bg,t); bok.draw(bg,t)
    return bg
if __name__=='__main__':
    if len(sys.argv)>1: strip([frame(int(x)) for x in sys.argv[1].split(',')],D+'test.png',cols=5,w=420)
    else: encode(N,frame,'out/clips2/A1.mp4',3)
