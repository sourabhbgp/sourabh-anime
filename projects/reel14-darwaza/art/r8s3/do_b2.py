import sys; sys.path.insert(0,'.')
from reg import *
F='../../board/frames/'
b1=load(F+'S2S3-b1.png'); b3=load(F+'S2S3-b3.png'); b4=load('b4-raw.png')
H,Wd=b1.shape[:2]
static=boxes_mask(b1.shape,[(700,0,941,430),(110,0,235,300)])
# 1) global similarity b3 -> b1 on door+garden
W3,n,e,_,_=sift_align(b3,b1,static,static); b3a=warp_fwd(b3,W3,b1.shape)
# 2) b1's clean door/door-base/right floor (no shoe there) over b3a, right of his right leg
# cut along his right jeans edge: per row, rightmost navy pixel (b3a), ramp 4 px right of it
hsv=cv2.cvtColor(b3a.astype(np.uint8),cv2.COLOR_RGB2HSV)
navy=((hsv[...,0]>100)&(hsv[...,0]<130)&(hsv[...,2]<120)).astype(np.uint8)
navy=cv2.morphologyEx(navy,cv2.MORPH_OPEN,np.ones((5,5),np.uint8))
mf=np.zeros((H,Wd),np.float32)
for y in range(0,600):
    xs=np.where(navy[y,600:800])[0]
    e=600+xs.max() if len(xs) else 715
    e=max(e,700)
    mf[y,:]=np.clip((np.arange(Wd)-(e+2))/4.0,0,1)
mf[560:600]*=np.clip((600-np.arange(560,600))/40.0,0,1)[:,None]
mf=mf[...,None]
b1g,g=gain_match(b1,b3a,boxes_mask(b1.shape,[(740,450,941,560)]))
b3r=b3a*(1-mf)+b1*mf
save(b3r,'S2S3-b3r.png')
# 3) b4: align to b3 raw (same chat look), then same warp, then paste only the changed legs/feet/trolley
W4,n4,e4,_,_=sift_align(b4,b3,static,static); W4c=np.vstack([W3,[0,0,1]])@np.vstack([W4,[0,0,1]])
b4a=warp_fwd(b4,W4c[:2],b1.shape)
d=np.abs(cv2.GaussianBlur(b4a,(0,0),2)-cv2.GaussianBlur(b3a,(0,0),2)).max(2)
roi=np.zeros((H,Wd),bool); roi[0:1150,0:760]=True
mk=((d>18)&roi).astype(np.uint8)*255
mk=cv2.morphologyEx(mk,cv2.MORPH_CLOSE,np.ones((25,25),np.uint8))
mk=cv2.dilate(mk,np.ones((15,15),np.uint8))
# fill holes
cnts,_=cv2.findContours(mk,cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_SIMPLE)
big=[c for c in cnts if cv2.contourArea(c)>3000]
mk2=np.zeros_like(mk); cv2.drawContours(mk2,big,-1,255,-1)
b4g,g4=gain_match(b4a,b3r,cv2.bitwise_and(cv2.dilate(mk2,np.ones((41,41),np.uint8)),255-mk2))
b4c=paste(b3r,b4g,mk2,r=5)
save(b4c,'S2S3-b4.png'); cv2.imwrite('b4mask.png',mk2)
print('W3',W3.round(4).tolist(),'W4 inl',n4,'gain',g4.round(3))
for nm,a in [('b3 raw',b3),('b3r',b3r),('b4',b4c)]:
    print(nm,'door+garden',check_pts(a,b1,static),'door-right-floor',check_pts(a,b1,boxes_mask(b1.shape,[(728,0,941,560)])))
print('b4 vs b3r outside mask max diff', float(np.abs(b4c-b3r)[cv2.dilate(mk2,np.ones((31,31),np.uint8))==0].max()))
