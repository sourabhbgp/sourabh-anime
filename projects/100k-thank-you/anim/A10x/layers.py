"""All layers of the swing at the walk's own size (1080x1920), built on the walk's frame 0. Saves layers.npz."""
import sys; sys.path.insert(0,'anim')
from figlib import *
S_='/private/tmp/claude-501/s/795538347887/scratchpad/'; D='anim/A10x/'; R=D+'raw/'; q=W/941
MW=np.memmap(S_+'w.raw',np.uint8,'r').reshape(-1,H,W,3); m0=np.asarray(MW[0]).astype(np.float32)
yy,xx=np.mgrid[0:H,0:W].astype(np.float32); kx,ky=xx/q,yy/q
g=lambda n: cv2.resize(fitkey(load(up(R+n+'.png'))),(W,H),interpolation=cv2.INTER_AREA)
us=lambda a: np.clip(a+.6*(a-cv2.GaussianBlur(a,(0,0),1.2)),0,255)
gr=g('green'); A0=matte2(gr)[...,3]; ins=nd.binary_erosion(A0>250,iterations=3)
gr=affine_to(m0,gr,ins.astype(np.float32),1.0); Q=matte2(gr); A=Q[...,3]
print('man tone: drawing vs model',(m0-Q[...,:3])[ins].mean(0).round(1))
# the man: the walk's own pixels inside, drawing's clean edge at the rim
inn=nd.gaussian_filter((nd.binary_erosion(A>250,iterations=2)).astype(np.float32),1)[...,None]
def tone(a,al):
    z=nd.binary_erosion(al>250,iterations=4)&ins; return np.clip(a+np.median((m0-a)[z],0),0,255)
man=premul(np.dstack([m0*inn+tone(us(Q[...,:3]),A)*(1-inn),A]))
# background = the walk's frame 0 with only the man taken out (his ground shadow stays)
pl=g('plate'); far=~nd.binary_dilation(A>40,iterations=14); pl=us(affine_to(m0,pl,far.astype(np.float32),1.0))
sh=m0-pl; wide=nd.binary_dilation(A>10,iterations=9); near=nd.binary_dilation(A>10,iterations=3); hole=np.where(ky<1130,wide,near).astype(np.float32)
hole[630:725,690:860]=1; hole=nd.gaussian_filter(hole,1.2)[...,None]; pl2=pl+np.where(far[...,None],sh,0)*0
bg=m0*(1-hole)+pl2*hole
# bag on the shoulder
P=np.float32([(487,590),(500,580),(545,583),(562,598),(597,581),(622,584),(636,604),(630,616),(592,618),(600,637),(637,668),(677,708),(712,748),(738,798),(753,840),(744,890),(710,925),(660,943),(625,943),(586,935),(542,906),(516,850),(510,808),(513,785),(517,772),(518,752),(528,735),(545,690),(549,640),(553,618),(492,607)])*q
m=np.zeros((H,W),np.uint8); cv2.fillPoly(m,[P.astype(np.int32)],1); e,d=cv2.erode(m,np.ones((13,13))),cv2.dilate(m,np.ones((15,15)))
gc=np.full((H,W),cv2.GC_BGD,np.uint8); gc[d>0]=cv2.GC_PR_BGD; gc[m>0]=cv2.GC_PR_FGD; gc[e>0]=cv2.GC_FGD; gc[A<60]=cv2.GC_BGD
x0,x1,y0,y1=520,900,640,1110
roi=np.clip(Q[y0:y1,x0:x1,:3],0,255).astype(np.uint8); gg=gc[y0:y1,x0:x1].copy(); cv2.grabCut(roi,gg,None,np.zeros((1,65)),np.zeros((1,65)),6,cv2.GC_INIT_WITH_MASK)
bm=np.zeros((H,W),np.float32); bm[y0:y1,x0:x1]=((gg==1)|(gg==3)); bm=nd.binary_opening(bm>0,iterations=2); lab,n=nd.label(bm); bm=lab==1+np.argmax(nd.sum(bm,lab,range(1,n+1))); bm=nd.binary_fill_holes(nd.binary_closing(bm,iterations=3)); bm=nd.gaussian_filter(bm.astype(np.float32),.9)[...,None]
BAG=man*bm; BAGA=bm
# arms
JN=json_=dict(
 sw0=((580,680),(627,832),(680,1030)), sw05=((580,680),(652,800),(748,962)), sw1=((580,672),(662,738),(794,806)), sw15=((578,668),(683,672),(716,566)),
 sw2=((578,668),(722,634),(584,514)), sw25=((582,690),(616,782),(535,608)))
MASKP=dict(
 sw0=[(590,625),(640,690),(690,820),(720,1040),(700,1052),(650,1052),(635,960),(585,880),(577,800),(566,760),(566,700),(580,660)],
 sw05=[(590,625),(640,690),(715,790),(790,960),(770,995),(715,985),(640,880),(580,790),(566,735),(566,700),(580,660)],
 sw1=[(565,612),(620,640),(720,700),(830,770),(822,830),(750,835),(640,780),(562,735),(556,690)],
 sw15=[(560,612),(660,605),(690,540),(720,535),(752,560),(745,620),(705,690),(640,720),(560,735),(556,680)],
 sw2=[(570,612),(630,610),(640,600),(545,530),(540,500),(580,480),(625,500),(730,600),(738,640),(690,680),(578,735),(564,690)],
 sw25=[(500,582),(540,578),(577,598),(614,650),(642,703),(662,720),(658,785),(625,830),(590,818),(566,760),(553,720),(553,690),(545,655),(503,645)])
for n in('sw12','sw17','sw22'):
    if os.path.exists(R+n+'n.png'): print('in-between present',n)
left=ins&(kx<470)
out={}; JR={}
def aff(ref,a,box):
    import io,contextlib,re,ast
    b=io.StringIO()
    with contextlib.redirect_stdout(b): r=affine_to(ref,a,box,1.0)
    s=b.getvalue(); print(s.strip()); return r,np.array(ast.literal_eval(s[s.index('[['):].strip()),np.float64)
for n in JN:
    a,Mx=aff(m0,g(n),left.astype(np.float32)); qn=matte2(a); pm=tone(us(qn[...,:3]),np.minimum(qn[...,3],A*(kx<540))); al=qn[...,3]
    mk=np.zeros((H,W),np.uint8); cv2.fillPoly(mk,[(np.float32(MASKP[n])*q).astype(np.int32)],1)
    # inside the polygon: drop bag-black and peel beyond the fist
    r_,g_,b_=qn[...,0],qn[...,1],qn[...,2]; F=np.float32(JN[n][2])*q; E=np.float32(JN[n][1])*q
    col=((b_-r_>12)|(r_-b_>45))&(qn[...,3]>150)&(mk>0)           # denim, skin or cuff
    u=(F-E)/np.linalg.norm(F-E); along=(xx-F[0])*u[0]+(yy-F[1])*u[1]
    col&=~((g_>r_*.95)&(g_>b_*1.2)); col&=~((n!='sw25')&(g_>r_*.72)&(r_-b_>110)&(np.hypot(xx-F[0],yy-F[1])<150)&(along>-45)&(g_>r_*.60))           # peel yellow near the fist
    col=nd.binary_opening(col,iterations=1); lab,k_=nd.label(nd.binary_dilation(col,iterations=2)); 
    if k_: col=lab==1+np.argmax(nd.sum(col,lab,range(1,k_+1)))
    arm=nd.binary_closing(col,iterations=4)|col; arm=nd.binary_dilation(arm,iterations=2)&(mk>0); arm=nd.binary_fill_holes(arm)
    am=nd.gaussian_filter(arm.astype(np.float32),.9)*al/255
    Mi=np.linalg.inv(np.vstack([Mx,[0,0,1]])); JR[n]=[tuple((Mi@[a_*q,b__*q,1])[:2]) for a_,b__ in JN[n]]
    out[n]=premul(np.dstack([np.clip(pm,0,255),am*255]))
    if n=='sw2': body2=premul(np.dstack([np.clip(pm,0,255),al])); 
    if n=='sw0': body0=premul(np.dstack([np.clip(pm,0,255),al]))
# body without right arm: left from the walk frame, right half from sw2 (arm up), shoulder stub cut
sx=np.clip((kx-(478))/8,0,1); sx=np.where((ky>955),0,sx)        # take sw2 right of 505 above the hem
hemz=np.clip((kx-470)/14,0,1)*np.clip((ky-860)/20,0,1)*np.clip((980-ky)/14,0,1)   # hem right half hidden by the bag
w2=np.maximum(sx*np.clip((ky-572)/6,0,1),hemz)[...,None]
stub=((kx<577)|(ky>728)).astype(np.float32); stub=nd.gaussian_filter(stub,1.)[...,None]
body=(man*(1-BAGA))*(1-w2)+body2*w2*stub
bd=nd.gaussian_filter(nd.binary_dilation(BAGA[...,0]>.1,iterations=5).astype(np.float32),.8)[...,None]
kb=man*(1-bd); z=(kb[...,3]>40)&(kx>577)&(ky<940); lab,n_=nd.label(z); sz=nd.sum(z,lab,range(1,n_+1)); dele=np.isin(lab,[i+1 for i,v_ in enumerate(sz) if v_<1500]); kb=kb*(1-nd.binary_dilation(dele,iterations=3)[...,None]*(kx>577)[...,None]*(ky<940)[...,None])
kb=np.where((bd>.02)&((kx<577)|(ky>740))[...,None],man*(1-bd)+body*bd,kb)
lo=np.where(((kx>535)&(ky<700)&(ky>560))[...,None],np.minimum(1,body0[...,3:]/np.maximum(body[...,3:],1)),1); bodylo=body*lo
np.savez(D+'layers.npz',bg=bg.astype(np.float32),man=man.astype(np.float32),BAG=BAG.astype(np.float32),bodylo=bodylo.astype(np.float32),body=body.astype(np.float32),kb=kb.astype(np.float32),A=A.astype(np.float32),**{'arm_'+n:v.astype(np.float32) for n,v in out.items()})
import pickle; pickle.dump(JR,open(D+'joints.pkl','wb'))
v=lambda L: over(np.full((H,W,3),(0,150,200),np.float32),np.clip(L,0,255))[300:1700]
strip([np.vstack([bg[300:1700]]),v(man),v(BAG),v(body),v(kb)]+[v(out[n]) for n in out],D+'lay.png',cols=6,w=420)
