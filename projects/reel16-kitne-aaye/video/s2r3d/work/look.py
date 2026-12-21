import cv2,numpy as np,sys
SP=sys.argv[1]; W='video/s2r3d/work/src2x/'; F='board/frames/S2-'
def c(p,y0,y1,x0,x1,s=1): i=cv2.imread(p); assert i is not None,p; return cv2.resize(i[y0:y1,x0:x1],None,fx=s,fy=s,interpolation=cv2.INTER_AREA)
q=(200,2120,0,640,.5); cv2.imwrite(SP+'/pp.png',np.hstack([c(W+'E3b-papa-half.png',*q),c(F+'E3b-papa-turn-r1.png',*q)]+[c(W+f'E3b-papa-{n}.png',*q) for n in ('pass','step','off1','off2')]))
q=(1120,2110,130,1150); cv2.imwrite(SP+'/d2.png',np.hstack([c(W+'E3b-down-a.png',*q),c(W+'E3b-down-b.png',*q)]))
q=(1420,1860,380,880); cv2.imwrite(SP+'/p4.png',np.vstack([np.hstack([c(F+'P-contact-r1.png',*q),c(W+'P-k1.66.png',*q),c(W+'P-k1.33.png',*q)]),np.hstack([c(F+'P-slide-mid-r1.png',*q),c(W+'P-k0.66.png',*q),c(W+'P-k0.33.png',*q)])]))
