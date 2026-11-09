"""Scene 6 G1: align mouth-sheet cells (Real-ESRGAN x4) onto plates (x2). Writes build/s6/align.json (cell->plate affine) and debug crops."""
import cv2, numpy as np, json, os
U='build/up-s6/'; OUT='build/s6/'; os.makedirs(OUT,exist_ok=True)
PL={'T3':('T3-toddler',(890,1590)),'T4':('T4-mummy',(1024,1797)),'T7':('T7-lean',(1030,1927))}
import sys; R=int(sys.argv[1]) if len(sys.argv)>1 else 260
res={}
for k,(pn,(mx,my)) in PL.items():
    P=cv2.imread(U+pn+'.png'); pg=cv2.GaussianBlur(cv2.cvtColor(P,cv2.COLOR_BGR2GRAY),(0,0),1.5).astype(np.float32)
    x0,y0=mx-R,my-R; T=pg[y0:my+R,x0:mx+R].copy()
    tm=np.full(T.shape,255,np.uint8); cv2.ellipse(tm,(R,R),(100,70),0,0,360,0,-1)
    res[k]=[]
    for i in range(4):
        C=cv2.imread(U+'m%s-%d.png'%(k,i)); cg=cv2.GaussianBlur(cv2.cvtColor(C,cv2.COLOR_BGR2GRAY),(0,0),1.5).astype(np.float32)
        best=(-2,0,0,0)
        for s in np.arange(1.05,1.55,.02):   # template scaled up by s into the cell
            Ts=cv2.resize(T,None,fx=s,fy=s,interpolation=cv2.INTER_AREA)
            r=cv2.matchTemplate(cg,Ts,cv2.TM_CCOEFF_NORMED); _,mv,_,ml=cv2.minMaxLoc(r)
            if mv>best[0]: best=(mv,s,ml[0],ml[1])
        mv,s,tx,ty=best
        warp=np.float32([[s,0,tx],[0,s,ty]])   # template coords -> cell coords
        cc,warp=cv2.findTransformECCWithMask(T,cg,tm,np.full(cg.shape,255,np.uint8),warp,cv2.MOTION_AFFINE,(cv2.TERM_CRITERIA_EPS|cv2.TERM_CRITERIA_COUNT,300,1e-7),1)
        w3=np.vstack([warp,[0,0,1]]); off=np.array([[1,0,-x0],[0,1,-y0],[0,0,1]])
        F=np.linalg.inv(w3@off)[:2]   # cell -> plate
        res[k].append(F.tolist())
        print(k,i,'tm %.3f s %.2f'%(mv,s),'ecc %.4f'%cc,'scale %.3f'%np.sqrt(abs(np.linalg.det(F[:,:2]))))
        W2=cv2.warpAffine(C,F,(P.shape[1],P.shape[0]),flags=cv2.INTER_CUBIC)
        a=P[y0:my+R,x0:mx+R]; b=W2[y0:my+R,x0:mx+R]
        cv2.imwrite(OUT+'al-%s-%d.png'%(k,i),np.hstack([a,b,cv2.addWeighted(a,.5,b,.5,0)]))
json.dump(res,open(OUT+'align.json','w'))
