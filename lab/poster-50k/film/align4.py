import cv2, numpy as np, json
from PIL import Image
def nine16(p):
    im=Image.open(p).convert('RGB'); w,h=im.size; tw=int(h*9/16)
    if tw<w: im=im.crop(((w-tw)//2,0,(w-tw)//2+tw,h))
    else: th=int(w*16/9); im=im.crop((0,(h-th)//2,w,(h-th)//2+th))
    return np.asarray(im.resize((1080,1920),Image.LANCZOS))
ref=nine16('s1.png'); rg=cv2.cvtColor(ref,cv2.COLOR_RGB2GRAY)
# background mask: top band + left/right edges (boy is centre)
def bgmask():
    m=np.zeros((1920,1080),np.uint8); m[:620,:]=255; m[:1100,:200]=255; m[:1100,880:]=255; return m
sift=cv2.SIFT_create(4000)
kr,dr=sift.detectAndCompute(rg,bgmask())
bf=cv2.BFMatcher()
out={}
for p in ['s2.png']+[f'w{i}-up.png' for i in range(1,9)]+[f'm{i}-up.png' for i in range(1,10)]:
    im=nine16(p); g=cv2.cvtColor(im,cv2.COLOR_RGB2GRAY)
    k,d=sift.detectAndCompute(g,bgmask())
    ms=[a for a,b in bf.knnMatch(d,dr,k=2) if a.distance<0.75*b.distance]
    src=np.float32([k[m.queryIdx].pt for m in ms]); dst=np.float32([kr[m.trainIdx].pt for m in ms])
    M,inl=cv2.estimateAffinePartial2D(src,dst,method=cv2.RANSAC,ransacReprojThreshold=4)
    s=1.0 if p=='s2.png' else 0.785
    il=inl.ravel()==1; t=np.median(dst[il]-s*src[il],axis=0)
    M=np.float32([[s,0,t[0]],[0,s,t[1]]])
    warped=cv2.warpAffine(im,M,(1080,1920),borderMode=cv2.BORDER_REPLICATE)
    Image.fromarray(warped).save('al_'+p.replace('-up','').replace('.png','')+'.png')
    out[p]=[float(s),float(M[0,2]),float(M[1,2]),int(inl.sum()),len(ms)]
    print(p,'scale %.3f tx %.0f ty %.0f inliers %d/%d'%(s,M[0,2],M[1,2],inl.sum(),len(ms)),flush=True)
Image.fromarray(ref).save('al_s1.png')
json.dump(out,open('align3.json','w'))
