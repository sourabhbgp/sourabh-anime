"""The one rigid bat: cut out of the r4 pictures, with matte. bat.at(toe,top) -> (colour, alpha) on the 941 x 1672 plate."""
import cv2,numpy as np
B='../../../board/frames/'; rd=lambda p:cv2.imread(p).astype(np.float32); H,Wd=1672,941
def blend(x,y,poly,s):
    z=cv2.fillPoly(np.zeros(x.shape[:2],np.uint8),[np.int32(poly)],1).astype(np.float32); z=cv2.GaussianBlur(z,(0,0),s)[:,:,None]; return x*(1-z)+y*z
def source():
    a,b,c=rd('in/p465.png'),rd('in/p530.png'),rd(B+'S1-04b.png')
    k=lambda q:np.median(q[990:1025,180:280].reshape(-1,3),0); b=b+(k(c)-k(b)); k=lambda q:np.median(q[945:985,524:548].reshape(-1,3),0); a=a+(k(c)-k(a))
    b=cv2.warpAffine(b,np.float32([[1,0,0],[0,1,1.2]]),(Wd,H)); r=(slice(1033,1048),slice(132,200)); b=b+np.median((c[r]-b[r]).reshape(-1,3),0)
    t=blend(c,b,[(126,1046),(200,1038),(212,1026),(285,1020),(285,1100),(126,1100)],3) if 1 else blend(c,b,[(126,1038),(200,1030),(292,1022),(292,1100),(126,1100)],2.5); return blend(t,a,[(528,900),(860,900),(860,1000),(528,1000)],1.5)
OUT=[(40,977.5),(80,972),(160,961.5),(200,957.5),(300,948),(400,938.5),(500,925.5),(508,929),(513.5,937),(516.5,944),(560,941.5),(600,938.5),(700,932),(790,925.5),(797,923),(803,918),(818,916),(829,919),(836.5,930),(840,945),(838,957),(833,968),(825,974),(810,974.5),(801,972),(795,970.5),(700,978),(580,987.5),(521.5,991.8),(520.8,1005),(517,1014),(508,1021.5),(480,1027.5),(400,1037.5),(300,1048.5),(200,1059),(100,1069.5),(50,1074.5),(35,1075),(25,1070.5),(15,1061),(8,1048),(3.8,1030),(4,1015),(8,998),(15,986),(28,980)]
def soft(P,n=3):
    P=np.array(P,float)
    for _ in range(n): Q=np.roll(P,-1,0); far=np.hypot(*(Q-P).T)[:,None]; k=np.minimum(.25,4/far); P=np.stack([P+(Q-P)*k,Q-(Q-P)*k],1).reshape(-1,2)
    return P
OUT=soft(OUT)
def matte(S=8):
    z=np.zeros((300*S,900*S),np.uint8); cv2.fillPoly(z,[np.int32([((x+.5-0)*S+20*S,(y+.5-860)*S) for x,y in OUT])],255,cv2.LINE_AA); return cv2.resize(z,(900,300),interpolation=cv2.INTER_AREA).astype(np.float32)/255
SRC=source()[860:1160]; SRC=cv2.copyMakeBorder(SRC,0,0,20,0,cv2.BORDER_REPLICATE)[:,:900]; M=matte()
# outside the matte: colour carried out from the bat, so no old background rides along on the edge
core=(M>.98).astype(np.uint8); _,lab=cv2.distanceTransformWithLabels(1-core,cv2.DIST_L2,5,labelType=cv2.DIST_LABEL_PIXEL); ys,xs=np.where(core>0); idx=np.zeros(lab.max()+1,int); idx[lab[ys,xs]]=np.arange(len(ys)); near=SRC[ys[idx[lab]],xs[idx[lab]]]; SRC=np.where(core[:,:,None]>0,SRC,near)
# one clean ink line all round, as thick as the neighbours' (about 3.5 px)
def ink(S=8,w=3.4):
    z=np.zeros((300*S,900*S),np.uint8); c=np.mean(OUT,0); P=np.int32([((x+.5+20)*S,(y+.5-860)*S) for x,y in OUT]); cv2.polylines(z,[P],True,255,int(w*2*S),cv2.LINE_AA); return cv2.resize(z,(900,300),interpolation=cv2.INTER_AREA).astype(np.float32)/255*(matte()>0)
K=ink(w=1.7)[:,:,None]; SRC=SRC*(1-K)+np.array([20,22,27.])*K
TOE,TOP=np.array([4.5,1026.]),np.array([840.,945.]); LEN=float(np.hypot(*(TOP-TOE)))      # axis ends on the plate
def at(top,deg,flip=False):
    """the same bat, never scaled: handle end at `top`, axis turned deg from the lying one (counter-clockwise: the toe sinks)"""
    a=np.deg2rad(-deg); R=np.array([[np.cos(a),-np.sin(a)],[np.sin(a),np.cos(a)]]); t0=TOP+[20,-860]; A=np.hstack([R,(np.array(top,float)-R@t0)[:,None]]).astype(np.float64)
    S=3; A2=A*S; A2[:,2]+=(S-1)/2; w=lambda q,b:cv2.resize(cv2.warpAffine(q,A2,(Wd*S,(H+60)*S),flags=cv2.INTER_CUBIC,borderMode=b),(Wd,H+60),interpolation=cv2.INTER_AREA)
    c=w(SRC,cv2.BORDER_REPLICATE)[:H]; m=w(M,cv2.BORDER_CONSTANT)[:H].clip(0,1); toe=R@(TOE+[20,-860])+A[:,2]; return c,m,toe
ANG0=float(np.degrees(np.arctan2(TOE[1]-TOP[1],TOP[0]-TOE[0])))                             # how much it already slopes when lying
def lay(im,bat): c,m,_=bat; return im*(1-m[:,:,None])+c*m[:,:,None]
if __name__=='__main__':
    print('length',LEN,'slope',ANG0); g=np.full((H,Wd,3),(200,190,180),np.float32); o=[]
    for top,d in ((TOP,0),((760,880),30),((640,840),62),((550,830),90-13-ANG0)):
        b=at(top,d); print(d,'toe',b[2].round(1)); o.append(lay(g,b))
    cv2.imwrite('in/bat-check.png',np.hstack(o).clip(0,255).astype(np.uint8))
