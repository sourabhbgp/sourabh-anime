"""S5-2: her arms on the way between stance (2-1) and lifted fists (2-2); body, plait, legs, shadow stay the stance's pixels."""
import sys; sys.path.insert(0,'video/s5r1/work'); from ib import *; from herarm import fillin,f32,box
A,B=rd('2-1'),rd('2-2')
PA=[(850,1725),(925,1790),(912,1850),(903,1885),(965,1975),(905,2085),(815,2165),(700,2205),(660,2160),(662,2110),(645,2050),(650,2005),(715,1990),(785,1865)]
PB=[(860,1712),(925,1790),(905,1835),(893,1850),(935,1925),(850,2020),(700,2050),(560,2056),(534,2000),(538,1950),(528,1890),(545,1860),(600,1860),(640,1880),(755,1822),(795,1795)]
pin=[(870,1735),(925,1785),(896,1862),(912,1840)]
QA=[(800,1850),(850,1960),(720,2000),(770,2045),(655,2050),(705,2100),(690,2005),(770,2105),(805,2150),(855,1985),(905,2080),(670,2140),(700,2195),(955,1975)]
QB=[(790,1825),(800,1900),(640,1885),(655,1938),(535,1900),(600,1945),(570,1868),(662,1980),(665,2040),(810,1945),(850,2010),(545,1990),(570,2045),(925,1925)]
zA,zB=(cv2.dilate(poly(p),ell(9)) for p in(PA,PB)); sh=box(0,1500,1000,2300)
def clean(S,z,O,zo):                          # the stance without arms: wall from the other still, the rest filled smoothly
    return fillin(S,z,[(O,sh*(zo==0))])
def go(name,t):
    S,P,q0,z,O,zo=(A,PA,QA,zA,B,zB) if t<=.5 else (B,PB,QB,zB,A,zA); b=clean(S,z,O,zo); d=np.abs(S.astype(int)-b).max(2); m=inked(S,(poly(P)>0)*(d>9)*1.,line=6,op=2,mn=1500); pt=np.float64(QA)*(1-t)+np.float64(QB)*t; c=np.float64((880,1830)); r0=lambda q:np.hypot(*(np.float64(q)-c).T); k=((r0(QA)*(1-t)+r0(QB)*t)/r0(pt))[:,None]; pt=c+(pt-c)*k
    o=lay(b,S,m,pin+q0,pin+list(pt),(450,1650,1050,2300)); wr(name,o)
if __name__=='__main__': go('s30',.30); go('s68',.68)
