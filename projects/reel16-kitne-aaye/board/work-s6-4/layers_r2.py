"""layers_r2.py: the layers of S6-4 for the close-up. Plate = 2 px per source px: 2508 wide, 2840 high (the kurta runs on 332 px under the source's foot). Run here after faces.py and keys.py.
-> layers-r2/: K0..K3.png (locked head on plain grey), head.png + features-0..3.png, neck.png, cloth-front.png, cloth-under.png, head-no-features.png, bg.png"""
import numpy as np, cv2
W,H0,H=2508,2508,2840; cv2.setNumThreads(4); O='layers-r2/'
def matte(im,tol=11):
    """grey ground -> alpha; edge pixels un-mixed from the ink beside them"""
    f=im.astype(np.float32); b=np.median(im[60:300,1900:2450].reshape(-1,3),0).astype(np.float32); d=np.abs(cv2.GaussianBlur(f,(0,0),.7)-b).max(2); g=(d<tol).astype(np.uint8); n,l,s,_=cv2.connectedComponentsWithStats(g,connectivity=4); keep=(s[:,4]>400).astype(np.uint8); cx,cy=s[:,0]+s[:,2]/2,s[:,1]+s[:,3]/2
    keep|=((s[:,4]>30)&(((cx<790)&(cy<1330))|((cx>1575)&(cx<1660)&(cy>840)&(cy<1040)))).astype(np.uint8); keep[(cy>1340)&(s[:,4]<60000)]=0; keep[0]=0; g=keep[l]          # loops of the hair, the clear end of the far lens; never the buttons
    near=cv2.dilate(g,np.ones((7,7),np.uint8))-g; ink=cv2.erode(im,np.ones((7,7),np.uint8)).astype(np.float32); a=np.clip((b-f).sum(2)/np.maximum(b-ink,1).sum(2),0,1)
    return np.where((near>0)[...,None],ink,f),np.where(g>0,0,np.where(near>0,a,1)).astype(np.float32)
def poly(P,fe=0):
    m=np.zeros((H0,W),np.float32); cv2.fillPoly(m,[np.int32(np.float64(P)*16)],1,cv2.LINE_8,4); return cv2.GaussianBlur(m,(0,0),fe) if fe else m
def save(n,c,a): cv2.imwrite(O+n+'.png',np.dstack([c,a*255]).clip(0,255).round().astype(np.uint8))
def calm(k):
    """the third face's white eye lights become the small dim ones of the dead eyes (K2: 11 x 11 and 8 x 9 px, brown). Nothing else"""
    o=k.astype(np.float32)
    for (cx,cy,rx,ry),(px,py,pr,ps),(sx,sy,sw,sh) in (((1207.5,922.5,9.5,11),(1221,932,11,14),(1202.5,926,5,5.5)),((1483,905,8.5,10),(1491,914,10,13.5),(1479,907,4,4.5))):
        yy,xx=np.mgrid[0:H0,0:W][0][860:980,1170:1540],np.mgrid[0:H0,0:W][1][860:980,1170:1540]; r=o[860:980,1170:1540]
        e=lambda x,y,a,b,s=.6:np.clip((1-np.sqrt(((xx-x)/a)**2+((yy-y)/b)**2))*min(a,b)/s+.5,0,1)[...,None]
        fill=np.full(r.shape,(14,18,30),np.float32); p=e(px,py,pr,ps); fill=fill*(1-p); t=e(sx,sy,sw,sh); fill=fill*(1-t)+np.float32([22,37,58])*t; m=e(cx,cy,rx,ry); r[:]=r*(1-m)+fill*m
    return o.clip(0,255).round().astype(np.uint8)
FACE=[(452,318),(476,300),(530,296),(556,262),(556,232),(600,214),(680,212),(735,235),(764,300),(778,372),(800,400),(845,415),(845,520),(800,540),(792,735),(715,779),(672,781),(652,815),(626,895),(590,895),(560,842),(470,800),(392,745),(400,690),(436,610),(446,520),(420,470),(440,425),(455,380)]
if __name__=='__main__':
    K=[cv2.imread(f'c/K{i}.png') for i in range(4)]; K[3]=calm(K[3]); [cv2.imwrite(f'{O}K{i}.png',k) for i,k in enumerate(K)]
    im=K[0]; col,al=matte(im); y=np.arange(H0)[:,None]; x=np.arange(W)[None]; I=im.astype(int); r,b=I[...,2],I[...,0]
    # neck: the skin under the jaw, closed in by ink
    sk=((r-b>45)&(I.max(2)>120)).astype(np.uint8); JAW=[(760,1270),(905,1270),(915,1283),(930,1310),(960,1341),(1020,1387),(1120,1437),(1220,1472),(1290,1486),(1345,1486),(1345,1700),(760,1700)]; below=poly([(700,1200)]+JAW[1:-1]+[(700,1810),(1345,1810)][::-1])>0
    n,l,s,_=cv2.connectedComponentsWithStats((sk&below).astype(np.uint8),connectivity=4); N=(l==l[1500,1000])|((l>0)&(np.isin(l,np.where(s[:,4]>150)[0]))&(x>1260)&(x<1295)&(y>1615)&(y<1670)); N=N.astype(np.uint8); print('neck px',N.sum())
    NLINE=poly([(812,1262),(826,1262),(812,1330),(803,1390),(786,1430),(777,1446),(768,1438),(780,1400),(791,1362),(793,1350),(795,1335),(796,1327),(800,1290)])+poly([(1318,1482),(1332,1482),(1319,1503),(1310,1521),(1303,1541),(1297,1570),(1283,1615),(1294,1648),(1286,1655),(1270,1664),(1262,1672),(1262,1650),(1272,1610),(1284,1580),(1296,1540),(1302,1518)]); NLINE=(NLINE>0)&((I.max(2)<110)|(N>0))
    lut=lambda sel:(lambda d,lab:(lambda t:t[lab])(np.vstack([np.zeros((1,3),np.float32),im[sel>0][np.argsort(lab[sel>0])]]).astype(np.float32)))(*cv2.distanceTransformWithLabels(1-(sel>0).astype(np.uint8),cv2.DIST_L2,5,labelType=cv2.DIST_LABEL_PIXEL))
    core=cv2.erode(N,np.ones((3,3),np.uint8)); wide=cv2.dilate(N,np.ones((25,25),np.uint8)); skin=lut(core); nc=np.where((NLINE&(N==0))[...,None],col,skin); na=np.where((wide>0)|NLINE,1.,0.)
    side=poly([(700,1250),(815,1250),(800,1335),(790,1395),(764,1448),(700,1420)])+poly([(1327,1484),(1420,1488),(1420,1760),(1255,1760),(1266,1668),(1277,1620),(1287,1598),(1297,1565),(1304,1535),(1311,1512)]); TRI=cv2.dilate((N*(poly([(1262,1612),(1300,1612),(1300,1672),(1262,1672)])>0)).astype(np.uint8),np.ones((9,9),np.uint8))>0; out=(side>0)&~NLINE&~TRI; na[out]=0; nc=np.where(out[...,None],np.minimum(nc,10),nc)          # skin never runs past the neck's own outline
    na=cv2.GaussianBlur(na.astype(np.float32),(0,0),.8); na=np.where(NLINE&(y>1318),np.minimum(na,al),na)
    # cloth: all that is blue, with its ink
    blue=((b-r)>14)&(b>95)&(y>1330); n,l,s,_=cv2.connectedComponentsWithStats(cv2.morphologyEx(blue.astype(np.uint8),cv2.MORPH_CLOSE,np.ones((13,13),np.uint8))); cl=np.isin(l,[i for i in range(1,n) if s[i,4]>250]).astype(np.uint8)
    n,l,s,_=cv2.connectedComponentsWithStats(1-cl,connectivity=4); [cl.__setitem__(l==i,1) for i in range(1,n) if s[i,4]<9000 and not (N[l==i]).any()]
    cl=cv2.dilate(cl,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(37,37))); cl[(cv2.dilate(N,np.ones((3,3),np.uint8))>0)|(NLINE)]=0; cl[:1345]=0; hair=(I.max(2)<140)&(poly([(560,1200),(805,1200),(797,1330),(700,1330)])>0); cl[hair]=0
    ca=al*cv2.GaussianBlur(cl.astype(np.float32),(0,0),.8); ca[cv2.erode(cl,np.ones((5,5),np.uint8))>0]=al[cv2.erode(cl,np.ones((5,5),np.uint8))>0]
    z=cv2.dilate(N,np.ones((7,7),np.uint8))>0; e=np.clip(1-(im[...,2].astype(np.float32)-6)/np.maximum(skin[...,2]-6,1),0,1); e=np.where(e<.07,0,e); ca=np.where(z&~NLINE&(y>1400),e,ca).astype(np.float32); kc=np.where((z&~NLINE)[...,None],np.minimum(col,12),col)          # the collar's ink against his skin
    m=((kc[...,0]-kc[...,2])>-6)&(kc.max(2)>60); cc=np.where(m[...,None],kc*np.float32([.945,.94,.965]),kc)
    BEHIND=poly([(722,1340),(727,1372),(731,1388),(736,1401),(746,1414),(758,1428),(767,1439),(775,1446),(840,1446),(840,1340)])+poly([(1240,1488),(1420,1488),(1343,1572),(1343,1590),(1324,1592),(1322,1612),(1306,1634),(1290,1650),(1264,1668),(1240,1668)])
    fa=np.where(BEHIND>0,0,ca); U=cc.copy(); ua=ca.copy()          # under = all the cloth, its inside carried on behind the neck
    for Y in range(1352,1480): X=int(np.interp(Y,[1352,1380,1400,1420,1436,1450],[786,783,776,769,762,758])); U[Y,X:X+75]=U[min(Y,1424),X if Y<1425 else 767]; ua[Y,X:X+75]=1
    for Y in range(1527,1660): X=int(np.interp(Y,[1527,1545,1575,1600,1612,1640,1660],[1316,1312,1303,1295,1291,1299,1310])); U[Y,X-75:X]=U[min(Y,1630),X if Y<1631 else 1297]; ua[Y,X-75:X]=1
    # the kurta runs on under the foot of the source
    yy=np.arange(H,dtype=np.float32); k0,k1=2060,H0-10; t=np.clip((yy-k0)/(H-1-k0),0,1); a_=(H-1-k0); my=np.where(yy<k0,yy,k0+(k1-k0)*(t+ (a_/(k1-k0)-1)*t*(1-t)**2)).astype(np.float32); print('stretch at the foot',round(float(1/(my[-2]-my[-3])),2),'monotone',bool((np.diff(my)>0).all()))
    long=lambda c,a:(lambda p:(p[...,:3],p[...,3]))(cv2.remap(np.dstack([c,a]).astype(np.float32),np.tile(np.arange(W,dtype=np.float32),(H,1)),np.tile(my[:,None],(1,W)),cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE).clip(0,255))
    save('cloth-front',*long(cc,fa)); save('cloth-under',*long(U,ua)); pad=lambda c,a:(np.vstack([c,np.zeros((H-H0,W,3),np.float32)]),np.vstack([a,np.zeros((H-H0,W),np.float32)])); save('neck',*pad(nc,na)); q=cv2.erode(N,np.ones((9,9),np.uint8)); q[(y>1605)&(x>1262)]=0; cv2.imwrite(O+'neck-core.png',(cv2.GaussianBlur(q.astype(np.float32),(0,0),1.2)*255).astype(np.uint8))
    # head: face, hair, ear, glasses. All that is neither neck nor cloth
    hm=np.ones(al.shape,np.float32); low=poly([(700,1200)]+[(X,min(Y+45,1519) if X>930 else Y) for X,Y in JAW[1:-3]]+[(1500,1519),(1500,1700),(700,1700)])>0; lo=low&(x>805)|(poly([(797,1328),(812,1250),(835,1262),(905,1270),(905,1500),(700,1500),(700,1335)])>0); lo&=y>1283; hm[lo]=0; hm[(y>1335)&((x<900)|(x>1345))&~(poly([(1300,1200),(1900,1200),(1900,1330),(1500,1500),(1440,1519),(1300,1519)])>0)]=0; hm[1520:]=0; ha=al*hm; cv2.imwrite(O+'head-mask.png',(hm*255).astype(np.uint8))
    f=poly(FACE,1.5) if 0 else cv2.GaussianBlur(poly(np.float64(FACE)*2),(0,0),5); cs=[]
    for i in range(4): c,a=matte(K[i]); cs.append(c); save(f'features-{i}',*pad(c,np.minimum(ha,a)*f))
    save('head',*pad(col,ha))
    # behind him: morning in the hall, far out of focus. Two walls and the light that falls between them; no thing
    w2,h2=3000,3300; X,Y=np.meshgrid(np.linspace(0,1,w2,dtype=np.float32),np.linspace(0,1,h2,dtype=np.float32)); wall=np.float32([225,237,249]); sm=lambda v,c,s:1/(1+np.exp(-(v-c)/s)); g=np.tile(wall,(h2,w2,1))
    g*=(1-.115*(1-sm(X,.36,.045))[...,None]*np.float32([.72,.80,1.]));  g*=(1-.05*sm(Y,.62,.16)[...,None]*np.float32([1.25,1,.9])); d=np.exp(-(((X-.80-.10*(Y-.3))/.20)**2+((Y-.30)/.34)**2))[...,None]; g=g+(np.float32([240,250,255])-g)*.55*d
    g+=np.random.default_rng(4).normal(0,.55,(h2,w2,1)); cv2.imwrite(O+'bg.png',g.clip(0,255).round().astype(np.uint8))
