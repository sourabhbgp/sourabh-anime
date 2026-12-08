import sys; sys.path.insert(0,'.')
from reg import *
F='../../board/frames/'
b1=load(F+'S2S3-b1.png'); b3=load(F+'S2S3-b3.png'); b4=load('b4-raw.png')
def edges(a):
    g=cv2.cvtColor(a.astype(np.uint8),cv2.COLOR_RGB2GRAY)
    e=cv2.Canny(g,40,120).astype(np.float32)
    return cv2.GaussianBlur(e,(0,0),3)
def ecc_h(src,ref,mask):
    W=np.eye(3,dtype=np.float32); crit=(cv2.TERM_CRITERIA_EPS|cv2.TERM_CRITERIA_COUNT,300,1e-7)
    for s in (0.5,1.0):
        if s==1.0: W=W*np.array([[1,1,2],[1,1,2],[.5,.5,1]],np.float32)
        a=cv2.resize(edges(ref),None,fx=s,fy=s); b=cv2.resize(edges(src),None,fx=s,fy=s)
        m=cv2.resize(mask,(a.shape[1],a.shape[0]),interpolation=cv2.INTER_NEAREST)
        _,W=cv2.findTransformECC(a,b,W,cv2.MOTION_HOMOGRAPHY,crit,m,5)
    return W
def wh(src,W,shape): return cv2.warpPerspective(src,W,(shape[1],shape[0]),flags=cv2.INTER_CUBIC|cv2.WARP_INVERSE_MAP,borderMode=cv2.BORDER_REPLICATE)
def lineprof(a, x, y0, y1):
    g=cv2.cvtColor(a.astype(np.uint8),cv2.COLOR_RGB2GRAY).astype(float)
    col=g[y0:y1,x-3:x+3].mean(1); d=np.abs(np.diff(col)); return y0+int(np.argmax(d))
# door base line at x=880 (right of legs), threshold seam at x=60? floor seam y~1300 at x=300
def report(tag,a):
    print(tag,'doorbase@880',lineprof(a,880,350,450),'doorbase@760',lineprof(a,760,360,450),'seam@300',lineprof(a,300,1250,1360),'seam@100',lineprof(a,100,1250,1360),'hinge-top', check_pts(a,b1,boxes_mask(b1.shape,[(700,0,941,430),(110,0,235,300)])))
report('b1',b1); report('b3',b3); report('b4raw',b4)
M=boxes_mask(b1.shape,[(700,0,941,470),(110,0,235,300),(0,1230,941,1672)])
for name,src in [('b3',b3),('b4',b4)]:
    W=ecc_h(src,b1,M); r=wh(src,W,b1.shape); report(name+'r',r); save(r,name+'r_h.png'); np.save('H_'+name+'.npy',W)
