# S1-05h r3 (no fist: his hands stop half closed and rest). Was v3, film frames 586..671 (straight cut on the move at 586; 663 + 8 spare). One Papa, on the left: only his arm. Body = the approved still.
# Layers: soft room | boy (one still, six hand drawings) | bat with Papa's fist and forearm, moved straight up as one piece | the boy's fingertips
from com2 import *
A=rd(R2+'in/5h-approved.png'); H,Wd=A.shape[:2]; K=lambda n:cv2.getStructuringElement(2,(n,n)); g=lambda q:cv2.GaussianBlur(cv2.cvtColor(q.clip(0,255).astype(np.uint8),6),(0,0),.8); G=lambda m,s:cv2.GaussianBlur(m.astype(np.float32),(0,0),s)
GR=np.array([1.04,.975,.90],np.float32)
def reg(s,b,still):
    cc,M=cv2.findTransformECC(g(b),g(s),np.eye(2,3,dtype=np.float32),cv2.MOTION_AFFINE,(3,300,1e-7),still.astype(np.uint8),5); print('ecc %.4f'%cc,M[:,2].round(2)); return cv2.warpAffine(s,M,(b.shape[1],b.shape[0]),flags=cv2.INTER_CUBIC|cv2.WARP_INVERSE_MAP,borderMode=cv2.BORDER_REPLICATE)
# the room: new background, its rug and skirting put on the place of the still
bg=rd(R2+'out/5hBG.png'); ROOMP=bg.copy()
def fg(q):
    """the boy in a full frame q: everything the room can not reach without crossing his ink line"""
    t_=np.full(q.shape[:2],74); t_[985:1360,575:830]=125; ink=(G2(q).max(2)<t_).astype(np.uint8); free=(1-cv2.dilate(ink,np.ones((2,2),np.uint8))); free[1452:]=0; free[:,832:]=1; free[:1040,776:]=1; free[1452:]=0
    n,l=cv2.connectedComponents(free,connectivity=4); wl=lambda v:v[0]>97 and 190<v[2]<247; qs=G2(q); ids={l[y,x] for y,x in SEED if l[y,x] and (x<590 or x>665 or y<1005 or wl(qs[y,x]))}; b=np.isin(l,list(ids)).astype(np.uint8); b=cv2.dilate(b,np.ones((2,2),np.uint8)); b=cv2.morphologyEx(b,cv2.MORPH_CLOSE,K(5)); n,l,t,_=cv2.connectedComponentsWithStats(1-b,connectivity=4); m=1+int(np.argmax(t[1:,4])); return np.where((b==0)&(l!=m),1,b).astype(np.uint8)
G2=lambda q:cv2.GaussianBlur(q,(0,0),.5)
SEED=[(200,30),(900,20),(1300,30),(200,690),(60,500),(700,860),(1000,900),(1300,900),(1430,900),(500,700)]+[(y,x) for y in range(1034,1084,8) for x in range(603,614,3)]
def state(n,box):
    if n is None: return A.copy()
    x,y,X,Y=box; s=cv2.resize(rd(R2+f'out/{n}.png'),(X-x,Y-y),interpolation=cv2.INTER_AREA); b=cv2.copyMakeBorder(A,0,80,0,0,cv2.BORDER_REPLICATE)[y:Y,x:X]; still=np.zeros(b.shape[:2],np.uint8); still[:110]=1; still[560:]=1; s=reg(s,b,still)
    sk=lambda i:(i[...,2]>235)&(i[...,0]<118)&(i[...,1]>140)&(i[...,1]<172); r_=sk(s)&sk(b); off=np.median(b[r_]-s[r_],0); w=np.exp(-((s-np.median(s[r_],0))**2).sum(2)/(2*26**2))[:,:,None]; s=s+off*w; print(n,'skin',off)
    d=G(np.abs(s-b).max(2),.8); z=np.zeros(d.shape,np.uint8); z[95:560]=1; c=((d>16)&(z>0)).astype(np.uint8); c=cv2.morphologyEx(c,cv2.MORPH_OPEN,K(3)); k,l,st_,_=cv2.connectedComponentsWithStats(cv2.morphologyEx(c,cv2.MORPH_CLOSE,K(9))); c=np.isin(l,[i for i in range(1,k) if st_[i,4]>260]).astype(np.uint8)
    cn,_=cv2.findContours(c,cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_NONE); c=cv2.drawContours(np.zeros_like(c),cn,-1,1,-1); m=G(cv2.dilate(c,K(7)),1.)[:,:,None]; q=cv2.copyMakeBorder(A,0,80,0,0,cv2.BORDER_REPLICATE); q[y:Y,x:X]=b*(1-m)+s*m; return q[:H]
BG_,BH_=(60,900,800,1640),(130,860,850,1580); ST={}
for k,n,b in (('G','5hG0',BG_),('M','5hM',BG_),('A',None,None),('c0','5hC0',BH_),('c1','5hC1',BH_),('c15','5hC15',BH_),('c2','5hC2',BH_)):
    q=state(n,b); f=fg(q); a=G(1-f,.8)[:,:,None]; ST[k]=(q,a)

# one room for every frame: the new background above the rug, brought to the wall of 04 to 06
WT=np.array([107,135.5,194.],np.float32); wl=np.median(bg[150:900,500:900].reshape(-1,3),0); GRD=WT/wl; print('wall',wl,GRD)
R0=bg*(1+(GRD-1)*G(np.pad(np.ones((1385,Wd)),((0,H-1385),(0,0))),8)[:,:,None])
UP=G((np.arange(H)[:,None]<1455)*np.ones((1,Wd)),1.5)[:,:,None]
def still(k): q,a=ST[k]; a=1-(1-a)*1.; return q*a+R0*(1-a)
F={k:still(k) for k in ST}
# bat, fist, forearm: one piece out of 5hB3; under his fingertips the wood is carried on
bm=np.zeros((H,Wd),np.uint8); bm[620:960,70:365]=1; bm[620:960,570:775]=1; bm[1400:1600,90:370]=1; bm[1400:1600,570:760]=1
b3=reg(rd(R2+'out/5hB3.png'),A,bm)
PB=[(-9,-9),(47,-3),(62,16),(80,37),(101,57),(106,70),(105.5,81),(125,96.5),(150,117.5),(180,144),(200,159),(240,189),(280,216.5),(325,246),(355,262),(376,273),(386,265),(400,248.5),(415,236),(428,230.5),(437,225.5),(437,214),(441,208.5),(455,205),(470,204),(485,205),(499,208),(503.5,213),(503.5,221),(512,223.5),(528,228.5),(541,236),(547.5,245),(548,262),(547,278),(552.5,293),(554.5,303),(550.5,310),(541,312),(533,309.5),(531,320),(524,333),(527.5,345),(526.5,358),(523.5,369),(518,377),(520.5,386),(519.5,397),(514,406),(504,412.5),(504,650),(512,668),(527.5,687),(551,713.5),(553.5,720),(553.2,1400),(553.2,1482),(548.8,1503),(539.5,1520),(519,1531),(463.7,1534.5),(408,1531),(392.5,1522),(383,1503.5),(379.3,1482),(379.3,724),(381,716),(408,689.5),(427,669),(435.5,655),(436,420),(420,418),(408,411.5),(384.5,396),(369,383),(342,372),(300,352),(231,326),(200,313.5),(150,301),(102,276.5),(50,246.5),(11.5,212),(5,216),(-9,222)]
def poly(p,S=8,pad=1600):
    z=np.zeros((H,(Wd))*1 if False else (H,Wd),np.uint8); big=np.zeros((H*4,Wd*4),np.uint8); cv2.fillPoly(big,[((np.array(p)+.5)*4*16).round().astype(np.int32)],255,cv2.LINE_AA,4); return cv2.resize(big,(Wd,H),interpolation=cv2.INTER_AREA).astype(np.float32)/255
BM=poly(PB); wood=b3.copy(); ys=np.arange(1008,1392)
tri=lambda y,a,b:a+np.abs((y-a)%(2*(b-a))-(b-a))                # the same columns of clean wood again, there and back: no seam
for lo,hi,x0,x1,left in ((862,1004,376,436,1),(958,1010,502,557,0)):
    src=b3[tri(ys,lo,hi)][:,x0:x1]; k=np.clip((x1-np.arange(x0,x1))/8.,0,1) if left else np.clip((np.arange(x0,x1)-x0)/8.,0,1); e=np.clip(np.minimum(ys-1007,1392-ys)/6.,0,1)[:,None,None]; k=k[None,:,None]*e; wood[1008:1392,x0:x1]=b3[1008:1392,x0:x1]*(1-k)+src*k
def front(q):
    """his fingers and thumbs, as far as they lie over the place of the blade"""
    k=((q[...,2]-q[...,0]>88)&(q[...,2]>150)).astype(np.uint8); z=np.zeros_like(k); z[1005:1385,372:560]=1; k=cv2.morphologyEx(k*z,cv2.MORPH_OPEN,K(3)); n,l,t,_=cv2.connectedComponentsWithStats(k); k=np.isin(l,[i for i in range(1,n) if t[i,4]>60]).astype(np.uint8)
    k=cv2.morphologyEx(k,cv2.MORPH_CLOSE,K(5)); return G(cv2.dilate(k,K(5)),.7)
FRT={k:front(F[k]) for k in ('G','M','A')}
#       holds, the wood slides through | lets go | open | closing on nothing ... closed
HAND=[(0,'G'),(594,'M'),(598,'A'),(627,'c0'),(634,'c1')]
def rise(f): t=f-586; return 90+24*t+.811*t*t                    # px of the plate; leaves the top edge at 616
def breath(f): return -3.2*ease((f-600)/16.)+3.2*ease((f-622)/22.)+4.5*ease((f-636)/24.)      # he breathes out: shoulders and hands sink a little
wb=np.clip((1450-np.arange(H))/65.,0,1)[:,None,None].astype(np.float32)
def boy(k,dy):
    q,a=ST[k]
    if abs(dy)>.01: T=np.float32([[1,0,0],[0,1,dy]]); w=lambda i:cv2.warpAffine(i,T,(Wd,H),flags=cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE); q=q*(1-wb)+w(q)*wb; a=(a*(1-wb)+w(a[:,:,0])[:,:,None]*wb).clip(0,1)
    return q*a+R0*(1-a)
def fn(f):
    k=st(HAND,f); dy=breath(f); im=boy(k,dy); s=rise(f)
    if s<1620:
        T=np.float32([[1,0,0],[0,1,-s]]); p=np.dstack([wood*BM[:,:,None],BM]); p=cv2.warpAffine(p,T,(Wd,H),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_CONSTANT); v=max(1,int(round(.28*(rise(f+.5)-rise(f-.5))))); p=cv2.blur(p,(1,v)) if v>1 else p; al=p[:,:,3:]
        fr=FRT.get(k); 
        if fr is not None: sh=G(np.roll(np.roll(fr,7,0),2,1),2.2)*(1-fr); p[:,:,:3]*=1-.2*sh[:,:,None]
        o=im.copy(); im=im*(1-al)+p[:,:,:3]
        if fr is not None: im=im*(1-fr[:,:,None])+o*fr[:,:,None]
    return sharp(cam(im,1+.03*(f-586)/85.,466,640))
if __name__=='__main__': run('S1-05h-r3',586,671,fn)
