"""Round 1, step c: the poses, all part edits of the ONE base (placed crop space):
 sA, sB  the step: only the feet and the hem band from the 2x2 step sheet, pasted under a soft line across the saree
 t1, t2  the head tip (6, 12 degrees) from the round 0 head sheet; t2 gets t1's eyes and lids (level), turned as a whole."""
import sys, json; sys.path.insert(0,'prod/cuts/S1-29'); from s29 import *
R1='/tmp/s1lib/s29r1/'; EPw=L.load(R1+'room.png'); F=L.load(R1+'base-full.png'); ms=L.load(R1+'base-m.png')[...,0]/255; Xb=L.load(R1+'base-fg.png')
M=np.float32(json.load(open(R1+'fit.json'))['M']); W=lambda a: cv2.warpAffine(a,M,(CW,CH),flags=cv2.INTER_AREA,borderMode=cv2.BORDER_REPLICATE)
def out(n,X,m):
    h=ndi.binary_fill_holes(m>0.5)&~(m>0.5); lab,k=ndi.label(h)          # pinholes (under 400 px here) back into the matte
    if k: m=np.maximum(m,np.isin(lab,1+np.where(ndi.sum(h,lab,range(1,k+1))<400)[0]).astype(np.float32))
    L.save(X,R1+'pose-%s.png'%n); L.save(np.repeat(np.clip(m,0,1)[...,None]*255,3,2),R1+'pose-%s-m.png'%n)
out('base',Xb,ms)
# ---------------- step
SR=json.load(open(R1+'sr.json'))['SR']; bx=cbox(*SR); n=bx[2]-bx[0]; S=L.load(up('step-sheet-raw')); Aref=F[bx[1]:bx[3],bx[0]:bx[2]]
CUT=int(n*300/626); ex=[[0,CUT-20,n,n]]; chk=[Aref]
ramp=np.clip((np.arange(n)-(CUT-12))/24,0,1)[:,None]*np.ones((1,n),np.float32)
for k,(c,r) in {'sA':(1,0),'sB':(0,1)}.items():
    cell=cv2.resize(S[2*r*628:2*r*628+1252,2*c*628:2*c*628+1252],(n,n),interpolation=cv2.INTER_AREA)
    Xc,reg=L.register(cell,Aref,ex,scales=np.arange(0.97,1.0301,0.005)); Xc,reg=L.register(cell,Aref,ex,scales=np.arange(reg['scale']-0.004,reg['scale']+0.0041,0.001)); Xc=L.tone(Xc,Aref,ex)
    d=np.abs(L.blur(Xc,2)-L.blur(Aref,2)).max(2); rows=d[:,int(n*.2):int(n*.75)].mean(1)
    print(k,'scale %.3f shift %.1f,%.1f err %.2f | row diff above cut: mean %.1f, at cut %.1f, below %.1f'%(reg['scale'],reg['dx'],reg['dy'],reg['err'],rows[:CUT-20].mean(),rows[CUT-12:CUT+12].mean(),rows[CUT+12:].mean()))
    C=F.copy(); C[bx[1]:bx[3],bx[0]:bx[2]]=Aref*(1-ramp[...,None])+Xc*ramp[...,None]
    box=[bx[0],bx[1]+CUT-40,bx[2],bx[3]]; md=L.matte_diff(C,EPw)*L.boxmask(C.shape,[box])
    mr=np.zeros(C.shape[:2],np.float32); mr[bx[1]:bx[3],bx[0]:bx[2]]=L.matte_rembg(C[bx[1]:bx[3],bx[0]:bx[2]])
    print('   diff px %d rembg px %d iou %.3f'%((md>0.5).sum(),((mr>0.5)&L.boxmask(C.shape,[box])).sum(),((md>0.5)&(mr>0.5)).sum()/max(1,((md>0.5)|((mr>0.5)&L.boxmask(C.shape,[box]))).sum())))
    L.save(np.repeat(md[...,None]*255,3,2)[bx[1]:bx[3],bx[0]:bx[2]],R1+'m-%s-diff.png'%k); L.save(np.repeat(mr[...,None]*255,3,2)[bx[1]:bx[3],bx[0]:bx[2]],R1+'m-%s-rb.png'%k)
    L.save(C,R1+'step-%s-full.png'%k); chk.append(C[bx[1]:bx[3],bx[0]:bx[2]])
L.save(np.hstack(chk),R1+'chk-step.png')
# ---- step mattes: above the cut the base matte, below it the difference from the empty room plus rembg
yy=np.arange(CH)[:,None]; rg=np.clip((yy-(bx[1]+CUT-12))/24,0,1).astype(np.float32)*np.ones((1,CW),np.float32)
feet={}
ys,xs=np.where(ms>0.5); feet['base']=int(ys.max())
for k in ('sA','sB'):
    C=L.load(R1+'step-%s-full.png'%k); box=[bx[0],bx[1]+CUT-40,bx[2],bx[3]]
    md=L.matte_diff(C,EPw)*L.boxmask(C.shape,[box]); mr=np.zeros(C.shape[:2],np.float32); mr[bx[1]:bx[3],bx[0]:bx[2]]=L.matte_rembg(C[bx[1]:bx[3],bx[0]:bx[2]])
    mr=mr*L.boxmask(C.shape,[box]); lo=np.maximum(md,mr*ndi.binary_dilation(md>0.5,iterations=5)); lo=lo*L._keep(lo>0.5,3000,0)   # the redrawn sill is not figure: difference only next to rembg's figure
    m=ms*(1-rg)+lo*rg; f=ndi.binary_fill_holes(m>0.5); m=np.maximum(m,f*(m>0.5))
    fg,m=L.decontaminate(C,m); out(k,fg,m); ys,xs=np.where(m>0.5); feet[k]=int(ys.max()); print(k,L.matte_report(m,None,fg,EPw),'lowest toe row',feet[k])
print('feet rows (crop px)',feet,'-> front foot ahead of base feet by (master px)',{k:(v-feet['base'])/K for k,v in feet.items()})
json.dump(feet,open(R1+'feet.json','w'))
g=lambda n:(L.paste(EPw,L.load(R1+'pose-%s.png'%n),L.load(R1+'pose-%s-m.png'%n)[...,0]/255))[bx[1]+200:bx[3],bx[0]:bx[2]]
L.save(np.hstack([g('base'),g('sA'),g('sB')]),R1+'chk-step2.png'); gm=lambda n:np.repeat(L.load(R1+'pose-%s-m.png'%n)[...,:1],3,2)[bx[1]+200:bx[3],bx[0]:bx[2]]; L.save(np.hstack([gm('base'),gm('sA'),gm('sB')]),R1+'chk-step2m.png')
# ---------------- heads (unplaced crop space, then placed by M like the base)
EP0=L.load(T+'openplate.png'); X=L.load(T+'base-reg.png'); m0=L.load(T+'base-m2.png')[...,0]/255
scrap=(L.lum(X)>176); scrap[:1586]=False; m0=m0*(1-ndi.binary_dilation(scrap,iterations=3)); m0=np.maximum(m0,ndi.binary_fill_holes(m0>0.5)*(1.0)).astype(np.float32)
HR=cbox(1335,180,1495,340); cut=HR[1]+394
H1=L.load(T+'head-t1.png'); H2=L.load(T+'head-t2.png')
# t2 eyes: t1's eyes and lids, moved as a whole (scale + turn + shift from the two eye centres), soft ellipses
p1=np.float32([[147,251],[207,251]])+HR[:2]; p2=np.float32([[146,266],[203,260]])+HR[:2]
A,_=cv2.estimateAffinePartial2D(p1.reshape(-1,1,2),p2.reshape(-1,1,2)); print('eye patch: scale %.3f turn %.1f deg'%(np.hypot(A[0,0],A[1,0]),np.degrees(np.arctan2(A[1,0],A[0,0]))))
E1=cv2.warpAffine(H1,A,(CW,CH),flags=cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE)
em=np.zeros((CH,CW),np.float32); ang=float(np.degrees(np.arctan2(A[1,0],A[0,0])))
cv2.ellipse(em,(int(p2[0,0]),int(p2[0,1])),(19,13),ang,0,360,1.0,-1,cv2.LINE_AA); cv2.ellipse(em,(int(p2[1,0])+3,int(p2[1,1])),(27,13),ang,0,360,1.0,-1,cv2.LINE_AA)
em=ndi.gaussian_filter(em,2.5); H2e=H2*(1-em[...,None])+E1*em[...,None]; L.save(H2e,R1+'head-t2e.png')
a,b,c,d=HR[0]+60,HR[1]+140,HR[0]+280,HR[1]+320
big=lambda I: cv2.resize(I[b:d,a:c],None,fx=3,fy=3,interpolation=cv2.INTER_LANCZOS4)
L.save(np.hstack([big(X),big(H1),big(H2),big(H2e)]),R1+'chk-eyes.png')
W=lambda a: cv2.warpAffine(a,M,(CW,CH),flags=cv2.INTER_AREA,borderMode=cv2.BORDER_REPLICATE)
for k,C,rbn in (('t1',H1,'head-t1-rb.png'),('t2',H2e,'head-t2-rb.png')):
    rb=L.load(T+rbn)[...,0]/255; md=L.matte_diff(C,EP0); hb=L.boxmask(C.shape,[[HR[0]-60,HR[1]-60,HR[2]+60,cut]])
    mh=np.maximum(md,np.clip(ndi.gaussian_filter(L._keep((rb>0.5)&hb,600,0).astype(np.float32),0.8),0,1))*hb
    mt=np.where(hb,mh,m0); f=ndi.binary_fill_holes(mt>0.5); mt=np.maximum(mt,f*(mt>0.5)).astype(np.float32)
    fg,mt=L.decontaminate(C,mt,deep=24); Xs=W(fg); mp=np.clip(W(mt),0,1); out(k,Xs,mp); print(k,L.matte_report(mp,None,Xs,EPw))
hd=cbox(1340,215,1500,345); g=lambda n:(L.paste(EPw,L.load(R1+'pose-%s.png'%n),L.load(R1+'pose-%s-m.png'%n)[...,0]/255))[hd[1]:hd[3],hd[0]:hd[2]]
L.save(np.hstack([g('base'),g('t1'),g('t2')]),R1+'chk-heads.png')
