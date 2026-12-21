import cv2,sys,numpy as np
v=cv2.VideoCapture('video/s2v5/S2-v5-r3.mp4');C=sys.argv[1];w=[]
for f in range(164):
    _,a=v.read();b=cv2.imread(f'{C}/{f:04d}.png');d=np.abs(cv2.GaussianBlur(a,(3,3),0).astype(int)-cv2.GaussianBlur(b,(3,3),0)).max(2);w.append((int((d>24).sum()),int(d.max()),f))
print('E1 vs approved mp4: worst frames (px over 24, max, frame)',sorted(w)[::-1][:4])
