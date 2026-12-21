# Mummy's last look: the t2 mouth was too sad, the t1 smile too big. Half of each: the t2 lips with the corners lifted 5 px by a local warp, brows from t2
import os,cv2,numpy as np
os.chdir('/Users/sourabh/Desktop/sourabh-anime/projects/reel16-kitne-aaye/board/refs/s4')
a=cv2.imread('mum-heads-t2.png'); H,W=a.shape[:2]; y,x=np.mgrid[0:H,0:W].astype(np.float32)
dy=sum(k*np.exp(-(((x-cx)/15)**2+((y-494)/13)**2)) for cx,k in ((1295,5),(1344,6))) - 1.5*np.exp(-(((x-1318)/12)**2+((y-494)/10)**2))
bx=sum(k*np.exp(-(((x-cx)/22)**2+((y-cy)/16)**2)) for cx,cy,k in ((1330,334,-6),(1266,331,-3)))
o=cv2.remap(a,x,y+dy+bx,cv2.INTER_CUBIC); cv2.imwrite('mum-heads-t2b.png',o)
t=cv2.imread('mum-heads-t1.png'); f=lambda i:cv2.resize(i[90:560,1130:1610],None,fx=1.1,fy=1.1)
cv2.imwrite('/private/tmp/claude-501/s/297108560245/scratchpad/h3.png',np.hstack([f(t),f(o),f(a)]))
