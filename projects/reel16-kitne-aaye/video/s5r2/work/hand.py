"""S5-3: her RIGHT forearm from the approved still 3-05b, turned about the elbow behind her body: low (rs1), higher (rs2), then the still itself, then the grip (3-06)."""
import sys; sys.path.insert(0,'video/s5r2/work'); from ib import *
f32=lambda x:x.astype(np.float32); A,B=rd('3-05b'),rd('3-05s'); v=A.max(2).astype(int); yy,xx=np.mgrid[0:H,0:W]
EDGE=[(1355,1808),(1350,1850),(1343,1890),(1335,1930),(1326,1975),(1316,2020),(1309,2050),(1291,2130)]                     # her body's own edge line: the arm comes from behind it
T=[(1169,1800),(1168,1788),(1175,1777),(1187,1775),(1222,1775),(1245,1786),(1262,1801),(1275,1825),(1285,1862),(1293,1862),(1320,1877),(1346,1888),(1332,1968),(1318,2034),(1296,2022),(1272,1998),(1262,1980),(1239,1954),(1237,1942),(1206,1930),(1165,1931),(1156,1922),(1157,1910),(1146,1903),(1142,1890),(1147,1880),(1139,1868),(1141,1854),(1148,1846),(1139,1832),(1141,1818),(1160,1811),(1190,1811),(1177,1808)]
arm=poly(T)>0; wall=(v>150)&(~(A[...,1]>172))&(xx>1168)&(xx<1300)&(yy>1770)&(yy<1960)&~(cv2.dilate(arm.astype(np.uint8),ell(4))>0)
ink=(v<62); free=((v>=62)&arm).astype(np.uint8); n,l=cv2.connectedComponents(free,connectivity=4); n0=[(1163,1850)]                                # nothing of the room is left between the fingers: skin or ink only
nav=arm&(A[...,0].astype(int)>A[...,2]-4)&(v<175); INK=(8,8,10); G=f32(A).copy(); G[nav&(xx<1175)]=INK
core=np.uint8(arm&(v>95)&(A[...,2].astype(int)>A[...,0]+28)); core=cv2.morphologyEx(core,cv2.MORPH_OPEN,ell(2)); n,l,st,_=cv2.connectedComponentsWithStats(core); core=np.isin(l,[i for i in range(1,n) if st[i,4]>250]).astype(np.uint8)
a8=np.uint8(arm); tip=cv2.dilate(core,ell(5)); a8[:,:1185]&=tip[:,:1185]; a8[:1812]=np.uint8(arm)[:1812]; a8=np.uint8(cv2.GaussianBlur(f32(a8),(0,0),1.5)>.5)
m=cv2.GaussianBlur(f32(a8),(0,0),.8)
q=np.c_[xx[wall],yy[wall],np.ones(wall.sum())]; k,_,_,_=np.linalg.lstsq(q,A[wall].astype(float),rcond=None); W0=f32(xx[...,None]*k[0]+yy[...,None]*k[1]+k[2]); print('wall fit error',np.abs(q@k-A[wall]).mean().round(1))
R=np.arange(1812,2125); E0=np.interp(R,[y for _,y in EDGE],[x for x,_ in EDGE]); st0=[]
for y,e in zip(R,E0):
    e=int(e); xs=[x for x in range(e-6,e+14) if v[y,x]<62]; st0.append(xs[0] if xs else np.nan)
st0=np.array(st0); ok=~np.isnan(st0); ok&=~(((R>1868)&(R<1900))|((R>2005)&(R<2045))); c=np.polyfit(R[ok],st0[ok],4); r=np.abs(np.polyval(c,R)-st0); ok&=r<2.5; c=np.polyfit(R[ok],st0[ok],4); print('edge fit',np.abs(np.polyval(c,R[ok])-st0[ok]).max().round(1)); EDGE=[(np.polyval(c,y)+.5,y) for y in range(1812,2125,12)]
body=poly(EDGE+[(1500,2124),(1500,1812)])>0; near=cv2.dilate(a8,ell(6))>0; hole=near&~body&((a8>0)|(cv2.dilate(a8,ell(2))>0)|(v>62)); P=f32(A).copy(); L=np.where((xx<1172)[...,None],f32(B),W0); g=cv2.GaussianBlur(f32(hole),(0,0),.8)*(~body); P=mix(P,L,g); bm=f32(body)
def go(name,deg,sh):
    M=cv2.getRotationMatrix2D((1420,1960),-deg,1); M[:,2]+=sh; q=cv2.warpAffine(G*m[...,None],np.float32(M),(W,H),flags=cv2.INTER_CUBIC); a=cv2.warpAffine(m,np.float32(M),(W,H),flags=cv2.INTER_CUBIC).clip(0,1); a=a*(1-bm); q=q*(1-bm)[...,None]; wr(name,P*(1-a[...,None])+q)
wr('rs0',P); go('rs1',-40,(100,14)); go('rs2',-20,(56,10))
