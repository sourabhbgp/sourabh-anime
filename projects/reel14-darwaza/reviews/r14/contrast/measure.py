import cv2, numpy as np, json, sys
cap=cv2.VideoCapture(sys.argv[1]); rows=[]; prev=None; i=0
while True:
    ok,fr=cap.read()
    if not ok: break
    s=cv2.resize(fr,(270,480),interpolation=cv2.INTER_AREA)
    rgb=s[...,::-1].astype(np.float32)
    Y=0.2126*rgb[...,0]+0.7152*rgb[...,1]+0.0722*rgb[...,2]
    hsv=cv2.cvtColor(s,cv2.COLOR_BGR2HSV)
    p=np.percentile(Y,[1,5,50,95,99])
    lab=cv2.cvtColor(s,cv2.COLOR_BGR2LAB).astype(np.float32)
    small=cv2.resize(cv2.cvtColor(s,cv2.COLOR_BGR2GRAY),(64,112)).astype(np.float32)
    diff=float(np.abs(small-prev).mean()) if prev is not None else 0; prev=small
    rows.append(dict(f=i,mean=float(Y.mean()),p1=p[0],p5=p[1],p50=p[2],p95=p[3],p99=p[4],std=float(Y.std()),
      sat=float(hsv[...,1].mean()),a=float(lab[...,1].mean()-128),b=float(lab[...,2].mean()-128),
      r=float(rgb[...,0].mean()),g=float(rgb[...,1].mean()),bl=float(rgb[...,2].mean()),diff=diff))
    i+=1
json.dump(rows,open(sys.argv[2],'w'),default=float)
print(i)
