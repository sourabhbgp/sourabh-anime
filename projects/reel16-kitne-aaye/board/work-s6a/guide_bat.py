"""guide_bat.py: her bat and arms by the plan's table painted on master-1 -> g-bat.png (crop 460 at 250,790, x2.726) and src-bat.png (the same crop, untouched)."""
from mock import *
S='/private/tmp/claude-501/s/254018834301/scratchpad/'
a0=cv2.imread('master-1.png').astype(np.float32); a0=cv2.resize(a0,(W,H)); o=a0.copy(); ink=(20,14,16)
def spl(pts,n=14):
    q=np.float32(pts); q=np.vstack([2*q[0]-q[1],q,2*q[-1]-q[-2]]); out=[]
    for i in range(1,len(q)-2):
        for t in np.linspace(0,1,n,endpoint=False): out.append(.5*((2*q[i])+(q[i+1]-q[i-1])*t+(2*q[i-1]-5*q[i]+4*q[i+1]-q[i+2])*t*t+(3*q[i]-q[i-1]-3*q[i+1]+q[i+2])*t**3))
    return np.int32(np.vstack(out+[q[-2]]))
def shape(pts,c,edge=None,w=3):
    cv2.fillPoly(o,[spl(pts)],c,cv2.LINE_AA)
    if edge!=0: cv2.polylines(o,[spl(edge or pts)],edge is None,ink,w,cv2.LINE_AA)
YEL=tuple(np.median(a0[905:925,470:500].reshape(-1,3),0).tolist()); QU=tuple(np.median(a0[1100:1130,300:360].reshape(-1,3),0).tolist()); PI=tuple(np.median(a0[1010:1030,790:800].reshape(-1,3),0).tolist())
cv2.fillPoly(o,[np.int32([(655,985),(700,985),(705,1040),(690,1075),(622,1090),(640,1040)])],PI)                    # pillow where her fists were
cv2.fillPoly(o,[np.int32([(545,880),(575,890),(608,930),(622,975),(655,988),(650,1030),(628,1075),(560,1062),(470,1050),(345,1075),(365,990),(420,900),(480,905)])],YEL)
shape([(640,1000),(655,1010),(648,1045),(625,1080)],YEL,[(655,992),(652,1025),(640,1055),(618,1085)])
# bat
B=cv2.imread('../work-s5/layers/s53-bat.png',-1).astype(np.float32); al=B[...,3]/255; k=212/376; bl=al.copy(); bl[int(26+(212+122)/k):]=0
o=np.ascontiguousarray(put(o,B[...,:3],bl,k,(100,26),(612,965),rot=90-22),np.float32)
q=poly(o.shape,[(420,898),(385,935),(350,1010),(330,1078),(300,1130),(280,1130),(250,1000),(330,930)])[...,None]; o=np.ascontiguousarray(o*(1-q)+a0*q,np.float32); cv2.polylines(o,[spl([(420,898),(385,935),(352,1010),(336,1075),(318,1115)])],False,ink,3,cv2.LINE_AA)
shape([(636,1062),(610,1030),(585,1003),(560,1000),(556,1020),(585,1050),(612,1085)],YEL)                              # LEFT forearm from below
shape([(560,878),(520,880),(470,905),(436,935),(428,962),(446,985),(486,1012),(504,990),(478,962),(520,945),(565,925)],YEL)   # RIGHT arm above the handle
a,m=cut(R+'sis-sleep-t2.png')
for c in ((565,984),(507,1007)): o=np.ascontiguousarray(put(o,a,poly(m.shape,[(925,640),(985,585),(1050,585),(1055,720),(1040,728),(925,725)]),.38,(1000,655),c,rot=-22),np.float32)
for n,i in (('g-bat',o),('src-bat',a0)): cv2.imwrite(n+'.png',cv2.resize(i[790:1250,250:710],(1254,1254),interpolation=cv2.INTER_CUBIC).clip(0,255).astype(np.uint8))
