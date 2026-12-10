"""python strip.py <shot> <x0,y0,x1,y1 in 1080x1920> <cell width> <step> [cols] [out]: crop of every step-th frame of the clip"""
import cv2,sys,numpy as np
sh=sys.argv[1]; b=list(map(int,sys.argv[2].split(','))); w=int(sys.argv[3]); st=int(sys.argv[4]); cols=int(sys.argv[5]) if len(sys.argv)>5 else 10; out=sys.argv[6] if len(sys.argv)>6 else f'{sh}/strip.png'
c=cv2.VideoCapture(f'../out/clips/{sh}.mp4'); L=[]; f=0
while 1:
    ok,x=c.read()
    if not ok: break
    if f%st==0:
        x=x[b[1]:b[3],b[0]:b[2]]; x=cv2.resize(x,(w,int(w*x.shape[0]/x.shape[1])),interpolation=cv2.INTER_AREA); cv2.putText(x,str(f),(3,14),0,.45,(255,255,255),2); cv2.putText(x,str(f),(3,14),0,.45,(0,0,0),1); L.append(x)
    f+=1
while len(L)%cols: L.append(np.zeros_like(L[0]))
cv2.imwrite(out,np.vstack([np.hstack(L[i:i+cols]) for i in range(0,len(L),cols)])); print(f,'frames')
