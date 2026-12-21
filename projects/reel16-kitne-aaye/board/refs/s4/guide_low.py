import os,cv2,numpy as np
os.chdir('/Users/sourabh/Desktop/sourabh-anime/projects/reel16-kitne-aaye/board/refs/s4')
a=cv2.imread('lean3-t2.png'); H,W=a.shape[:2]; D=92
pts=np.array([(205,430),(230,330),(330,270),(480,280),(540,370),(538,520),(480,590),(410,640),(402,660),(396,760),(408,905),(395,945),(388,1062),(362,1190),(362,1250),(310,1340),(190,1330),(180,1200),(60,1060),(0,1090),(0,640),(60,585),(200,550),(262,540),(200,470)])
m=np.zeros((H,W),np.uint8); cv2.fillPoly(m,[pts],255)
# background behind him: grey wall, sofa back, and her shoulder/braid/sleeve patched by inpainting
b=a.copy(); b[270:497,150:480][m[270:497,150:480]>0]=a[200,150]; sofa=a[520,60]; r=np.zeros_like(m); r[497:1100,0:400]=255; b[(m>0)&(r>0)]=sofa
hole=((m>0)&(np.arange(W)[None,:]>=470)&(np.arange(H)[:,None]<660)).astype(np.uint8)*255; b=cv2.inpaint(b,cv2.dilate(hole,np.ones((5,5),np.uint8)),7,cv2.INPAINT_TELEA)
M=np.float32([[1,0,0],[0,1,D]]); s=cv2.warpAffine(a,M,(W,H)); mm=cv2.warpAffine(m,M,(W,H)); o=b.copy(); o[mm>0]=s[mm>0]
cv2.imwrite('src-lean-low.png',o)
