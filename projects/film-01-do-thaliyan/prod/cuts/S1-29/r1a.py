"""Round 1, step a: warm open room with a floor, the ONE base figure placed on the sill (scale + shift as a whole),
hair edge decontaminated, and the 2x2 step-sheet template (lower body, cells pre-filled)."""
import sys, json; sys.path.insert(0,'prod/cuts/S1-29'); from s29 import *
from PIL import Image
R1='/tmp/s1lib/s29r1/'; OPEN=[2146,123,3002,1612]
EP=L.load(T+'openplate.png'); X=L.load(T+'base-reg.png'); m0=L.load(T+'base-m2.png')[...,0]/255
# ---- room: the base drawing's own warm room; the floor reads: a soft warm lift toward the sill, strongest at the picture-left (sun side)
yy,xx=np.mgrid[0:CH,0:CW].astype(np.float32); x0,y0,x1,y1=OPEN
v=np.clip((yy-(y1-330))/330,0,1)**1.6; h=0.55+0.45*np.clip((x1-xx)/(x1-x0),0,1)
lift=(v*h*L.boxmask(EP.shape,[OPEN]))[...,None]*np.float32([46,30,16]); EPw=np.clip(EP+lift,0,255); L.save(EPw,R1+'room.png')
# ---- base: clean edge, then placed (whole image scale + shift)
scrap=(L.lum(X)>176); scrap[:1586]=False; m0=m0*(1-ndi.binary_dilation(scrap,iterations=3)); m0=np.maximum(m0,ndi.binary_fill_holes(m0>0.5)*(1.0)).astype(np.float32)   # flakes of the lit sill under the toes are not figure
fg,m=L.decontaminate(X,m0,deep=24)
s=0.9358; FEET=1604
ys,xs=np.where(m0>0.5); print('matte bottom',ys.max())
M=np.float32([[s,0,157.66],[0,s,FEET-s*ys.max()]]); json.dump({'M':M.tolist()},open(R1+'fit.json','w'))
W=lambda a,fl=cv2.INTER_AREA: cv2.warpAffine(a,M,(CW,CH),flags=fl,borderMode=cv2.BORDER_REPLICATE)
Xs=W(fg); ms=np.clip(W(m),0,1); L.save(Xs,R1+'base-fg.png'); L.save(np.repeat(ms[...,None]*255,3,2),R1+'base-m.png')
F=L.paste(EPw,Xs,ms); L.save(F,R1+'base-full.png')
ys,xs=np.where(ms>0.5); print('placed: master y %.1f..%.1f x %.1f..%.1f height %.1f'%(ys.min()/K+150,ys.max()/K+150,xs.min()/K+557,xs.max()/K+557,(ys.max()-ys.min())/K))
print(L.matte_report(ms,None,Xs,EPw))
g=np.repeat(ms[...,None],3,2)*255
a,b,c,d=cbox(1340,215,1500,330); L.save(np.hstack([F[b:d,a:c],g[b:d,a:c]]),R1+'chk-hair.png')
a,b,c,d=cbox(1330,590,1510,700); L.save(np.hstack([F[b:d,a:c],g[b:d,a:c]]),R1+'chk-feet.png')
a,b,c,d=cbox(1228,160,1601,720); L.save(F[b:d,a:c][::2,::2],R1+'chk-whole.png')
# ---- step sheet template: master box 200x200 around the legs, 2x2 cells of 626
SR=(1318,500,1518,700); bx=cbox(*SR); json.dump({'SR':SR},open(R1+'sr.json','w'))
e=Image.fromarray(np.clip(F[bx[1]:bx[3],bx[0]:bx[2]],0,255).astype(np.uint8)).resize((626,626),Image.LANCZOS)
S=Image.new('RGB',(1254,1254),'white')
for i in range(4): S.paste(e,((i%2)*628,(i//2)*628))
S.save(D+'step-template.png')
