"""S3-2 works at native size on a wider canvas: 1148 x 2039, the master 2-K-t2 (941 x 1672) sits at (0,110). Final frame = the whole canvas."""
import sys; sys.path[:0]=['../work-s2r3b','../work-s2v5']; from lib import *
CW,CH,OX,OY=1148,2039,0,110
def ext(im):
    """code extension: plain wall above and at the right, plain desk right and below"""
    h,w=im.shape[:2]; o=np.zeros((CH,CW,3),np.float32); o[OY:OY+h,:w]=im
    o[OY:OY+h,w:]=cv2.GaussianBlur(im,(0,0),1)[:,w-6:w-5]
    wall=im[8:60].mean((0,1)); 
    for y in range(OY): o[y]=o[OY+2]
    o[:OY]=cv2.GaussianBlur(np.repeat(o[OY+2:OY+3],OY,0),(0,0),25)
    last=cv2.GaussianBlur(np.repeat(o[OY+h-12:OY+h-11],60,0),(0,0),20)[30]; o[OY+h-8:]=last
    return o
if __name__=='__main__':
    K=load('2-K-t2.png'); C=ext(K); save(C,'2-canvas-code.png'); save(C[257:1929,207:],'2-ext-guide.png')
