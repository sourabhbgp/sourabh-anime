"""S3-r3.mp4 against S3-r2.mp4: length, parts that must be the same, motion, flashes, black"""
import cv2,numpy as np
def rd(p):
    c=cv2.VideoCapture(p); o=[]
    while True:
        k,i=c.read()
        if not k: return o,c.get(5)
        o.append(cv2.resize(i,(540,960),interpolation=cv2.INTER_AREA).astype(np.int16))
a,_=rd('video/s3r2/S3-r2.mp4'); b,fps=rd('video/s3r3/S3-r3.mp4'); print('frames',len(a),len(b),fps)
m=lambda x,y:float(np.abs(x-y).mean())
print('0-124 worst diff',max(m(a[f],b[f]) for f in range(125)),'| last shot +18',max(m(a[f],b[f+18]) for f in range(330,408)),'| middle +18',max(m(a[f],b[f+18]) for f in range(221,330)))
d=[m(b[f],b[f-1]) for f in range(1,len(b))]; print('least motion',sorted((round(v,3),i+1) for i,v in enumerate(d))[:4],'most',sorted((round(v,2),i+1) for i,v in enumerate(d))[-6:]); print('exact repeats',sum(v==0 for v in d),'darkest',min(float(x.mean()) for x in b))
fl=[f for f in range(1,len(b)-1) if m(b[f-1],b[f+1])<.35*min(m(b[f],b[f-1]),m(b[f],b[f+1])) and m(b[f],b[f-1])>2]; print('flash',fl)
