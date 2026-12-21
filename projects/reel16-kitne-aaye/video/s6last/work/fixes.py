"""fixes-r3.jpg: every frame of the two face changes, before (r2) and after (r3), out of the finished mp4 files. fixes.py OUT PHONE_STRIP"""
import cv2,numpy as np,sys,os
def rd(p):
    c=cv2.VideoCapture(p); L=[]
    while True:
        k,i=c.read()
        if not k: return L
        L.append(i)
V='video/'; a0,a1,b0,b1,f0,f1=[rd(V+p) for p in ('s6face-r2/S6-4a-r2.mp4','s6face-r3/S6-4a-r3.mp4','s6last/S6-4b-r2.mp4','s6last/S6-4b-r3.mp4','s6floor/S6-5-r2.mp4','s6floor/S6-5-r3.mp4')]
def row(L,F,box,n,name,base):
    x0,y0,x1,y1=box; w=1500//n; o=[]
    for f in F:
        i=cv2.resize(L[f][y0:y1,x0:x1],(w,round(w*(y1-y0)/(x1-x0))),interpolation=cv2.INTER_AREA); cv2.putText(i,f'{base+f/30:.2f}',(6,i.shape[0]-8),0,.5,(0,0,0),1,cv2.LINE_AA)
        if f==F[0]: cv2.rectangle(i,(0,0),(78,22),(255,255,255),-1); cv2.putText(i,name,(5,16),0,.5,(0,0,200) if name=='BEFORE' else (0,120,0),1,cv2.LINE_AA)
        o.append(i)
    while len(o)<n: o.append(np.full_like(o[0],255))
    return np.hstack(o)
R=[]; gap=lambda h:R.append(np.full((h,1500,3),255,np.uint8))
for base,old,new,box,n,G in ((109.7,a0,a1,(380,560,970,1210),5,(range(69,74),range(74,79))),(116.3,b0,b1,(370,330,1030,980),6,(range(41,47),range(47,53)))):
    for F in G: R.append(row(old,list(F),box,n,'BEFORE',base)); R.append(row(new,list(F),box,n,'AFTER',base)); gap(10)
assert not os.path.exists(sys.argv[1]); cv2.imwrite(sys.argv[1],np.vstack(R),[cv2.IMWRITE_JPEG_QUALITY,90])
s=lambda i:cv2.resize(i,(360,640),interpolation=cv2.INTER_AREA); cv2.imwrite(sys.argv[2],np.vstack([np.hstack([s(a1[f]) for f in (60,73,76,100,119)]),np.hstack([s(f1[10]),s(f1[70]),s(b1[5]),s(b1[45]),s(b1[77])])]))
