"""S1-05h r7 (film 592 to 668; here film - 6, 8 spare): his hands are carried up with the bat, hold it, it slides out, they sink back in steps; a thumb and four fingers in every drawing. Run from the project root: strip <out> <frames> [h] [box] | write"""
import sys; A_=sys.argv[:]; sys.argv=['x','none']; sys.path.insert(0,'video/s1r2/workB'); import r3_05h as o
from r3_05h import *
D='video/s1r6/workB/'; D7='video/s1r7/workB/'; S=lambda n,i:cv2.imwrite(D+n,np.asarray(i).clip(0,255).round().astype(np.uint8)); EL=lambda n:cv2.getStructuringElement(2,(n,n))
hm=rd(D+'in/hm-full.png'); w=np.clip((np.arange(H)-742)/18.,0,1)[:,None,None]; HM=A*(1-w)+hm*w; DB=(0,731,941,1672)
def drawn(n,arm):
    x,y,X,Y=DB; s=cv2.resize(rd((D7 if os.path.exists(D7+f'out/{n}.png') else D)+f'out/{n}.png'),(X-x,Y-y),interpolation=cv2.INTER_AREA); b=HM[y:Y,x:X]; still=(1-arm[y:Y,x:X]).astype(np.uint8); still[:40]=0
    cc,M=cv2.findTransformECC(g(b),g(s),np.eye(2,3,dtype=np.float32),cv2.MOTION_AFFINE,(3,300,1e-7),still,5); s=cv2.warpAffine(s,M,(X-x,Y-y),flags=cv2.INTER_CUBIC|cv2.WARP_INVERSE_MAP,borderMode=cv2.BORDER_REPLICATE); k=(still>0)&(np.abs(s-b).max(2)<24); off=np.median((b-s)[k],0); print(n,'ecc %.4f'%cc,M[:,2].round(2),off.round(1)); q=HM.copy(); q[y:Y,x:X]=s+off
    sk=lambda i:(i[...,2]>235)&(i[...,0]<118)&(i[...,1]>140)&(i[...,1]<172); d=np.median(HM[900:1200][sk(HM[900:1200])],0)-np.median(q[900:1200][sk(q[900:1200])],0); e=np.exp(-((q-np.median(q[900:1200][sk(q[900:1200])],0))**2).sum(2)/(2*26**2))[:,:,None]; return q+d*e
P=lambda *p:cv2.fillPoly(np.zeros((H,Wd),np.uint8),[np.int32(p)],1)
def skin(q): k=((q[...,2]-q[...,0]>96)&(q[...,2]>160)&(q[...,2]-q[...,1]>62)).astype(np.uint8); return cv2.morphologyEx(k,cv2.MORPH_OPEN,K(3))
def wood(q): return ((q[...,2]>165)&(q[...,2]-q[...,1]<62)&(q[...,2]-q[...,0]>15)).astype(np.uint8)
o.SEED[:]=[q for q in o.SEED if not (1030<q[0]<1090 and 600<q[1]<620)]      # the gap between the old big arm and the shirt is gone
ARM=P((60,905),(880,905),(880,1330),(60,1330)); ST={}; o.SEED[:]=o.SEED; FRT={}
# one body for every frame: his clothes without hands (nohands) below y 731; each hand state is only a layer of two arms with their ink line
NH=drawn('nohands',ARM); NW=NH.copy()
def seam(a,b,y0,y1):
    """a above, b below, joined along the line where the two drawings agree best"""
    c=G(np.abs(a-b).max(2),1.5)[y0:y1]**1.5+.3; D_=c.copy(); n=y1-y0
    for x in range(1,Wd): q=np.pad(D_[:,x-1],1,constant_values=1e9); D_[:,x]+=np.minimum(np.minimum(q[:-2]+.4,q[1:-1]),q[2:]+.4)
    y=int(np.argmin(D_[:,-1])); m=np.zeros((H,Wd),np.float32)
    for x in range(Wd-1,-1,-1):
        m[y0+y:,x]=1
        if x: lo=max(0,y-1); y=lo+int(np.argmin(D_[lo:y+2,x-1]))
    print('seam cost',D_[:,-1].min()/Wd); m=G(m,1.2)[:,:,None]; return a*(1-m)+b*m
NH=seam(A,NH,736,950); FN=fg(NH); ZW=P((330,900),(600,900),(600,1300),(330,1300))
FO=fg(drawn('o1',ARM))
for k,n in (('G1','g1'),('U0','u0'),('U1','u1'),('V2','v2'),('V3','v3'),('O1','o1'),('O2','o2'),('M','mn'),('C1','e1n'),('C2','e2n')):
    r=HM if n is None else drawn(n,ARM); fgr=fg(r); fgr[:,:240]=FO[:,:240] if k=='V3' else fgr[:,:240]          # the wall; V3: left of his arm as in o1, its own ink line has a gap
    yel=(r[...,1]>140)&(r[...,0]<60)
    s=skin(r)*ARM*(1-fgr); s[yel]=0; m_,l,t,_=cv2.connectedComponentsWithStats(s); big=cv2.dilate(np.isin(l,[i for i in range(1,m_) if t[i,4]>2500]).astype(np.uint8),EL(13)); s=np.isin(l,[i for i in range(1,m_) if t[i,4]>2500 or (t[i,4]>60 and (big[l==i]>0).any() and np.median((r[...,2]-r[...,1])[l==i])>80)]).astype(np.uint8)
    s=cv2.morphologyEx(s,cv2.MORPH_CLOSE,EL(9)); m_,l,t,_=cv2.connectedComponentsWithStats(1-s,connectivity=4); s[np.isin(l,[i for i in range(1,m_) if t[i,4]<700])]=1          # nails and finger lines belong to the hand
    if k[0] in 'MOC': s=np.maximum(s,cv2.dilate(s,EL(13))*(FN==0)*(r[...,2]>135)*(r[...,2]-r[...,0]>45)).astype(np.uint8)          # nail tips at the ink line
    s0=s.copy(); ink=(r.max(2)<(60 if n and n[0] in 'guv' else 80)).astype(np.uint8); s=np.maximum(cv2.dilate(s,EL(5 if n and n[0] in 'guv' else 3)),cv2.dilate(s,EL(9))*ink*(1-yel.astype(np.uint8))); s=np.maximum(s*(1-FN),np.maximum(s*(1-fgr),cv2.dilate(s,EL(7))*(1-fgr)*FN*(1-yel))).astype(np.uint8); wn=cv2.dilate(fgr,EL(11)); out=(FN>0)&(s0==0); lost=out&(wn==0); s[lost]=0; ln=lost&(cv2.dilate(s0,EL(7))>0); r=r.copy(); r[ln]=(26,20,24); s[ln]=1          # beside his own shirt in the drawing, free in the film: only the ink line
    s=cv2.morphologyEx(s,cv2.MORPH_CLOSE,EL(3)); s[(FN>0)&(cv2.dilate(s0,EL(7))==0)]=0; m=G(s,.8)[:,:,None]; q=NH*(1-m)+r*m
    if n and n[0] in 'guv': FRT[k]=m[:,:,0]*G(ZW,2)
    a=np.maximum(G(1-FN,.8),m[:,:,0])[:,:,None]; ST[k]=(q,a); S('../../s1r7/workB/'+f'out/F-h{k}.png',q*a+R0*(1-a))
#       holds | carried up with the bat | ... he does not let go, the wood creeps, then slides | upper fingers off | only the tips | empty, still high | sinking | down | closing on nothing
HAND=[(0,'G1'),(588,'U0'),(590,'U1'),(600,'V2'),(602,'V3'),(604,'O1'),(607,'O2'),(610,'M'),(627,'C1'),(633,'C2')]
RP=np.float64([(580,66),(586,90),(588,117),(590,143),(592,154),(594,175),(596,215),(598,285),(600,390),(602,505),(604,625),(608,880),(612,1150),(616,1430),(620,1720),(640,3200)])
from scipy.interpolate import PchipInterpolator as PI; RI=PI(RP[:,0],RP[:,1])
def rise(f): return {586:90.,587:90.,588:117.,589:117.}.get(f) or float(RI(f))          # carried up together: bat and hands on the same steps, no slip
ez=lambda a:a*a*(3-2*a)
def fn(f):
    k=st(HAND,f); dy=breath(f); q,a=ST[k]
    if abs(dy)>.01: T=np.float32([[1,0,0],[0,1,dy]]); w=lambda i:cv2.warpAffine(i,T,(Wd,H),flags=cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE); q=q*(1-wb)+w(q)*wb; a=(a*(1-wb)+w(a[:,:,0])[:,:,None]*wb).clip(0,1)
    im=q*a+R0*(1-a); s=rise(f)
    if s<1640:
        u=ez(min(1,max(0,(f-604)/18.))); th=np.deg2rad(1.5*u); c,n=np.cos(th),np.sin(th); px,py=466.,760.          # free of his hands it swings a little in Papa's fist
        T=np.float32([[c,-n,px-c*px+n*py-10*u],[n,c,py-n*px-c*py-s]]); p=np.dstack([o.wood*BM[:,:,None],BM]); p=cv2.warpAffine(p,T,(Wd,H),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_CONSTANT); v=max(1,int(round(.28*(rise(f+.5)-rise(f-.5))))); p=cv2.blur(p,(1,v)) if v>1 else p; al=p[:,:,3:]; fr=FRT.get(k)
        if fr is not None: sh=G(np.roll(np.roll(fr,7,0),2,1),2.2)*(1-fr); p[:,:,:3]*=1-.2*sh[:,:,None]
        i0=im.copy(); im=im*(1-al)+p[:,:,:3]
        if fr is not None: im=im*(1-fr[:,:,None])+i0*fr[:,:,None]
    return sharp(cam(im,1+.03*(f-586)/85.,466,640))
if __name__=='__main__':
    if A_[1]=='strip': strip(fn,[int(x) for x in A_[3].split(',')],A_[2],int(A_[4]) if len(A_)>4 else 640,eval(A_[5]) if len(A_)>5 else None)
    else: p='video/s1r7/S1-05h-r7.mp4'; assert not os.path.exists(p); write(p,586,671,fn)
