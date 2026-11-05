"""Scene 6 G1: try T4 mouth cells on T5 (small face). Adds 'T5' to build/s6/align.json."""
import cv2, numpy as np, json
U='build/up-s6/'; OUT='build/s6/'
AL=json.load(open(OUT+'align.json'))
P=cv2.imread(U+'T5-sits.png'); pg=cv2.GaussianBlur(cv2.cvtColor(P,cv2.COLOR_BGR2GRAY),(0,0),1).astype(np.float32)
mx,my,R=1085,1481,120; x0,y0=mx-R,my-R; T=pg[y0:my+R,x0:mx+R].copy()
tm=np.full(T.shape,255,np.uint8); cv2.ellipse(tm,(R,R),(50,38),-15,0,360,0,-1)
AL['T5']=[]
for i in range(4):
    C=cv2.imread(U+'mT4-%d.png'%i); cg=cv2.GaussianBlur(cv2.cvtColor(C,cv2.COLOR_BGR2GRAY),(0,0),2).astype(np.float32)
    best=(-2,0,0,0,0)
    for ang in range(-24,25,4):
        Rm=cv2.getRotationMatrix2D((R,R),ang,1); Tr=cv2.warpAffine(T,Rm,T.shape[::-1],borderMode=cv2.BORDER_REPLICATE)
        for s in np.arange(1.6,3.0,.05):
            Ts=cv2.resize(Tr,None,fx=s,fy=s,interpolation=cv2.INTER_CUBIC)
            r=cv2.matchTemplate(cg,Ts,cv2.TM_CCOEFF_NORMED); _,mv,_,ml=cv2.minMaxLoc(r)
            if mv>best[0]: best=(mv,s,ang,ml[0],ml[1])
    mv,s,ang,tx,ty=best
    Rm=np.vstack([cv2.getRotationMatrix2D((R,R),ang,1),[0,0,1]])
    warp=(np.array([[s,0,tx],[0,s,ty],[0,0,1]])@Rm)[:2].astype(np.float32)
    try: cc,warp=cv2.findTransformECCWithMask(T,cg,tm,np.full(cg.shape,255,np.uint8),warp,cv2.MOTION_AFFINE,(cv2.TERM_CRITERIA_EPS|cv2.TERM_CRITERIA_COUNT,300,1e-7),1)
    except cv2.error: cc=-1
    F=np.linalg.inv(np.vstack([warp,[0,0,1]])@np.array([[1,0,-x0],[0,1,-y0],[0,0,1]]))[:2]
    AL['T5'].append(F.tolist())
    print(i,'tm %.3f s %.2f ang %d ecc %.3f'%(mv,s,ang,cc))
    W2=cv2.warpAffine(C,F,(P.shape[1],P.shape[0]),flags=cv2.INTER_AREA)
    a=P[y0:my+R,x0:mx+R]; b=W2[y0:my+R,x0:mx+R]
    cv2.imwrite(OUT+'al-T5-%d.png'%i,np.hstack([a,b,cv2.addWeighted(a,.5,b,.5,0)]))
json.dump(AL,open(OUT+'align.json','w'))
