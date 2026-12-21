"""her.py : her face at the door for SNAP. The plate is ONE drawing (n1-a); from the others only her features and her left arm come in.
Features move point to point between two drawings (never two drawings on top of each other). Coordinates: 941x1672, the drawings' own pixels."""
import cv2,numpy as np
from functools import lru_cache
from scipy.interpolate import RBFInterpolator
W='board/work-hook2/'; H,Wd=1672,941; BX,BY,BW,BH=196,430,468,450                                  # the box of her features
@lru_cache(12)
def D(n): im=cv2.imread(W+n+'.png'); assert im is not None and im.shape==(H,Wd,3),n; return im.astype(np.float32)
def reg(P,s):
    m=np.zeros((H,Wd),np.float32); cv2.fillPoly(m,[np.int32(P)],1,cv2.LINE_AA); return cv2.GaussianBlur(m,(0,0),s)[...,None]
# skin only, inside the hairline and the outline of the face
FACE=reg([(388,468),(486,464),(560,482),(594,515),(608,556),(608,640),(601,700),(590,770),(545,822),(440,852),(350,815),(275,745),(248,690),(238,640),(245,585),(262,535),(300,500)],2.2)
BROW1=[(369,501),(336,485),(295,506),(263,544),(496,500),(531,485),(568,501),(593,528)]
BROW2=[(392,480),(356,508),(311,525),(262,547),(469,480),(511,512),(552,526),(592,545)]
BROW3=[(399,519),(367,558),(320,585),(255,634),(461,521),(501,562),(548,589),(595,632)]
M1=[(394,766),(418,780),(443,785),(468,780),(490,765)]; M2=[(407,788),(420,777),(435,775),(450,777),(463,788)]; M3=[(405,806),(422,799),(438,800),(455,799),(471,806)]
EYE2=[(272,633),(322,580),(371,618),(329,690),(340,647),(340,690),(340,605),(496,622),(540,580),(589,631),(538,688),(527,645),(529,688),(528,603)]
EYE3=[(256,691),(320,677),(383,660),(347,720),(345,695),(347,719),(347,676),(482,660),(536,676),(596,691),(522,720),(524,698),(524,719),(524,676)]
N2=[(449,689),(460,706)]; N3=[(450,720),(459,735)]
EDGE=[(196,430),(430,430),(664,430),(664,560),(664,700),(664,880),(430,880),(196,880),(196,700),(196,560)]
def warp(im,src,dst):                                                                              # im moved so that src lands on dst
    s,d=np.float64(src+EDGE),np.float64(dst+EDGE); q=RBFInterpolator(d/100,s-d,kernel='thin_plate_spline',smoothing=1e-4); g=6
    X,Y=np.meshgrid(np.arange(0,BW+g,g),np.arange(0,BH+g,g)); v=q(np.c_[X.ravel()+BX,Y.ravel()+BY]/100).reshape(X.shape+(2,)).astype(np.float32); yy,xx=np.mgrid[0:BH,0:BW].astype(np.float32)
    m=cv2.remap(v,xx/g,yy/g,cv2.INTER_LINEAR); return cv2.remap(im,xx+BX+m[...,0],yy+BY+m[...,1],cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE)
mid=lambda a,b,t:[tuple(np.multiply(p,1-t)+np.multiply(q,t)) for p,q in zip(a,b)]
A12=(BROW1+M1+EYE2+N2,BROW2+M2+EYE2+N2); A23=(BROW2+M2+EYE2+N2,BROW3+M3+EYE3+N3)
@lru_cache(24)
def features(k):                                                                                   # k = 1..3 : 1 smile, 2 smile gone, 3 eyes down
    n=('n1-a','n2-a','h-a'); i=int(k); t=k-i; o=D(n[i-1])
    if t==0: return o
    a,b=(A12,A23)[i-1]; d=mid(a,b,t); o=o.copy(); o[BY:BY+BH,BX:BX+BW]=warp(D(n[i-1]) if t<.5 else D(n[i]),a if t<.5 else b,d); return o
ARM=reg([(650,650),(960,600),(960,1700),(300,1700),(300,1090),(500,1040),(538,985),(546,945),(592,922),(645,868)],1.5)
def near(P,w):                                                                                     # the skin close round a pair of brows
    m=np.zeros((H,Wd),np.uint8); [cv2.polylines(m,[np.int32(q)],False,1,w) for q in (P[:4],P[4:])]; return m
@lru_cache(1)
def bare():                                                                                        # the plate: n1-a without its brows (the only features that reach outside FACE)
    a=D('n1-a'); m=cv2.dilate((near(BROW1,34)&(a.max(2)<225)).astype(np.uint8),np.ones((9,9),np.uint8)); s=np.zeros_like(m); cv2.fillPoly(s,[np.int32([(254,562),(254,543),(286,498),(319,468),(600,462),(606,560)])],1); m=m&s; return cv2.inpaint(a.astype(np.uint8),m,7,cv2.INPAINT_TELEA).astype(np.float32)
FACE1=np.maximum(FACE,cv2.GaussianBlur(near(BROW1,30).astype(np.float32),(0,0),2)[...,None])
@lru_cache(8)
def armd(n):                                                                                       # colours of the drawing set to the plate (broad, no lines)
    a,b=D(n),D('n1-a'); w=(np.abs(cv2.GaussianBlur(b-a,(0,0),1)).max(2)<20).astype(np.float32); k=cv2.GaussianBlur(w,(0,0),30)[...,None]+.02; return a+np.clip(cv2.GaussianBlur((b-a)*w[...,None],(0,0),30)/k,-16,16)
@lru_cache(12)
def still(k,arm):
    if k==1: o=D('n1-a')
    else: q=FACE1 if k<1.5 else FACE; o=bare()*(1-q)+features(k)*q
    if arm!='n1-a': o=o*(1-ARM)+armd(arm)*ARM
    return o.clip(0,255)
