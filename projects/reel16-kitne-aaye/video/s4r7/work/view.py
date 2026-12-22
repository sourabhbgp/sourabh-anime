import cv2,numpy as np,sys
S=sys.argv[1]; q=cv2.imread('video/s4r7/work/arm-piece.png',-1).astype(np.float32); a=q[...,3:]/255
p=cv2.imread('board/frames/S4-3a.png'); o=(p*(1-a)+q[...,:3]*a).round().astype(np.uint8); cv2.imwrite(S+'/new3a.png',o); cv2.imwrite(S+'/c.png',o[1300:2100,702:1882]); cv2.imwrite(S+'/half.jpg',cv2.resize(np.hstack([p,o]),None,fx=.4,fy=.4,interpolation=cv2.INTER_AREA))
z=lambda x0,y0,x1,y1:cv2.resize(o[y0+1180:y1+1180,x0+702:x1+702],(900,600),interpolation=cv2.INTER_CUBIC)
cv2.imwrite(S+'/z.png',np.vstack([np.hstack([z(580,470,880,670),z(700,470,880,590)]),np.hstack([z(40,160,340,360),z(420,700,720,900)])]))
