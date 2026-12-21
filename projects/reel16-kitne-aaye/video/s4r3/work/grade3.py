"""Round 3, point B4 (code only): the sofa of 3g, 3h, 3i, 3j and the moves between them graded to 3f; the folds of her sleeve stay at 9.70 and then
travel with her arm and fade (9.77, 9.83, 9.90). Reads the stills and the round 2 plates, writes mid/<name>-r3.png."""
import sys, cv2, numpy as np
sys.path.insert(0,'video/s4r3/work'); import clean3 as c3
F,R2,M='board/frames/S4-','video/s4r2/work/mid/','video/s4r3/work/mid/'; H,W=3344,1882; rd=lambda p:cv2.imread(p); k=c3.k
TO=np.float32([33.5,123,189]); FROM={'3g':np.float32([25.5,131,203.5])}; BASE=np.float32([22.5,143,214])
T={'3g-3h-16':.16,'3g-3h-38':.38,'3g-3h-62':.62,'3g-3h-83':.83,'3g-3h-95':.95,'3h':1.,'3i':1.,'3j':1.}
def sofa(I,n):
    hs=cv2.cvtColor(I,40); m=((hs[...,0]>=15)&(hs[...,0]<=23)&(hs[...,1]>140)&(hs[...,2]>95)).astype(np.uint8); top=m.copy(); top[870:]=0; m[hs[...,2]>=238]=0
    c,l,st,ce=cv2.connectedComponentsWithStats(m,connectivity=4); keep=[]
    for i in range(1,c):
        x,y=ce[i]
        if x<520 and 400<y<1020: keep.append(i)
        elif n!='3g' and x>800 and y<2100:
            t=T[n]; e=np.interp(y,c3.G[:,1],c3.G[:,0])+100*(1-t)-4 if y<1310 else 982-(y-1310)*.35+100*(1-t)
            if x<e and (t>.5 or y>1340): keep.append(i)
    o=np.isin(l,keep).astype(np.uint8); o[400:870,:520]|=top[400:870,:520]; return cv2.GaussianBlur(cv2.dilate(o,k(2)).astype(np.float32),(0,0),1.)[...,None]
def grade(I,n): q=sofa(I,n); g=TO/FROM.get(n,BASE); return np.clip(I*(1-q)+I*g*q,0,255).round().astype(np.uint8)
def cloth(I,v,r,x1=1500):      # her sleeve with its lines closed; v = darkest cloth taken
    hs=cv2.cvtColor(I,40); m=((hs[...,0]>=15)&(hs[...,0]<=25)&(hs[...,1]>150)&(hs[...,2]>v)).astype(np.uint8); m[:600]=0; m[1500:]=0; m[:,:940]=0; m[:,x1:]=0
    m=cv2.morphologyEx(cv2.copyMakeBorder(m,60,60,60,60,cv2.BORDER_CONSTANT),cv2.MORPH_CLOSE,k(r))[60:-60,60:-60]; c,l,st,_=cv2.connectedComponentsWithStats(m); return (l==1+np.argmax(st[1:,4])).astype(np.uint8)
if __name__=='__main__':
    G,P=rd(F+'3g.png'),rd(R2+'3f-3g-50.png'); mA=cv2.imread('video/s4r3/work/matte/3gt.png',0); g=grade(G,'3g'); cp=cloth(P,140,7)
    # 9.70: the sleeve, its outline and the cloth behind it as at 9.63, his new head over it
    r=np.zeros((H,W),np.uint8); r[600:1500,900:1500]=1; hs=cv2.cvtColor(P,40); skin=(hs[...,0]<=14)&(hs[...,1]>60)&(hs[...,2]>150)
    n=((r>0)&(cp==0)).astype(np.uint8); n[1322:]=0; n[:,1405:]=0; c,l,st,_=cv2.connectedComponentsWithStats(n); old=np.isin(l,[i for i in range(1,c) if st[i,4]>400 and (mA[l==i]>0).mean()>.3])       # his old head
    tips=(P.max(2)<120)&(cv2.dilate(mA,k(45))>0); tips[1040:]=False; tips[:,1405:]=False; old|=tips; jaw=(P.max(2)<130)&(cv2.dilate(mA,k(26))>0); jaw[:1200]=False; jaw[1335:]=False; old|=jaw; full=r.copy()
    r[cv2.dilate(old.astype(np.uint8),k(4))>0]=0; r[skin&(np.arange(H)[:,None]>1322)]=0; r[cv2.dilate(mA,k(2))>0]=0
    gap=(full>0)&(r==0)&(cv2.dilate(mA,k(1))==0); gap[1335:]=False; gap[:880]=False; x=np.arange(W)[None].repeat(H,0); nx=np.minimum.accumulate(np.where(r>0,x,W)[:,::-1],1)[:,::-1]; gap&=nx<W      # between his old and new outline: the cloth beside it
    P=P.copy(); P0=P.copy(); yy,xx=np.nonzero(gap); P[yy,xx]=P0[yy,np.minimum(nx[yy,xx]+2,W-1)]; b=cv2.GaussianBlur(P,(0,0),sigmaX=1,sigmaY=2.5); P[gap]=b[gap]; r[gap]=1
    q=cv2.GaussianBlur(r.astype(np.float32),(0,0),1.)[...,None]; cv2.imwrite(M+'3g-r3.png',(g*(1-q)+P*q).round().astype(np.uint8))
    P=P0; sh=cv2.erode(cp,k(6)); sh[:,1385:]=0; sh[:980]=0; fold=np.where(sh[...,None]>0,np.minimum(1,P/np.float32([25,178,251])),1).astype(np.float32); fold=cv2.GaussianBlur(fold,(0,0),.8)
    for n,t in T.items():
        I=rd((F if '-' not in n else R2)+n+'.png'); o=grade(I,n).astype(np.float32); a={.16:.75,.38:.5,.62:.25}.get(t,0)
        if a:
            f=cv2.warpAffine(fold,np.float32([[1,0,-100*t-4],[0,1,-55]]),(W,H),borderValue=(1,1,1)); lit=cloth(I,238,1,1390); lit=cv2.erode(lit,k(9)); s=cv2.GaussianBlur(lit.astype(np.float32),(0,0),4)[...,None]*a; o=o*(1-s*(1-f))
        cv2.imwrite(M+n+'-r3.png',o.clip(0,255).round().astype(np.uint8))
