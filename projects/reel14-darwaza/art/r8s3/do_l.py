import sys; sys.path.insert(0,'.')
from reg import *
v2=load('S3-03a-v2.png'); H,Wd=v2.shape[:2]
static=boxes_mask(v2.shape,[(0,0,941,160),(790,160,941,1400),(0,160,180,500),(480,1230,941,1672)])
for k in ['l1','l2','l3']:
    r=load(f'{k}-raw.png')
    W,n,e,_,_=sift_align(r,v2,static,static); ra=warp_fwd(r,W,v2.shape)
    d=np.abs(cv2.GaussianBlur(ra,(0,0),1.2)-cv2.GaussianBlur(v2,(0,0),1.2)).max(2)
    roi=np.zeros((H,Wd),bool); roi[470:690,436:670]=True
    mk=((d>20)&roi).astype(np.uint8)*255
    mk=cv2.morphologyEx(mk,cv2.MORPH_CLOSE,np.ones((9,9),np.uint8))
    cn,_=cv2.findContours(mk,cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_SIMPLE)
    m2=np.zeros_like(mk); core=np.zeros((H,Wd),np.uint8); core[525:662,462:625]=255
    keep=[]
    for c in cn:
        t=np.zeros((H,Wd),np.uint8); cv2.drawContours(t,[c],-1,255,-1)
        if cv2.contourArea(c)>150 and (t&core).any(): keep.append(c)
    cv2.drawContours(m2,keep,-1,255,-1)
    m2=cv2.bitwise_and(m2,cv2.dilate(core,np.ones((61,61),np.uint8)))
    m2=cv2.dilate(m2,np.ones((7,7),np.uint8)); m2[~roi]=0
    ring=cv2.bitwise_and(cv2.dilate(m2,np.ones((21,21),np.uint8)),255-m2)
    rg,g=gain_match(ra,v2,ring)
    out=paste(v2,rg,m2,r=2)
    save(out,f'S3-03a-v2-{k}.png'); cv2.imwrite(f'{k}mask.png',m2)
    print(k,'inl',n,'err',round(e,2),'gain',g.round(3),'static',check_pts(out,v2,static),'mask px',int((m2>0).sum()),'outside-roi maxdiff',float(np.abs(out-v2)[~roi].max()))
