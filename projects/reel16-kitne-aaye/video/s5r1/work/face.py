"""Half lids and half / wide mouths from the approved stills. Lids: above the moving lash the shut still's own skin, below it the open still; the lash one tapered stroke.
Mouths: the still's own open mouth, only taller or flatter (upper lip stays). Writes work/mid/."""
import sys; sys.path.insert(0,'video/s5r1/work'); from ib import *
f32=lambda x:x.astype(np.float32); Q=8
def area(p,s=.6):
    m=np.zeros((H,W),np.float32); p=np.float32(p); x0,y0=np.floor(p.min(0)).astype(int)-6; x1,y1=np.ceil(p.max(0)).astype(int)+6; t=np.zeros(((y1-y0)*Q,(x1-x0)*Q),np.uint8); cv2.fillPoly(t,[np.int32(np.round((p-[x0,y0])*Q))],255)
    m[y0:y1,x0:x1]=cv2.GaussianBlur(cv2.resize(t,(x1-x0,y1-y0),interpolation=cv2.INTER_AREA),(0,0),s).astype(np.float32)/255; return m
def curve(p,n=60): t=np.linspace(0,1,n)[:,None]; a,b,c=map(np.float32,p); k=2*b-(a+c)/2; return (1-t)**2*a+2*t*(1-t)*k+t*t*c        # goes through the middle point
def lash(q,w0,wm,w1):
    u=np.linspace(0,1,len(q)); d=np.gradient(q,axis=0); n=np.c_[-d[:,1],d[:,0]]/np.hypot(*d.T)[:,None]; w=np.where(u<.5,w0+(wm-w0)*np.sin(u*np.pi),w1+(wm-w1)*np.sin(u*np.pi)); return np.vstack([q+n*w[:,None]/2,(q-n*w[:,None]/2)[::-1]])
INK=np.float32([5,5,7])
def lids(op,sh,eyes,k,out):                 # k 0 open .. 1 shut
    A,B=f32(rd(op)),f32(rd(sh)); o=A.copy()
    for a,b,top,w in eyes:
        c=curve(np.float64(a)*(1-k)+np.float64(b)*k); x0,x1=min(a[0][0],b[0][0])-9,max(a[2][0],b[2][0])+9; lo=max(a[2][1],b[2][1])+8; reg=area(np.vstack([[x0,top],[x1,top],[x1,lo],[c[-1,0]+3,lo],[c[-1,0]+3,c[-1,1]],c[::-1],[c[0,0]-3,c[0,1]],[c[0,0]-3,lo],[x0,lo]]),.7); o=mix(o,B,reg); o=mix(o,np.full_like(o,INK),area(lash(c,*w),.5))
    wr(out,o)
def fill(n,polys,lashes,out):               # shut eyes without a shut still (her): eye filled with her own skin
    A=f32(rd(n)); o=A.copy()
    for p,skin,l,w in zip(*[iter(sum(zip(polys,SK,lashes,LW),()))]*4):
        x,y=skin; o=mix(o,np.full_like(o,np.median(A[y-4:y+5,x-4:x+5].reshape(-1,3),0)),cv2.GaussianBlur(cv2.dilate(area(p,.3),ell(4)),(0,0),1.2)); o=mix(o,np.full_like(o,INK),area(lash(curve(l),*w),.5))
    wr(out,o)
def mouth(n,x0,x1,ytop,ybot,yend,k,out):    # rows ytop..ybot become k times as tall, the skin below takes it up until yend; columns outside x0..x1 stay
    A=f32(rd(n)); yy,xx=np.mgrid[0:H,0:W].astype(np.float32); nb=ytop+(ybot-ytop)*k; v=np.interp(np.arange(H),[0,ytop,nb,yend,H],[0,ytop,ybot,yend,H]).astype(np.float32)
    w=np.interp(np.arange(W),[x0-5,x0,x1,x1+5],[0,1,1,0]).astype(np.float32); a,b=slice(ytop-8,yend+8),slice(x0-10,x1+10); m=(yy+(v[:,None]-yy)*w[None])[a,b]; o=A.copy(); o[a,b]=cv2.remap(A,xx[a,b],m,cv2.INTER_CUBIC); wr(out,o)
if __name__=='__main__':
    E3=[([(444,1197),(510,1201),(572,1207)],[(446,1211),(510,1231),(562,1217)],1174,(4,14,7)),([(654,1212),(695,1207),(733,1206)],[(648,1221),(690,1233),(727,1216)],1181,(6,13,6))]
    E1=[([(420,965),(480,969),(530,986)],[(430,989),(485,1005),(528,998)],955,(4,12,7)),([(612,975),(670,969),(752,964)],[(614,998),(672,1004),(728,988)],955,(7,13,4))]
    lids('3-10','3-11',E3,.5,'he-half'); [lids('1b-7','1b-9',E1,k,'li%02d'%(k*100)) for k in(.3,.6,.85)]
    SK=[(1360,1010),(1390,1010)]; LW=[(3,9,4),(5,11,5)]
    P7=[[(1303,1034),(1298,1006),(1297,980),(1303,968),(1314,967),(1328,974),(1340,988),(1347,1008),(1347,1038),(1342,1050),(1310,1050),(1306,1046)],[(1413,993),(1418,976),(1432,968),(1448,964),(1470,964),(1492,973),(1510,990),(1528,1010),(1520,1030),(1514,1040),(1498,1047),(1450,1050),(1424,1054),(1418,1046)]]
    fill('3-07',P7,[[(1305,1034),(1324,1045),(1344,1036)],[(1421,1038),(1468,1053),(1514,1024)]],'her-shut7')
    A,B=f32(rd('her-shut7')),f32(rd('3-06')); m=cv2.GaussianBlur((poly([(1290,1056),(1420,1056),(1440,1180),(1330,1180),(1300,1120)])>0).astype(np.float32),(0,0),2); wr('her-shut6',mix(A,B,m))
    mouth('3-02',1350,1394,1138,1155,1176,.55,'m2-half'); mouth('3-02',1350,1394,1138,1155,1176,1.7,'m2-wide'); mouth('3-03m',1350,1394,1138,1155,1176,.55,'m3-half'); mouth('3-03m',1350,1394,1138,1155,1176,1.7,'m3-wide')
    mouth('3-04',564,612,1353,1370,1405,.55,'m4-half'); mouth('3-04',564,612,1353,1370,1405,1.75,'m4-wide'); mouth('1a-2',1396,1456,1215,1248,1256,.5,'m1-half')
