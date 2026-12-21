"""S5-3: his right arm. (a) the bat leans 3.47 degrees with his hand (3-03 > 3-04s), (b) the hand leaves the handle and sinks (3-08 > 09 > 09b > 10)."""
import sys; sys.path.insert(0,'video/s5r1/work'); from ib import *
ARM={'3-03':[(20,1780),(330,1770),(425,1960),(470,2125),(640,2130),(830,2080),(925,1950),(1060,1935),(1108,1990),(1110,2130),(1090,2190),(960,2212),(880,2222),(650,2301),(390,2350),(300,2300),(215,2170),(90,2165)],
 '3-04s':[(20,1780),(330,1770),(455,1910),(535,2085),(700,2090),(950,2060),(1035,1950),(1160,1950),(1205,2010),(1205,2140),(1185,2195),(1060,2210),(970,2222),(700,2285),(470,2300),(320,2200),(240,2160),(120,2150)],
 '3-08':[(20,1780),(330,1770),(455,1910),(530,2085),(700,2100),(900,2085),(1010,1960),(1160,1950),(1205,2010),(1205,2140),(1185,2195),(1060,2210),(970,2232),(700,2275),(470,2300),(320,2200),(240,2160),(120,2150)],
 '3-09':[(20,1780),(330,1770),(375,1960),(385,2100),(600,2110),(715,2090),(790,1970),(870,1925),(1005,1950),(1025,2060),(990,2160),(860,2175),(760,2206),(600,2244),(300,2310),(240,2270),(170,2150),(70,2150)],
 '3-09b':[(20,1780),(330,1770),(365,1980),(345,2160),(600,2390),(750,2550),(815,2640),(815,2705),(795,2770),(745,2810),(630,2790),(615,2700),(530,2530),(200,2310),(140,2150),(60,2130)],
 '3-10':[(20,1780),(330,1770),(405,1975),(400,2190),(480,2320),(560,2540),(700,2750),(745,2890),(700,2970),(620,2990),(555,2960),(540,2850),(500,2700),(320,2460),(230,2280),(170,2150),(90,2140)]}
def fat(p,r=12): return cv2.dilate(poly(p),ell(r))
S={n:rd(n) for n in ARM}; BATZ=poly([(850,1420),(1260,1420),(1260,3344),(850,3344)])>0
def wide(n,g=17): return cv2.dilate(poly(ARM[n]),cv2.getStructuringElement(2,(g,g)))>0
def body():                                  # him without the right arm, from the stills that do not cover the place
    o=S['3-10'].copy(); todo=wide('3-10')
    for n in ('3-09','3-09b','3-04s'):
        m=todo&~wide(n)&~(BATZ if n!='3-09' else np.zeros_like(BATZ)); o[m]=S[n][m]; todo&=~m
    q=cv2.inpaint(cv2.resize(o,None,fx=.25,fy=.25,interpolation=cv2.INTER_AREA),cv2.dilate(cv2.resize(todo.astype(np.uint8),None,fx=.25,fy=.25,interpolation=cv2.INTER_NEAREST),np.ones((5,5),np.uint8)),3,cv2.INPAINT_TELEA); q=cv2.resize(q,(W,H),interpolation=cv2.INTER_CUBIC)
    o=np.where(todo[...,None],q,o); return o,todo
B,_=body(); wr('p-body',B)
# hand-set points: 4 pins on the shoulder, cuff (4), upper arm, elbow out and in, forearm, wrist, hand
PIN=[(30,1650),(180,1560),(345,1700),(30,1780),(300,1620)]
A={'3-03':[(138,2085),(160,2150),(390,1975),(410,2045),(215,2110),(390,2330),(450,2145),(650,2140),(650,2295),(840,2095),(880,2210)],
 '3-04s':[(170,2080),(200,2138),(420,1925),(440,1990),(255,2085),(470,2280),(520,2100),(700,2105),(700,2265),(950,2075),(970,2200)],
 '3-09':[(112,2075),(135,2138),(345,1970),(360,2040),(180,2095),(285,2285),(370,2120),(540,2125),(540,2255),(715,2100),(735,2200)],
 '3-09b':[(98,2055),(112,2122),(345,1992),(350,2060),(150,2110),(200,2285),(335,2190),(520,2360),(360,2430),(690,2520),(545,2505)],
 '3-10':[(140,2075),(160,2135),(380,1978),(387,2045),(200,2110),(275,2310),(395,2210),(500,2430),(390,2540),(650,2700),(505,2690)]}
A={k:np.float64(v) for k,v in A.items()}
def tidy(m,r=6):                              # thorns along the outline off, the outline itself stays
    d=(m>.5).astype(np.uint8); k=lambda q:cv2.getStructuringElement(2,(2*q+1,)*2); o=cv2.morphologyEx(d,cv2.MORPH_OPEN,k(r)); return cv2.GaussianBlur((d&cv2.dilate(o,k(2))).astype(np.float32),(0,0),.9)
def sleeve(n): a=A[n]; return poly([(45,1800),(325,1800),a[2]+(8,0),a[3]+(2,0),a[1]+(0,-10),a[0]+(-2,0)])>0
FIST=np.float64([(850,2095),(935,1965),(1050,1955),(1082,1985),(1086,2010),(1090,2060),(1086,2110),(1080,2160),(1040,2175),(960,2192),(885,2205),(800,2228),(800,2112)])
def solid(n):
    a=A[n]; m=cv2.erode(poly([a[3],a[6],a[7],a[9],a[10],a[8],a[5],a[4]]),ell(5 if n in('3-03','3-04s') else 9)); return m|cv2.erode(poly(FIST if n=='3-03' else rot(FIST,TOE,LEAN)+(13,0)),ell(3)) if n in('3-03','3-04s') else m
TOE=np.float64((1004,3480)); LEAN=3.466
def matte(n,P): return np.maximum(inked(S[n],cut(S[n],P,None,z=fat(ARM[n],2),th=14,close=7,mn=60000)*(~sleeve(n)),solid(n),zone=fat(ARM[n])),cv2.GaussianBlur(sleeve(n).astype(np.float32),(0,0),.9))
MAT={n:matte(n,B) for n in ('3-09','3-09b','3-10')}
def clean(n):                                 # the still without his arm
    m=cv2.GaussianBlur(cv2.dilate((MAT[n]>.05).astype(np.uint8),np.ones((15,15),np.uint8)).astype(np.float32),(0,0),1.5); return mix(S[n].astype(np.float32),B.astype(np.float32),m)
BOX=(0,1500,1300,3150)
HAND={'3-09':[(860,1945),(985,1985),(1000,2050),(985,2095),(950,2145),(830,2010),(850,2130)],'3-09b':[(805,2690),(785,2755),(745,2790),(700,2795),(650,2775),(640,2640),(740,2590)],'3-10':[(725,2885),(705,2940),(650,2970),(620,2965),(575,2945),(550,2830),(680,2770)]}
ANG={'3-09':(-7.4,-15),'3-09b':(38.,32),'3-10':(61.,16)}
mid=lambda a,i,j:(a[i]+a[j])/2
def pose(n,ang,h,to=None,s=0.):               # arm of still n: elbow and cuff on the way (s) to still `to`, forearm at ang degrees, hand h more
    a=A[n]; b=A[to] if to else a; q=a*(1-s)+b*s; e0,e1=mid(a,5,6),mid(q,5,6); w0,w1=mid(a,9,10),mid(q,9,10); k=np.hypot(*(w1-e1))/np.hypot(*(w0-e0)) if to else 1.
    d=ang-ANG[n][0]; f=lambda p,t:rot(p,e0,t)-e0+e1; out=q.copy()
    for i,t in ((5,.5*d),(6,.5*d),(7,d),(8,d),(9,d),(10,d)): out[i]=f(a[i][None],t)[0] if i<7 else (rot(e0+(a[i]-e0)*1.0,e0,d)-e0+e1 if False else f(a[i][None],t)[0])
    ax=np.float64([np.cos(np.deg2rad(ang)),np.sin(np.deg2rad(ang))]); L=np.hypot(*(w0-e0))
    for i,z in ((7,.5),(8,.5),(9,1),(10,1)): out[i]+=ax*L*(k-1)*z
    wc=mid(out,9,10); hd=rot(rot(np.float64(HAND[n]),w0,d)-w0+wc,wc,h-ANG[n][1]); return out,hd
def leave():
    J=[('h1','3-09',(-8.5,-14),'3-04s',.45),('h2','3-09',(-3,-9),'3-09b',.1),('h3','3-09',(6,5),'3-09b',.25),('h4','3-09',(17,18),'3-09b',.5),('h5','3-09b',(28,27),'3-09',.25),('h6','3-09b',(48,27),'3-10',.4),('h7','3-10',(56,19),'3-09b',.2)]
    for name,n,(a,h),to,s in J:
        d,hd=pose(n,a,h,to,s); o=lay(clean(n),S[n],MAT[n],PIN+list(A[n])+list(HAND[n]),PIN+list(d)+list(hd),BOX); wr(name,o)
# ---------- the lean: bat, hand and arm are one layer; the bat turns rigidly about its toe
def wall():
    s=S['3-03'].astype(np.float32); f=lambda x0,x1:cv2.GaussianBlur(s[:,x0:x1].mean(1,keepdims=True),(1,85),14); l,r=cv2.GaussianBlur(S['3-10'].astype(np.float32)[:,846:868].mean(1,keepdims=True),(1,85),14),f(1202,1220); t=np.clip((np.arange(W)-857)/(1211-857),0,1)[None,:,None]
    w=l*(1-t)+r*t; m=np.zeros((H,W),np.float32); m[1400:,862:1216]=1; m=cv2.GaussianBlur(m,(0,0),3); base=B.astype(np.float32); base[1400:,1190:]=s[1400:,1190:]; return mix(base,w,m)
BAT0=[(930,1435),(1080,1435),(1085,1560),(1070,1900),(1075,2270),(1140,2370),(1140,3344),(868,3344),(872,2360),(935,2270),(935,1560)]
def lean(ts):
    P=wall(); wr('p-wall',P); LAY={}
    for n,a0 in (('3-03',0.),('3-04s',LEAN)):
        z=np.maximum(poly(ARM[n]),poly(rot(BAT0,TOE,a0)))>0; d=cut(S[n],P,None,z=fat(ARM[n],2),th=14,close=7,mn=60000); b=cut(S[n],P,rot(BAT0,TOE,a0),th=14,close=5,mn=90000,keep=3); a=inked(S[n],d*(~sleeve(n)),solid(n),line=11,zone=fat(ARM[n])); LAY[n]=np.maximum(np.maximum(a,tidy(b,4)),cv2.GaussianBlur((sleeve(n)|((d>.5)&(poly(rot(BAT0,TOE,a0))>0))).astype(np.float32),(0,0),.9))
    for t in ts:
        n,a0=('3-03',0.) if t<=.5 else ('3-04s',LEAN); s=S[n]; m=cv2.GaussianBlur(cv2.dilate((LAY[n]>.05).astype(np.uint8),np.ones((13,13),np.uint8)).astype(np.float32),(0,0),1.5); o=mix(s.astype(np.float32),P,m)
        g=[(x,y) for y in range(1440,3560,90) for x in (900,1004,1110)]+[(940,1960),(960,2180)]; k=[(1085,1985),(1095,2060),(1085,2160)]; j=0 if a0==0 else 1; src=np.vstack([rot(g,TOE,a0),rot(k,TOE,a0)+(13*j,0)]); dst=np.vstack([rot(g,TOE,LEAN*t),rot(k,TOE,LEAN*t)+(13*t,0)]); pa=A['3-03']*(1-t)+A['3-04s']*t
        o=lay(o,s,LAY[n],PIN+list(A[n])+list(src),PIN+list(pa)+list(dst),(0,1380,1330,H)); wr('l%02d'%round(t*100),o)
if __name__=='__main__':
    if sys.argv[1]=='leave': leave()
    if sys.argv[1]=='lean': lean([float(x) for x in sys.argv[2:]])
