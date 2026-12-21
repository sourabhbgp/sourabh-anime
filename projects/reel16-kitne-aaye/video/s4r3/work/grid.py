import cv2,sys,numpy as np
T=[]
for n in sys.argv[2:]:
    im=cv2.resize(cv2.imread(f'board/frames/S4-{n}.png'),(900,1600),interpolation=cv2.INTER_AREA)
    for i in range(5,100,5):
        c=(255,0,255) if i%10==0 else (255,255,0)
        cv2.line(im,(i*9,0),(i*9,1600),c,1); cv2.line(im,(0,i*16),(900,i*16),c,1)
        if i%10==0: cv2.putText(im,str(i),(i*9+2,14),0,.5,(0,0,255),2); cv2.putText(im,str(i),(2,i*16-2),0,.5,(0,0,255),2)
    cv2.putText(im,n,(20,60),0,1.5,(0,0,255),3); T.append(im)
cv2.imwrite(sys.argv[1],np.hstack(T),[1,88])
