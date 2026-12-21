import sys,numpy as np,cv2
sys.path.insert(0,'video/s6last/work'); import build as B
p=B.figure(77); a=p[...,3:]; np.save('/private/tmp/claude-501/s/122544047081/scratchpad/fig77.npy',p.astype(np.float32))
g=np.array([223,221,222],np.float32); im=np.clip(p[...,:3]+g*(1-a),0,255); print(p.shape)
s=.56/2; W,H=941,1672; x0,y0=150,40
M=np.float32([[s,0,x0],[0,s,y0-25*.56]]); small=cv2.warpAffine(cv2.GaussianBlur(im[:2508-44],(0,0),1.4),M,(W,H),flags=cv2.INTER_AREA,borderValue=(223,221,222))
cv2.imwrite('board/work-s6-6/guide-mid.png',small)
