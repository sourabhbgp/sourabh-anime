import cv2,numpy as np,sys
W='video/s1r7/workG/'; F=[int(x) for x in sys.argv[2:]]; n=len(F)//2
def rd(p):
    c=cv2.VideoCapture(p); r=[]
    while 1:
        ok,i=c.read()
        if not ok: return r
        r.append(i)
r=rd('video/s1r6/S1-00-r6.mp4'); v=None if sys.argv[1]=='stills' else rd(sys.argv[1]); a=[];b=[]
for f in F:
    q=cv2.imread(W+f'out/s/{f}.png') if v is None else v[f-120]
    for l,i in((a,r[f-120]),(b,q)): i=i.copy(); cv2.line(i,(940,0),(940,1919),(0,0,255),3); t=cv2.resize(i,(300,533),interpolation=cv2.INTER_AREA); cv2.putText(t,str(f),(8,30),0,.9,(255,255,255),2); l.append(t)
h=np.hstack; cv2.imwrite(W+'out/cmp1.jpg',np.vstack([h(a[:n]),h(b[:n])])); cv2.imwrite(W+'out/cmp2.jpg',np.vstack([h(a[n:]),h(b[n:])]))
