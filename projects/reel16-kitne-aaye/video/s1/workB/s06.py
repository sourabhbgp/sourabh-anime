import sys; from common import *; from feats import patch,put
C=(80,330,660,910)
def arm(n,base):
    """one held drawing of bat + arm: registered on what stands still, pasted inside one fixed zone"""
    x,y,X,Y=C; s=cv2.resize(rd(W+f'out/{n}.png'),(X-x,Y-y),interpolation=cv2.INTER_AREA); b=base[y:Y,x:X]; g=lambda q:cv2.cvtColor(q.clip(0,255).astype(np.uint8),cv2.COLOR_BGR2GRAY)
    z=np.zeros((Y-y,X-x),np.uint8); pts=np.array([[95,373],[620,373],[620,413],[494,413],[493,424],[480,432],[440,428],[400,432],[372,446],[358,462],[347,470],[343,500],[338,528],[352,545],[322,600],[330,640],[338,742],[322,742],[236,540],[190,452],[95,444]])-[x,y]; cv2.fillPoly(z,[pts.astype(np.int32)],255)
    if n=='06-A18': z[411-y:,484-x:]=0                  # that drawing grew a piece of cupboard right of his head
    still=(cv2.dilate(z,np.ones((11,11),np.uint8))==0).astype(np.uint8); cc,T=cv2.findTransformECC(g(b),g(s),np.eye(2,3,dtype=np.float32),cv2.MOTION_AFFINE,(3,400,1e-6),still,5); s=cv2.warpAffine(s,T,(X-x,Y-y),flags=cv2.INTER_CUBIC|cv2.WARP_INVERSE_MAP,borderMode=cv2.BORDER_REPLICATE)
    ring=(cv2.dilate(z,np.ones((9,9),np.uint8))>0)&(z==0); print(n,'ecc %.4f'%cc,T[:,2].round(2),'ring',np.percentile(np.abs(s-b).max(2)[ring],[50,90,99]).round())
    # the redraw shifts colours a little: bring wall, cupboard, bat, skin and doorway back one by one
    dx=int(n[4:]); bx=lambda q,r,o=0:np.median(q[r[1]-y:r[3]-y,r[0]-x+o:r[2]-x+o].reshape(-1,3),0); wt=np.zeros(s.shape[:2],np.float32); acc=np.zeros_like(s); s0=s.copy()
    for r,o in (((130,360,480,372),0),((120,470,170,560),0),((300,386,400,398),dx),((395,540,405,548),0),((560,420,620,440),0)):
        cs,cb=bx(s0,r,o),bx(b,r); d=np.sqrt(((s0-cs)**2).sum(2)); k=np.exp(-(d/26)**2); acc+=k[:,:,None]*(cb-cs); wt+=k; print('   ',(cb-cs).round(),end='')
    s=s0+acc/np.maximum(wt,1.)[:,:,None]; print()
    # left end: wall above the cupboard uncovered by the bat = the wall just above it, row by row
    q=s[396-y:413-y,400-x:474-x]; wood=np.median(s[390-y:398-y,380-x:430-x].reshape(-1,3),0); blue=(q[...,0]>q[...,2]+4).astype(np.float32)
    if dx>18: k=np.clip(cv2.GaussianBlur(cv2.dilate(blue,np.ones((5,5))),(0,0),.8),0,1)[:,:,None]; q[:]=q*(1-k)+wood*k
    if dx==62: q=s[400-y:411-y,474-x:492-x]; k=np.zeros(q.shape[:2],np.float32); k[1:-1,1:-1]=1; k=cv2.GaussianBlur(k,(0,0),.8)[:,:,None]; q[:]=q*(1-k)+wood*k
    xs=np.arange(95,117+dx-3)-x; w=cv2.GaussianBlur(b,(0,0),4)[367-y,xs]; e=np.clip((117+dx-3-x-xs)/3.,0,1)[None,:,None]; yy=slice(373-y,416-y); s[yy,xs[0]:xs[-1]+1]=s[yy,xs[0]:xs[-1]+1]*(1-e)+w[None]*e
    return s,cv2.GaussianBlur(cv2.erode(z,np.ones((3,3),np.uint8)),(0,0),1.3).astype(np.float32)[:,:,None]/255
def build():
    b=rd('board/frames/S1-06.png'); L={'base':b}
    for n in ('P0','P1','P2','P4'): L[n]=patch('06-'+n,'06p',[(467,541,25,21,-6)],.9)
    L['PB']=patch('06-PB','06p',[(453,502,16,10,0),(482,497,10,10,0)],.7)
    for d in (62,40,18):
        s,m=arm(f'06-A{d}',b); x,y,X,Y=C; o=b.copy(); o[y:Y,x:X]=o[y:Y,x:X]*(1-m)+s*m; L[d]=o
    L[0]=b; return L
L=build()
#                     h aa  n        hun  d- red     din       hi     toh       hai    n
MOUTH=[(0,'P1'),(304,'P2'),(309,'P1'),(312,'P0'),(332,'P1'),(336,'P2'),(338,None),(341,'P1'),(344,None),(347,'P1'),(350,None),(353,'P1'),(354,'P4'),(357,'P2'),(359,None),(363,'P1'),(366,None)]
MOUTH[0]=(0,'P0'); MOUTH.insert(1,(303,'P1'))
EYES=[(0,0),(322,'PB'),(325,0),(370,'PB'),(373,0)]
BAT=[(0,62),(312,40),(318,18),(325,0)]
def fn(f):
    im=L[st(BAT,f)].copy(); m=st(MOUTH,f); e=st(EYES,f)
    if m: put(im,L[m])
    if e: put(im,L[e])
    return sharp(cam(im,*ROOM(f)))
if __name__=='__main__':
    if sys.argv[1]=='strip': strip(fn,[int(x) for x in sys.argv[3].split(',')],sys.argv[2],int(sys.argv[4]) if len(sys.argv)>4 else 640,eval(sys.argv[5]) if len(sys.argv)>5 else None)
    else: write('video/s1/shots/S1-06.mp4',292,396,fn)
