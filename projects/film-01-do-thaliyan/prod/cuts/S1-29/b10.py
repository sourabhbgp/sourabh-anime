"""match the base figure (size, place) and the open room tone to leaf state L6. Whole-image scale + shift only."""
import sys, json; sys.path.insert(0,'prod/cuts/S1-29'); from s29 import *
EP=L.load(T+'openplate.png'); X=L.load(T+'base-reg.png'); m=L.load(T+'base-m2.png')[...,0]/255; L6=L.load(T+'leaf-L6.png'); r6=L.load(T+'leaf-L6-rb.png')[...,0]/255
OPEN=[2146,123,3002,1612]; inner=L.boxmask(EP.shape,[[OPEN[0]+20,OPEN[1]+20,OPEN[2]-90,OPEN[3]+40]])
def meas(a):
    b=L._keep((a>0.5)&inner,2000,0); ys,xs=np.where(b); y1=ys.max(); y0=ys.min(); ft=xs[ys>y1-0.04*(y1-y0)]; return y0,y1,(ft.min()+ft.max())/2
a0,a1,ax=meas(m); b0,b1,bx=meas(r6); s=(b1-b0)/(a1-a0); print('base top %d feet %d x %.0f | L6 top %d feet %d x %.0f | scale %.4f'%(a0,a1,ax,b0,b1,bx,s))
M=np.float32([[s,0,bx-s*ax],[0,s,b1-s*a1]]); json.dump({'M':M.tolist()},open(T+'fit.json','w'))
Xs=cv2.warpAffine(X,M,(CW,CH),flags=cv2.INTER_AREA,borderMode=cv2.BORDER_REPLICATE); ms=np.clip(cv2.warpAffine(m,M,(CW,CH),flags=cv2.INTER_AREA),0,1)
# room tone: the open plate's dark room -> L6's dark room (per channel gain from pixels that are room in both)
x0,y0,x1,y1=OPEN; fig=ndi.binary_dilation((r6>0.2)|(ms>0.2),iterations=25)
room=L.boxmask(EP.shape,[[x0+15,y0+25,x1-130,y1-140]])&~fig&(L.lum(L6)<70)&(L.lum(EP)<90)
g=[float(np.median(L6[...,c][room])/np.median(EP[...,c][room])) for c in range(3)]; print('room px',int(room.sum()),'gain',g,'EP med',[float(np.median(EP[...,c][room])) for c in range(3)],'L6 med',[float(np.median(L6[...,c][room])) for c in range(3)])
dark=np.clip((110-L.blur(EP,2).max(2))/40,0,1)*L.boxmask(EP.shape,[OPEN]); EP2=EP*(1-dark[...,None])+EP*np.float32(g)*dark[...,None]
L.save(EP2,T+'openplate2.png'); L.save(Xs,T+'base-fit.png'); L.save(np.repeat(ms[...,None]*255,3,2),T+'base-fit-m.png')
F=L.paste(EP2,Xs,ms); L.save(F,T+'base-full2.png'); L.save(F,D+'stop-key-source.png')
R=cbox(1228,160,1601,720); L.save(np.hstack([L6[R[1]:R[3],R[0]:R[2]],F[R[1]:R[3],R[0]:R[2]],EP2[R[1]:R[3],R[0]:R[2]]])[::2,::2],T+'chk-fit.png')
print('height master px %.0f, share of opening %.3f'%((b1-b0)/K,(b1-b0)/(1597-123)))
