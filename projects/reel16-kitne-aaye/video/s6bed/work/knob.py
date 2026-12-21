"""A1: the knob slides 43 px (2.3 % of the width) down the handle against her LEFT fist; collar, neck line and cloth behind it are drawn closed. Same patch on every still."""
import cv2, numpy as np
X0,Y0,X1,Y1=1160,1890,1320,2080; Q=8; DX,DY=-40,16
f32=np.float32
def up(p,s=0.):                                  # polygon, anti-aliased, box coordinates in, soft by s px
    t=np.zeros(((Y1-Y0)*Q,(X1-X0)*Q),np.uint8); cv2.fillPoly(t,[np.int32(np.round((f32(p)-[X0,Y0]+.5)*Q))],255); m=cv2.resize(t,(X1-X0,Y1-Y0),interpolation=cv2.INTER_AREA).astype(f32)/255; return cv2.GaussianBlur(m,(0,0),s) if s else m
def bez(a,b,c,d,n=40): t=np.linspace(0,1,n)[:,None]; a,b,c,d=map(f32,(a,b,c,d)); return (1-t)**3*a+3*t*(1-t)**2*b+3*t*t*(1-t)*c+t**3*d
def line(p,w,s=.45):
    t=np.zeros(((Y1-Y0)*Q,(X1-X0)*Q),np.uint8); cv2.polylines(t,[np.int32(np.round((f32(p)-[X0,Y0]+.5)*Q))],False,255,int(round(w*Q)),cv2.LINE_AA); return cv2.GaussianBlur(cv2.resize(t,(X1-X0,Y1-Y0),interpolation=cv2.INTER_AREA).astype(f32)/255,(0,0),s)
mix=lambda a,b,m:a*(1-m[...,None])+b*m[...,None]
FIST=[(1100,1890),(1100,1955),(1172,1955),(1183,1962.5),(1190,1971),(1195,1983),(1198,1998),(1198.5,2015),(1197,2030),(1192,2050),(1100,2080)]   # everything left of this line is her hand and stays
from scipy.interpolate import splprep,splev
_k=f32([(1198,1949),(1206,1941),(1218,1936),(1230,1933),(1242,1935.5),(1252,1943),(1260,1954),(1264.5,1968),(1266.3,1984),(1264.8,1995),(1259.5,2002.5),(1250,2008.5),(1239,2013.5),(1228,2016.5),(1217,2015)])
KNOB=np.stack(splev(np.linspace(0,1,120),splprep(_k.T,s=6)[0]),1)
NECK=np.vstack([[(1229.5,1928)],bez((1230,1934),(1231,1962),(1240,1988),(1262,2002.3)),[(1269,2007.6),(1278,2012.3)]])
COLL=np.vstack([[(1206,1932)],bez((1206,1938),(1207,1970),(1219,1996),(1242,2016.5)),[(1250,2023.3),(1260,2030),(1272,2036)]])
_s=np.stack(splev(np.linspace(0,1,60),splprep(f32([(1226,2004),(1235,2012),(1238,2022),(1234,2032),(1226,2039),(1220.5,2048),(1218.5,2060)]).T,s=2)[0]),1)
SHAD=np.vstack([[(1190,2000)],_s,[(1190,2062)]])
LIT,SKIN,DARK,INK,CLINE=map(f32,((123,211,255),(137,186,254),(82,175,232),(6,10,16),(38,104,146)))
def fix(im):
    o=im.astype(f32).copy(); b=o[Y0:Y1,X0:X1]; src=b.copy(); fist=up(FIST,.5)
    kn=up(KNOB); k=up(KNOB,.45); col=mix(src,INK,np.maximum(line(np.vstack([KNOB,KNOB[:1]]),5.0),(k<.97)*1.)); whole=(up([(1176,1960),(1184,1957),(1195,1952),(1198,1944),(1206,1936),(1218,1931),(1230,1928),(1244,1930),(1256,1940),(1266,1952),(1270,1968),(1271,1984),(1270,2000),(1262,2008),(1250,2014),(1238,2019),(1228,2022),(1214,2020),(1197,2026),(1176,2030)])>0).astype(np.uint8)
    # clean cloth
    old=whole|(up([(1200,1996),(1276,2003),(1276,2022),(1266,2038),(1252,2050),(1228,2048),(1222,2057),(1210,2050),(1200,2036)])>0).astype(np.uint8)
    p=np.empty_like(b); p[:]=LIT; p=mix(p,DARK,up(SHAD,.5)*(1-0)); sk=up(np.vstack([NECK,[(1300,2007),(1300,1928)]]),.4); p=mix(p,SKIN,sk)
    for x,y in ((1247,2036),): t=up([(x+3.6*np.cos(a),y+3.6*np.sin(a)) for a in np.linspace(0,6.283,24)],.5); p=mix(p,f32((199,237,255)),t)
    t=up([(1215+3.8*np.cos(a),2040+3.8*np.sin(a)) for a in np.linspace(0,6.283,24)],.5); p=mix(p,f32((126,193,237)),t)
    p=mix(p,CLINE,line(COLL,1.9)*(1-sk)); p=mix(p,INK,line(NECK,2.7))
    zone=cv2.GaussianBlur(old.astype(f32),(0,0),.8); below=up([(1255,2004),(1320,2010),(1320,2080),(1160,2080),(1160,1890),(1320,1890),(1320,2003)]); 
    r=mix(b,p,zone)
    # the knob again, 40 px down the handle, behind the fist
    M=f32([[1,0,DX],[0,1,DY]]); s=(X1-X0,Y1-Y0); a2=cv2.warpAffine(k,M,s); c2=cv2.warpAffine(col*k[...,None],M,s); r=r*(1-a2[...,None])+c2
    r=mix(r,src,fist); o[Y0:Y1,X0:X1]=r; return o.clip(0,255).round().astype(np.uint8)
if __name__=='__main__':
    import sys; a=cv2.imread('video/s6bed/work/old/S6-1-02.png'); b=fix(a); g=lambda i:cv2.resize(i[1890:2070,1090:1340],None,fx=4,fy=4,interpolation=cv2.INTER_CUBIC); cv2.imwrite(sys.argv[1],np.vstack([g(a),g(b)]))
