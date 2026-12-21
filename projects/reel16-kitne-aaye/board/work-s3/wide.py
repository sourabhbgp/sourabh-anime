"""941x1672 still -> 1148x2039 frame: the right strip and the bottom come once from 2-ext-t1 (registered, light-matched), the same pixels under every state"""
import s32; from s32 import *
CW,CH,OY=1148,2039,110
X0,Y0=207,257; E=load('2-ext-t1.png'); R=load('st/reach.png'); wall=load('st/wall.png')
g=lambda z:cv2.cvtColor(np.clip(z,0,255).astype(np.uint8),cv2.COLOR_RGB2GRAY)
r=cv2.matchTemplate(g(R[Y0-OY+500:Y0-OY+1250,X0+400:X0+720]),g(E[520:1230,420:700]),cv2.TM_CCOEFF_NORMED); _,v,_,l=cv2.minMaxLoc(r); dx,dy=l[0]-20,l[1]-20; print('ext match',round(v,3),dx,dy)
C=np.zeros((CH,CW,3),np.float32); C[OY:OY+H,:W]=R
xs,ys=X0+dx,Y0+dy; big=np.zeros_like(C); have=np.zeros((CH,CW),np.float32); y1=min(CH,ys+E.shape[0]); x1=min(CW,xs+E.shape[1]); big[ys:y1,xs:x1]=E[:y1-ys,:x1-xs]; have[ys:y1,xs:x1]=1
known=np.zeros((CH,CW),np.float32); known[OY:OY+H,:W]=1; ov=have*known*(np.abs(big-C).max(2)<18)
ov[OY+DESK-14:OY+DESK+16]=0
for z in (slice(0,OY+DESK),slice(OY+DESK,CH)):                                            # slow light match, wall and desk apart, carried outward
    k=ov[z]; w=np.zeros_like(k); D=np.zeros_like(C[z])
    for sg,q in((40,1),(150,.01),(500,.0001)): w+=q*cv2.GaussianBlur(k,(0,0),sg); D+=q*cv2.GaussianBlur((C-big)[z]*k[...,None],(0,0),sg)
    big[z]+=D/np.maximum(w,1e-9)[...,None]
BG=big.copy(); L=OY+DESK
def fill(im,k):
    r=.2; sm=lambda z,sg:cv2.resize(cv2.GaussianBlur(cv2.resize(z,None,fx=r,fy=r,interpolation=cv2.INTER_AREA),(0,0),sg*r,borderType=cv2.BORDER_REFLECT),(im.shape[1],im.shape[0]),interpolation=cv2.INTER_LINEAR)
    n=0;d=0
    for sg,q in((30,1),(90,.01),(300,.0001)): n=n+q*sm(im*k[...,None],sg); d=d+q*sm(k,sg)
    return n/np.maximum(d,1e-12)[...,None]
# wall: one smooth plate; only the boy's shawl edge comes from the drawing
wk=np.zeros((L-4,CW),np.float32); wk[OY:,:W-4]=1; Cw=C.copy(); Cw[OY:L,:W]=wall[:DESK]; WP=fill(Cw[:L-4],wk); bw=big[:L-4]
fg=(np.abs(bw-WP).max(2)>=24).astype(np.uint8); fg[:,:W-8]=0; fg[have[:L-4]<.5]=0; fg[:OY+800]=0; fg=cv2.morphologyEx(fg,cv2.MORPH_OPEN,np.ones((3,3),np.uint8)); fg=feather(cv2.dilate(fg,np.ones((3,3),np.uint8)),1)[...,None]
BG[:L-4]=WP*(1-fg)+bw*fg
# desk: below the drawings a smooth carry-on of the plain desk
yb=OY+H-20; dk=np.zeros((CH-L-220,CW),np.float32); o=L+220; dk[:yb-o,:W-4]=1; dk[:1929-o-8]=np.maximum(dk[:1929-o-8],have[o:1929-8]); src=np.where((np.arange(CH)[:,None]<yb)[...,None]&(np.arange(CW)<W-4)[None,:,None],C,big)[o:]
DP=fill(src,dk); t=np.clip((np.arange(CH)-(yb-90))/80,0,1)[:,None,None]
u=np.maximum(t[o:],1-have[o:][...,None]); BG[o:]=BG[o:]*(1-u)+DP*u
mix=np.clip((np.arange(CH)-(yb-90))/80,0,1)[:,None]
M=np.zeros((CH,CW),np.float32); M[OY:,:W-5]=1; M=cv2.GaussianBlur(M,(0,0),2.2); M*=1-mix; M[:OY+4]=0
YY=np.clip((np.arange(CH)-OY)/40,0,1)[:,None]; M*=np.where(np.arange(CH)[:,None]<OY+40,YY,1)
def widen(im):
    c=np.zeros((CH,CW,3),np.float32); c[OY:OY+H,:W]=im; c[:OY,:W]=im[:1]; m=M.copy(); return BG*(1-m[...,None])+c*m[...,None]
if __name__=='__main__':
    for n in('reach','shut'): save(widen(load(f'st/{n}.png')),f'n/w-{n}.png')
