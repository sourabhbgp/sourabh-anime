# colour only: warm cast back to scene 1 (wall, sofa, bat, table medians of S1-02 and S1-06); the window stays
import numpy as np, cv2
a=cv2.imread('hall-left-try2.png').astype(np.float32)
w=np.ones(a.shape[:2],np.float32); w[0:600,868:]=0; w=cv2.GaussianBlur(w,(0,0),1.5)[...,None]
a=a*(1-w)+np.clip(a*np.array((1.2,.99,.95)),0,255)*w
t=np.zeros(a.shape[:2],np.float32); cv2.fillPoly(t,[np.array([(62,1030),(437,1030),(750,1671),(0,1671),(0,1136)])],1); t=cv2.GaussianBlur(t,(0,0),1.)[...,None]
a=a*(1-t)+np.clip(a*np.array((1.25,1.15,1.03)),0,255)*t
cv2.imwrite('hall-left-col.png',a.clip(0,255).astype(np.uint8))
