import cv2,numpy as np,sys
T=sys.argv[1]; R=lambda p:cv2.imread(p).astype(np.float32); F=lambda n:f'out/F-{n}.png'; o=[]
for a,b in (('in/p552.png',F('hold')),(F('hold'),F('slip')),(F('slip'),F('slip2')),(F('slip2'),F('slip3')),(F('slip3'),'in/p558.png')):
    d=cv2.GaussianBlur(np.abs(R(a)-R(b)).max(2),(0,0),.8); i=R(b)*.35+160; i[d>14]=i[d>14]*.3+np.array([40,40,255.])*.7; o.append(cv2.resize(i[740:1320,330:900],None,fx=.85,fy=.85,interpolation=cv2.INTER_AREA))
cv2.imwrite(T,np.hstack(o).clip(0,255).astype(np.uint8))
