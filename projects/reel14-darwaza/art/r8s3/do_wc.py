import sys; sys.path.insert(0,'.')
from reg import *
o=load('../../board/frames/S3-01a.png'); H,Wd=o.shape[:2]
static=boxes_mask(o.shape,[(0,0,250,1672),(780,0,941,1672),(0,0,941,70),(250,1380,941,1672)]); static[1150:,540:800]=0
p=load('01a-plate-raw.png'); W,n,e,_,_=sift_align(p,o,static,static); pa=warp_fwd(p,W,o.shape)
print('plate', n, round(e,2), check_pts(pa,o,static))
box=np.zeros((H,Wd),np.uint8); box[66:1372,258:780]=255
# her hand/arm inside the box = pixels close to 01a, connected to the hand seed
ds=cv2.GaussianBlur(np.abs(pa-o).max(2),(0,0),2.5)
low=(ds<20).astype(np.uint8)*255; low=cv2.morphologyEx(low,cv2.MORPH_OPEN,np.ones((5,5),np.uint8))
nl,lab=cv2.connectedComponents(low); her=np.zeros_like(low)
for sx,sy in [(690,1260),(640,1330),(720,1220)]:
    if lab[sy,sx]>0: her[lab==lab[sy,sx]]=255
her=cv2.morphologyEx(her,cv2.MORPH_CLOSE,np.ones((9,9),np.uint8))
her_box=np.zeros_like(her); her_box[1120:1400,520:790]=255; her&=her_box   # the hand only
out=cv2.bitwise_and(box,255-her)
w4=load('w4-c-al.png')
d4=np.abs(cv2.GaussianBlur(w4,(0,0),1.5)-cv2.GaussianBlur(pa,(0,0),1.5)).max(2)
f4=((d4>35)).astype(np.uint8)*255; f4[:, :400]=0; f4[:, 720:]=0; f4[:390]=0; f4[1000:]=0
f4=cv2.morphologyEx(f4,cv2.MORPH_CLOSE,np.ones((25,25),np.uint8))
cn,_=cv2.findContours(f4,cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_SIMPLE)
f4b=np.zeros_like(f4); cv2.drawContours(f4b,[c for c in cn if cv2.contourArea(c)>800],-1,255,-1); f4b=cv2.dilate(f4b,np.ones((13,13),np.uint8))
door=paste(w4,pa,f4b,r=3)
plate=paste(o,door,out,r=1.2); save(plate,'S3-01a-plate.png'); cv2.imwrite('plate_mask.png',out); cv2.imwrite('plate_fig4.png',f4b)
pmask=out
core=np.zeros((H,Wd),np.uint8)
for k in ['w1n','w2-c','w3-c','w4-c']:
    a=load(k+'-al.png')
    d=np.abs(cv2.GaussianBlur(a,(0,0),1.5)-cv2.GaussianBlur(plate,(0,0),1.5)).max(2)
    m=((d>40)&(pmask>0)).astype(np.uint8)*255
    m=cv2.morphologyEx(m,cv2.MORPH_OPEN,np.ones((3,3),np.uint8))
    m=cv2.morphologyEx(m,cv2.MORPH_CLOSE,np.ones((21,21),np.uint8))
    cn,_=cv2.findContours(m,cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_SIMPLE)
    cn=sorted(cn,key=cv2.contourArea,reverse=True)
    corez=np.zeros((H,Wd),np.uint8); corez[420:1220,430:660]=255
    keep=[]
    for c in cn:
        t=np.zeros((H,Wd),np.uint8); cv2.drawContours(t,[c],-1,255,-1)
        if cv2.contourArea(c)>1500 and (t&corez).any(): keep.append(c)
    m2=np.zeros_like(m); cv2.drawContours(m2,keep,-1,255,-1)
    m2=cv2.dilate(m2,np.ones((9,9),np.uint8)); m2&=pmask
    ring=cv2.bitwise_and(cv2.dilate(m2,np.ones((25,25),np.uint8)),255-m2)
    ag,g=gain_match(a,plate,ring)
    outk=paste(plate,ag,m2,r=3)
    nm={'w1n':'w1','w2-c':'w2','w3-c':'w3','w4-c':'w4'}[k]
    save(outk,f'S3-01a-{nm}.png'); cv2.imwrite(f'{nm}mask.png',m2)
    ys,xs=np.where(m2>0)
    print(nm,'gain',g.round(3),'bbox',xs.min(),ys.min(),xs.max(),ys.max(),'outside box maxdiff vs 01a',float(np.abs(outk-o)[box==0].max()),'her hand maxdiff',float(np.abs(outk-o)[her>0].max()) if her.any() else None)
