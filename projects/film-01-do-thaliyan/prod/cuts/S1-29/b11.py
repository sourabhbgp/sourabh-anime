"""head-tip sheet -> t1, t2 (and t3 spare): the base drawing with ONLY the head replaced (above the neck line)."""
import sys, json; sys.path.insert(0,'prod/cuts/S1-29'); from s29 import *
EP0=L.load(T+'openplate.png'); X=L.load(T+'base-reg.png'); m=L.load(T+'base-m2.png')[...,0]/255; B=L.paste(EP0,X,m)
HR=cbox(1335,180,1495,340); n=HR[2]-HR[0]; S=L.load(up('head-sheet-raw')); Aref=B[HR[1]:HR[3],HR[0]:HR[2]]
ex=[[30,30,n-30,340]]; ramp=np.clip((394-np.arange(n))/14,0,1)[:,None]*np.ones((1,n)); ramp=ramp.astype(np.float32)
if len(sys.argv)<2:
    chk=[Aref]
    for k,(c,r) in {'t0':(0,0),'t1':(1,0),'t2':(0,1),'t3':(1,1)}.items():
        cell=cv2.resize(S[2*r*628:2*r*628+1252,2*c*628:2*c*628+1252],(n,n),interpolation=cv2.INTER_AREA)
        Xc,reg=L.register(cell,Aref,ex,scales=np.arange(0.94,1.0601,0.005)); Xc,reg=L.register(cell,Aref,ex,scales=np.arange(reg['scale']-0.004,reg['scale']+0.0041,0.001))
        Xc=L.tone(Xc,Aref,ex); print(k,'scale %.3f shift %.1f,%.1f err %.2f'%(reg['scale'],reg['dx'],reg['dy'],reg['err']))
        C=B.copy(); C[HR[1]:HR[3],HR[0]:HR[2]]=Aref*(1-ramp[...,None])+Xc*ramp[...,None]; L.save(C,T+'head-%s.png'%k); chk.append(C[HR[1]:HR[3],HR[0]:HR[2]])
    L.save(np.hstack(chk),T+'chk-heads.png')
else:
    M=np.float32(json.load(open(T+'fit.json'))['M']); cut=HR[1]+394
    for k in ('t1','t2','t3'):
        C=L.load(T+'head-%s.png'%k); rb=L.load(T+'head-%s-rb.png'%k)[...,0]/255
        md=L.matte_diff(C,EP0); hb=L.boxmask(C.shape,[[HR[0]-60,HR[1]-60,HR[2]+60,cut]])
        mh=np.maximum(md,np.clip(ndi.gaussian_filter(L._keep((rb>0.5)&hb,600,0).astype(np.float32),0.8),0,1))*hb
        mt=np.where(hb,mh,m); f=ndi.binary_fill_holes(mt>0.5); mt=np.maximum(mt,f*(mt>0.5))
        mt[1601:]=0
        Xs=cv2.warpAffine(C,M,(CW,CH),flags=cv2.INTER_AREA,borderMode=cv2.BORDER_REPLICATE); ms=np.clip(cv2.warpAffine(mt.astype(np.float32),M,(CW,CH),flags=cv2.INTER_AREA),0,1)
        L.save(Xs,T+'amma-%s.png'%k); L.save(np.repeat(ms[...,None]*255,3,2),T+'amma-%s-m.png'%k); print(k,L.matte_report(ms,None,Xs,L.load(T+'openplate2.png')))
    mb=m.copy(); mb[1601:]=0; L.save(np.repeat(np.clip(cv2.warpAffine(mb,M,(CW,CH),flags=cv2.INTER_AREA),0,1)[...,None]*255,3,2),T+'base-fit-m.png')
