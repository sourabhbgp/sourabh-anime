# fixes after the check (FIXES-S3-S4-STILLS.md): only the named stills, new folder out/r2
from lib4 import *
os.makedirs(D+'out/r2',exist_ok=True); F=lambda k:load(D+'out/final/'+k+'.png'); R={}
def poly(sh,P,s=1.5):
    m=np.zeros(sh[:2],np.uint8); cv2.fillPoly(m,[np.array(P,np.int32)],1); return cv2.GaussianBlur(m.astype(np.float32),(0,0),s)
# A4: second needle state; her right hand, wrist and knob stay the base's, the change of needle hides behind the thumb
a=F('S4-1a'); R['S4-1d']=paste(a,F('S4-1d'),poly(a.shape,[(552,1345),(745,1345),(762,1420),(762,1462),(772,1482),(795,1500),(812,1516),(700,1560),(585,1560),(548,1480)],2))
# B8: the same floor shadow as the standing stills, under both feet
i=F('S4-1i'); H,W=i.shape[:2]; sh=np.zeros((H*4,W*4),np.uint8); cv2.ellipse(sh,(470*4,1537*4),(158*4,25*4),8,0,360,255,-1); sh=cv2.resize(sh,(W,H),interpolation=cv2.INTER_AREA).astype(np.float32)/255
v=i.mean(2); fl=((v<112)&(v>60)&((i.max(2)-i.min(2))<26)).astype(np.uint8); fl[:1440]=0; fl[1640:]=0; n,l,s,_=cv2.connectedComponentsWithStats(fl,4); fl=np.isin(l,[j for j in range(1,n) if s[j,4]>260]).astype(np.uint8); fl=cv2.morphologyEx(fl,cv2.MORPH_OPEN,np.ones((5,5),np.uint8))
f0=cv2.GaussianBlur(cv2.dilate(fl,np.ones((2,2),np.uint8)).astype(np.float32),(3,3),.6); dark=np.minimum(i,np.array([68,60,60],np.float32)*np.clip(v/98,.85,1.05)[...,None]); m=sh*f0; R['S4-1i']=i*(1-m[...,None])+dark*m[...,None]
# amber left eye of the straightening, and hair flecks left on the curtain
b=F('S4-4b'); B4=L('B4'); hs=[(0,330,500,1672),(505,352,925,850)]; st=lowmatch(B4,reg(B4,'e4-straight',hs),hs)
R['S4-4a']=brown(paste(b,st,poly(b.shape,[(-9,335),(478,335),(478,900),(466,960),(462,1240),(478,1330),(478,1690),(-9,1690)],2.5)),(326,671))
# A5: a's clean fringe over the brow patch; d and e on c's tired eyes
a=F('S4-3a'); c=F('S4-3c'); q=lambda P:[(230+x/1.6,340+y/1.6) for x,y in P]
hair=np.maximum(poly(a.shape,q([(183,58),(205,38),(275,38),(262,68),(236,88),(214,116),(183,130)]),1),np.maximum(poly(a.shape,q([(60,-20),(405,-20),(372,74),(300,66),(230,52),(130,52),(60,60)]),1.2),np.maximum(poly(a.shape,q([(380,-20),(585,-20),(565,60),(495,124),(430,172),(332,226),(374,116)]),1),poly(a.shape,q([(556,-20),(700,-20),(700,190),(612,196),(590,110)]),1.2))))
c=paste(c,a,hair); R['S4-3c']=c; fm=poly(a.shape,[(232,360),(655,360),(655,690),(232,690)],3); dd=paste(a,c,fm); R['S4-3d']=dd
R['S4-3e']=paste(dd,F('S4-3e'),poly(a.shape,[(352,596),(468,596),(468,654),(352,654)],2.5))
exec(open('work-s4/fix2b.py').read()) if os.path.exists('work-s4/fix2b.py') else None
R.pop('S4-1i')   # out of the film (Sourabh, 2026-12-21)
for k in R: save(R[k],D+'out/r2/'+k+'.png')
f=lambda k,x,y,w,h,Z=560:cv2.resize(np.clip(R[k],0,255).astype(np.uint8)[y:y+h,x:x+w][...,::-1],(round(w*Z/h),Z),interpolation=cv2.INTER_CUBIC)
cv2.imwrite(SP+'r1.png',cv2.vconcat([cv2.resize(cv2.hconcat(r),(2240,round(2240*560/sum(x.shape[1] for x in r)))) for r in ([f('S4-1d',530,1310,411,260),f('S4-1d',741,1320,200,124)],[f('S4-3'+k,230,340,400,340) for k in 'cde'],[f('S4-4a',150,620,200,120),f('S4-4a',0,330,420,260)])]))
