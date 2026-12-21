"""B8: the little one's breath, three times still 13. Her sleeve, side and the quilt over her are ONE cloth layer, cut along its drawn outline and lifted over
the sheet (18 px of 3344 at the shoulder, 0 at collar, cuffs, fists, bat, neck, head, ball). Everything else keeps the still's own pixels."""
import cv2, numpy as np
from scipy.interpolate import RBFInterpolator, PchipInterpolator
H,W=3344,1882; X0,Y0,X1,Y1=540,1690,1330,2430; f32=np.float32
G=[(560,1935),(600,1898),(630,1868),(660,1845),(690,1826),(725,1811),(760,1806),(800,1810),(840,1822),(870,1826),(905,1819),(950,1800),(1000,1779),(1040,1762),(1075,1751),(1105,1746),(1135,1748),(1165,1758),(1190,1776),(1210,1799),(1235,1835),(1262,1874)]
#       place on the cloth, rise at the top of the breath (px of 3344)
PT=[(1105,1746,18),(1040,1762,18),(1000,1779,17.5),(950,1800,16.5),(905,1819,15.5),(860,1826,14),(810,1812,13),(760,1806,11.5),(720,1812,9),(690,1826,6),(655,1848,2),(620,1880,0),(560,1935,0),
 (1165,1758,14.5),(1200,1788,9),(1235,1835,3),(1262,1874,0),(1270,1890,0),(1225,1900,0),(1210,1950,0),(1200,2000,0),(1150,1945,0),(1100,1965,0),(1060,1990,0),(1020,1992,0),(985,2005,0),(940,2020,0),(915,2065,0),(930,2090,0),
 (788,1925,8),(800,1980,5),(850,2010,2.5),(890,2045,.5),(935,1935,7),(900,1880,11),(1000,1870,11.5),(1100,1840,12),(1160,1865,7),(1050,1930,5),(1130,1905,5),(980,1935,5),(760,1890,8),(725,1970,4.5),(700,2030,2),(655,2130,0),(750,2120,0),(840,2100,0),(700,2230,0),(600,2260,0),(560,2100,0),(600,2000,0),(620,2300,0),
 (840,2160,1),(900,2142,5),(980,2136,7.5),(1060,2143,7),(1130,2165,4.5),(1200,2200,1.5),(1265,2258,0),(1000,2230,4),(1000,2330,0),(850,2300,0),(1150,2300,0),(1250,2180,0),(1235,2100,0),(1160,2085,0),(1100,2085,0),(1125,2112,.5),(1040,2122,1),(560,2420,0),(900,2420,0),(1320,2420,0),(1320,1890,0),(1320,2150,0)]
_y=PchipInterpolator(*np.float64(G).T)
def outline(A):                                    # the ink line itself, found next to the hand-set points
    lum=A.max(2).astype(f32); xs=np.arange(560,1263); ys=[]
    for x in xs: g=_y(x); a=int(g-13); col=cv2.GaussianBlur(lum[a:a+27,x:x+1],(1,5),0).ravel()+.12*(np.arange(27)-13)**2; ys.append(a+int(col.argmin()))
    ys=f32(ys); ys=cv2.GaussianBlur(cv2.medianBlur(ys[:,None],5),(1,9),0,borderType=cv2.BORDER_REPLICATE).ravel(); return xs,ys
def prep(A):
    xs,ys=outline(A); m=np.zeros((H,W),f32); yy=np.arange(H)[:,None]
    m[:,560:1263]=np.clip(yy-(ys-3.2)[None]+.5,0,1); m[Y1:]=0
    P=np.float64(PT); q=RBFInterpolator(P[:,:2]/300,P[:,2],kernel='thin_plate_spline',smoothing=1e-3); g=6; X,Y=np.meshgrid(np.arange(X0,X1+g,g),np.arange(Y0,Y1+g,g)); D=q(np.c_[X.ravel(),Y.ravel()]/300).reshape(X.shape).astype(f32).clip(0,18.5)
    D=cv2.resize(D,None,fx=g,fy=g,interpolation=cv2.INTER_CUBIC)[:Y1-Y0,:X1-X0]; D=cv2.GaussianBlur(D,(0,0),6)
    e=np.zeros_like(D); n=60; e[:]=1; r=np.linspace(0,1,n); e[-n:]*=r[::-1][:,None]; e[:,:n]*=r[None]; e[:,-n:]*=r[::-1][None]
    # what lies in front and never moves: hair, neck, both fists, cuffs, the bat
    fr=np.zeros((H,W),np.uint8)
    for p in FRONT: cv2.fillPoly(fr,[np.int32(p)],255)
    hair=np.zeros((H,W),np.uint8); cv2.fillPoly(hair,[np.int32([(1225,1690),(1330,1690),(1330,1900),(1262,1880),(1236,1846),(1222,1800)])],255); hair&=((A.max(2)<120)*255).astype(np.uint8)
    return m,D*e,np.maximum(cv2.GaussianBlur(fr.astype(f32)/255,(0,0),1.),cv2.GaussianBlur(cv2.dilate(hair,np.ones((3,3),np.uint8)).astype(f32)/255,(0,0),.7))
FRONT=[[(640,2262),(662,2126),(758,2091),(812,2100),(900,2070),(925,2062),(938,2028),(985,2010),(1018,1995),(1055,2002),(1068,2016),(1090,2004),(1098,1975),(1120,1957),(1160,1949),(1190,1962),(1232,1945),(1232,2030),(1196,2045),(1212,2075),(1140,2114),(1116,2096),(1096,2070),(1080,2068),(1074,2108),(1052,2126),(1022,2131),(985,2128),(956,2112),(830,2164)]]
def lift(A,k,pre):
    """A at breath k (0..1)"""
    if k<=0: return A
    m,D,fr=pre; s=np.s_[Y0:Y1,X0:X1]; yy,xx=np.mgrid[0:Y1-Y0,0:X1-X0].astype(f32); u=yy+k*D
    for _ in range(3): u=yy+k*cv2.remap(D,xx,u,cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE)
    S=A[s].astype(f32); a=m[s]; q=cv2.remap(S*a[...,None],xx,u,cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE); b=cv2.remap(a,xx,u,cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE).clip(0,1)
    r=S*(1-b[...,None])+q; f=fr[s][...,None]; r=r*(1-f)+S*f; o=A.copy(); mv=(cv2.dilate((k*D>.02).astype(np.uint8),np.ones((41,41),np.uint8))>0)[...,None]; o[s]=np.where(mv,r.clip(0,255).round(),S).astype(np.uint8); return o
if __name__=='__main__':
    import sys; sys.path.insert(0,'video/s6bed/work'); import knob; A=knob.fix(cv2.imread('video/s6bed/work/old/S6-1-02.png')); p=prep(A); B=lift(A,1,p); r=np.s_[1700:2300,560:1360]; V=A.copy(); V[p[2]>.5]=(V[p[2]>.5]*.5+np.array([0,0,127])).astype(np.uint8); xs,ys=outline(A)
    for x,y in zip(xs,ys): V[int(y),x]=(0,255,0)
    d=np.abs(A.astype(int)-B).max(2).clip(0,127).astype(np.uint8)*2; cv2.imwrite(sys.argv[1],np.vstack([np.hstack([A[r],B[r]]),np.hstack([V[r],cv2.cvtColor(d,8)[r]])]))
