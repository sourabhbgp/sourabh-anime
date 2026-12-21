"""Toss drawings: the ball as a layer (from 3-02) and the empty hand low (e-rest: 3-03b without its ball, door from 3-01, colour matched). work/mid/."""
import cv2, numpy as np
F='board/frames/S6-'; O='video/s6door/work/mid/'; rd=lambda n:cv2.imread(F+n+'.png').astype(np.float32); H,W=3344,1882
yy,xx=np.mgrid[0:H,0:W].astype(np.float32); X0,Y0=953.0,1453.3; r=84
def disc(x,y,R,s=.8): return np.clip((R-np.hypot(xx-x,yy-y))/s+.5,0,1)
def noball(src,x,y):                                                # the ball of a toss still painted out with the empty door
    c=rd('3-01'); ring=(np.hypot(xx-x,yy-y)<96)&(np.hypot(xx-x,yy-y)>80)&(np.abs(src-c).max(2)<14); o=np.median((src-c)[ring],0); m=cv2.GaussianBlur(disc(x,y,78),(0,0),1.5)[...,None]; print('door colour step',o); return src*(1-m)+(c+o)*m
if __name__=='__main__':
    a=rd('3-02'); g=a.max(2)
    for t in np.linspace(0,2*np.pi,12,endpoint=False)[6:]:          # where the ink ends, upper half
        s=[g[int(round(Y0+R*np.sin(t))),int(round(X0+R*np.cos(t)))] for R in range(62,82)]; print(int(np.degrees(t)),[int(v) for v in s])
    e=noball(rd('3-03b'),955.8,1321); cv2.imwrite(O+'e-rest.png',e.round().clip(0,255).astype(np.uint8))
    ink=(disc(X0,Y0,71.3)*(1-disc(X0,Y0,68.2)))[...,None]; a=a*(1-ink)+np.float32([10,20,22])*ink; A=disc(X0,Y0,71.0); s=(slice(1452-r,1452+r),slice(953-r,953+r)); np.savez(O+'ball.npz',a=A[s],rgb=a[s])
    cv2.imwrite('/private/tmp/claude-501/s/503228202722/scratchpad/e.png',np.hstack([e[1150:1650,700:1200],a[1150:1650,700:1200]*A[1150:1650,700:1200,None]+np.float32([255,0,255])*(1-A[1150:1650,700:1200,None])]))
