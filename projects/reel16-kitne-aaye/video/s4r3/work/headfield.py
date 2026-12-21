"""The move of his head as one stiff turn (matched points inside the head, RANSAC), blended through neck and collar into the still body.
head(A,mA,B,mB,ylim,pts) > field A>B, field B>A at full size. pts = matching places on neck, collar, shirt, read off the two stills."""
import cv2, numpy as np
from scipy.interpolate import RBFInterpolator
H,W=3344,1882
def dense(X,V):
    q=RBFInterpolator(X/100,V,kernel='thin_plate_spline',smoothing=.5); gy,gx=np.mgrid[0:H+32:32,0:W+32:32]; G=q(np.c_[gx.ravel(),gy.ravel()]/100).reshape(*gx.shape,2).astype(np.float32)
    yy,xx=np.mgrid[0:H,0:W].astype(np.float32); return cv2.remap(G,xx/32,yy/32,cv2.INTER_CUBIC)
def head(A,mA,B,mB,ylim,pts,still):
    s=cv2.SIFT_create(8000,contrastThreshold=.015); g=lambda i:cv2.cvtColor(i,6); up=lambda m,y:np.where(np.arange(H)[:,None]<y,m,0).astype(np.uint8)
    ka,da=s.detectAndCompute(g(A),up(mA,ylim)); kb,db=s.detectAndCompute(g(B),up(mB,ylim+130)); M=cv2.BFMatcher().knnMatch(da,db,k=2)
    P=np.array([[*ka[a.queryIdx].pt,*kb[a.trainIdx].pt] for a,b in M if a.distance<.8*b.distance]); T,i=cv2.estimateAffinePartial2D(P[:,:2].copy().astype(np.float32),P[:,2:].copy().astype(np.float32),ransacReprojThreshold=9,maxIters=20000,confidence=.9999)
    print('  head: matches',len(P),'fit',int(i.sum()),'turn',round(float(np.degrees(np.arctan2(T[1,0],T[0,0]))),2),'deg, size',round(float(np.hypot(T[0,0],T[1,0])),3))
    ys,xs=np.nonzero(up(mA,ylim)[::70,::70]); h=np.c_[xs,ys]*70.; hb=h@T[:,:2].T+T[:,2]; a=np.vstack([h]+[np.float32(p)[:,0] for p in (pts,)]+[np.float32(still)]); b=np.vstack([hb]+[np.float32(p)[:,1] for p in (pts,)]+[np.float32(still)])
    return dense(a,b-a),dense(b,a-b)
k=.9*W/620
P3=[((0,412),(0,452)),((35,405),(40,447)),((68,400),(90,443)),((190,605),(215,598)),((262,520),(277,490)),((155,555),(183,545)),((300,545),(315,533)),((288,640),(320,640)),((110,560),(128,560)),((225,590),(247,575))]
P3=[tuple(np.float32(q)*k for q in p) for p in P3]
S3=[(x,y) for y in (2700,2950,3200,3340) for x in (20,350,700,1000,1400)]+[(20,2300),(300,2350),(700,2280),(20,2000)]
# S4-2d > 2e, places read off a grid of both stills (grid px x 1.25, y + 1400)
P2=[((365,150),(345,235)),((400,290),(385,365)),((485,345),(460,425)),((545,290),(525,345)),((480,305),(460,385)),((300,133),(300,205)),((220,150),(212,222)),((160,210),(135,268)),((135,330),(68,385)),
    ((143,470),(112,545)),((145,540),(116,615)),((148,600),(120,672)),((330,545),(302,618)),((306,605),(290,678)),((238,512),(205,588)),((335,480),(308,555)),((128,640),(18,640)),((100,770),(4,760)),
    ((535,555),(525,628)),((605,610),(600,690)),((475,630),(448,712)),((480,560),(455,640)),((172,680),(144,750)),((298,680),(275,752)),((470,770),(460,805)),((585,740),(576,790)),((240,900),(222,922)),((335,860),(322,895)),((600,960),(610,960)),((500,940),(505,945)),((62,950),(-20,935)),((50,1040),(-30,1030)),((450,410),(440,480)),((400,600),(385,650)),((390,800),(385,815))]
q2=lambda p:np.float32([p[0]*1.25,1400+p[1]*1.25]); P2=[(q2(a),q2(b)) for a,b in P2]
S2=[q2(p) for p in [(400,1290),(520,1200),(550,1300),(655,1180),(370,1090),(150,1250),(400,1450),(900,1100),(850,1000),(650,1300),(300,1500),(700,930),(480,890),(620,1050),(160,1500),(800,1500),(1000,1300)]]
# from 2d the back stays behind the sleeve (the drawn back of 2e comes in with the second half)
BACK={(135,330):(103,398),(128,640):(98,655),(100,770):(78,775)}
P2A=[(a,q2(BACK[t]) if (t:=tuple(int(round(v)) for v in (a[0]/1.25,(a[1]-1400)/1.25))) in BACK else b) for a,b in P2]
