"""Register the green cut-outs to the E3 frame: similarity (scale + move, no rotation or skew) from SIFT matches."""
import sys; sys.path.insert(0,'..')
from lib import *
def key(img):
    r,g,b=img[...,0],img[...,1],img[...,2]
    a=1-np.clip((g-np.maximum(r,b)-25)/90,0,1)
    n,lab,st,_=cv2.connectedComponentsWithStats((a>.5).astype(np.uint8),8)
    k=lab==1+np.argmax(st[1:,4]); a=a*cv2.dilate(k.astype(np.uint8),np.ones((5,5),np.uint8))
    out=img.copy(); edge=cv2.dilate((a<.98).astype(np.uint8),np.ones((5,5),np.uint8))>0
    out[...,1]=np.where(edge|(g>np.maximum(r,b)+12),np.minimum(g,(r+b)/2+4),g)
    return out,a.astype(np.float32)
def reg(src,dst,mask_dst):
    s=cv2.SIFT_create(6000,contrastThreshold=.01); g=lambda i:cv2.cvtColor(np.clip(i,0,255).astype(np.uint8),cv2.COLOR_RGB2GRAY)
    k1,d1=s.detectAndCompute(g(src),None); k2,d2=s.detectAndCompute(g(dst),mask_dst)
    m=[a for a,b in cv2.BFMatcher().knnMatch(d1,d2,k=2) if a.distance<.75*b.distance]
    p=np.float32([k1[a.queryIdx].pt for a in m]); q=np.float32([k2[a.trainIdx].pt for a in m])
    M,inl=cv2.estimateAffinePartial2D(p,q,ransacReprojThreshold=4); p,q=p[inl[:,0]>0],q[inl[:,0]>0]
    pc,qc=p.mean(0),q.mean(0); sc=((p-pc)*(q-qc)).sum()/((p-pc)**2).sum(); t=qc-sc*pc
    print('matches',len(m),'inliers',len(p),'rot deg',round(float(np.degrees(np.arctan2(M[1,0],M[0,0]))),2),'scale',round(float(sc),4),'move',t.round(1),'rms px',round(float(np.sqrt((((p*sc+t)-q)**2).sum(1).mean())),2))
    return np.float32([[sc,0,t[0]],[0,sc,t[1]]])
if __name__=='__main__':
    B=load('../E3-master-f.png');H,W=B.shape[:2]
    m=np.zeros((H,W),np.uint8);m[150:930,40:370]=255
    for f,dst in [('Papa-neutral.png',B),('Papa-turn.png',load('../E3-papa-turn.png'))]:
        im,a=key(load(f)); M=reg(im,dst,m if 'neutral' in f else None)
        ys,xs=np.nonzero(a>.5); print(f,'figure y %',(ys.min()*M[1,1]+M[1,2])/H*100,(ys.max()*M[1,1]+M[1,2])/H*100)
