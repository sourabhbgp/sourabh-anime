"""mids.py: the few in-betweens of S6-1 > work/mid/. Lids drawn in code on the locked heads; mouth, moustache and brows moved by optical flow between two fixed stills
(below half way only the first still's lines, above only the second's: never two drawings mixed). Nothing outside the named boxes changes."""
import sys; sys.path.insert(0,'video/s6bed/work'); from faces import *
N='video/s6bed/work/fixed/S6-1-'; O='video/s6bed/work/mid/'; rd=lambda n:cv2.imread(N+n+'.png'); wr=lambda n,i:cv2.imwrite(O+n+'.png',i,[16,1])
def flow(a,b,sm):
    g=lambda i:cv2.GaussianBlur(cv2.cvtColor(i,6),(0,0),2.); d=cv2.DISOpticalFlow_create(cv2.DISOPTICAL_FLOW_PRESET_MEDIUM); d.setFinestScale(0); d.setPatchSize(16); d.setPatchStride(4); d.setVariationalRefinementAlpha(40.); d.setVariationalRefinementIterations(10)
    return cv2.GaussianBlur(d.calc(g(a),g(b),None),(0,0),sm)
def ib(A,B,box,ts,sm=5):
    x0,y0,x1,y1=box; a,b=A[y0:y1,x0:x1],B[y0:y1,x0:x1]; f,r=flow(a,b,sm),flow(b,a,sm); yy,xx=np.mgrid[0:y1-y0,0:x1-x0].astype(f32); e=np.ones((y1-y0,x1-x0),f32); e[:4]=e[-4:]=0; e[:,:4]=e[:,-4:]=0; m=(np.abs(a.astype(int)-b).max(2)>10).astype(np.uint8); m=cv2.morphologyEx(cv2.morphologyEx(m,cv2.MORPH_OPEN,np.ones((3,3),np.uint8)),cv2.MORPH_CLOSE,np.ones((25,25),np.uint8)); e=e*np.float32(cv2.fillPoly(np.zeros(e.shape,np.uint8),[np.int32(JAW)-[x0,y0]],1)) if box==MOU else e; e=cv2.GaussianBlur(e*cv2.dilate(m,np.ones((9,9),np.uint8)),(0,0),2)[...,None]; print(box,'flow 99 %% %.1f px'%np.percentile(np.hypot(f[...,0],f[...,1]),99)); R=[]
    for t in ts:
        w=cv2.remap(a,xx-t*f[...,0],yy-t*f[...,1],cv2.INTER_CUBIC,borderMode=1) if t<=.5 else cv2.remap(b,xx-(1-t)*r[...,0],yy-(1-t)*r[...,1],cv2.INTER_CUBIC,borderMode=1); base=a if t<=.5 else b
        o=A.copy(); o[y0:y1,x0:x1]=(base*(1-e)+w*e).round().clip(0,255).astype(np.uint8); R.append(o)
    return R
EYES=(520,760,870,945); MOU=(585,930,870,1066); JAW=[(500,900),(821,900),(821,950),(815,985),(795,1008),(779,1033),(762,1066),(762,1100),(500,1100)]; MM=(1400,840,1545,915)
def mouthline(im,k):                              # the mouth between the smile (k=0) and the level line (k=1): one stroke in the ink of both
    B=Box(im,670,1026,772,1064); c=B.col(720,1060,1); B.put(B.m([(678,1040),(700,1036),(735,1034.5),(764,1029),(766,1048),(735,1060),(700,1060),(678,1054)],.8),c); m=lambda p,q:[(a[0]*(1-k)+b[0]*k,a[1]*(1-k)+b[1]*k) for a,b in zip(p,q)]
    B.put(B.m(stroke(m([(683,1045),(698,1051.5),(716,1053),(740,1048),(757,1036)],[(694,1046.6),(708,1047.2),(722,1047),(736,1046.2),(748,1044.8)]),[2.2,4,4.3,4,2.2])),(27,42,90)); B.done()
def mum_lids(im,shut):
    if shut:
        for box,z,l,s in (((1355,765,1440,825),[(1366,790),(1376,777),(1390,775),(1410,783),(1426,800),(1424,811),(1400,815),(1380,811)],[(1370,794),(1384,803.5),(1402,808),(1423,805.5)],(1405,825)),((1455,755,1550,815),[(1465,781),(1474,771),(1487,764.6),(1500,763),(1519,765.4),(1536,776),(1531,791),(1516,803),(1495,807),(1470,804),(1463,794)],[(1467,789),(1482,799),(1503,801.5),(1520,796),(1535,782.5)],(1500,822))):
            c=np.median(im[s[1]-3:s[1]+4,s[0]-3:s[0]+4].reshape(-1,3),0); B=Box(im,*box); B.put(B.m(z,.8),c); B.put(B.m(stroke(l,[2.5,5,5.2,4.5,1.8])),INK); B.done()
    else:
        eye(im,(1355,765,1440,825),[(1368,786),(1375,776.5),(1387,775),(1400,777.8),(1412,785.3),(1425.5,801.5)],[(1369.5,792),(1380,796),(1392,798),(1408,801.5),(1422.5,806)],[2.5,5,5.5,5,1.5],(1405,825),shade=3.)
        eye(im,(1455,755,1550,815),[(1464,787),(1467,779),(1472.5,771),(1484,764.6),(1500,762.8),(1517,764.8),(1530,771.5),(1535.5,778)],[(1467,789),(1482,789),(1500,789),(1518,787),(1535,781.5)],[2.5,5,5.6,5.2,2.5],(1500,822),shade=3.)
def paste(D,Sr,b): x0,y0,x1,y1=b; D[y0:y1,x0:x1]=Sr[y0:y1,x0:x1]; return D
if __name__=='__main__':
    a,s,l,u,k,t,g=[rd(n) for n in ('02','03','04','05','06','12','08')]
    wr('e1',ib(a,s,EYES,[.5])[0])                                                      # the crinkle going
    e=ib(s,l,EYES,[.35,.65]); mo=ib(s,l,MOU,[.2,.4,.6,.8])                             # the corners going, and the lids and brows with them
    for i,(q,v,h) in enumerate(((mo[0],s,.2),(mo[1],e[0],.4),(mo[2],e[1],.6),(mo[3],l,.8))): o=paste(paste(s.copy(),v,EYES),q,MOU); mouthline(o,h); wr(f'c{i+1}',o)
    o=u.copy(); papa_up(o,13); wr('uh',o); o=l.copy(); papa_down_half(o); wr('dh',o)   # the two half lids of his blink
    o=paste(k.copy(),t,(660,1030,790,1080)); wr('k2',o); wr('k3',paste(ib(k,t,EYES,[.5])[0],t,(660,1030,790,1080)))    # after "Khud?": mouth shut, then the brow lets go
    b=ib(l,g,EYES,[.35,.65]); wr('g1',b[0]); wr('g2',b[1])                             # the brows let go before he speaks
    w=ib(a,t,MM,[.35,.7]); o=paste(t.copy(),w[0],MM); mum_lids(o,0); wr('m1',o); wr('m2',paste(t.copy(),w[1],MM)); o=t.copy(); mum_lids(o,0); wr('mh',o); o=t.copy(); mum_lids(o,1); wr('ms',o)
    P=np.s_[770:1090,540:870]; M=np.s_[740:920,1340:1560]; z=lambda n,q,w,h,d=O:cv2.putText(cv2.resize(cv2.imread(d+n+'.png')[q],(w,h),interpolation=cv2.INTER_CUBIC),n,(6,22),0,.7,(0,0,255),2)
    r=[z(n,P,330,320) for n in 'e1 c1 c2 c3 c4 uh dh k2 k3 g1 g2'.split()]+[z('08',P,330,320,N)]; cv2.imwrite(sys.argv[1],np.vstack([np.hstack(r[:4]),np.hstack(r[4:8]),np.hstack(r[8:]),np.hstack([z(n,M,330,270) for n in ('m1','m2','mh','ms')])]))
