"""S3-2: every still = the master 2-K-t2 (or its shawl-on twin) with only the changed shapes taken from a registered edit.
Native 941x1672 work, then the wider canvas (canvas.py) for the final frame."""
import sys,os; sys.path[:0]=['../work-s2r3b','../work-s2v5']; from lib import *
import canvas
K=load('2-K-t2.png'); H,W=K.shape[:2]; F=lambda x0,y0,x1,y1:[x0/W,y0/H,x1/W,y1/H]
def shift(E,n):
    """whole-pixel shift only (an affine fit stretched the lower body by 3 px): median over anchors that no edit touches"""
    anch=[(770,1220,940,1370),(500,1380,800,1480)] if n[2] in 'AB' else [(560,540,760,720),(700,640,860,760),(770,1220,940,1370)]
    ga,gb=[cv2.cvtColor(np.clip(i,0,255).astype(np.uint8),cv2.COLOR_RGB2GRAY) for i in(K,E)]; O=[]
    for x0,y0,x1,y1 in anch:
        r=cv2.matchTemplate(ga[y0:y1,x0:x1],gb[y0+8:y1-8,x0+8:x1-8],cv2.TM_CCOEFF_NORMED); l=cv2.minMaxLoc(r)[3]; O.append((l[0]-8,l[1]-8))
    dx,dy=np.median(O,0).round().astype(int); print(n,O,'->',dx,dy); return cv2.warpAffine(E,np.float32([[1,0,dx],[0,1,dy]]),(W,H),borderMode=cv2.BORDER_REPLICATE)
def al(n,ch):
    """register an edit on the master (ch = areas that changed, ignored), fit its colour on the unchanged pixels, then even out slow light differences"""
    import hashlib
    key=hashlib.md5((n+str(os.path.getmtime(n))+str(ch)+'v3').encode()).hexdigest()[:12]; c=f'al/{key}.npy'
    if os.path.exists(c): return np.load(c).astype(np.float32)
    E=shift(load(n),n).astype(np.float32); keep=box_mask(K.shape,ch,0)<=0; d=np.abs(E-K).max(2); ok=keep&(d<40)
    X=np.c_[E[ok][::7],np.ones(ok.sum())[::7]]; M=np.linalg.lstsq(X,K[ok][::7],rcond=None)[0]; E=E@M[:3].astype(np.float32)+M[3].astype(np.float32)
    d=np.abs(E-K).max(2); ok=(d<14).astype(np.float32); ok[1255:1270]=0; top=np.zeros((H,W),np.float32); top[:1262]=1; ramp=cv2.GaussianBlur(top,(0,0),14); out=E.copy()
    for z,g in((top,ramp),(1-top,1-ramp)):
        k=ok*z; w=cv2.GaussianBlur(k,(0,0),45); D=cv2.GaussianBlur((K-E)*k[...,None],(0,0),45)/np.maximum(w,.02)[...,None]; out+=D*(np.clip(w/.05,0,1)*g)[...,None]
    E=np.clip(out,0,255); np.save(c,E.astype(np.float16)); return E
def warm(L):
    from concurrent.futures import ThreadPoolExecutor
    with ThreadPoolExecutor(4) as ex: return list(ex.map(lambda t:al(*t),L))
def shapes(a,b,boxes,excl=(),thr=26,opn=4,small=260,grow=4,close=13):
    d=(np.abs(a-b).max(2)>thr).astype(np.uint8)*(box_mask(a.shape,boxes,0)>0).astype(np.uint8)
    for e in excl: x0,y0,x1,y1=px(a,e); d[y0:y1,x0:x1]=0
    d=cv2.morphologyEx(d,cv2.MORPH_OPEN,np.ones((opn,opn),np.uint8)); d=cv2.morphologyEx(d,cv2.MORPH_CLOSE,np.ones((close,close),np.uint8))
    n,lab,st,_=cv2.connectedComponentsWithStats(d,8); d=np.isin(lab,[i for i in range(1,n) if st[i,4]>small]).astype(np.uint8)
    inv=1-d; n,lab,st,_=cv2.connectedComponentsWithStats(inv,4)                      # fill inner holes
    for i in range(1,n):
        x,y,w,h,ar=st[i]
        if x>0 and y>0 and x+w<W and y+h<H: d[lab==i]=1
    d=cv2.dilate(d,np.ones((grow*2+1,)*2,np.uint8)); return feather(d,2)*(box_mask(a.shape,boxes,0)>0)
def take(base,E,boxes,**k):
    m=shapes(base,E,boxes,**k); return paste(base,E,m),m
LEFT=F(0,0,500,1262)
BOYH=F(480,360,941,900)
WALL=np.median(K[60:300,760:920].reshape(-1,3),0)
def wallmask(im,seeds=((700,200),),tol=15):
    """what is NOT wall: wall = pixels within tol of the wall colour, joined to the open wall (the navy t-shirt is cut off by its ink line)"""
    w=(np.abs(im-WALL).max(2)<tol).astype(np.uint8); n,lab=cv2.connectedComponents(w,connectivity=4)
    ids={lab[y,x] for x,y in list(seeds)+[(700,200),(930,20),(380,250),(225,790),(200,20)]}-{0}
    f=1-np.isin(lab,list(ids)).astype(np.uint8); return cv2.morphologyEx(f,cv2.MORPH_OPEN,np.ones((2,2),np.uint8))
def cell(sheet,i,crop,base,feat):
    """one face cell -> registered on its base picture; only the feature ellipses are used"""
    S=load(sheet); s=S.shape[0]//2; c=S[(i//3)*s:(i//3+1)*s,(i%3)*s:(i%3+1)*s]; x0,y0,x1,y1=crop
    c=cv2.resize(c,(x1-x0,y1-y0),interpolation=cv2.INTER_AREA); b=base[y0:y1,x0:x1]
    bx=[[(ax-x0)/(x1-x0),(ay-y0)/(y1-y0),(bx_-x0)/(x1-x0),(by-y0)/(y1-y0)] for ax,ay,bx_,by in feat]
    e=align(b,c,bx)[0]; g=np.median(b[(b[...,0]>235)&(b[...,2]<150)],0)/np.median(e[(e[...,0]>235)&(e[...,2]<150)],0); e=np.clip(e*g,0,255)
    m=np.zeros(b.shape[:2],np.float32)
    for ax,ay,bx_,by in feat: cv2.ellipse(m,((ax+bx_)//2-x0,(ay+by)//2-y0),((bx_-ax)//2,(by-ay)//2),0,0,360,1,-1)
    m=cv2.GaussianBlur(m,(0,0),2); E=base.copy(); E[y0:y1,x0:x1]=e; M=np.zeros((H,W),np.float32); M[y0:y1,x0:x1]=m; return E,M
BC=(480,360,930,810); MO=[(556,636,650,712)]; EY=[(546,556,622,614),(640,566,744,642)]
KC=(90,60,500,470); P2C=(90,140,500,550)
def poly(P,f=3): m=np.zeros((H,W),np.uint8); cv2.fillPoly(m,[np.array(P,np.int32)],1); return feather(m,f)
DESK=1262
HAND=poly([(716,1180),(941,1180),(941,1400),(800,1400),(792,1345),(768,1306),(762,1262),(745,1240)],1)
def lockwall(o,wall):
    z=wallmask(o,tol=22); z2=wallmask(o,tol=32); z[1000:]=z2[1000:]; m=cv2.dilate(z,np.ones((3,3),np.uint8)); m[DESK-4:]=1; m=feather(m,1); return paste(wall,o,m)
def figure(E,plate,zone=None,low=(),seeds=((700,200),(60,30))):
    """whole figures of a registered drawing over the locked wall and desk; zone = the part of the picture it may change;
    low = boxes on the desk (hands, book) that are taken whole-shape"""
    m=cv2.dilate(wallmask(E,seeds),np.ones((7,7),np.uint8)); m[DESK:]=0; m=feather(m,1); m[DESK:]=0
    if zone is not None: m*=zone
    o=paste(plate,E,m)
    if low: q=shapes(plate,E,low,thr=20,opn=3,close=9,grow=3); q[:DESK-6]=0; o=paste(o,E,q)
    return o
if __name__=='__main__':
    save_=lambda n,a:save(a,f'st/{n}.png'); UP=F(0,0,941,DESK); R=[UP,F(180,1230,560,1470)]; B2=[F(150,1235,860,1500)]; LOW=[F(0,0,640,DESK)]+B2
    hf='2-P5-t3.png' if os.path.exists('2-P5-t3.png') else '2-P5-t2.png'
    N,A,B,P2,P3,P4,E5,E6,E7=warm([('2-N-t1.png',[LEFT]),('2-A-t1.png',R),('2-B-t1.png',R),('2-P2-t1.png',[LEFT]),('2-P3-t1.png',[LEFT]),('2-P4-t1.png',[F(0,0,640,DESK)]),(hf,LOW),('2-P6-t2.png',LOW),('2-P7-t2.png',LOW)])
    L=poly([(0,0),(478,0),(478,DESK),(0,DESK)]); PL=paste(K,N,L); save_('nopapa-reach',PL)      # room and boy, nobody else: Papa's part of the wall and the bare chair
    w=(1-cv2.dilate(wallmask(K),np.ones((17,17),np.uint8))).astype(np.float32); w[DESK-12:]=0        # one smooth empty wall, only from the master's own open wall
    col=np.zeros_like(K); den=np.zeros((H,W),np.float32)
    for sg,g in((40,1),(120,.02),(400,.0005)):
        r=.25; sm=lambda z:cv2.resize(cv2.GaussianBlur(cv2.resize(z,None,fx=r,fy=r,interpolation=cv2.INTER_AREA),(0,0),sg*r),(W,H),interpolation=cv2.INTER_LINEAR)
        col+=g*sm(K*w[...,None]); den+=g*sm(w)
    wall=(col/np.maximum(den,1e-9)[...,None]+np.random.default_rng(3).uniform(-.5,.5,(H,W,1))).astype(np.float32); wall[DESK-3:]=PL[DESK-3:]
    save_('wall',wall)
    O={}; HANDS=[F(180,1230,560,1470),F(715,1190,941,1370)]
    save_('wall',wall); O['cover']=figure(A,wall,low=[F(230,1230,520,1420)]); O['turn']=figure(B,wall,low=[F(200,1200,440,1340)]); O['reach']=K
    pm=shapes(PL,K,[LEFT],thr=22); fig=(wallmask(K)&(1-cv2.dilate(wallmask(PL),np.ones((5,5),np.uint8)))).astype(np.uint8); fig[:,478:]=0; fig[DESK:]=0; pm=np.maximum(pm,feather(cv2.dilate(fig,np.ones((3,3),np.uint8)),1)); rgba(K,pm,'layers/2-papa-chair.png')
    for n in('cover','turn'):
        boy=wallmask(O[n]); boy[:,:335]=0; boy[900:]=0; boy[790:,:500]=0; src=O[n]
        sh=((src[...,2]>src[...,0]+18)&(np.abs(src-WALL).max(2)<70)).astype(np.uint8); fg_=wallmask(src); sh&=fg_; sh[:790]=0; sh[DESK:]=0; sh[:,:300]=0; sh=cv2.morphologyEx(sh,cv2.MORPH_OPEN,np.ones((5,5),np.uint8)); n_,lb,stt,_=cv2.connectedComponentsWithStats(sh,8); sh=(lb==1+int(np.argmax(stt[1:,4]))).astype(np.uint8); sh=cv2.dilate(cv2.morphologyEx(sh,cv2.MORPH_CLOSE,np.ones((9,9),np.uint8)),cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(12,12)))
        boy=feather(np.maximum(boy,sh),1); rgba(src,boy,f'layers/2-boy-front-{n}.png'); O[n+'-papa']=paste(O[n],K,pm*(1-boy))
    O['bend']=paste(K,P2,L); O['lift']=paste(K,P3,L)
    Z4=np.maximum(L,poly([(400,735),(640,735),(640,DESK),(400,DESK)])); O['shawl']=paste(K,P4,Z4); SH=O['shawl']
    Z6=np.maximum(Z4,poly([(0,0),(535,0),(535,640),(0,640)]))
    for n,E in (('half',E5),('shut',E6),('leave',E7)):
        o=paste(K,E,Z6); q=shapes(K,E,B2,thr=20,opn=3,close=9,grow=3); q[:DESK-7]=0; q*=1-HAND; q[:1262,700:]=0; O[n]=paste(o,E,q)
    for n in O: O[n]=lockwall(O[n],wall); save_(n,O[n])
    sys.exit()
    fb={'closed':(0,MO),'small':(1,MO),'aa':(2,MO),'oo':(3,MO),'eyesdown':(4,EY),'blink':(5,EY)}
    for n,(i,ft) in fb.items(): E,M=cell('2-boyfaces-t1.png',i,BC,K,ft); rgba(E,M,f'layers/2-boy-{n}.png')
    pf={'yawn1':(0,KC,K,[(200,325,480,470)]),'yawn2':(1,KC,K,[(200,300,480,470)]),'bend-smile':(2,P2C,O['bend'],[(200,415,480,550)]),
        'shawl-talk':(3,KC,SH,[(300,398,430,470)]),'shawl-aa':(4,KC,SH,[(300,398,430,470)]),'shawl-oo':(5,KC,SH,[(300,398,430,470)])}
    for n,(i,c,b,ft) in pf.items(): E,M=cell('2-papafaces-t1.png',i,c,b,ft); rgba(E,M,f'layers/2-papa-{n}.png')
