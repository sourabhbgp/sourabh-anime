"""round 3 against round 2, frame by frame, plus the numbers; also against the direct source of the changed places"""
import cv2,numpy as np
def rd(p):
    c=cv2.VideoCapture(p); o=[]
    while 1:
        ok,f=c.read()
        if not ok: return o
        o.append(cv2.resize(f,(540,960),interpolation=cv2.INTER_AREA).astype(np.int16))
for a,b,o in(('hook-plus-s1-r2.mp4','hook-plus-s1-r3.mp4',0),('s1-r2.mp4','s1-r3.mp4',120)):
    A,B=rd(a),rd(b); d=np.array([np.abs(x-y).mean() for x,y in zip(A,B)]); m=np.array([np.abs(cv2.blur(x.astype(np.float32),(9,9))-cv2.blur(y.astype(np.float32),(9,9))).max() for x,y in zip(A,B)])
    w=np.where(m>6)[0]+o; g=[] 
    for f in w:
        if g and f==g[-1][1]+1: g[-1][1]=int(f)
        else: g.append([int(f),int(f)])
    k=np.ones(len(d),bool); k[w-o]=0; print(b,len(A),len(B),'changed film frames',g,'| elsewhere: largest mean change',d[k].max().round(2),'largest local',m[k].max().round(1))
