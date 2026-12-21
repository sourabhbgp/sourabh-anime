"""P r1. contact = r1/P-master-a (lit E3 room). half / end = its registered in-place drawings, only arm + shawl + hand +
plate + bare wood taken as ONE region; then the contact's own plate and food pixels go back over the drawn plate (moved,
same size) below the fingertip band, so the food never changes. End: only the eyes from P-end. Breath: shawl lift."""
import sys,os; sys.path.insert(0,'..')
from lib import *
H,W=1672,941
rd=lambda n:cv2.resize(load(n),(W,H),interpolation=cv2.INTER_LANCZOS4)
A=rd('P-master-a.png'); save(A,'out/P-contact.png')
gray=lambda i:cv2.cvtColor(np.clip(i,0,255).astype(np.uint8),cv2.COLOR_RGB2GRAY)
# contact plate ellipse (steel rim), found from the difference to the bare table
C=align(A,rd('P-clean.png'),[[.05,.28,.56,.75]])[0]
pm=solid(diffmask(A,C,[.12,.555,.52,.70],thr=30),close=15,grow=0); ys,xs=np.nonzero(pm)
# ellipse from its lower half (the hand touches the top)
x0,x1=xs.min(),xs.max(); yb=ys.max(); wrow=[(xs[ys==y].max()-xs[ys==y].min(),y) for y in range(ys.min(),yb)]
print('plate box',x0,ys.min(),x1,yb,'width %',round((x1-x0)/W*100,1))
def build(name,out,eyes=None):
    if not os.path.exists(name): return None
    D=align(A,rd(name),[[.05,.28,.56,.80]])[0]
    bx=[.04,.285,.545,.80]; d=diffmask(A,D,bx,thr=22); d=cv2.morphologyEx(d,cv2.MORPH_OPEN,np.ones((3,3),np.uint8))
    m=cv2.morphologyEx(d,cv2.MORPH_CLOSE,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(111,111)))
    n,lab,st,_=cv2.connectedComponentsWithStats(m,8); m=np.isin(lab,[i for i in range(1,n) if st[i,4]>2500]).astype(np.uint8)
    m=cv2.dilate(m,np.ones((17,17),np.uint8)); a,b,c,e=px(A,bx); k=np.zeros_like(m);k[b:e,a:c]=1; m*=k
    f=feather(m,5); R=paste(A,D,f)
    t=gray(A)[ys.min()+45:yb-4,x0+4:x1-4]; r=cv2.matchTemplate(gray(D)[900:1420,20:560],t,cv2.TM_CCOEFF_NORMED); _,sc,_,loc=cv2.minMaxLoc(r)
    dx,dy=loc[0]+20-(x0+4),loc[1]+900-(ys.min()+45); print(name,'plate moved px',dx,dy,'%',round(dx/W*100,1),round(dy/H*100,1),'match',round(sc,3))
    pe=np.zeros((H,W),np.float32); cx,cy=(x0+x1)/2,(ys.min()+yb)/2; cv2.ellipse(pe,(int(cx),int(cy)),(int((x1-x0)/2-9),int((yb-ys.min())/2-13)),0,0,360,1,-1); pe=cv2.GaussianBlur(pe,(0,0),2)
    T=np.float32([[1,0,dx],[0,1,dy]]); mv=cv2.warpAffine(A,T,(W,H)); pmv=cv2.warpAffine(pe,T,(W,H))
    fx=f   # drawn plates are whole: no plate overlay
    if eyes:
        Y=align(A,rd(eyes),[[.05,.28,.56,.80],[.58,.2,.85,.32]])[0]; eb=[.60,.225,.80,.285]
        em=solid(diffmask(A,Y,eb,thr=30),close=5,grow=2)*0; 
        dd=cv2.dilate(cv2.morphologyEx(diffmask(A,Y,eb,thr=30),cv2.MORPH_CLOSE,np.ones((9,9),np.uint8)),np.ones((5,5),np.uint8)); ef=feather(dd,2)
        R=paste(R,Y,ef); fx=np.maximum(fx,ef); save(Y,'P-eyes-al.png')
    print('  outside max diff',outside_diff(R,A,fx)); save(R,out); cv2.imwrite('masks/'+os.path.basename(out),(fx*255).astype(np.uint8)); return R
build('P-half.png','out/P-slide-mid.png'); build('P-mid.png','P-end-noeyes.png')
save(C,'layers/P-table-noarm.png')
