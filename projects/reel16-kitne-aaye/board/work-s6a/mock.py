"""mock.py: layout guide for S6-1-02 from the approved cut-outs, plan's percent table. Master 941x1672; FILM = its middle 1/1.10 (855.5x1520)."""
import numpy as np, cv2
W,H=941,1672; FW,FH=W/1.1,H/1.1; X0,Y0=(W-FW)/2,(H-FH)/2
P=lambda x,y:(X0+x/100*FW, Y0+y/100*FH)
R='../refs/s6/'; L=lambda f:cv2.imread(f).astype(np.float32)
def cut(f,tol=10):                                             # plain grey background off, by flood fill from the border
    a=cv2.imread(f); h,w=a.shape[:2]; m=np.zeros((h+2,w+2),np.uint8); b=cv2.GaussianBlur(a,(0,0),1)
    for x in range(4,w-4,23):
        for y in (3,h-4):
            if m[y+1,x+1]==0 and np.abs(b[y,x].astype(int)-b[5,5].astype(int)).max()<22: cv2.floodFill(b.copy(),m,(x,y),0,(3,)*3,(3,)*3,4|cv2.FLOODFILL_MASK_ONLY|(255<<8))
    for y in range(4,h-4,23):
        for x in (3,w-4):
            if m[y+1,x+1]==0 and np.abs(b[y,x].astype(int)-b[5,5].astype(int)).max()<22: cv2.floodFill(b.copy(),m,(x,y),0,(3,)*3,(3,)*3,4|cv2.FLOODFILL_MASK_ONLY|(255<<8))
    k=(m[1:-1,1:-1]==0).astype(np.uint8); k=cv2.morphologyEx(k,cv2.MORPH_OPEN,np.ones((3,3),np.uint8)); return a.astype(np.float32),k.astype(np.float32)
def put(o,a,m,k,src,dst,rot=0,mul=1.):
    t=np.radians(rot); c,s=k*np.cos(t),k*np.sin(t); M=np.float32([[c,-s,dst[0]-c*src[0]+s*src[1]],[s,c,dst[1]-s*src[0]-c*src[1]]])
    g=cv2.warpAffine(a,M,(W,H),flags=cv2.INTER_AREA,borderMode=cv2.BORDER_REPLICATE); q=cv2.warpAffine(m,M,(W,H))[...,None]; return o*(1-q)+g*mul*q
def poly(shape,pts): m=np.zeros(shape[:2],np.float32); cv2.fillPoly(m,[np.int32(pts)],1); return m
def build():
    b=L(R+'bed-t2.png'); M=np.float32([[1/1.1,0,X0],[0,1/1.1,Y0]]); o=cv2.warpAffine(b,M,(W,H),flags=cv2.INTER_AREA,borderMode=cv2.BORDER_REPLICATE)
    # Mummy, shawl carried down to the bed
    a,m=cut(R+'mummy-m1-t1.png'); k=.24*FW/575; o2=put(o,a,m,k,(556,414),P(77,24))
    y=int(P(0,42.2)[1]); row=o2[y-6:y-5].copy(); rm=(np.abs(row-o[y-6:y-5]).max(2)>12)[...,None]; ye=int(P(0,50.5)[1]); o2[y-6:ye]=np.where(rm,row,o2[y-6:ye]); o=o2
    # Papa without his right arm
    a,m=cut(R+'papa-a-t2.png'); k=.32*FW/500; ma=m*(1-poly(m.shape,[(0,1024),(0,300),(420,420),(560,610),(585,700),(585,1024)])); o=put(o,a,ma,k,(1030,365),P(38,27))
    # the bed in front again
    bw=cv2.warpAffine(b,M,(W,H),flags=cv2.INTER_AREA,borderMode=cv2.BORDER_REPLICATE); yb=int(P(0,50)[1]); o[yb:]=bw[yb:]
    # the little one: body and head, no arms over the bat
    a,m=cut(R+'sis-sleep-t2.png'); ks=.26*FW/500; o=put(o,a,m*(1-poly(m.shape,[(0,1024),(0,300),(985,300),(985,560),(1100,612),(1200,612),(1205,690),(1150,740),(1100,800),(1100,1024)])),ks,(1225,465),P(78,56))
    return o,a,m,ks
if __name__=='__main__':
    o,a,m,ks=build()
    S='/private/tmp/claude-501/s/254018834301/scratchpad/'
    cv2.imwrite(S+'m0.png',o.clip(0,255).astype(np.uint8))
