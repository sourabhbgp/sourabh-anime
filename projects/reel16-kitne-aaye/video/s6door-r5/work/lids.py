"""lids.py : his eye in S6-3-02 with the lid half down (he looks at the ball) and shut (the blink), drawn in code on the still. Writes mid/eye-h.png, mid/eye-c.png (whole stills, only the eye differs)."""
import cv2, numpy as np
O='video/s6door-r5/work/mid/'; a=cv2.imread('board/frames/S6-3-02.png').astype(np.float32); X,Y,K=630,740,8      # window, supersampling
w=a[Y:Y+130,X:X+120]; big=cv2.resize(w,None,fx=K,fy=K,interpolation=cv2.INTER_CUBIC); p=lambda L:np.int32(np.float32(L)*K/5)    # points in 5x window pixels
skin=np.median(w[37:60,10:30].reshape(-1,3),0); print('skin',skin)
def poly(L): m=np.zeros(big.shape[:2],np.uint8); cv2.fillPoly(m,[p(L)],255,cv2.LINE_AA); return cv2.GaussianBlur(m,(0,0),2).astype(np.float32)[...,None]/255
def curve(i,P,wid,col):                                            # tapered ink line through a quadratic curve
    P=np.float32(P)*K/5; m=np.zeros(big.shape[:2],np.float32)
    for t in np.linspace(0,1,160): q=(1-t)**2*P[0]+2*t*(1-t)*P[1]+t*t*P[2]; r=wid[0]+(wid[1]-wid[0])*t; cv2.circle(m,tuple(int(v*16) for v in q),int(r*K/5*16),1,-1,cv2.LINE_AA,4)
    m=cv2.GaussianBlur(m,(0,0),1.5)[...,None]; return i*(1-m)+np.float32(col)*m
def arm(i):                                                        # the glasses arm stays on top
    g=np.zeros(big.shape[:2],np.uint8); cv2.fillPoly(g,[p([(0,234),(100,250),(200,262),(300,268),(350,276),(350,322),(300,312),(230,302),(160,298),(100,288),(0,264)])],255); d=(big.max(2)<95)&(g>0); d=cv2.GaussianBlur(d.astype(np.float32),(0,0),1.5)[...,None]; return i*(1-d)+big*d
top=[(160,262),(172,236),(205,205),(255,180),(300,176),(324,196),(322,222),(300,232),(300,275),(160,275)]
low=[(150,296),(230,302),(298,310),(292,345),(272,366),(230,356),(185,330)]
INK=(24,20,22)
def out(n,i):
    s=cv2.resize(i,(120,130),interpolation=cv2.INTER_AREA); d=np.abs(s-w).max(2)>3; o=a.copy(); o[Y:Y+130,X:X+120][d]=s[d]; cv2.imwrite(O+n+'.png',o.round().clip(0,255).astype(np.uint8)); return s
m=poly(top); h=big*(1-m)+skin*m; h=curve(h,[(160,272),(230,262),(318,262)],(3.5,8),INK); h=arm(h); H=out('eye-h',h)
m=poly(low); c=h*(1-m)+skin*m; m=poly([(290,232),(330,232),(330,275),(290,275)]); c=c*(1-m)+skin*m; c=curve(c,[(158,304),(205,345),(290,347)],(4,8.5),INK); c=arm(c); C=out('eye-c',c)
S='/private/tmp/claude-501/s/428241217431/scratchpad/'; f=lambda i,k:cv2.resize(i,None,fx=k,fy=k,interpolation=cv2.INTER_CUBIC); cv2.imwrite(S+'e.jpg',np.hstack([f(i,5) for i in (w,H,C)]))
cv2.imwrite(S+'e2.jpg',np.hstack([cv2.imread(q)[480:1010,360:820] for q in ('board/frames/S6-3-02.png',O+'eye-h.png',O+'eye-c.png')]))
