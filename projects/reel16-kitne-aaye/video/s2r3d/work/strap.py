"""The approved back view with only the inside of the watch strap changed: near-black to the brown of the other drawings (QA C6). 2x."""
import cv2,numpy as np,sys
A=cv2.imread('board/frames/S2-E3b-papa-turn-r1.png'); m=np.zeros(A.shape[:2],np.float32)
cv2.fillPoly(m,[np.int32([(82,1206),(103,1207),(102,1228),(82,1227)])],1); m=cv2.GaussianBlur(m,(3,3),.7)[...,None]
br=np.float32([34,48,92])*np.clip(A.max(2,keepdims=True)/44.,.75,1.1); out=(A*(1-m)+br*m).clip(0,255).round().astype(np.uint8); cv2.imwrite('video/s2r3d/work/src2x/E3b-papa-turn.png',out)
d=np.abs(out.astype(int)-A).max(2)>0; ys,xs=np.nonzero(d); print('changed px',d.sum(),'box',xs.min(),ys.min(),xs.max(),ys.max())
cv2.imwrite(sys.argv[1]+'/w1.png',cv2.resize(np.hstack([out[1150:1280,0:180],cv2.imread('video/s2r3d/work/src2x/E3b-papa-half.png')[1150:1280,120:300]]),None,fx=3,fy=3))
