"""B3, B7: lids, highlights and mouth lines on the locked heads, drawn in code (2x stills, 1882x3344). Nothing outside the eyes and the mouth line changes."""
import cv2, numpy as np
from scipy.interpolate import splprep,splev
Q=8; f32=np.float32
class Box:
    def __init__(s,im,x0,y0,x1,y1): s.im=im; s.b=(x0,y0,x1,y1); s.a=im[y0:y1,x0:x1].astype(f32).copy(); s.o=s.a.copy()
    def m(s,p,soft=.45): x0,y0,x1,y1=s.b; t=np.zeros(((y1-y0)*Q,(x1-x0)*Q),np.uint8); cv2.fillPoly(t,[np.int32(np.round((f32(p)-[x0,y0]+.5)*Q))],255); return cv2.GaussianBlur(cv2.resize(t,(x1-x0,y1-y0),interpolation=cv2.INTER_AREA).astype(f32)/255,(0,0),soft)
    def put(s,m,col): m=m[...,None]; s.a=s.a*(1-m)+f32(col)*m
    def dot(s,x,y,r,col,soft=.5): t=np.linspace(0,2*np.pi,40); s.put(s.m(np.c_[x+r*np.cos(t),y+r*np.sin(t)],soft),col)
    def col(s,x,y,r=3): x0,y0,*_=s.b; return np.median(s.o[y-y0-r:y-y0+r+1,x-x0-r:x-x0+r+1].reshape(-1,3),0)
    def done(s): x0,y0,x1,y1=s.b; s.im[y0:y1,x0:x1]=s.a.clip(0,255).round().astype(np.uint8)
def curve(p,n=80): return np.stack(splev(np.linspace(0,1,n),splprep(f32(p).T,s=0,k=min(3,len(p)-1))[0]),1)
def stroke(p,w):                                  # smooth line through p, widths w along it
    q=curve(p); d=np.gradient(q,axis=0); n=np.c_[-d[:,1],d[:,0]]/np.hypot(*d.T)[:,None]; w=np.interp(np.linspace(0,1,len(q)),np.linspace(0,1,len(w)),w)[:,None]/2; return np.vstack([q+n*w,(q-n*w)[::-1]])
INK=(8,8,10)
def eye(im,box,top,lash,w,skin,rim=None,old=None,new=None,shade=5.,ink=INK,extra=None):
    """top = upper edge of the skin to lay (rim or the old lash), lash = the new lid line; old, new = highlight"""
    B=Box(im,*box); L=curve(lash); c=np.median(im[skin[1]-3:skin[1]+4,skin[0]-3:skin[0]+4].reshape(-1,3),0).astype(f32)
    white=(B.o.min(2)>140)
    if old: B.dot(*old,B.col(*extra,1))
    if new: B.dot(*new,(238,244,246))
    if shade:
        band=B.m(np.vstack([L,(L+[0,shade+2])[::-1]]),.6)*cv2.GaussianBlur(white.astype(f32),(0,0),.6); B.a*=(1-.17*band)[...,None]
    B.put(B.m(np.vstack([top,L[::-1]])),c)
    if rim: B.put(B.m(stroke(rim,[.2,1.9,2,2,1.9,.2])),INK)
    B.put(B.m(stroke(lash,w)),ink); B.done()
RL=[(583.5,914),(584,901),(589,894.5),(600,890),(610,887),(620,884.2),(630,881.6),(640,879.4),(650,877.5),(660,876),(670,875.2),(675,875.4),(680,880),(681,888)]
RR=[(745.6,879),(746.5,868),(752,861.5),(760,855.6),(770,851.6),(780,848.6),(790,846),(800,843.9),(810,842.2),(814.8,843),(814.8,858)]
def papa_up(im,d=0.):                             # eyes to Mummy: d=0 the held look, d>0 further down for the blink
    k=lambda p:[(x,y+d*f) for (x,y),f in p]
    eye(im,(565,850,700,935),RL,k([((587.5,913),.4),((597,902.5),.9),((614,894),1),((635,888.2),1),((655,885.2),1),((669,886),.9),((679,891),.6)]),[2.5,5.5,6.5,6.5,6.5,5.5,2],(583,905),[(606,888.4),(620,884.6),(640,879.8),(660,876.4),(676,875.8)],(660,885.2,4.4),(660.5,893.5+d*.5,3.1) if d<5 else None,extra=(659,892))
    eye(im,(735,835,818,900),RR,k([((749,877.5),.4),((756,867.5),.9),((769,860),1),((784,855.3),1),((797,853.6),1),((806,854.8),.9),((813.2,859.5),.6)]),[2.5,5,6.3,6.3,6.3,5.3,2],(782,905),[(757,857.4),(770,852),(785,847.6),(800,844.3),(813,842.4)],(795.6,852.4,4.4),(796,861,3.) if d<5 else None,extra=(795,862))
def papa_down_half(im):                           # eyes on the bat, lids half way (last drawing of the blink)
    eye(im,(565,850,700,935),[(582,922),(584,914),(592,908),(625,900.5),(650,895),(668,892.5),(676,894),(680,903)],[(588,919),(605,920),(628,919),(650,914.5),(667,908),(676,904)],[2.5,5.5,6.5,6.5,5.5,2],(590,930),shade=3.)
    eye(im,(735,835,818,900),[(742.6,891),(742.6,883),(757,874.5),(778,868),(800,861),(811,857.5),(815.4,861),(815,870)],[(746,888),(760,889.5),(780,888),(797,882),(808,875),(813,870)],[2.5,5.5,6.5,6.5,5.5,2],(782,905),shade=3.)
def papa_mouth(im):                               # the level mouth in the ink and weight of the smile of 02
    B=Box(im,670,1034,772,1066); c=B.col(720,1056); B.put(B.m([(690,1041),(750,1040.5),(750,1053),(690,1053)],1.),c); B.put(B.m(stroke([(694,1046.6),(708,1047.2),(722,1047),(736,1046.2),(748,1044.8)],[2.4,4,4.3,4,2.2])),(27,42,90)); B.done()
def mummy_look(im):
    eye(im,(1355,765,1432,820),[(1369.5,783),(1375,776.5),(1387,775),(1400,777.8),(1412,785.3),(1425.5,801.5)],[(1369.5,788.5),(1377,787),(1388,786.6),(1402,790),(1413,796.5),(1422.5,805)],[3,5,5.5,5,4,1.5],(1405,822),None,(1386,791,4.2),(1387.5,797.5,2.6),4.,extra=(1386,798))
    eye(im,(1455,755,1550,815),[(1467,781),(1472.5,771),(1484,764.6),(1500,762.8),(1517,764.8),(1530,771.5),(1535,777)],[(1468.5,786),(1475,780),(1486,776),(1500,774.4),(1516,775.8),(1527,778.5),(1535,781)],[3,5,5.8,5.8,5.5,5,3],(1500,822),None,(1482,783,4.2),(1483,790,2.7),4.,extra=(1481,792))
    B=Box(im,1436,866,1512,896); c=B.col(1504,890,2); B.put(B.m([(1443,875),(1455,875),(1455,882.3),(1443,886)],.8),c); B.put(B.m([(1489,873),(1504,873),(1504,886),(1489,882)],.8),c)
    B.put(B.m(stroke([(1445.5,879.4),(1450,881.4),(1458,882.6)],[1.4,2.2,2.4])),(28,38,74)); B.put(B.m(stroke([(1484,881.6),(1492,880.4),(1500,877)],[2.4,2.4,1.3])),(28,38,74)); B.done()
if __name__=='__main__':
    import sys; O='video/s6bed/work/old/S6-1-'; r=[]
    def t(n,*f):
        a=cv2.imread(O+n+'.png'); b=a.copy(); [g(b) for g in f]; return a,b
    P=np.s_[830:1080,540:860]; M=np.s_[735:905,1340:1560]
    a,b=t('06',papa_up,mummy_look); _,c=t('12',papa_up,papa_mouth,mummy_look); _,d=t('08',papa_mouth); _,e=t('08',papa_down_half,papa_mouth); _,g=t('12',lambda i:papa_up(i,13),papa_mouth)
    z=lambda i,s,w=640:cv2.resize(i[s],(w,int(w*(s[0].stop-s[0].start)/(s[1].stop-s[1].start))),interpolation=cv2.INTER_CUBIC)
    cv2.imwrite(sys.argv[1],np.vstack([np.hstack([z(a,P),z(b,P),z(c,P)]),np.hstack([z(d,P),z(e,P),z(g,P)]),np.hstack([z(a,M),z(b,M),z(cv2.imread(O+'02.png'),M)])]))
