import sys; sys.path.insert(0,'..')
from reg import *
o=load('../../../board/frames/S3-01a.png'); H,Wd=o.shape[:2]
static=boxes_mask(o.shape,[(0,0,250,1672),(780,0,941,1672),(0,0,941,70),(250,1380,941,1672)]); static[1150:,540:800]=0
def al(f):
    r=load(f); W,n,e,_,_=sift_align(r,o,static,static); a=warp_fwd(r,W,o.shape)
    print(f,'scale',round(float(np.hypot(W[0,0],W[1,0])),4),'resid',check_pts(a,o,static)); return a
c=al('01a-clean.png')
def blob(a,b,thr,core,area=1500):
    d=np.abs(cv2.GaussianBlur(a,(0,0),1.5)-cv2.GaussianBlur(b,(0,0),1.5)).max(2)
    m=(d>thr).astype(np.uint8)*255; m=cv2.morphologyEx(m,cv2.MORPH_OPEN,np.ones((3,3),np.uint8))
    m=cv2.morphologyEx(m,cv2.MORPH_CLOSE,np.ones((21,21),np.uint8))
    cn,_=cv2.findContours(m,cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_SIMPLE); keep=[]
    for q in cn:
        t=np.zeros((H,Wd),np.uint8); cv2.drawContours(t,[q],-1,255,-1)
        if cv2.contourArea(q)>area and (t&core).any(): keep.append(q)
    m2=np.zeros_like(m); cv2.drawContours(m2,keep,-1,255,-1); return cv2.dilate(m2,np.ones((9,9),np.uint8))
box=np.zeros((H,Wd),np.uint8); box[66:1372,258:780]=255
core=np.zeros((H,Wd),np.uint8); core[450:1260,380:740]=255
# her hand inside the doorway: keep from 01a always (pixels where clean ~ 01a near the hand seed)
ds=cv2.GaussianBlur(np.abs(c-o).max(2),(0,0),2.5); low=(ds<20).astype(np.uint8)*255
nl,lab=cv2.connectedComponents(low); her=np.zeros_like(low)
for sx,sy in [(690,1260),(640,1330),(720,1220)]:
    if lab[sy,sx]>0: her[lab==lab[sy,sx]]=255
hb=np.zeros_like(her); hb[1120:1400,520:790]=255; her&=hb
her=cv2.dilate(cv2.morphologyEx(her,cv2.MORPH_CLOSE,np.ones((9,9),np.uint8)),np.ones((3,3),np.uint8))
old=blob(o,c,35,core)&box&(255-her)            # old him in 01a
ring=cv2.bitwise_and(cv2.dilate(old,np.ones((25,25),np.uint8)),255-old)
cg,_=gain_match(c,o,ring)
plate=paste(o,cg,old,r=4); save(plate,'S3-01a-plate2.png')
for k in ['w1','w2','w3']:
    a=al(f'{k}-raw.png')
    m=blob(a,plate,40,core)&box
    ring=cv2.bitwise_and(cv2.dilate(m,np.ones((25,25),np.uint8)),255-m)
    ag,g=gain_match(a,plate,ring)
    out=paste(plate,ag,m,r=3); save(out,f'S3-01a-{k}.png'); cv2.imwrite(f'{k}mask.png',m)
    ys,xs=np.where(m>0); print(k,'gain',g.round(3),'bbox',xs.min(),ys.min(),xs.max(),ys.max(),
      'outside-door maxdiff vs 01a',round(float(np.abs(out-o)[box==0].max()),1),'her hand maxdiff',round(float(np.abs(out-o)[her>0].max()),1))
ys,xs=np.where(old>0); print('01a him bbox',xs.min(),ys.min(),xs.max(),ys.max())
