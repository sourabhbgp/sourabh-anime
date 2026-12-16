import sys; sys.path.insert(0,'video/s1/workB'); import cv2,numpy as np, s05
L=s05.L; b=L[150].copy()
cv2.imwrite('video/s1/workR2/in/05-low.png',b.clip(0,255))
x,y,X,Y=290,620,850,1180
cv2.imwrite('video/s1/workR2/in/05h.png',cv2.resize(b[y:Y,x:X],(1254,1254),interpolation=cv2.INTER_LANCZOS4).clip(0,255))
