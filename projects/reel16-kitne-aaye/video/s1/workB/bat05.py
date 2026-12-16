# S1-05: bat + fist as one rigid layer (never rotated, never warped), and the hall wall graded to S1-04
import cv2,numpy as np
W='video/s1/workB/'
P=[(402.5,531),(404,524),(410,521.3),(424,520),(436,522),(442,528),(443.7,540),(447,539.6),(455,539.3),(461,543),(464.3,549),(462.6,559),(464,568),(460.5,574),(455,575),(454.6,580),(451.6,588),(452.3,596),(449,602),(448.6,609),(445,616),(441.3,617),(441.3,640),(441.5,700),(443,708),(452,721),(462,734),(467,742),(467.5,900),(467.6,1130),(468,1150),(468,1166),(465.8,1183),(462,1193.5),(455,1200),(440,1204.6),(424,1206),(405,1205),(392,1201.5),(383,1194.5),(379,1184),(376,1175),(374.8,1165),(375.2,1140),(375.8,1120),(376.3,900),(376.5,742),(384,732.5),(396,720.5),(403,708),(403.7,700),(404,622.5),(401,626),(394,629.5),(386,630),(383,629),(366,594),(370,580),(376,562),(381,550),(386,538),(391,532.5)]
def batmask(shape):
    S=4; z=np.zeros((shape[0]*S,shape[1]*S),np.uint8); cv2.fillPoly(z,[((np.array(P)+.5)*S*16).round().astype(np.int32)],255,cv2.LINE_AA,4); m=cv2.resize(z,(shape[1],shape[0]),interpolation=cv2.INTER_AREA).astype(np.float32)/255
    # soft cut across the wrist only
    f=cv2.GaussianBlur(m,(0,0),2.2); yy,xx=np.mgrid[:shape[0],:shape[1]]; d=((xx-366)*(629-594)-(yy-594)*(383-366))/np.hypot(35,17)   # signed distance from the wrist line, + = hand side
    return m*np.where((yy<640)&(xx<402),np.clip(d/5,0,1),1)
def wall(im):
    """hall wall of 05 -> hue of the wall in 04, flat regions only"""
    H,Wd=im.shape[:2]; u=im.clip(0,255).astype(np.uint8).copy(); tot=np.zeros((H,Wd),np.uint8)
    b=cv2.bilateralFilter(u,9,18,7)
    for s in [(60,60),(60,500),(60,900),(880,60),(880,500),(850,770),(470,120),(240,420),(400,235),(560,360),(230,330),(640,300),(700,380),(750,560)]:
        m=np.zeros((H+2,Wd+2),np.uint8); cv2.floodFill(b.copy(),m,s,0,(3,3,3),(3,3,3),4|cv2.FLOODFILL_MASK_ONLY|(255<<8)); tot|=m[1:-1,1:-1]
    tot=cv2.morphologyEx(tot,cv2.MORPH_CLOSE,np.ones((5,5),np.uint8)); w=cv2.GaussianBlur(tot.astype(np.float32)/255,(0,0),1.2)[:,:,None]
    return tot,im*(1-w)+im*np.array([1.07,1.0,.935],np.float32)*w
if __name__=='__main__':
    im=cv2.imread('board/frames/S1-05.png').astype(np.float32); m=batmask(im.shape)[:,:,None]; S='/private/tmp/claude-501/s/366970917954/scratchpad/'
    t,g=wall(im); z=np.zeros_like(im)+np.array([90,200,90.]); z=im*m+z*(1-m); c=lambda q:cv2.resize(q[505:760,350:490],None,fx=4,fy=4,interpolation=cv2.INTER_CUBIC); d=lambda q:cv2.resize(q[1060:1215,350:490],None,fx=4,fy=4,interpolation=cv2.INTER_CUBIC)
    r=np.vstack([c(z),d(z)]); h=r.shape[0]; f=lambda q:cv2.resize(q,(int(941*h/1672),h)); o4=cv2.imread('board/frames/S1-04.png').astype(np.float32)
    cv2.imwrite(S+'w.png',np.hstack([r,f(im),f(g),f(o4),f(np.repeat(t[:,:,None],3,2).astype(np.float32))]).clip(0,255))
