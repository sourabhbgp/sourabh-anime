import cv2
a=cv2.resize(cv2.imread('master-1.png'),(941,1672))
FACE={'papa':(210,350,240),'mum':(620,350,190)}
if __name__=='__main__':
    for n,(x,y,s) in FACE.items(): cv2.imwrite(f'face-{n}.png',cv2.resize(a[y:y+s,x:x+s],(1254,1254),interpolation=cv2.INTER_CUBIC))
    import numpy as np
    b=cv2.resize(cv2.imread('master-2.png'),(941,1672)); S='/private/tmp/claude-501/s/254018834301/scratchpad/'
    c=lambda i,x,y,s:cv2.resize(i[y:y+s,x:x+s],(700,700),interpolation=cv2.INTER_CUBIC)
    cv2.imwrite(S+'z.png',np.vstack([np.hstack([c(i,210,350,240),c(i,620,350,190),c(i,190,790,190)]) for i in (a,b)]))
