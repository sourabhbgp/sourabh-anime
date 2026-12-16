# cuts the boy of version B (s107-B3) into a layer. Every edge of him is dark ink, so alpha is solved from local background and local ink.
import cv2,numpy as np
W='video/s1/workB/'; K=lambda n:cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(n,n))
def mask(im):
    L=im.max(2)
    def flood(t,seed,clip):
        f=np.zeros(L.shape,np.uint8); x,y,X,Y=clip; f[y:Y,x:X]=L[y:Y,x:X]>=t
        n,l=cv2.connectedComponents(f,connectivity=4); return l==l[seed[1],seed[0]]
    H,Wd=L.shape; bg=flood(85,(200,1300),(0,0,Wd,H)); bg[:742]=True
    n,l=cv2.connectedComponents((~bg).astype(np.uint8),connectivity=4); fg=l==l[1500,700]
    fg&=~flood(78,(895,1220),(845,1080,941,1300)); fg&=~flood(85,(925,845),(895,828,941,862))
    fg[735:744,805:818]=False
    fg=cv2.morphologyEx(fg.astype(np.uint8),cv2.MORPH_OPEN,np.ones((1,1)))>0
    n,l,st,_=cv2.connectedComponentsWithStats((~fg).astype(np.uint8)); 
    for i in range(1,n):
        if st[i,4]<8: fg[l==i]=True
    n,l=cv2.connectedComponents(fg.astype(np.uint8)); return l==l[1500,700]
def layer(im,fg):
    """im float BGR, fg bool -> colour, alpha"""
    f=fg.astype(np.uint8); out=(cv2.dilate(f,K(9))==0).astype(np.float32); B=np.zeros_like(im); wt=np.zeros(f.shape,np.float32)
    for s in (2.5,5,12,30):
        d=cv2.GaussianBlur(out,(0,0),s); b=cv2.GaussianBlur(im*out[:,:,None],(0,0),s)/np.maximum(d,1e-5)[:,:,None]; k=np.clip(d/.05,0,1)*(1-wt); B+=b*k[:,:,None]; wt+=k
    B/=np.maximum(wt,1e-4)[:,:,None]; Lb=B.mean(2); L=im.mean(2)
    ink=cv2.erode(np.where(cv2.dilate(f,K(3))>0,L,255).astype(np.float32),K(5)); ink=np.minimum(ink,Lb-25)
    a=np.clip((Lb-L)/(Lb-ink),0,1); inner=cv2.erode(f,K(5))>0; band=(cv2.dilate(f,K(5))>0)&~inner
    a=np.where(inner,1,np.where(band,a,0)).astype(np.float32); a[(cv2.erode(f,K(3))>0)]=1; a=np.clip((a-.12)/.86,0,1)
    C=np.clip((im-(1-a[:,:,None])*B)/np.maximum(a,.15)[:,:,None],0,255); C=np.where(a[:,:,None]>.98,im,np.minimum(C,im)); return C,a
if __name__=='__main__':
    im=cv2.imread('board/refs/s107-B3.png').astype(np.float32); fg=mask(im); C,a=layer(im,fg); print(fg.mean(),a.mean())
    np.savez_compressed(W+'boy.npz',c=C.astype(np.uint8),a=(a*255).round().astype(np.uint8))
    far=cv2.imread('board/refs/s107-far-soft.png').astype(np.float32); o=C*a[:,:,None]+far*(1-a[:,:,None]); cv2.imwrite(W+'in/07-comp0.png',o)
    g=C*a[:,:,None]+np.array([60,200,60.])*(1-a[:,:,None]); S='/private/tmp/claude-501/s/366970917954/scratchpad/'
    r=lambda q,b:cv2.resize(q[b[1]:b[3],b[0]:b[2]].clip(0,255).astype(np.uint8),None,fx=3,fy=3,interpolation=cv2.INTER_CUBIC)
    cv2.imwrite(S+'c2.png',np.hstack([r(o,(540,735,941,1335)),r(g,(540,735,941,1335))]))
