# lean singles, code only: stray needle tip out (4), needle knobs up (close), his skin to the approved scene 4 tone
import os,cv2,numpy as np
os.chdir('/Users/sourabh/Desktop/sourabh-anime/projects/reel16-kitne-aaye/board/refs/s4'); S='/private/tmp/claude-501/s/297108560245/scratchpad/'
def grey(f,box,d=5):
    x0,y0,x1,y1=box; r=f[y0:y1,x0:x1].astype(int); m=np.zeros(f.shape[:2],np.uint8); m[y0:y1,x0:x1]=((r.max(2)-r.min(2)<34)&(r.min(2)>118))*255
    return cv2.dilate(m,np.ones((2*d+1,2*d+1),np.uint8))
a=cv2.imread('lean4-t1.png'); m=grey(a,(505,900,552,945),5); a=cv2.inpaint(a,m,5,cv2.INPAINT_TELEA); cv2.imwrite('lean4-t1b.png',a)
c=cv2.imread('lean-close-t1.png'); K=8; big=cv2.resize(c,None,fx=K,fy=K,interpolation=cv2.INTER_CUBIC); q=lambda P:np.array([[int(x*K),int(y*K)] for x,y in P],np.int32)
DK=tuple(int(v) for v in np.median(c[694:700,540:570].reshape(-1,3),0)); LT=tuple(int(v) for v in np.median(c[722:732,478:488].reshape(-1,3),0)); print('teal dark, light (BGR)',DK,LT)
cv2.circle(big,(494*K,750*K),20*K,LT,-1,cv2.LINE_AA); cv2.ellipse(big,(495*K,757*K),(19*K,18*K),0,0,360,LT,-1,cv2.LINE_AA)
cv2.fillPoly(big,[q([(503,731),(545,711),(592,690.5),(606,689.5),(621,689.5),(606,703),(588,713),(512,754)])],DK,cv2.LINE_AA)
cv2.fillPoly(big,[q([(873,709),(888,707),(898,706),(941,726),(941,746),(908,730),(880,718)])],DK,cv2.LINE_AA)
for i in range(40):  # the fold line that ended at the knob runs on and thins out
    t=i/40; x=476+t*78; y=754.5-t*50+6*t*t; cv2.circle(big,(int(x*K),int(y*K)),max(2,int((1.5*(1-t)+.2)*K)),(20,22,20),-1,cv2.LINE_AA)
c=cv2.resize(big,(c.shape[1],c.shape[0]),interpolation=cv2.INTER_AREA)
def needle(c,p0,p1,w=12,R=17):
    k=4; L=cv2.resize(c,None,fx=k,fy=k,interpolation=cv2.INTER_CUBIC); q=lambda p:(int(p[0]*k),int(p[1]*k)); n=np.array([p1[1]-p0[1],p0[0]-p1[0]],float); n/=np.hypot(*n)
    cv2.line(L,q(p0),q(p1),(20,20,20),(w+5)*k,cv2.LINE_AA); cv2.line(L,q(p0),q(p1),(196,190,192),w*k,cv2.LINE_AA)
    s=n*2.5*(1 if n[1]<0 else -1); cv2.line(L,q(np.array(p0)+s),q(np.array(p1)+s),(228,224,226),4*k,cv2.LINE_AA)
    cv2.circle(L,q(p1),(R+2)*k,(20,20,20),-1,cv2.LINE_AA); cv2.circle(L,q(p1),int((R-.5)*k),(200,194,196),-1,cv2.LINE_AA); cv2.circle(L,(q(p1)[0]-3*k,q(p1)[1]-3*k),int(10.5*k),(232,229,231),-1,cv2.LINE_AA); cv2.circle(L,(q(p1)[0]-6*k,q(p1)[1]-7*k),4*k,(255,255,255),-1,cv2.LINE_AA)
    return cv2.resize(L,(c.shape[1],c.shape[0]),interpolation=cv2.INTER_AREA)
hand=c.copy(); d=needle(c,(690,614),(606,532)); d=needle(d,(800,622),(858,546))
# the hands lie over the shafts: put back everything below the hands' upper outlines
f=hand.astype(int); sk=((f[...,2]>195)&(f[...,0]>92)&(f[...,2]-f[...,0]>60)&(f[...,1]>120)&(f[...,1]<215)&(f[...,2]-f[...,1]>35)).astype(np.uint8); sk[:, :]=cv2.dilate(sk,np.ones((7,7),np.uint8)); box=np.zeros_like(sk); box[560:720,520:941]=1; box[525:600,520:640]=0; box[525:606,840:941]=0; sk=(sk&box).astype(np.float32); sk=cv2.GaussianBlur(sk,(0,0),.6)[...,None]
c=(hand*sk+d*(1-sk)).astype(np.uint8); cv2.imwrite('lean-close-t1b.png',c); cv2.imwrite(S+'cl.png',cv2.resize(c[480:800,440:941],None,fx=2,fy=2))
src=cv2.imread('src-lead-head4.png').astype(np.float32); T=src[790:830,560:680].reshape(-1,3).mean(0)
for n,thr in (('lean1-t1',400),('lean2-t1',395),('lean3-t4',392),('lean4-t1b',400),('lean5-t1b',420),('lean-close-t1b',385)):
    a=cv2.imread(n+'.png').astype(np.float32); b,g,r=a[...,0],a[...,1],a[...,2]
    s=((r>105)&(r-b>38)&(r-g>22)&(r-g<125)&(g>r*.46)&(b>r*.24)&(b>32)).astype(np.uint8); k,lab,st,ce=cv2.connectedComponentsWithStats(s,connectivity=4)
    keep=[i for i in range(1,k) if st[i,4]>60 and ce[i][0]<thr]; m=np.isin(lab,keep).astype(np.uint8); main=max(keep,key=lambda i:st[i,4]*(ce[i][1]<900)); p=a[(lab==main)]; p=p[p[:,2]>225] if (p[:,2]>225).sum()>500 else p; mm=np.median(p,0); G=T/mm
    w=cv2.GaussianBlur(cv2.dilate(m,np.ones((3,3),np.uint8)).astype(np.float32),(0,0),.7)[...,None]; cv2.imwrite(n+'-s.png',np.clip(a*(1-w)+a*G*w,0,255).astype(np.uint8)); print(n,'skin',mm[::-1],'gain',G[::-1].round(3),'comps',len(keep))
