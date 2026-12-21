"""S5-1b: her raised hand sinks with the ball (two foreshortened steps), the turn (narrow, then full) and going out to the right behind the door frame. He, room: the still's pixels."""
import sys; sys.path.insert(0,'video/s5r1/work'); from ib import *
f32=lambda x:x.astype(np.float32); E=rd('1b-6'); JAMB=1628
def girl(n):
    A=rd(n); d=(np.abs(A.astype(int)-E).max(2)>7).astype(np.uint8); z=np.zeros((H,W),np.uint8); z[1180:,(1235 if n=='1b-4' else 1222):JAMB+1]=1; d&=z; d=cv2.morphologyEx(d,cv2.MORPH_CLOSE,ell(5)); c,l,st,_=cv2.connectedComponentsWithStats(1-d); d[np.isin(l,[i for i in range(1,c) if st[i,4]<9000])]=1
    d=cv2.morphologyEx(d,cv2.MORPH_OPEN,ell(1)); c,l,st,_=cv2.connectedComponentsWithStats(d); d[np.isin(l,[i for i in range(1,c) if st[i,4]<4000])]=0; return A,cv2.GaussianBlur(f32(d),(0,0),.8)
def shift(n,out,dx,sx=1.,cx=0,dy=0,base=None):
    A,m=girl(n); M=np.float32([[sx,0,cx*(1-sx)+dx],[0,1,dy]]); q=cv2.warpAffine(f32(A)*m[...,None],M,(W,H),flags=cv2.INTER_CUBIC); a=cv2.warpAffine(m,M,(W,H),flags=cv2.INTER_CUBIC).clip(0,1)
    cl=np.zeros((H,W),np.float32); cl[:,1206:JAMB]=1; his=(np.abs(rd('1b-3').astype(int)-E).max(2)<3); q*=cl[...,None]; a=a*cl; o=f32(E if base is None else base); wr(out,o*(1-a[...,None])+q)
def stroke(o,p,w,col): t=np.zeros((H,W),np.uint8); cv2.polylines(t,[np.int32(np.float64(p)*16)],False,255,w,cv2.LINE_AA,4); return mix(o,np.full((H,W,3),col,np.float32),f32(t)/255)
R1=[(1464,1600),(1466,1580),(1472,1570),(1475,1556),(1464,1535),(1451,1505),(1445,1495),(1447,1488),(1452,1486),(1454,1475),(1462,1457),(1478,1445),(1495,1442),(1512,1447),(1522,1457),(1530,1459),(1540,1474),(1545,1495),(1541,1515),(1529,1535),(1514,1553),(1513,1571),(1520,1574),(1521,1600),(1524,1660),(1521,1685),(1511,1705),(1501,1718),(1488,1721),(1475,1716),(1460,1701),(1455,1690),(1460,1650),(1465,1620)]
R3=[(1424,1600),(1456,1600),(1463,1650),(1471,1710),(1483,1790),(1492,1840),(1486,1848),(1488,1860),(1505,1888),(1516,1910),(1523,1930),(1519,1945),(1511,1965),(1495,1980),(1477,1985),(1455,1977),(1440,1962),(1432,1940),(1437,1920),(1454,1902),(1449,1880),(1451,1850),(1444,1800),(1433,1720),(1427,1640)]
def arm1(dy):
    A=f32(rd('1b-2')); z=poly(R1); P=mix(A,f32(E),cv2.GaussianBlur(f32(cv2.dilate(z,ell(3)))/255,(0,0),.8)); P=stroke(P,[(1462,1572),(1467,1600),(1465,1625),(1457,1650)],4,(28,38,55))
    k=lambda y: y+dy if y<=1575 else 1718-(1718-y)*(1718-1575-dy)/(1718-1575); Q=[(x,y) for x in (1450,1490,1540) for y in (1440,1500,1575,1610,1650,1690,1718)]; wr('ga1',lay(P,A,cv2.GaussianBlur(f32(z)/255,(0,0),.7),Q,[(x,k(y)) for x,y in Q],(1200,1400,1640,1760)))
def arm2(dy):
    A=f32(rd('1b-3')); T=cv2.warpAffine(f32(rd('1b-2')),np.float32([[1,0,-8],[0,1,0]]),(W,H)); z=poly(R3); P=f32(E).copy(); P[1722:]=T[1722:]; P[1560:1722,:1434]=T[1560:1722,:1434]; P=mix(A,P,cv2.GaussianBlur(f32(cv2.dilate(z,ell(3)))/255,(0,0),.8))
    k=lambda y: y-dy if y>=1846 else 1600+(y-1600)*(246-dy)/246; Q=[(x,y) for x in (1430,1475,1520) for y in (1600,1640,1700,1760,1810,1846,1900,1985)]; wr('ga2',lay(P,A,cv2.GaussianBlur(f32(z)/255,(0,0),.7),Q,[(x,k(y)) for x,y in Q],(1200,1560,1640,2010)))
if __name__=='__main__':
    arm1(75); arm2(115)
    shift('1b-4','gt1',0,.86,1400); shift('1b-4','gt2',55,1,0,-4); shift('1b-4','gt3',125,1,0,2)
    shift('1b-5','gt5',75,1,0,3); shift('1b-5','gt6',150,1,0,0)
    A=rd('1b-3'); print('him 1b-4 against 1b-6:',int((np.abs(rd('1b-4')[:,:1200].astype(int)-E[:,:1200]).max(2)>4).sum()))
