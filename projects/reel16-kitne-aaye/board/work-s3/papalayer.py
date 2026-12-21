import sys,os; from fix1 import *; from PIL import Image
S='/private/tmp/claude-501/s/456546152358/scratchpad/'
la=lambda n:np.asarray(Image.open(f'layers/{n}.png').convert('RGBA')).astype(np.float32)
P=la('2-papa-chair'); U=load('out/2-up.png'); K0=load('out/2-papa.png')
# his hand is whole in 2-up (same Papa): how equal are they?
hd=(slice(905,1050),slice(250,350)); print('hand same in 2-up and 2-papa:',float(np.abs(U[hd]-K0[hd]).mean()))
V=np.empty((CH,CW,3),np.float32); V[:]=OW; a=P[...,3:]/255; V[110:1782,:941]=V[110:1782,:941]*(1-a)+P[...,:3]*a
box=(slice(880,1100),slice(230,410)); save(np.hstack([cv2.resize(I[box],None,fx=3,fy=3,interpolation=3) for I in(V,U,K0)]),S+'lay.png')
W=relight(V,'papa-layer',alpha=True)[...,0]; A=1-W; RGB=np.clip((V-W[...,None]*OW)/np.maximum(A,.15)[...,None],0,255); A[A<.04]=0
H=np.zeros((CH,CW),np.uint8); cv2.fillPoly(H,[np.array([(230+x/3,880+y/3) for x,y in[(80,240),(78,300),(100,318),(130,338),(160,343),(184,328),(188,300),(216,292),(226,350),(236,440),(255,461),(295,458),(325,472),(352,468),(364,448),(390,456),(414,448),(430,398),(450,403),(472,395),(508,300),(516,250),(516,150),(300,90)]],np.int32)],255)
Hs=cv2.GaussianBlur(H.astype(np.float32)/255,(0,0),.6); reg=np.zeros((CH,CW),bool); reg[968:1372,188:460]=True; reg&=(H==0)
warm=(V[...,0]-V[...,2]>18)&reg; kill=cv2.morphologyEx(cv2.dilate(warm.astype(np.uint8),np.ones((9,9),np.uint8)),cv2.MORPH_CLOSE,np.ones((9,9),np.uint8))>0; A=np.where(reg&kill,0,A); A=np.where(reg&(H==0)&(np.mgrid[0:CH,0:CW][1]>232),0,A)
lum=V.mean(2); n,l,st,_=cv2.connectedComponentsWithStats((A>.3).astype(np.uint8)); big=np.isin(l,[i for i in range(1,n) if st[i,4]>4000]); A=np.where(cv2.dilate(big.astype(np.uint8),np.ones((3,3),np.uint8))>0,A,0)
KC=np.median(V[1200:1350,180:190].reshape(-1,3),0)               # the coat's edge, straight where the chair stood in front of it
for y in range(1000,1372):
    f=np.clip((np.arange(176,206)-184)/4.,0,1)[:,None]*(A[y,176:206]<2)[:,None]; bad=(A[y,176:206]<.9)[:,None]; f=np.where(bad,1,f); RGB[y,176:206]=RGB[y,176:206]*(1-f)+KC*f
    A[y,176:206]=1; RGB[y,204:207]=(12,12,22); A[y,204:207]=(1,1,.5); A[y,207:232]=np.where(H[y,207:232]>0,A[y,207:232],0)
os.makedirs('layers-fix',exist_ok=True); A[1372:]=0; Image.fromarray(np.dstack([RGB,A*255]).round().astype(np.uint8),'RGBA').save('layers-fix/2-papa-in.png')
R=load('out-fix/2-read.png'); K=load('out-fix/2-papa.png')
Rm=relight(load('out/2-read.png'),'read',alpha=True)[...,0]                    # Papa shows only where the wall, the chair or the shawl show; the boy stays in front
F=cv2.copyMakeBorder(la('2-boy-front-cover')[...,3],110,CH-1782,0,CW-941,cv2.BORDER_CONSTANT)/255; Fc=np.where(Rm>.5,0,1-Rm)*(F>.5); Fc[:, :1]=0
Image.fromarray(np.dstack([load('out/2-read.png')*0+np.clip((load('out/2-read.png')-Rm[...,None]*OW)/np.maximum(1-Rm,.15)[...,None],0,255),Fc*255]).round().astype(np.uint8),'RGBA').save('layers-fix/2-boy-front-read.png')
L=[np.asarray(Image.open(f'layers-fix/{n}.png')).astype(np.float32) for n in('2-papa-in','2-boy-front-read')]
def sl(dx):
    o=R.copy(); 
    for l,d in((L[0],dx),(L[1],0)):
        l=np.roll(l,d,1); 
        if d<0: l[:,d:]=0
        a=l[...,3:]/255; o=o*(1-a)+l[...,:3]*a
    return o
z=lambda I:I[250:1400,0:620]; d=np.abs(sl(0)-K).max(2); print('end pose vs still, px>12:',int((d>12).sum()))
save(np.hstack([z(K),z(sl(0)),z(sl(-150)),z(sl(-280))]),S+'lay.png')
