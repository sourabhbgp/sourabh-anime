"""S5-1b: her raised hand sinks with the ball (two foreshortened steps), the turn (narrow, then full) and going out to the right behind the door frame. He, room: the still's pixels."""
import sys; sys.path.insert(0,'video/s5r2/work'); from ib import *
f32=lambda x:x.astype(np.float32); E=rd('1b-6'); JAMB=1628
def girl(n):
    A=rd(n); d=(np.abs(A.astype(int)-E).max(2)>7).astype(np.uint8); z=np.zeros((H,W),np.uint8); z[1180:,(1235 if n=='1b-4' else 1222):JAMB+1]=1; d&=z; d=cv2.morphologyEx(d,cv2.MORPH_CLOSE,ell(5)); c,l,st,_=cv2.connectedComponentsWithStats(1-d); d[np.isin(l,[i for i in range(1,c) if st[i,4]<9000])]=1
    b=slice(2066,2112); d[b]=cv2.morphologyEx(d,cv2.MORPH_OPEN,np.ones((17,1),np.uint8))[b]
    if n=='1b-4b': d[:,1612:]&=(np.abs(A.astype(int)-E).max(2)>30)[:,1612:]&(A.max(2)<140)[:,1612:]; d[:,1623:]=0
    d=cv2.morphologyEx(d,cv2.MORPH_OPEN,ell(1)); c,l,st,_=cv2.connectedComponentsWithStats(d); d[np.isin(l,[i for i in range(1,c) if st[i,4]<4000])]=0; return A,cv2.GaussianBlur(f32(d),(0,0),.8)
def shift(n,out,dx,sx=1.,cx=0,dy=0,base=None):
    A,m=girl(n); M=np.float32([[sx,0,cx*(1-sx)+dx],[0,1,dy]]); q=cv2.warpAffine(f32(A)*m[...,None],M,(W,H),flags=cv2.INTER_CUBIC); a=cv2.warpAffine(m,M,(W,H),flags=cv2.INTER_CUBIC).clip(0,1)
    cl=np.zeros((H,W),np.float32); cl[:,1206:JAMB]=1; his=(np.abs(rd('1b-3').astype(int)-E).max(2)<3); q*=cl[...,None]; a=a*cl; o=f32(E if base is None else base); wr(out,o*(1-a[...,None])+q)
def stroke(o,p,w,col): t=np.zeros((H,W),np.uint8); cv2.polylines(t,[np.int32(np.float64(p)*16)],False,255,w,cv2.LINE_AA,4); return mix(o,np.full((H,W,3),col,np.float32),f32(t)/255)
R1=[(1464,1600),(1466,1580),(1472,1570),(1475,1556),(1464,1535),(1451,1505),(1445,1495),(1447,1488),(1452,1486),(1454,1475),(1462,1457),(1478,1445),(1495,1442),(1512,1447),(1522,1457),(1530,1459),(1540,1474),(1545,1495),(1541,1515),(1529,1535),(1514,1553),(1513,1571),(1520,1574),(1521,1600),(1524,1660),(1521,1685),(1511,1705),(1501,1718),(1488,1721),(1475,1716),(1460,1701),(1455,1690),(1460,1650),(1465,1620)]
R3=[(1424,1600),(1456,1600),(1463,1650),(1471,1710),(1483,1790),(1492,1840),(1486,1848),(1488,1860),(1505,1888),(1516,1910),(1523,1930),(1519,1945),(1511,1965),(1495,1980),(1477,1985),(1455,1977),(1440,1962),(1432,1940),(1437,1920),(1455,1902),(1451,1880),(1453,1852),(1452,1846),(1444,1800),(1433,1720),(1427,1640)]
def arm2(dy):                             # r2: her side is closed again behind the raised forearm: wall, shirt, trousers, one outline
    A=f32(rd('1b-3')); z=cv2.dilate(poly(R3),ell(3)); z[:1606]=0; P=f32(E).copy(); L=[(1424,1600),(1427,1640),(1430,1680),(1434,1715),(1441,1760),(1449,1820),(1453,1848),(1454,1855)]; T=[(1445,1860),(1446,1905),(1445,1972),(1445,1990)]
    med=lambda x0,x1,y0,y1:np.median(A[y0:y1,x0:x1].reshape(-1,3),0); sh=poly(L+[(1450,1859),(1380,1872),(1380,1600)])>0; tr=poly([(1380,1868)]+T+[(1380,1990)])>0; P[sh]=med(1400,1425,1700,1760); P[tr]=med(1405,1440,1885,1960)
    P=stroke(P,L,2,med(1452,1455,1840,1846)*0+(22,38,62)); P=stroke(P,[(1454,1855),(1440,1861),(1420,1866)],3,(22,38,62)); P=stroke(P,T,2,(22,38,62)); P=mix(A,P,cv2.GaussianBlur(f32(z)/255,(0,0),.8))
    k=lambda y: y-dy if y>=1846 else 1600+(y-1600)*(246-dy)/246; Q=[(x,y) for x in (1430,1475,1520) for y in (1560,1580,1600,1640,1700,1760,1810,1846,1900,1985)]; k0=k; k=lambda y: y if y<=1600 else k0(y)
    wr('ga2',lay(P,A,cv2.GaussianBlur(f32(poly(R3))/255,(0,0),.7),Q,[(x,k(y)) for x,y in Q],(1200,1560,1640,2010)))
if __name__=='__main__':
    arm2(115)
    # the walk on threes: turn = passing pose where she stood, contact, passing (planted foot on its spot), contact (same spot, now its toes), passing behind the frame
    shift('1b-4b','wt',-55,1,0,8); shift('1b-4b','w2',0); shift('1b-5','w3',22,1,0,28); shift('1b-4b','w4',205,1,0,4)
