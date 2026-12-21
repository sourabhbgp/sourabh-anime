"""room.py: one fixed room per shot = the approved empty place, laid on the master's lines (homography) with one constant colour step. The man is a layer (alpha at his ink outline), his shadow a soft darkening of the room.
-> out/room-K.png, out/man-K.png (RGBA), out/shade-K.png (grey, 255 = no shadow), out/base-K.png (all three together = the master again)"""
import sys, numpy as np, cv2; sys.path.insert(0,'../work-s2v5'); import comp as C
W,H=941,1672
SRC={'day':('d-master-F.png','plates/day.png',[(60,230),(470,230),(470,560),(600,560),(600,860),(450,900),(450,1600),(60,1600)]),
     'night':('n-master-3.png','plates/night.png',[(0,130),(385,130),(385,440),(700,440),(700,960),(360,1000),(360,1672),(0,1672)])}
def full(p): a=C.load(p); return a if a.shape==(H,W,3) else cv2.resize(a,(W,H),interpolation=cv2.INTER_LANCZOS4)
def reg(a,p,poly):
    keep=np.full((H,W),1,np.uint8); cv2.fillPoly(keep,[np.int32(poly)],0); g=lambda x:cv2.GaussianBlur(cv2.cvtColor(x.astype(np.uint8),cv2.COLOR_RGB2GRAY).astype(np.float32)/255,(0,0),1)
    M=np.eye(3,dtype=np.float32); _,M=cv2.findTransformECC(g(a),g(p),M,cv2.MOTION_HOMOGRAPHY,(3,400,1e-7),keep,5); return np.clip(cv2.warpPerspective(p,M,(W,H),flags=cv2.INTER_LANCZOS4+cv2.WARP_INVERSE_MAP,borderMode=cv2.BORDER_REPLICATE),0,255)
def ratio(a,r):                                                      # best grey factor k of the room, and what is left over
    A=cv2.GaussianBlur(a,(0,0),.7); R=cv2.GaussianBlur(r,(0,0),.7); k=(A*R).sum(2)/((R*R).sum(2)+1); return k,np.abs(A-k[...,None]*R).max(2)
def layer(a,r,zone,kmin=.55,res=12,grow=0,shade=True):               # alpha of what is drawn over the room inside zone
    k,d=ratio(a,r); lo=.93 if not shade else kmin; bg=((d<res)&(k>lo)&(k<1.13)); z=np.zeros((H,W),np.uint8); cv2.fillPoly(z,[np.int32(zone)],1)
    line=cv2.morphologyEx(cv2.cvtColor(r.astype(np.uint8),cv2.COLOR_RGB2GRAY),cv2.MORPH_BLACKHAT,np.ones((9,9)))>14; line=cv2.dilate(line.astype(np.uint8),np.ones((5,5)))>0     # the room's own lines may sit a pixel off
    solid=((~bg)&(z>0)).astype(np.uint8); core=cv2.morphologyEx((solid*(~line)).astype(np.uint8),cv2.MORPH_OPEN,np.ones((3,3))); n,l,st,_=cv2.connectedComponentsWithStats(solid); big=np.zeros_like(solid)
    for i in range(1,n):
        if core[l==i].sum()>400: big[l==i]=1
    thin=big.copy(); op=cv2.morphologyEx(big,cv2.MORPH_OPEN,np.ones((5,5))); big=np.where(line&(cv2.dilate(op,np.ones((5,5)))==0),0,big).astype(np.uint8)
    inv=(1-big).astype(np.uint8); n,l,st,_=cv2.connectedComponentsWithStats(inv,connectivity=4)
    for i in range(1,n):
        x,y,w,h,ar=st[i]
        if ar<60 or (ar<200000 and not(x==0 or y==0 or x+w==W or y+h==H) and d[l==i].mean()>6): big[l==i]=1
    n,l,st,_=cv2.connectedComponentsWithStats(big); keep=[i for i in range(1,n) if st[i,4]>300]; return np.isin(l,keep).astype(np.uint8)
def make(k):
    m,p,poly=SRC[k]; a=full(m); e=reg(a,C.load(p),poly); z=np.zeros((H,W),np.uint8); cv2.fillPoly(z,[np.int32(poly)],1); e=np.clip(e+np.median((a-e)[z==0],0),0,255)
    M=layer(a,e,poly); kk,d=ratio(a,e); np.save(f'out/k-{k}.npy',kk); C.save(e,f'out/room-{k}.png'); C.save(a,f'out/master-{k}.png'); cv2.imwrite(f'out/mask-{k}.png',M*255); g=a.copy(); g[M==0]=(255,0,255); C.save(g,f'out/chk-{k}.png')
if __name__=='__main__': [make(k) for k in SRC]
