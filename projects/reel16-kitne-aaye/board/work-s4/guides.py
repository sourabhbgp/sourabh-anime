# placement guides (rough paste-ups at the plan's percent table) for the shot masters; Codex redraws them as one drawing
import cv2,numpy as np
W,H=941,1672; R='refs/s4/'
def rd(p): return cv2.imread(p).astype(np.float32)
def fit(a): return cv2.resize(a,(W,H),interpolation=cv2.INTER_AREA)
def cut(a,box=None,thr=26):
    # alpha by flood of the plain grey background from the borders
    if box: a=a[box[1]:box[3],box[0]:box[2]]
    h,w=a.shape[:2]; f=np.zeros((h+2,w+2),np.uint8); b=cv2.GaussianBlur(a,(3,3),0).astype(np.uint8).copy(); bg=np.median(a[:12,:12].reshape(-1,3),0)
    near=(np.abs(a-bg).max(2)<thr).astype(np.uint8); n,l=cv2.connectedComponents(near); edge=set(np.r_[l[0],l[:,0],l[:,-1]])-{0}
    m=np.isin(l,[e for e in edge if (l==e).sum()>200]); al=(~m).astype(np.uint8); al=cv2.erode(al,np.ones((3,3),np.uint8)); return a,cv2.GaussianBlur(al.astype(np.float32),(3,3),0)
def put(bg,s,al,k,src,dst):
    M=np.float32([[k,0,dst[0]-k*src[0]],[0,k,dst[1]-k*src[1]]]); i=cv2.warpAffine(s,M,(W,H),flags=cv2.INTER_AREA); m=cv2.warpAffine(al,M,(W,H))[...,None]; return bg*(1-m)+i*m
def grid(p):
    a=cv2.imread(p); h,w=a.shape[:2]
    for i in range(1,10): cv2.line(a,(w*i//10,0),(w*i//10,h),(255,0,0),1); cv2.line(a,(0,h*i//10),(w,h*i//10),(255,0,0),1)
    return a
if __name__=='__main__':
    v1=fit(rd(R+'v1-t1c.png')); v2=fit(rd(R+'v2-t1b.png')); v3=fit(rd(R+'v3-t1.png'))
    a,al=cut(rd(R+'lead-ask-t2.png')); print('ask',a.shape, 'x range of hair', np.where(al[60:300].max(0)>.5)[0][[0,-1]])
    g=cv2.GaussianBlur(v1,(0,0),2.2); g=put(g,a,al,.48,(505,370),(.42*W,.205*H))
    h,hl=cut(rd(R+'mum-hands-a-t2-g.png')); g=put(g,h,hl,.40,(300,0),(.60*W,.80*H)); cv2.imwrite('work-s4/g1.png',g)
    s,sl=cut(rd(R+'mum-sit-t3-g.png')); print('sit',s.shape); f=s.astype(int); must=(f[...,2]>190)&(f[...,1]>130)&(f[...,0]<70)
    cv2.imwrite('work-s4/g5a.png',s); cv2.imwrite('work-s4/v2.png',v2); cv2.imwrite('work-s4/v3.png',v3); cv2.imwrite('work-s4/v1.png',v1)
    g=cv2.GaussianBlur(v1,(0,0),2.2); g=put(g,a,al,.61,(505,370),(.42*W,.205*H)); g=put(g,h,hl,.40,(300,0),(.655*W,.80*H)); cv2.imwrite('work-s4/g1.png',g.astype(np.uint8))
    c=rd(R+'lean-close-t1b-s-g.png')[51:51+1066,90:690]; c=cv2.resize(c,(W,H),interpolation=cv2.INTER_CUBIC); cv2.imwrite('work-s4/g3.png',np.clip(c,0,255).astype(np.uint8))
