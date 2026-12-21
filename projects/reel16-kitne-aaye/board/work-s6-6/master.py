"""Standing master, plate res (2 plate px per source px of the close-up): close-up (last frame of S6-4b) over mid over stand. Writes npy/png into board/work-s6-6/c/. Run from the reel folder."""
import cv2,numpy as np,json,os
S='/private/tmp/claude-501/s/122544047081/scratchpad/'; D='board/work-s6-6/'; os.makedirs(D+'c',exist_ok=True)
R=json.load(open(D+'reg.json')); OX,OY,CW,CH=260,60,2900,7700                       # canvas = plate + (OX,OY)
def matte(im,seeds,tol=7):                                              # paper away: flood from the border and from holes given by hand
    h,w=im.shape[:2]; L=cv2.cvtColor(im,cv2.COLOR_BGR2LAB); m=np.zeros((h+2,w+2),np.uint8)
    for s in [(2,2),(w-3,2),(2,h//2),(w-3,h//2)]+seeds: cv2.floodFill(L.copy(),m,s,0,(tol,)*3,(tol,)*3,8|cv2.FLOODFILL_MASK_ONLY|cv2.FLOODFILL_FIXED_RANGE|(255<<8))
    bgm=m[1:-1,1:-1]>0; bgm=cv2.morphologyEx(bgm.astype(np.uint8),cv2.MORPH_OPEN,np.ones((3,3)))
    g=cv2.dilate(bgm,np.ones((3,3)),iterations=2)                       # into the outline
    Y=im.astype(np.float32).mean(2); a=np.where(g>0,np.clip((226-Y)/(226-40),0,1),1.); a=np.where(bgm>0,0,a); return a.astype(np.float32)
def warp(im,a,T):                                                       # 2x image -> canvas, premultiplied
    T=np.float32(T).copy(); T[:,:2]/=2; T[:,2]+=(OX,OY); p=np.dstack([im*a[...,None],a]).astype(np.float32); return cv2.warpAffine(p,T,(CW,CH),flags=cv2.INTER_CUBIC,borderValue=0)
over=lambda a,b:a+b*(1-a[...,3:])
if __name__=='__main__':
    T1=np.vstack([R['mid2plate'],[0,0,1]]); T2=np.vstack([R['stand2mid'],[0,0,1]])
    mid=cv2.imread(D+'mid-1-2x.png').astype(np.float32); st=cv2.imread(D+'stand-1-2x.png').astype(np.float32)
    am=matte(mid.astype(np.uint8),[(2*626,2*1150),(2*412,2*1650)]); as_=matte(st.astype(np.uint8),[(2*437,2*1250),(2*586,2*812)])
    cv2.imwrite(S+'am.png',cv2.resize(am*255,None,fx=.4,fy=.4,interpolation=3)); cv2.imwrite(S+'as.png',cv2.resize(as_*255,None,fx=.4,fy=.4,interpolation=3))
    M=warp(mid,am,T1[:2]); N=warp(st,as_,(T1@T2)[:2])
    C=np.zeros((CH,CW,4),np.float32); p=np.load(S+'fig77.npy'); C[OY:OY+2840,OX:OX+2508]=p
    # colours: kurta of mid and stand onto the close-up's
    def med(P,x0,y0,x1,y1): q=P[y0+OY:y1+OY,x0+OX:x1+OX]; q=q[(q[...,3]>.99)&(q[...,:3].mean(2)>150)]; return np.median(q[:,:3],0)
    b=(1350,1500,1700,2200); k=med(C,*b); km=med(M,*b); b2=(1000,3000,1700,4200); km2=med(M,*b2); kn=med(N,*b2); print('kurta close,mid,mid low,stand',k,km,km2,kn)
    np.save(S+'C.npy',C); np.save(S+'M.npy',M); np.save(S+'N.npy',N)
