"""Numbers for a joined file: check.py file [strip.jpg]: black, repeated and jumping frames; strip of about 30 frames with times."""
import cv2,numpy as np,sys
c=cv2.VideoCapture(sys.argv[1]); p=None; R=[]; T=[]; H=[]
FS=[0,60,119,130,150,180,190,209,240,262,284,317,330,346,380,396,427,437,455,480,510,536,540,575,588,604,622,650,700,748,785,820,845,862,884]
f=0
while 1:
    ok,i=c.read()
    if not ok: break
    g=cv2.cvtColor(cv2.resize(i,(270,480),interpolation=cv2.INTER_AREA),6).astype(float); q=cv2.GaussianBlur(g,(0,0),3)
    R.append((g.mean(),0 if p is None else np.abs(g-p[0]).mean(),0 if p is None else np.abs(q-p[1]).max())); p=(g,q)
    if f in FS: t=cv2.resize(i,(270,480),interpolation=cv2.INTER_AREA); cv2.rectangle(t,(0,0),(86,26),(0,0,0),-1); cv2.putText(t,f'{f/30:.2f}s',(5,19),0,.55,(255,255,255),1,cv2.LINE_AA); T.append(t)
    f+=1
R=np.array(R); print('frames',len(R),'luma',R[:,0].min().round(1),R[:,0].max().round(1)); d=R[1:,1]; print('repeated (<.02):',[i+1 for i in np.where(d<.02)[0]],'smallest',d.min().round(3),'at',d.argmin()+1)
print('big local changes:',[(i,round(R[i,1],2),round(R[i,2])) for i in range(1,len(R)) if R[i,2]>22]); print('luma jumps >2:',[(i,round(R[i,0]-R[i-1,0],1)) for i in range(1,len(R)) if abs(R[i,0]-R[i-1,0])>2])
if len(sys.argv)>2:
    while len(T)%10: T.append(T[0]*0)
    cv2.imwrite(sys.argv[2],np.vstack([np.hstack(T[i:i+10]) for i in range(0,len(T),10)]),[cv2.IMWRITE_JPEG_QUALITY,90])
