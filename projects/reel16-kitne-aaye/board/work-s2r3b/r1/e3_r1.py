"""E3 r1: every still = r1/E3-empty (clean room) + Papa as a complete keyed figure BEHIND the boy's matte, or + the arm only."""
import sys,os; sys.path.insert(0,'..')
from lib import *; from papa_reg import key,reg
E=load('E3-empty.png');H,W=E.shape[:2]; boy=cv2.imread('masks/E3-boy.png',0)/255.
old=load('../E3-master-f.png'); m=np.zeros((H,W),np.uint8);m[150:930,40:370]=255
im0,a0=key(load('Papa-neutral.png')); M=reg(im0,old,m)
def trousers(im,a,y0):   # same cloth colour as the approved master (median), light and folds kept
    ref=old[int(.36*H):int(.52*H),int(.25*W):int(.34*W)].reshape(-1,3); ref=np.median(ref[ref.max(1)<95],0)
    z=np.zeros((H,W),np.uint8); z[int(y0*H):]=1; t=((im.max(2)<130)&(im[...,0]-im[...,2]<62)&(a>.3)).astype(np.uint8)*z
    n,l,s,_=cv2.connectedComponentsWithStats(t,8); t=(l==1+np.argmax(s[1:,4])).astype(np.uint8); t=cv2.morphologyEx(t,cv2.MORPH_CLOSE,np.ones((5,5),np.uint8)); mu=np.median(im[t>0],0)
    print('trousers',mu.round(),'->',ref.round()); f=feather(t,1)[...,None]
    return im*(1-f)+np.clip(im*(ref/np.maximum(mu,1)),0,255)*f
def put(im,a,M,shadow):
    warp=lambda x,f:cv2.warpAffine(x.astype(np.float32),M,(W,H),flags=f)
    pi=warp(im*a[...,None],cv2.INTER_AREA); pa=np.clip(warp(a,cv2.INTER_AREA),0,1)
    vis=pa*(1-boy); sh=np.zeros((H,W),np.float32)
    for c,r in shadow: cv2.ellipse(sh,c,r,0,0,360,1,-1)
    sh=cv2.GaussianBlur(sh,(0,0),5)*.42*(1-boy)
    out=E*(1-sh[...,None]); out=out*(1-(vis)[...,None])+pi*(1-boy)[...,None]
    return out,np.maximum(vis,sh),pi,pa
im0=trousers(im0,a0,.445)
S={'empty':E}; mats={}
for n in ['neutral','chin','smile']:
    if not os.path.exists(f'Papa-{n}.png'): continue
    im,a=key(load(f'Papa-{n}.png')); im=im0 if n=='neutral' else im
    if n!='neutral':          # same body for all three: only the head comes from the later drawings
        A=align(load('Papa-neutral.png'),load(f'Papa-{n}.png'),[[.15,.05,.45,.24]])[0]; im,a=key(A)
        hd=np.zeros((H,W),np.float32); hd[:int(.215*H)]=1; hd=cv2.GaussianBlur(hd,(0,0),3)
        a=a*hd+a0*(1-hd); im=im*hd[...,None]+im0*(1-hd[...,None])
    ft=lambda x,y:(int(x*W*M[0,0]+M[0,2]),int(y*H*M[1,1]+M[1,2]))
    S['base' if n=='neutral' else 'papa-'+n],mats[n],pi,pa=put(im,a,M,[(ft(.26,.838),(36,8)),(ft(.44,.832),(48,8))])
    rgba(pi/np.maximum(pa,1e-3)[...,None],pa,f'layers/E3-papa-{n}.png')
im,a=key(load('Papa-turn.png')); im=trousers(im,a,.27); s=1.17; Mt=np.float32([[s,0,0],[0,s,.123*H-s*.1145*H]])
S['papa-turn'],mats['turn'],pi,pa=put(im,a,Mt,[((int(.045*W*s),int(.505*H*s+Mt[1,2])),(44,8)),((int(.15*W*s),int(.503*H*s+Mt[1,2])),(30,7))])
rgba(pi/np.maximum(pa,1e-3)[...,None],pa,'layers/E3-papa-turn.png')
for k,src in [('down1','down1b'),('down2','down2'),('down3','down3')]:
    bx=[.10,.30,.62,.70]; D=align(E,load(src+'.png'),[bx])[0]
    d=diffmask(E,D,bx,thr=22); plate=np.zeros((H,W),np.uint8); py=int((.658 if k=='down3' else .64)*H); plate[py:]=1
    d=d*(1-plate); d=cv2.morphologyEx(d,cv2.MORPH_OPEN,np.ones((3,3),np.uint8)); mm=cv2.morphologyEx(d,cv2.MORPH_CLOSE,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(111,111)))
    n_,lab,st,_=cv2.connectedComponentsWithStats(mm,8); mm=np.isin(lab,[i for i in range(1,n_) if st[i,4]>1500]).astype(np.uint8)
    mm=cv2.dilate(mm,np.ones((13,13),np.uint8))*(1-plate) if k!='down3' else cv2.dilate(mm,np.ones((13,13),np.uint8))
    head=np.zeros((H,W),np.uint8); head[:int(.42*H),int(.435*W):]=1; mm*=(1-head)
    f=feather(mm,3); S[k]=paste(E,D,f); mats[k]=f
for k,v in S.items(): save(v,f'out/E3b-{k}.png')
np.savez_compressed('masks/e3.npz',**{k:np.clip(v,0,1) for k,v in mats.items()})
for k,v in mats.items(): cv2.imwrite(f'masks/E3-{k}.png',(np.clip(v,0,1)*255).astype(np.uint8))
cv2.imwrite('layers/E3-boy-matte.png',(boy*255).astype(np.uint8)); save(E,'layers/E3-empty.png')
