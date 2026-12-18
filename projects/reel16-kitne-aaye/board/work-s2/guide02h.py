from key import *
L=rd('S2-02.png')[:,:,:3]; c,d,m=flat('S2-papa-kurta',(1300,355,1660,600)); s=.70
c=cv2.resize(c,None,fx=s,fy=s,interpolation=cv2.INTER_AREA)[::-1,::-1]; m=cv2.resize(m,(c.shape[1],c.shape[0]),interpolation=cv2.INTER_NEAREST)[::-1,::-1]
pg=np.array([[430,1190],[640,1190],[640,1345],[430,1345]],np.int32); L[1195:1340,436:648]=L[1345:1490,300:512]   # old hand off, wood under it
h,w=m.shape; x,y=440,1200; s_=L[y:y+h,x:x+w]; s_[m>0]=c[m>0]; wr('guide-02h.png',L); wr('v.png',L[1000:1500,300:941])
