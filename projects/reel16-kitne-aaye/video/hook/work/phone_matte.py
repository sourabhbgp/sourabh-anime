# Phone cut-outs (case outline) for H1 and H2: grabCut seeded by a traced quad, smoothed. 4x supersampled edge.
import cv2, numpy as np
W='video/hook/work/'
def matte(src,quad,out):
    im=cv2.imread(src); q=np.array(quad,np.float32); c=q.mean(0)
    H,Wd=im.shape[:2]; gc=np.full((H,Wd),cv2.GC_BGD,np.uint8)
    cv2.fillConvexPoly(gc,(c+(q-c)*1.045).astype(int),cv2.GC_PR_BGD); cv2.fillConvexPoly(gc,(c+(q-c)*1.0).astype(int),cv2.GC_PR_FGD); cv2.fillConvexPoly(gc,(c+(q-c)*.9).astype(int),cv2.GC_FGD)
    cv2.grabCut(im,gc,None,np.zeros((1,65)),np.zeros((1,65)),6,cv2.GC_INIT_WITH_MASK)
    m=((gc==1)|(gc==3)).astype(np.uint8)
    n,l,st,_=cv2.connectedComponentsWithStats(m); m=(l==1+st[1:,4].argmax()).astype(np.uint8)
    cs,_=cv2.findContours(m,cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_NONE); m[:]=0; cv2.drawContours(m,cs,-1,1,-1)
    m=cv2.morphologyEx(m,cv2.MORPH_OPEN,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(15,15))); m=cv2.morphologyEx(m,cv2.MORPH_CLOSE,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(15,15)))
    big=cv2.resize(m.astype(np.float32),None,fx=4,fy=4,interpolation=cv2.INTER_CUBIC); big=(cv2.GaussianBlur(big,(0,0),7)>.5).astype(np.float32)
    a=cv2.resize(big,(Wd,H),interpolation=cv2.INTER_AREA); cv2.imwrite(out,(a*255).round().astype(np.uint8))
    x,y,w,h=cv2.boundingRect((a>.5).astype(np.uint8)); print(out,x,y,w,h)
    v=im.copy(); cs,_=cv2.findContours((a>.5).astype(np.uint8),cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_NONE); v=cv2.resize(v[y-20:y+h+20,x-20:x+w+20],None,fx=3,fy=3,interpolation=cv2.INTER_CUBIC)
    cv2.drawContours(v,[((c-[x-20,y-20])*3+1).astype(int) for c in cs],-1,(0,255,0),1); return v
if __name__=='__main__':
    a=matte(W+'H1-brown.png',[(540,998),(728,998),(777,1176),(502,1176)],W+'H1-phone-a.png')
    b=matte('board/refs/H2-closer-b.png',[(362,911),(634,911),(697,1441),(319,1441)],W+'H2-phone-a.png')
    import os; S=os.environ['S']; cv2.imwrite(S+'/pa.png',a); cv2.imwrite(S+'/pb.png',b)
