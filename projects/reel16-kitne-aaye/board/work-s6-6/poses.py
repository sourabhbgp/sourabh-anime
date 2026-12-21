"""The drawings of the way down -> plate coordinates. Per drawing: figure without its own head + one locked head (the last face). Saves c/p<k>.npy (sheet 2x px, premultiplied BGRA) and T (sheet 2x px -> canvas of the master).
Run from the reel folder after master.py/blend.py."""
import cv2,numpy as np,sys,os,json; sys.path.insert(0,'board/work-s6-6'); from master import matte,OX,OY
S='/private/tmp/claude-501/s/122544047081/scratchpad/'; D='board/work-s6-6/'; CH=1800; FL=1744
SRC={'1':('poses-1',2,328,()),'2':('poses-1',338,328,((464,1017),)),'25':('inb-1',338,328,((451,1040),)),'3':('poses-1',672,328,((469,1160),)),'35':('inb-2',672,328,()),'4':('poses-1',1006,328,((465,1338),)),'5':('poses-1',1340,328,((471,1433),))}
COL={'1':0,'2':334,'25':334,'3':668,'4':1002,'5':1336,'35':668}          # sheet px: where each column's own zero lies
DROP={'1':0,'2':25,'25':57,'3':107,'35':149,'4':191,'5':252}
def cut(k):
    n,x0,w,seeds=SRC[k]; im=cv2.imread(D+n+'-2x.png'); c=im[:CH,2*x0:2*(x0+w)].copy(); b=np.median(c[20:140,20:-20].reshape(-1,3),0); y=FL
    L=c[y-8:y+9].astype(np.int32); m=np.abs(L-b).max(2)<45; L[m]=b; c[y-8:y+9]=L.astype(np.uint8); hh,ww=c.shape[:2]
    a=matte(c,[(10,hh-10),(ww-10,hh-10)]+[tuple(s) for s in seeds])
    if k=='35': z=np.zeros_like(a); z[FL-70:]=1; q=np.abs(c.astype(int)-b).max(2); a=np.where(((z>0)&(q<9))|((np.arange(len(a))[:,None]>FL-34)&(q<20)),0,a).astype(np.float32)      # paper left between his feet
    return c,a
def sift(a,b,ma=None,mb=None):
    d=cv2.SIFT_create(5000,contrastThreshold=.02); ka,da=d.detectAndCompute(cv2.cvtColor(a,6),ma); kb,db=d.detectAndCompute(cv2.cvtColor(b,6),mb)
    M=[x for x,y in cv2.BFMatcher().knnMatch(da,db,k=2) if x.distance<.75*y.distance]; P=np.float32([ka[x.queryIdx].pt for x in M]); Q=np.float32([kb[x.trainIdx].pt for x in M]); T,i=cv2.estimateAffinePartial2D(P,Q,ransacReprojThreshold=4); r=(P@T[:,:2].T+T[:,2]-Q)[i[:,0]>0]; return T,len(M),int(i.sum()),float(np.sqrt((r**2).sum(1).mean()))
EDGE=[(200,-20),(700,-20),(700,436),(578,436),(562,449),(530,449),(500,444),(470,434),(432,404),(402,366),(386,374),(374,396),(340,392),(200,380)]     # guide-mid px: all that is head and hair
if __name__=='__main__':
    O=np.load(S+'master.npy'); MS=.25; ms=cv2.resize(O,None,fx=MS,fy=MS,interpolation=3); mb=np.clip(ms[...,:3]+225*(1-ms[...,3:]),0,255).astype(np.uint8)
    e=np.float32([((x-150)/.56*2+OX,(y-26)/.56*2+OY) for x,y in EDGE]); zone=np.zeros(O.shape[:2],np.float32); cv2.fillPoly(zone,[np.int32(e)],1)
    H=np.load(S+'head.npy')                                             # premultiplied head alone, plate + offset
    T1=None; out={}
    for k in sys.argv[1:] or SRC:
        c,a=cut(k); top=np.where(a.max(1)>.5)[0][0]; box=np.zeros(c.shape[:2],np.uint8); box[top:top+330]=255; hb=np.zeros(mb.shape[:2],np.uint8); hb[:int(1900*MS)]=255
        Th,n,i,r=sift(c,mb,box,hb); Th=Th/MS                                    # head of this drawing -> master
        if k=='1': Tb,n2,i2,r2=sift(c,mb); T1=Tb/MS; print('body',n2,i2,round(r2,2),T1.round(3).tolist())
        print(k,'hair top',top/2,'head match',n,i,round(r,2),'scale',round(float(np.hypot(Th[0,0],Th[0,1])),3),'rot',round(float(np.degrees(np.arctan2(Th[1,0],Th[0,0]))),2))
        nk=np.float64([1200+OX,1500+OY]); q=cv2.invertAffineTransform(Th)@np.r_[nk,1]; Th=np.float64([[4.72,0,nk[0]-4.72*q[0]],[0,4.72,nk[1]-4.72*q[1]]])          # one size, level: only its place comes from the drawing
        Ti=cv2.invertAffineTransform(Th); h,w=c.shape[:2]; pre=cv2.GaussianBlur(H,(0,0),1.6); hh=cv2.warpAffine(pre,Ti,(w,h),flags=cv2.INTER_AREA); zz=cv2.warpAffine(zone,Ti,(w,h),flags=cv2.INTER_LINEAR)
        a=a*(1-zz); P=np.dstack([c*a[...,None],a]).astype(np.float32); P=hh+P*(1-hh[...,3:]); np.save(D+f'c/p{k}.npy',P.astype(np.float16)); out[k]=dict(top=float(top/2))
        cv2.imwrite(S+f'p{k}.png',np.clip(P[...,:3]+np.array([90,150,90])*(1-P[...,3:]),0,255).astype(np.uint8))
    if T1 is not None: json.dump(dict(T1=T1.tolist(),COL=COL,DROP=DROP),open(D+'poses.json','w'))
