"""film.py: all stills of S6-2 and S6-3 at 1x (941x1672) -> film/<slot>.png, layers -> layers/. One locked master per shot; arms and faces are pasted states, registered on everything that does not change."""
import sys, os, numpy as np, cv2; sys.path.insert(0,'../work-s2v5'); import comp as C; import room as RM
W,H=941,1672
ARMBOX={'day':(260,420,460),'night':(240,440,520)}; HEADBOX={'day':(130,230,270),'night':(60,140,340)}
def fit(K,name,kind,change,color=None):                              # a crop edit, registered on the shot's master, back at 1x; change = boxes in fractions of the crop that may differ
    x0,y0,s=(ARMBOX if kind=='arm' else HEADBOX)[K]; big=cv2.resize(MASTER[K][y0:y0+s,x0:x0+s],(1254,1254),interpolation=cv2.INTER_CUBIC) if name.startswith(('d-','n-','nh','dh')) else None
    e=C.load(name+'.png'); e,w=C.align(big,e,change); keep=1-C.box_mask(big.shape,change,0); e=e+np.median((big-e)[keep>0],0) if color is None else e+color
    print(f'{name}: shift {w[0,2]:.1f} {w[1,2]:.1f} of 1254, scale {w[0,0]:.4f} {w[1,1]:.4f}, rest differs {np.abs(big-e).max(2)[keep>0].mean():.1f}')
    r=MASTER[K].copy(); r[y0:y0+s,x0:x0+s]=np.clip(cv2.resize(e,(s,s),interpolation=cv2.INTER_AREA),0,255); return r
def poly_mask(P,fe=2.0):
    m=np.zeros((H,W),np.float32); cv2.fillPoly(m,[np.int32(np.round(P))],1); return cv2.GaussianBlur(m,(0,0),fe) if fe else m
ROOM={}
MASTER={k:RM.full(RM.SRC[k][0]) for k in RM.SRC}
CR=lambda K,P,u=840:[((ARMBOX[K][0]+x*ARMBOX[K][2]/u),(ARMBOX[K][1]+y*ARMBOX[K][2]/u)) for x,y in P]
HD=lambda K,P,u=490:[((HEADBOX[K][0]+x*HEADBOX[K][2]/u),(HEADBOX[K][1]+y*HEADBOX[K][2]/u)) for x,y in P]
SPLIT={'day':(325,375),'night':(302,366)}                            # right edge of the cupboard, left edge of the door frame
def room(K):                                                         # the empty place: registered once whole, once more on the door round his arms, with the master's local colour, each material by itself
    m,p,poly=RM.SRC[K]; a=MASTER[K]; e=RM.reg(a,C.load(p),poly); man=cv2.dilate((cv2.imread(f'out/mask-{K}.png',0)>0).astype(np.uint8),np.ones((13,13))); man|=cv2.dilate(poly_mask(CR(K,ZH[K]),0).astype(np.uint8),np.ones((9,9)))
    x0,y0,x1,y1=280,300,800,1060; g=lambda x:cv2.GaussianBlur(cv2.cvtColor(x[y0:y1,x0:x1].astype(np.uint8),cv2.COLOR_RGB2GRAY).astype(np.float32)/255,(0,0),.8); M=np.eye(3,dtype=np.float32)
    _,M=cv2.findTransformECC(g(a),g(e),M,cv2.MOTION_HOMOGRAPHY,(3,300,1e-7),(1-man[y0:y1,x0:x1]).astype(np.uint8),3); e2=e.copy(); e2[y0:y1,x0:x1]=cv2.warpPerspective(e[y0:y1,x0:x1],M,(x1-x0,y1-y0),flags=cv2.INTER_LANCZOS4+cv2.WARP_INVERSE_MAP,borderMode=cv2.BORDER_REPLICATE); f=np.zeros((H,W),np.float32); f[y0+25:y1-25,x0:x1-25]=1; e=np.clip(C.paste(e,e2,cv2.GaussianBlur(f,(0,0),8)),0,255)
    k,_=RM.ratio(a,e); e=np.clip(e+np.median((a-e)[(man==0)&(k>.94)],0),0,255); k,_=RM.ratio(a,e); d=np.abs(cv2.GaussianBlur(a-e,(0,0),2)).max(2); good=(man==0)&(d<18)&(k>.93); out=e.copy(); A,B=SPLIT[K]
    dp,cp=((poly_mask(P,0)>0) for P in PLACE[K])
    for lab in (cp&~dp,dp,~(cp|dp)):
        w=(good&lab&(cv2.dilate(man,np.ones((31,31)))==0)).astype(np.float32); s_=45; med=np.median((a-e)[w>0],0); o=(cv2.GaussianBlur((a-e)*w[...,None],(0,0),s_)+.25*med)/(cv2.GaussianBlur(w,(0,0),s_)[...,None]+.25);   # far from what is seen: one even colour, no stain behind him
        out=np.where(lab[...,None],e+np.clip(o,-12,12),out)
    r=(man==0)&good; print(K,'room against master, off the man: med %.1f p95 %.1f p99 %.1f'%tuple(np.percentile(np.abs(a-out).max(2)[300:1060][r[300:1060]],[50,95,99]))); return np.clip(out,0,255)
PLACE={'day':([(375,187),(888,66),(888,1640),(375,1358)],[(0,262),(30,257),(325,310),(325,1300),(35,1420),(0,1410)]),'night':([(366,90),(941,-52),(941,1900),(366,1588)],[(0,190),(302,243),(302,1510),(0,1640)])}   # door with its frame, cupboard
ZH={'day':[(90,240),(330,340),(420,240),(490,240),(600,330),(570,400),(480,480),(480,720),(90,760)],'night':[(95,280),(330,215),(480,20),(600,40),(600,230),(410,390),(620,480),(620,700),(120,790)]}
ZL={'day':[(45,195),(105,150),(150,135),(230,40),(840,40),(840,488),(470,488),(330,488),(300,522),(92,522),(84,420),(62,300)],
    'night':[(20,150),(60,120),(120,75),(240,0),(840,0),(840,494),(440,494),(425,545),(372,590),(330,618),(155,618),(118,520),(100,400),(60,260)]}
ZR=[(0,535),(60,530),(112,500),(300,445),(480,445),(480,730),(300,730),(118,735),(0,728)]
FORCE={'d-half-1':[(405,330),(425,270),(500,172),(560,170),(570,215),(562,310),(500,368),(440,378),(335,445),(325,365)],
 'd-near-1':[(368,330),(455,278),(462,120),(530,76),(570,92),(596,112),(592,185),(607,220),(590,290),(545,312),(375,415)],
 'd-palm-1':[(435,290),(546,243),(551,110),(620,48),(656,60),(664,150),(692,165),(688,205),(645,292),(585,298),(450,380)]}
def over(base,edit,R,zone,name='',K='day',res=16):                   # inside zone: the room, and over it the arm as the edit draws it (tight round its ink line) with its soft shadow
    z=cv2.dilate(poly_mask(zone,0),np.ones((25,25))); k,d=RM.ratio(edit,R); g=cv2.cvtColor(R.astype(np.uint8),cv2.COLOR_RGB2GRAY); kr=np.ones((9,9))
    line=cv2.dilate(((cv2.morphologyEx(g,cv2.MORPH_BLACKHAT,kr)>10)|(cv2.morphologyEx(g,cv2.MORPH_TOPHAT,kr)>10)).astype(np.uint8),np.ones((5,5))); s=(((d>res)|(k<.6)|(k>1.16))&(z>0)).astype(np.uint8)
    op=cv2.morphologyEx(s,cv2.MORPH_OPEN,np.ones((7,7))); s=np.where((line>0)&(cv2.dilate(op,np.ones((3,3)))==0),0,s).astype(np.uint8); n,l,st,_=cv2.connectedComponentsWithStats(s); s=np.isin(l,[i for i in range(1,n) if st[i,4]>250]).astype(np.uint8)
    if name in FORCE: s*=(cv2.dilate(poly_mask(CR(K,[(-30,90),(110,150),(250,200),(470,275),(470,400),(430,440),(330,505),(300,522),(-30,522)] if name=='d-palm-1' else [(-30,90),(110,150),(250,200),(385,290),(400,420),(330,505),(300,522),(-30,522)]),0),np.ones((15,15)))>0).astype(np.uint8); s|=(poly_mask(CR(K,FORCE[name]),0)>0).astype(np.uint8)
    pad=np.pad(s,40); s=cv2.morphologyEx(pad,cv2.MORPH_CLOSE,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(23,23)))[40:-40,40:-40]*(z>0).astype(np.uint8)
    n,l,st,_=cv2.connectedComponentsWithStats(1-s,connectivity=4)
    for i in range(1,n):
        if st[i,4]<120: s[l==i]=1
    s=cv2.dilate(s,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(3,3))); m=cv2.GaussianBlur(s.astype(np.float32),(0,0),.9)
    edit=classes(edit,K,z)
    ring=(cv2.dilate(s,np.ones((25,25)))>0)&(s==0)&(z>0)&(d<10)&(k>.94)&(k<1.06); wood=np.median((R-edit)[ring],0) if ring.sum()>200 else np.zeros(3); edit=np.clip(edit+wood*(1-cv2.GaussianBlur(op.astype(np.float32),(0,0),2))[...,None],0,255)
    sh=(np.clip((1-k-.04)/.06,0,1)*(cv2.GaussianBlur(d,(0,0),1)<res)*(line==0)).astype(np.float32); sh=cv2.GaussianBlur(cv2.morphologyEx(cv2.morphologyEx(sh,cv2.MORPH_CLOSE,np.ones((11,11))),cv2.MORPH_OPEN,np.ones((9,9))),(0,0),2.0)*cv2.GaussianBlur(cv2.dilate(s,np.ones((71,71))).astype(np.float32),(0,0),8)
    if K=='day': sh*=poly_mask(CR(K,FORCE[name]),0) if name in ('d-near-1','d-palm-1') else 0
    kk=np.where((s>0)|(line>0),0,k).astype(np.float32); ww=np.where((s>0)|(line>0),0,1).astype(np.float32); kk=np.clip(cv2.GaussianBlur(kk,(0,0),4)/(cv2.GaussianBlur(ww,(0,0),4)+1e-3),.4,1); shade=1-sh*(1-kk)
    r=C.paste(R*shade[...,None],edit,m); zf=poly_mask(zone,2. if name in ('d-empty-1','d-lift-1') else 1.2); st=C.paste(base,r,zf); seam=(zf>.01)&(zf<.99)   # the layer: along the chest seam it carries the finished pixels, whole
    return st,(np.where(seam,(m>.4).astype(np.float32),m*zf),1-(1-shade)*zf,np.where(seam[...,None],st,edit))
def classes(e,K,z):                                                  # kurta and skin of the edit brought to the master's own colours (measured where both show the same thing)
    a=MASTER[K]; same=(np.abs(a-e).max(2)<30)&(cv2.imread(f'out/mask-{K}.png',0)>0); y,x=np.mgrid[0:H,0:W]; X0,Y0,S=ARMBOX[K]; same&=(x>=X0)&(x<X0+S)&(y>=Y0)&(y<Y0+S); out=e.copy()
    for f in (lambda p:(p[...,2]-p[...,0]>-6)&(p.max(2)>90)&(p[...,1]-p[...,2]<4),lambda p:(p[...,0]>200)&(p[...,0]-p[...,2]>70)&(p[...,1]>120)):
        m=f(e)&same&f(a)
        if m.sum()>300: o=np.median((a-e)[m],0); w=cv2.GaussianBlur(f(e).astype(np.float32),(0,0),.7)*(cv2.imread(f'out/zone-{K}.png',0)/255. if os.path.exists(f'out/zone-{K}.png') else 1); out+=w[...,None]*o
    return np.clip(out,0,255)
HAIR={'night':[(60,150),(385,150),(385,470),(290,470),(200,470),(60,470)]}
def base(K,R):                                                       # the fixed room, his soft shadow, and the man of the master cut at his ink line
    a=MASTER[K]; k,d=RM.ratio(a,R); m=(cv2.imread(f'out/mask-{K}.png',0)>0).astype(np.uint8); m[:,:]=m; A,B=SPLIT[K]
    if K=='night': m[:330,362:]=0
    bg=(m==0)&(d<18); kk=np.where(bg,k,0).astype(np.float32); k2=np.clip(cv2.GaussianBlur(kk,(0,0),5)/(cv2.GaussianBlur(bg.astype(np.float32),(0,0),5)+1e-3),.5,1); lim=np.zeros((H,W),np.float32)
    if K=='night': lim[:,:A-2]=1
    else: lim[1480:,60:420]=1
    k2=1-(1-k2)*np.clip((1-k2-.03)/.05,0,1)*lim; k2=np.where(cv2.GaussianBlur(bg.astype(np.float32),(0,0),5)<.02,1,k2); r=R*k2[...,None]
    f=cv2.GaussianBlur(cv2.dilate(m,np.ones((3,3))).astype(np.float32),(0,0),.8)
    if K=='night':                                                   # his hair is as dark as the cupboard: keep the master's own ground round it, faded out
        h=poly_mask([(48,165),(200,160),(345,205),(350,300),(300,330),(180,470),(48,440)],0).astype(np.uint8); f=np.maximum(f,cv2.GaussianBlur(cv2.erode(h,np.ones((9,9))).astype(np.float32),(0,0),6))
    return C.paste(r,a,f),f,k2
FACE=[(316,226),(430,226),(446,380),(412,398),(406,430),(406,489),(318,489),(300,440),(296,352),(312,335),(314,290)]; LIDS=[(348,300),(405,300),(405,314),(398,336),(380,341),(350,337)]
MOUTH=[(296,352),(345,349),(385,349),(428,352),(446,382),(412,398),(406,430),(406,489),(318,489),(300,440)]
def face(K,p,name,part):                                             # features only, on the locked head
    big=MASTER[K]; e=fit(K,name,'head',[(.6,.45,.95,.98)]); x0,y0,s=HEADBOX[K]; q=poly_mask(HD(K,part),1.3); w=lambda x:np.abs(cv2.GaussianBlur(x-ROOM[K],(0,0),1.5)).max(2)<16
    wall=cv2.morphologyEx((w(p)&w(e)).astype(np.uint8),cv2.MORPH_OPEN,np.ones((7,7))).astype(np.float32); return C.paste(p,e,q*(1-cv2.GaussianBlur(wall,(0,0),.8)))   # the wall before his face stays the room's own
def main():
    os.makedirs('film',exist_ok=True); os.makedirs('layers',exist_ok=True); sv=lambda p,n:C.save(p,f'film/{n}.png'); rgba=lambda p,a,n:cv2.imwrite(f'layers/{n}.png',cv2.cvtColor(np.dstack([np.clip(p,0,255),np.clip(a,0,1)*255]).astype(np.uint8),cv2.COLOR_RGBA2BGRA))
    only=sys.argv[1:] or ['night','day']
    if 'night' in only:
        K='night'; R=room(K); ROOM[K]=R; B,f,sh=base(K,R); z=CR(K,ZL[K]); sv(R,'S6-2-01'); st={}; sv(face(K,C.paste(B,R,poly_mask(z,1.2)),'nh-smile',FACE),'../layers/S62-under')
        for n,s in (('up',None),('third','n-third-1'),('twothird','n-twothird-1'),('low','n-low-2')):
            e=MASTER[K] if s is None else fit(K,s,'arm',[(.05,0,1,.63)]); st[n],(m,shd,ed)=over(B,e,R,z,s or '',K); rgba(ed,m,'S62-arm-'+n); C.save(np.repeat(shd[...,None]*255,3,2),f'layers/S62-arm-{n}-shadow.png')
        sv(face(K,st['up'],'nh-level',FACE),'S6-2-02'); sm=lambda q:face(K,q,'nh-smile',FACE); sv(sm(st['up']),'S6-2-03'); sv(sm(st['third']),'S6-2-04'); sv(sm(st['twothird']),'S6-2-05'); L=sm(st['low']); sv(L,'S6-2-06')
        for a,b in (('07','open'),('07h','half'),('07o','round')): sv(face(K,L,'nh-'+b,MOUTH),'S6-2-'+a)
        sv(face(K,L,'nh-lids',LIDS),'S6-2-08')
    if 'day' in only:
        K='day'; R=room(K); ROOM[K]=R; B,f,sh=base(K,R); z=CR(K,ZL[K]); zr=CR(K,ZR); sv(R,'S6-3-01'); st={}; sv(face(K,C.paste(B,R,poly_mask(z,1.2)),'dh-smile',FACE),'../layers/S63-under')
        for n,s in (('wait','d-wait-2'),('half','d-half-1'),('near','d-near-1'),('palm','d-palm-1')):
            st[n],(m,shd,ed)=over(B,fit(K,s,'arm',[(.05,.04,1,.63)]),R,z,s,K); rgba(ed,m,'S63-left-'+n); C.save(np.repeat(shd[...,None]*255,3,2),f'layers/S63-left-{n}-shadow.png')
        sm=lambda q:face(K,q,'dh-smile',FACE); a=MASTER[K]; cx,cy,r=BALL; ball=np.zeros((H*4,W*4),np.uint8); cv2.circle(ball,(int(cx*4),int(cy*4)),int(r*4),255,-1); ball=cv2.resize(ball,(W,H),interpolation=cv2.INTER_AREA).astype(np.float32)/255; rgba(a,ball,'S63-ball')
        def withball(p,dx,dy): M=np.float32([[1,0,dx],[0,1,dy]]); w=lambda q:cv2.warpAffine(q,M,(W,H)); return C.paste(p,w(a),w(ball))
        L=sm(st['wait']); sv(L,'S6-3-02'); right={}
        for n,s in (('empty','d-empty-1'),('lift','d-lift-1')): right[n],(m,_,ed)=over(L,fit(K,s,'arm',[(0,.5,.6,.95)]),R,zr,s,K); rgba(ed,m,'S63-right-'+n); sv(right[n],'../layers/S63-02-'+n)
        sv(withball(right['lift'],3,-110),'S6-3-03'); sv(withball(right['empty'],1,-66),'S6-3-03b')
        for n,b in (('07','open'),('07h','half'),('07o','round')): sv(face(K,L,'dh-'+b,MOUTH),'S6-3-'+n)
        sv(sm(st['half']),'S6-3-04'); sv(sm(st['near']),'S6-3-05'); sv(sm(st['palm']),'S6-3-06')
BALL=(476.6,726.6,36.3)
if __name__=='__main__': main()
