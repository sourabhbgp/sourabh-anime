"""S5-1a: he moves (shoulders on the snap, drawing back), the room does not. He is cut out by colour, warped by the flow between the two drawings, laid over the room as
the two stills show it. S5-1b: the shirt sinks on the breath (points by hand), head, arms, chair and desk stay."""
import sys; sys.path.insert(0,'video/s5r1/work'); from ib import *
f32=lambda x:x.astype(np.float32)
# hand-set points of the shirt in the three drawings: left outline 5, left cuff 4, body, right outline 6, right cuff 3, collar 3
T1=[(623,1022),(544,1054),(501,1104),(470,1205),(401,1298),(396,1324),(573,1423),(585,1385),(638,1521),(922,1032),(961,1032),(1026,1054),(1069,1104),(1098,1234),(1134,1377),(1144,1423),(976,1456),(971,1413),(688,1104),(789,1193),(789,1157)]
T4=[(600,985),(520,1000),(487,1040),(461,1162),(401,1277),(396,1317),(566,1410),(583,1370),(620,1518),(889,1004),(945,979),(1030,985),(1076,1032),(1110,1180),(1137,1320),(1138,1349),(968,1402),(954,1341),(690,1060),(770,1135),(765,1100)]
T9=[(640,1072),(566,1097),(516,1133),(487,1248),(418,1327),(415,1360),(580,1446),(599,1410),(638,1521),(932,1032),(990,1054),(1040,1080),(1070,1105),(1112,1240),(1140,1380),(1141,1432),(976,1461),(968,1413),(684,1104),(789,1170),(789,1133)]
BOT=[(660,1535),(760,1530),(860,1525),(930,1490)]
SH1=[(640,1005),(590,1022),(540,1043),(488,1098),(456,1203),(391,1293),(386,1330),(480,1390),(574,1434),(598,1385),(618,1360),(640,1530),(850,1530),(905,1484),(972,1464),(985,1460),(1030,1428),(1100,1418),(1132,1424),(1140,1452),(1153,1423),(1143,1375),(1107,1232),(1080,1097),(1032,1044),(965,1023),(925,1015),(885,985),(862,955),(832,962),(800,1010),(725,1083),(690,1090),(655,1068)]
HD1=[(380,470),(560,450),(890,450),(1000,600),(1035,800),(960,960),(900,1012),(880,985),(862,962),(838,968),(806,1014),(724,1092),(690,1096),(650,1076),(612,1018),(585,955),(420,900)]
def snapped(A,p,own):                         # hand outline drawn to the ink: polygon, a little shrunk, plus the ink and colours of the thing itself around it
    c=cv2.erode(poly(p),ell(9)); g=((c>0)|((cv2.dilate(poly(p),ell(4))>0)&own)).astype(np.uint8); g=cv2.morphologyEx(g,cv2.MORPH_CLOSE,ell(7))&(cv2.dilate(poly(p),ell(4))>0).astype(np.uint8); return cv2.morphologyEx(g,cv2.MORPH_OPEN,ell(3))
def head1(A,O):
    v=A.max(2); p=poly(HD1)>0; d=(p&((v<88)|((v>150)&(A[...,2]>A[...,1].astype(int)+30)&(A[...,2]>175)))).astype(np.uint8); o=cv2.morphologyEx(d,cv2.MORPH_OPEN,ell(5)); o=cv2.dilate(o,ell(8))&d
    tip=(p&(v<92)&(np.abs(A.astype(int)-O).max(2)>18)).astype(np.uint8); o|=tip; o=cv2.morphologyEx(o,cv2.MORPH_CLOSE,ell(2)); c,l,st,_=cv2.connectedComponentsWithStats(o); o=(l==1+np.argmax(st[1:,4])).astype(np.uint8)
    c,l,st,_=cv2.connectedComponentsWithStats(1-o); o[np.isin(l,[i for i in range(1,c) if st[i,4]<9000 and np.median(v[l==i])>110 or st[i,4]<60])]=1; return o
def move(src,other,TO,hsrc,hdst,ts,tag):      # src: the drawing whose lines are used (body of 1a-1)
    A,O=rd(src),rd(other); v=A.max(2); own=(v<90)|((A[...,2]>190)&(A[...,0]<95)); m=snapped(A,SH1,own); h=head1(A,O); g=lambda z,r:cv2.dilate(z,ell(r))>0
    plate=np.where((g(m,4)|g(h,4))[...,None],O,A); df=np.abs(A.astype(int)-O).max(2)>12; br=np.where((O.max(2)>v)[...,None],O,A); hz=poly([(360,380),(1060,380),(1060,1000),(960,1000),(880,900),(600,900),(560,960),(360,960)])>0; plate=np.where((df&hz)[...,None],br,plate)      # near the hair: the lighter of the two is the room
    for t in ts:
        d=np.float64(T1)*(1-t)+np.float64(TO)*t; o=lay(plate,A,cv2.GaussianBlur(f32(m),(0,0),.9),BOT+T1,BOT+list(d),(340,900,1200,1580)); hs=np.float64(hsrc); o=lay(o,A,cv2.GaussianBlur(f32(h),(0,0),.8),hs,hs*(1-t)+np.float64(hdst)*t,(340,380,1200,1200)); wr('%s%02d'%(tag,round(t*100)),o)
HS=[(610,934),(735,934),(860,905),(690,1085),(690,490),(490,740),(980,700)]
# ---- S5-1b, the shirt
P6=[(512,1156),(585,1212),(615,1228),(846,1163),(900,1175),(396,1165),(334,1206),(299,1297),(266,1407),(202,1537),(176,1588),(204,1622),(425,1721),(438,1672),(574,1246),(725,1397),(725,1351),(910,1188),(964,1188),(1067,1219),(1119,1271),(1158,1381),(1197,1523),(1229,1640),(996,1691),(1006,1756),(1235,1704),(1207,1747),(473,1575)]
P7=[(520,1240),(592,1228),(604,1228),(858,1200),(894,1192),(449,1260),(358,1310),(306,1382),(268,1485),(203,1595),(177,1646),(213,1676),(427,1757),(440,1710),(569,1284),(720,1445),(720,1400),(928,1245),(965,1226),(1069,1271),(1127,1323),(1166,1420),(1204,1549),(1226,1655),(991,1717),(1004,1771),(1236,1717),(1210,1756),(474,1626)]
PIN=[(515,1862),(620,1840),(750,1838),(880,1822),(700,1780),(560,1790),(860,1760)]
S6=[(512,1153),(396,1160),(322,1196),(283,1290),(256,1400),(192,1535),(172,1588),(200,1625),(425,1725),(442,1672),(480,1600),(520,1865),(620,1842),(750,1840),(880,1824),(1000,1770),(1008,1758),(1040,1722),(1130,1700),(1196,1708),(1207,1750),(1240,1706),(1233,1640),(1201,1523),(1162,1381),(1123,1268),(1067,1215),(964,1184),(905,1172),(880,1150),(848,1160),(868,1215),(845,1280),(790,1332),(725,1348),(680,1330),(640,1285),(618,1232),(600,1226),(560,1195)]
def shirt(n):
    A=rd(n); v=A.max(2); S=S6
    if n=='1b-7':
        q=RBFInterpolator(np.float64(PIN+P6)/300,np.float64(PIN+P7)-np.float64(PIN+P6),kernel='thin_plate_spline'); S=np.float64(S6)+q(np.float64(S6)/300)
    p=poly(S); e=cv2.dilate(p,ell(5))>0; c=cv2.erode(p,ell(10)); own=((v<92)&(A[...,2]<75))|((A[...,2]>200)&(A[...,0]<90))|((A[...,2]>A[...,0]+15)&(np.mgrid[0:H,0:W][1]<420))
    g=((c>0)|(e&own)).astype(np.uint8); g=cv2.morphologyEx(g,cv2.MORPH_CLOSE,ell(8))&e.astype(np.uint8); g=cv2.morphologyEx(g,cv2.MORPH_OPEN,ell(3))
    nk=np.zeros((H,W),bool); nk[1150:1430,585:940]=1; col=(((A[...,2]>170)&(A[...,0]<92)&(A[...,1]>110))|((A[...,0].astype(int)>A[...,2]+18)&(v<110))).astype(np.uint8); col=cv2.morphologyEx(col&nk.astype(np.uint8),cv2.MORPH_OPEN,ell(2)); k=col|(cv2.dilate(col,ell(6))&(v<120).astype(np.uint8)); k=cv2.morphologyEx(k,cv2.MORPH_CLOSE,ell(3)); n,l,st,_=cv2.connectedComponentsWithStats(k); k=np.isin(l,[i for i in range(1,n) if st[i,4]>1500]).astype(np.uint8)
    k=k|((c>0)&(v<125)).astype(np.uint8); n,l,st,_=cv2.connectedComponentsWithStats(1-k); k[np.isin(l,[i for i in range(1,n) if st[i,4]<400])]=1
    g=np.where(nk,k,g).astype(np.uint8); return A,g
def sink(ts):
    A6,m6=shirt('1b-6'); A7,m7=shirt('1b-7'); box=(120,1100,1320,1900)
    head=poly([(150,700),(1010,700),(930,1140),(905,1172),(880,1150),(846,1160),(868,1190),(700,1190),(640,1226),(600,1226),(512,1156),(420,1050),(150,1050)]); hz=cv2.GaussianBlur((head>0).astype(np.float32),(0,0),1.)
    for t in ts:
        S,m,O,src=(A6,m6,A7,P6) if t<=.5 else (A7,m7,A6,P7); plate=np.where((cv2.dilate(m,ell(3))>0)[...,None],O,S).astype(np.float32); dst=np.float64(P6)*(1-t)+np.float64(P7)*t
        o=lay(plate,S,cv2.GaussianBlur(f32(m),(0,0),.9),PIN+src,PIN+list(dst),box); wr('k%02d'%round(t*100),mix(o,f32(S),hz))
if __name__=='__main__':
    if sys.argv[1]=='snap': move('1a-1','1a-4',T4,HS,np.float64(HS)+(0,17),[.35,.7],'u')
    if sys.argv[1]=='back': move('1a-8h','1a-9',T9,HS,[(655,865),(775,862),(897,845),(720,1020),(730,432),(530,665),(1015,640)],[.2,.5,.8],'b')
    if sys.argv[1]=='sink': sink([float(x) for x in sys.argv[2:]])
