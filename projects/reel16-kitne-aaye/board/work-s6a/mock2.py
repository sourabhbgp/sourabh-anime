"""mock2.py: mock.py plus his arm, hand and ball, her arms, the slanted bat, the one quilt. -> mock-1.png"""
from mock import *
S='/private/tmp/claude-501/s/254018834301/scratchpad/'
o,a,m,ks=build(); ink=(20,14,16); I=lambda pts:np.int32([P(*p) for p in pts])
def spl(pts,n=14):
    q=np.float32(pts); q=np.vstack([2*q[0]-q[1],q,2*q[-1]-q[-2]]); out=[]
    for i in range(1,len(q)-2):
        for t in np.linspace(0,1,n,endpoint=False): out.append(.5*((2*q[i])+(q[i+1]-q[i-1])*t+(2*q[i-1]-5*q[i]+4*q[i+1]-q[i+2])*t*t+(3*q[i]-q[i-1]-3*q[i+1]+q[i+2])*t**3))
    return [tuple(x) for x in out]+[tuple(q[-2])]
def shape(pts,c,line=True,w=3):
    cv2.fillPoly(o,[I(pts)],c,cv2.LINE_AA)
    if line: cv2.polylines(o,[I(pts)],True,ink,w,cv2.LINE_AA)
b=L(R+'bed-t2.png'); M=np.float32([[1/1.1,0,X0],[0,1/1.1,Y0]]); bw=cv2.warpAffine(b,M,(W,H),flags=cv2.INTER_AREA,borderMode=cv2.BORDER_REPLICATE)
q=poly(o.shape,[P(*p) for p in [(-6,50.2),(40,50.2),(42,53),(41,66),(66,66),(68,80),(-6,80)]])[...,None]; o=o*(1-q)+bw*q; o=np.ascontiguousarray(o,np.float32)
YEL=(120,205,240); QU=(172,150,142); SK=(120,175,240)
# her body under the arms
shape(spl([(66,60),(60,54),(54,53),(46,53.3),(40,54),(39,60),(42,66),(56,68),(66,66)]),YEL)
# quilt over hip and knees, up to her ribs; hollow with the ball stays free at 26,56
shape(spl([(43,53),(38,52.8),(34,54.5),(31,59),(22,62),(14,66),(10,71),(16,75),(34,77),(56,74),(68,70),(66,66.5),(56,67.5),(46,66.5),(42.5,63),(41.5,58)]),QU)
# bat: the film's cut-out, blade under the quilt from 30
B=cv2.imread('../work-s5/layers/bat-upright.png',-1).astype(np.float32); h,w=B.shape[:2]; print('bat',B.shape)
B=cv2.imread('../work-s5/layers/s53-bat.png',-1).astype(np.float32); al=B[...,3]/255; ys,xs=np.where(al>.5); bx=(xs[ys<ys.min()+40].min()+xs[ys<ys.min()+40].max())/2; top=ys.min(); print('bat',B.shape,xs.min(),xs.max(),top,ys.max())
hs=[y for y in range(top+120,ys.max()) if B[y,int(bx),2]>B[y,int(bx),0]+20 and al[y,int(bx)]>.5][0]; k=212/(hs-top); print('handle',hs-top,'k',k)
bl=al.copy(); cutlen=int(top+(212+ .15*FW/np.cos(np.radians(27)))/k); bl[cutlen:]=0
o=put(o,B[...,:3],bl,k,(bx,top),P(65.5,55.0),rot=63); o=np.ascontiguousarray(o,np.float32)
# quilt edge over the blade
shape(spl([(33,60),(31.5,63),(31,68),(26,70),(20,68),(22,63),(28,60)]),QU,False); cv2.polylines(o,[I(spl([(34,58.5),(32,62),(31.5,66),(33.5,69.5)]))],False,ink,3,cv2.LINE_AA)
# her head again on top, no arms: polygon from the sheet
hm=m*poly(m.shape,[(985,120),(1536,120),(1536,830),(1120,830),(1190,700),(1195,600),(1100,600),(1050,560),(1020,480),(985,440)]); o=np.ascontiguousarray(put(o,a,hm,ks,(1225,465),P(78,56)),np.float32)
# LEFT arm from below, RIGHT arm over her side
shape(spl([(66,63),(62,60),(59,58.6),(57.6,60.3),(60,63.5),(63,66),(66,66)]),YEL)
shape(spl([(63,52.8),(58,52.4),(50,53.2),(45,54.6),(43.5,56.6),(45,58.3),(49,59.2),(51.4,60),(52.6,57.8),(50,56.4),(54,57),(60,56.6),(64,55.4)]),YEL)
def fist(c,rot,s=.40):                                      # one of the sheet's fists
    fm=poly(m.shape,[(925,640),(985,585),(1050,585),(1055,720),(1040,728),(925,725)]); return np.ascontiguousarray(put(o,a,fm,s,(1000,655),P(*c),rot=rot),np.float32)
o=fist((60,57),-20); o=fist((53.3,59.2),-20)
# his RIGHT arm down to the ball
shape(spl([(6,36),(12,32.5),(19,33.5),(22,38),(27,43),(31.5,47),(31,49),(26,50.4),(21.5,49),(16,45),(9,41.5)]),(185,160,152))
pa,pm=cut(R+'papa-a-t2.png'); hm=pm*poly(pm.shape,[(350,640),(400,600),(505,620),(505,680),(590,800),(560,920),(535,900),(520,1000),(400,1024),(300,960),(255,800)]); o=np.ascontiguousarray(put(o,pa,hm,.41,(410,915),P(26,56),rot=6),np.float32)
cv2.imwrite('mock-1.png',o.clip(0,255).astype(np.uint8)); cv2.imwrite(S+'m1.png',o[int(Y0):int(Y0+FH),int(X0):int(X0+FW)].clip(0,255).astype(np.uint8))
