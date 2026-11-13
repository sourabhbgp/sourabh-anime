"""Round 1, step b: the door leaf as its own layer (alpha ONLY on the leaf), cut from the 6 sheet cells that passed.
The woman drawn in those cells is not used: the one base figure stands behind the leaf layer. Leaf = what differs from
the cell's empty room and is not figure (rembg), closed to its convex outline (a leaf is a flat board); the fingers
that were over its free edge are painted out with wood (local, a few px)."""
import sys, json; sys.path.insert(0,'prod/cuts/S1-29'); from s29 import *
R1='/tmp/s1lib/s29r1/'; OPEN=[2146,123,3002,1612]; x0,y0,x1,y1=OPEN
EP2=L.load(T+'openplate2.png'); F=L.load(R1+'base-full.png'); chk=[]
for i in range(1,7):
    X=L.load(T+'leaf-L%d.png'%i); fig=np.zeros(X.shape[:2],np.float32); fig[y0-40:y1+40,x0-40:x1+40]=L.matte_rembg(X[y0-40:y1+40,x0-40:x1+40])
    d=np.abs(L.blur(X,2)-L.blur(EP2,2)).max(2); hsv=cv2.cvtColor(np.clip(X,0,255).astype(np.uint8),cv2.COLOR_RGB2HSV)
    wood=(d>26)&L.boxmask(X.shape,[OPEN])&~ndi.binary_dilation(fig>0.3,iterations=5)
    R_,G_,B_=X[...,0],X[...,1],X[...,2]; skinc=(R_>150)&(B_<125)&(R_-B_>60)&(G_>90)&(G_<175); cloth=(np.minimum(np.minimum(R_,G_),B_)>140)&(R_>190)
    wood0=wood; wood=wood&~ndi.binary_dilation(cloth,iterations=6)          # her saree at the free edge is not leaf
    wood=L._keep(ndi.binary_opening(wood,iterations=3),4000,0); lab,k=ndi.label(wood); sz=ndi.sum(wood,lab,range(1,k+1)); wood=lab==1+int(np.argmax(sz))
    pts=cv2.findNonZero(wood.astype(np.uint8)); hull=cv2.convexHull(pts)
    big=np.zeros((CH*4,CW*4),np.uint8); cv2.fillConvexPoly(big,(hull*4).astype(np.int32),255); a=cv2.resize(big,(CW,CH),interpolation=cv2.INTER_AREA).astype(np.float32)/255
    a*=L.boxmask(X.shape,[OPEN]); inh=a>0.5
    # the free edge is one upright line and the bottom one straight line: cut what the sheet's woman added to the outline
    rws=np.where(inh.any(1))[0]; mid=rws[int(len(rws)*.2):int(len(rws)*.8)]; xe=int(np.percentile(wood[mid].argmax(1),60)); a[:,:xe+2]=0
    cs=np.arange(xe+12,np.where(inh.any(0))[0].max()-12); yb=np.array([np.where(wood[:,c])[0].max() for c in cs]); ok=np.ones(len(cs),bool)
    for _ in range(4): pf=np.polyfit(cs[ok],yb[ok],1); ok=np.abs(np.polyval(pf,cs)-yb)<5
    a*=(np.arange(CH)[:,None]<=np.polyval(pf,np.arange(CW))[None,:]+1.5); inh=a>0.5; print('   free edge x %d, bottom line slope %.4f, kept cols %d/%d'%(xe,pf[0],ok.sum(),len(cs)))
    # figure px inside the leaf outline (fingers, a slice of her at the free edge): rembg, plus skin colour near the free edge
    xl=np.where(inh.any(1),inh.argmax(1),10**6)[:,None]; near=inh&(np.arange(CW)[None,:]<xl+26); skin=skinc&near
    near40=inh&(np.arange(CW)[None,:]<xl+40); hole=(near40&ndi.binary_dilation(fig>0.3,iterations=6))|(inh&(ndi.binary_dilation(skin,iterations=5)|ndi.binary_dilation(cloth&near,iterations=4))) if i<=4 else inh&False
    Xl=X.copy()
    for y in np.where(hole.any(1))[0]:                    # painted out with the wood to its right, mirrored (planks run down)
        r=hole[y]; xs=np.where(r)[0]; e=xs.max()+1
        src=np.clip(2*e-1-xs+2,0,CW-1); Xl[y,xs]=X[y,src]
    sm=L.blur(Xl,1.2); hs=ndi.gaussian_filter(hole.astype(np.float32),1.5)[...,None]; Xl=Xl*(1-hs)+sm*hs
    fing=ndi.binary_erosion(inh,iterations=4)&skin; lab,k=ndi.label(ndi.binary_closing(fing,iterations=3))
    hand=np.zeros(X.shape[:2],np.float32)
    if k and i<=2:
        sz=ndi.sum(fing,lab,range(1,k+1)); hand=ndi.gaussian_filter(ndi.binary_dilation(lab==1+int(np.argmax(sz)),iterations=5).astype(np.float32),1.0)*(inh)
        Xl=Xl*(1-hand[...,None])+X*hand[...,None]          # L1, L2: her four fingers stay on the free edge
    L.save(Xl,R1+'leafrgb-L%d.png'%i); L.save(np.repeat(a[...,None]*255,3,2),R1+'leaf-a-L%d.png'%i); L.save(np.repeat(hand[...,None]*255,3,2),R1+'hand-a-L%d.png'%i)
    print('L%d leaf px %d hull px %d (wood/hull %.3f) figure px inside %d, hand px %d, leaf x %d..%d'%(i,wood.sum(),inh.sum(),wood.sum()/inh.sum(),hole.sum(),(hand>0.5).sum(),np.where(inh.any(0))[0].min(),np.where(inh.any(0))[0].max()))
    C=L.paste(F,Xl,a); C2=C
    R=cbox(1228,160,1601,720); chk.append(np.hstack([X[R[1]:R[3],R[0]:R[2]],C2[R[1]:R[3],R[0]:R[2]]])[::2,::2])
L.save(np.vstack([np.hstack(chk[:3]),np.hstack(chk[3:])]),R1+'chk-leafs.png')
