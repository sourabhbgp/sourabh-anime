"""S5-3: her LEFT hand up to the handle (3-04s > 04bs > 05s), her RIGHT hand up (3-05s > 06). Her side only; his side of the picture is taken from the still."""
import sys; sys.path.insert(0,'video/s5r1/work'); from ib import *
S={n:rd(n) for n in('3-04s','3-04bs','3-05s','3-06')}; f32=lambda x:x.astype(np.float32)
def fillin(base,z,srcs):                       # base with zone z painted from other stills: [(still, zone where it is free)]
    o=f32(base).copy(); m=cv2.GaussianBlur((z>0).astype(np.float32),(0,0),1.2); r=o.copy(); done=np.zeros((H,W),bool)
    for s,q in srcs: k=(q>0)&~done; r[k]=f32(s)[k]; done|=k
    t=((z>0)&~done).astype(np.uint8)
    if t.any(): q=cv2.inpaint(r.clip(0,255).astype(np.uint8),cv2.dilate(t,ell(2)),5,cv2.INPAINT_TELEA); r[t>0]=q[t>0]
    return mix(o,r,m)
def stroke(o,p,w=7,col=(8,8,10)):
    t=np.zeros((H,W),np.uint8); q=np.int32(np.float64(p)*16); cv2.polylines(t,[q],False,255,w,cv2.LINE_AA,4); return mix(f32(o),np.full((H,W,3),col,np.float32),t.astype(np.float32)/255)
box=lambda x0,y0,x1,y1:poly([(x0,y0),(x1,y0),(x1,y1),(x0,y1)])
# ---- left, from 04bs: forearm and open hand turn about the elbow
FA=[(1612,1775),(1660,1752),(1745,1790),(1782,1850),(1745,1890),(1640,1940),(1520,1993),(1440,1990),(1400,1988),(1290,2001),(1258,1994),(1212,1950),(1212,1915),(1245,1880),(1310,1868),(1305,1842),(1360,1842),(1430,1880),(1480,1862)]
def left_a(name,deg,sh=(0,0)):
    A=S['3-04bs']; m=inked(A,poly(FA),line=4,op=2,warm=True,mn=1800)*(cv2.dilate(poly(FA),ell(3))>0); z=cv2.dilate(poly(FA),ell(9))|poly([(1290,1985),(1700,1915),(1720,1970),(1500,2035),(1240,2060),(1240,1990)])       # forearm and its shadow
    P=fillin(A,z,[(S['3-04s'],box(1200,1600,1562,1998)),(S['3-05s'],box(1200,1870,1720,2100))])
    c=(1720,1840); sh=np.float64(sh); g=[(1220,1930),(1310,1850),(1400,1985),(1440,1880),(1470,1985),(1560,1830),(1600,1950),(1300,1940),(1380,1930)]; pin=[(1650,1600),(1760,1600),(1775,1850),(1640,1700),(1750,1760)]; w=np.clip((1720-np.float64(g)[:,:1])/300,0,1)
    d=np.array([rot([p],c,deg*float(k[0]**.3))[0]+sh*k[0] for p,k in zip(g,w)]); o=lay(P,A,m,pin+g,pin+list(d),(1100,1500,1882,2620)); wr(name,o)
# ---- left, from 05s: the fist not yet on the handle
FB=[(1040,1560),(1130,1562),(1215,1640),(1300,1635),(1480,1660),(1545,1700),(1590,1770),(1540,1842),(1400,1840),(1230,1770),(1200,1760),(1150,1742),(1050,1738),(1015,1700),(1010,1620)]
def left_b(name,sh,deg):
    A=S['3-05s']; m=inked(A,poly(FB),line=5,op=2,warm=True,mn=1800)*(cv2.dilate(poly(FB),ell(3))>0); z=cv2.dilate(poly(FB),ell(9))|poly([(1300,1790),(1560,1840),(1560,1880),(1350,1880),(1330,1900)])
    P=fillin(A,z,[(S['3-04s'],box(980,1500,1240,1900)),(S['3-04s'],box(1380,1500,1560,1900))]); E=[(1298,1625),(1290,1690),(1277,1800)]
    w=poly([(1190,1600),(1300,1600),(1298,1625),(1290,1690),(1277,1800),(1190,1800)])&z; P[w>0]=np.median(f32(A)[1800:1850,1215:1245].reshape(-1,3),0)*.3+f32(S['3-04s'])[w>0]*0+np.median(f32(A)[1600:1630,1225:1270].reshape(-1,3),0)*.7
    y=poly([(1298,1625),(1385,1640),(1385,1850),(1277,1800),(1290,1690)])&z; P[y>0]=np.median(f32(A)[1580:1630,1310:1340].reshape(-1,3),0); P=stroke(P,E,4); P=stroke(P,[(1367,1618),(1364,1740),(1352,1822)],4)
    c=(1560,1790); sh=np.float64(sh); g=[(1020,1650),(1040,1570),(1140,1570),(1170,1740),(1040,1730),(1215,1640),(1205,1755),(1350,1650),(1330,1810)]; pin=[(1560,1830),(1545,1700),(1480,1665),(1600,1700),(1480,1840)]; w=np.clip((1520-np.float64(g)[:,:1])/300,0,1)
    d=np.array([rot([p],c,deg*float(k[0]))[0]+sh*k[0] for p,k in zip(g,w)]); wr(name,lay(P,A,m,pin+g,pin+list(d),(950,1400,1700,2100)))
# ---- right, from 05s: the hanging hand comes up in front (the sleeve shortens)
RA=[(1262,1790),(1318,1800),(1300,1990),(1282,2240),(1303,2275),(1306,2470),(1315,2515),(1285,2510),(1240,2450),(1222,2380),(1240,2240),(1222,2225),(1250,1960)]
def right_a(name,up,dx=0):
    A,B=S['3-05s'],S['3-06']; m=inked(A,poly(RA),line=5,op=2,warm=True,mn=1800)*(cv2.dilate(poly(RA),ell(3))>0); z=cv2.dilate(poly(RA),ell(9)); z[:1905]=0; P=fillin(A,z,[(B,np.ones((H,W)))]); k=cv2.GaussianBlur((poly([(1300,1900),(1346,1900),(1322,1990),(1300,2000)])>0).astype(np.float32),(0,0),1); P=mix(P,np.full_like(P,np.median(f32(B)[1940:1970,1400:1440].reshape(-1,3),0)),k)
    g=[(1230,2225),(1282,2240),(1225,2380),(1305,2300),(1310,2510),(1240,2450),(1260,2350)]; pin=[(1262,1800),(1318,1800),(1252,1905),(1306,1905)]; mid=[(1240,2050),(1295,2050)]; g,mid=np.float64(g),np.float64(mid); y=1905
    o=lay(P,A,m,pin+list(mid)+list(g),pin+list(mid+(dx*.4,-up*(2050-y)/(2230-y)))+list(g+(dx,-up)),(1100,1700,1500,2620)); keep=np.zeros((H,W),np.float32); keep[1900:]=1; b=cv2.dilate(poly(FB),ell(1))>0; keep[b]=0; o=mix(f32(A),o,cv2.GaussianBlur(keep,(0,0),.8)); wr(name,o)
# ---- right, from 06: the fist a little short of its place, under the left forearm
RB=[(1005,1715),(1090,1715),(1190,1745),(1215,1765),(1300,1795),(1372,1822),(1350,1880),(1290,1905),(1190,1895),(1130,1885),(1050,1900),(1010,1860)]
def right_b(name,sh):
    A,B=S['3-06'],S['3-05s']; m=inked(A,poly(RB),line=5,op=2,warm=True,mn=1800)*(cv2.dilate(poly(RB),ell(3))>0); m[cv2.dilate(poly(FB),ell(1))>0]=0; z=cv2.dilate(poly(RB),ell(8)); P=fillin(A,z,[(B,box(980,1500,1235,1960)),(B,box(980,1500,1882,2000))])
    w=cv2.GaussianBlur((poly([(1190,1836),(1390,1836),(1352,1870),(1338,1912),(1190,1912)])>0).astype(np.float32),(0,0),1); P=mix(P,np.full_like(P,np.median(f32(A)[1925:1960,1205:1290].reshape(-1,3),0)),w); g=[(1010,1740),(1010,1860),(1180,1750),(1180,1880),(1210,1770),(1200,1890)]; pin=[(1372,1822),(1360,1870),(1340,1800)]
    o=lay(P,A,m,pin+g,pin+list(np.float64(g)+sh),(950,1650,1450,2100)); top=cv2.GaussianBlur((poly(FB)>0).astype(np.float32),(0,0),.8); wr(name,mix(o,f32(B),top))
if __name__=='__main__':
    left_a('a1',-38); left_a('a2',-17); left_a('a3',9,(-30,-25)); left_b('b1',(80,60),-6); right_a('r1',90); right_a('r2',230,6); right_b('r3',np.float64((88,6)))
