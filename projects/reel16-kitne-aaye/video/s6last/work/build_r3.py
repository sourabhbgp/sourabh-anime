"""S6-4b round 3 = build.py with two changes, nothing else. Same commands (frames, still).
B2 frames 41 to 51: brows and the folds of the forehead first (41 to 46), the folds round the eyes after them (44 to 49), the wet edge last: it rises out of the lower lid over 47 to 51.
C6: the orange speck in the moustache of the last face takes the brown of the hair round it."""
import sys,os,numpy as np,cv2; sys.path.insert(0,'video/s6last/work'); import build as V
from functools import lru_cache
A=V.A; pt,ss,BW,BH,BX,BY=A.pt,A.ss,A.BW,A.BH,A.BX,A.BY
def poly(P,fe=0.):
    m=np.zeros((BH,BW),np.float32); cv2.fillPoly(m,[np.int32(np.float64(pt(P))*16)],1,cv2.LINE_8,4); return cv2.GaussianBlur(m,(0,0),fe)[...,None] if fe else m[...,None]
def ink(P,fe=.6):                                                  # clean edge: drawn four times larger. Source px -> soft mask on the box
    P=np.float64(P); x0,y0=np.floor(P.min(0)).astype(int)-3; x1,y1=np.ceil(P.max(0)).astype(int)+4; m=np.zeros(((y1-y0)*8,(x1-x0)*8),np.uint8); cv2.fillPoly(m,[np.round((P-(x0,y0))*8).astype(np.int32)],255); m=cv2.resize(m,None,fx=.25,fy=.25,interpolation=cv2.INTER_AREA).astype(np.float32)/255; m=cv2.GaussianBlur(m,(0,0),fe)
    o=np.zeros((BH,BW,1),np.float32); X,Y=x0*2-BX,y0*2-BY; o[Y:Y+m.shape[0],X:X+m.shape[1],0]=m; return o
SPECK=(696,594,718,621)                                            # source px
_P=V.P
# the wet edge: its upper line (top of the ink) and where the ink of the lid begins, left and right eye
WU=[[(559,481.5),(562,480.3),(567,479.3),(574,481.3),(581,481.3),(588,483.2),(594,484),(600,483.3),(606,482.3),(612,481.6),(618,480.6),(624,478.6),(629.5,478)],[(714,474.4),(720,474),(728,473.6),(738,474),(747,474),(753,473),(757,472),(763,470),(768,468.6)]]
WL=[[(559,481.5),(562,482.6),(567,485.2),(574,487.2),(581,488.9),(588,489.5),(594,489.6),(600,488.9),(606,488),(612,486.7),(618,485.2),(624,483.4),(629.5,480.5)],[(714,474.4),(720,476.6),(728,479),(738,480.6),(747,480),(753,479.2),(757,478.4),(763,476.4),(768,472.4)]]
@lru_cache(1)
def D():                                                           # the last face, speck gone
    k=_P('D').copy(); x0,y0,x1,y1=SPECK; q=k[y0*2-BY:y1*2-BY,x0*2-BX:x1*2-BX]; c=q[...,:3]; w=np.clip((c[...,2]-c[...,0]*1.0-62)/26,0,1); w=cv2.GaussianBlur(cv2.dilate(w,np.ones((3,3),np.uint8)),(0,0),.8)[...,None]
    hair=np.median(c[(c[...,2]>50)&(c[...,2]<105)],0); q[...,:3]=c*(1-w)+hair*w; return k
IRIS=[(609,465.6,18.6,18.6),(747.4,457.6,15.4,18.2)]                    # outer edge of the ink ring
@lru_cache(1)
def dry():
    """the same eye without the wet edge: the white runs down to the lower lid, the ring of the iris is closed, the lid is one clean line"""
    o=D().copy(); YY,XX=np.mgrid[0:BH,0:BW].astype(np.float32); X,Y=(XX+BX)/2,(YY+BY)/2
    for u,l,(cx,cy,rx,ry),(a,b) in zip(WU,WL,IRIS,(((575,470),(630,470)),((722,471),(764,464)))):
        c=[np.median(o[int(q[1])*2-BY-4:int(q[1])*2-BY+4,int(q[0])*2-BX-3:int(q[0])*2-BX+3,:3].reshape(-1,3),0) for q in (a,b)]; t=np.clip((X-cx+rx*.8)/(1.6*rx),0,1)[...,None]; white=c[0]*(1-t)+c[1]*t
        r=np.sqrt(((X-cx)/rx)**2+((Y-cy)/ry)**2); inn=np.clip((1-r)*rx*2+.5,0,1)[...,None]; band=ink([(x,y-1.4) for x,y in u]+[(x,y+.6) for x,y in l[::-1]])
        ring=np.minimum(o[...,:3],9+246*np.clip((.87-r[...,None])*rx*2+.5,0,1))                # inside the ring: what is there; the ring itself closed
        o[...,:3]=o[...,:3]*(1-band)+(white*(1-inn)+ring*inn)*band
        p=np.float64(l); q=np.linspace(p[0,0],p[-1,0],120); L=np.interp(q,p[:,0],cv2.GaussianBlur(p[:,1:],(1,3),0)[:,0]); L=cv2.GaussianBlur(L[:,None],(1,9),0)[:,0]; th=.62*np.clip(np.minimum(q-q[0],q[-1]-q)/5,.35,1)
        k=ink(list(zip(q,L-.1))+list(zip(q[::-1],(L-.1+2*th)[::-1]))); o[...,:3]=o[...,:3]*(1-k)+9*k
    return o
@lru_cache(8)
def wet(g):
    """g 0 dry .. 1 as drawn: the edge with its line stands lower and lower behind the lid"""
    if g>=1: return D()
    o=dry().copy()
    if g<=0: return o
    d=D(); yy,xx=np.mgrid[0:BH,0:BW].astype(np.float32); X=(np.arange(BW)+BX)/2
    for u,l in zip(WU,WL):
        U=np.interp(X,*np.float64(u).T); L=np.interp(X,*np.float64(l).T); on=(X>u[0][0])&(X<u[-1][0]); h=((L-U)*2*(1-g)).astype(np.float32); s=cv2.remap(d,xx,yy-h[None],cv2.INTER_LINEAR)
        top=(U*2-BY)[None]+h[None]; bot=(L*2-BY)[None]; m=np.clip(yy-top+1,0,1)*np.clip(bot-yy+1,0,1)*on[None]; m=cv2.GaussianBlur(m.astype(np.float32),(0,0),.5)[...,None]; o[...,:3]=o[...,:3]*(1-m)+s[...,:3]*m
    return o
# more spots that belong together, 6 > D: the lines of the forehead, the outer brow
FO=[((625,284.5),(624,285.5)),((656,291.5),(657,293)),((681,284.5),(680,286.5)),((586,298),(586,297)),((705,295),(707,299)),((651,269),(652,270)),((628,311.5),(622,312)),((605,322),(603,317.5)),((580,333),(577,326)),((688,311.5),(690,312.5)),((707,322),(707,321.5)),((724,330),(723,331)),((530,407.5),(530,423)),((530,428),(530,439))]
TAIL=[(482,440),(508,430),(508,447),(497,450.4),(482,450.4)]
FORE=[(557,236),(710,236),(742,292),(762,350),(774,398),(776,424),(740,425),(712,432),(700,444),(664,446),(655,437),(630,431.5),(600,429),(565,433),(540,440),(531,453),(470,449),(470,330),(500,308),(556,292)]          # above the glasses, inside the hair
LENS=[[(541,446),(600,434),(655,440),(661,470),(655,495),(640,508),(620,515),(560,517),(546,503),(539,480)],[(713,436),(740,428),(776,424),(775,470),(780,503),(735,505),(724,494),(714,472)]]
def drawing(f):
    me,ee=ss((f-41)/8),ss((f-40)/7); me=round(.3+.7*me,4); fo={44:.5,45:.74,46:.92}.get(f,1.); ba={44:.3,45:.46,46:.64,47:.82,48:.94}.get(f,1.); g=round(float(ss((f-46)/6)),4); T=V.T; i,n=2,3
    src=[t[i] for t in T]; dst=[t[n] for t in T]; q=lambda t:me if t[0]!='e' else ee; at=[tuple(np.multiply(a,1-q(t))+np.multiply(b,q(t))) for t,a,b in zip(T,src,dst)]
    S=[s for s in A.STILL+V.PUP if s not in ((712,573),(700,800),(560,850),(470,790),(480,560),(470,640),(430,640))]+[(430,640),(470,600),(470,640),(700,820),(560,850),(470,800),(840,700)]
    F=[tuple(np.multiply(a,1-ee)+np.multiply(b,ee)) for a,b in FO]
    X=A.move(_P('6'),pt(S+src+[a for a,_ in FO]),pt(S+at+F)); u=[k for k,t in enumerate(T) if t[0]!='u']; Y=A.move(wet(g),pt(S+[dst[k] for k in u]+[b for _,b in FO]),pt(S+[at[k] for k in u]+F))
    # one drawing at a time: the change falls between frames 43 and 44, when brows, lids and iris lie on each other. The folds of the last face start pale and take on their ink
    if ee<.5: Z=X
    else:
        q=Y[...,:3]; big=cv2.morphologyEx((q.max(2)<112).astype(np.uint8),cv2.MORPH_OPEN,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(7,7))); big=cv2.GaussianBlur(cv2.dilate(big,np.ones((9,9),np.uint8)).astype(np.float32),(0,0),1.5)[...,None]
        eye=np.zeros((BH,BW,1),np.float32)
        for P in EYES: eye=np.maximum(eye,poly(P,1.5))
        skin=cv2.GaussianBlur(cv2.morphologyEx(q,cv2.MORPH_CLOSE,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(25,25))),(0,0),1.5); keep=np.maximum(big,eye)
        pale=(1-fo)*poly(FORE,3.)+(1-ba)*np.maximum(poly(LENS[0],2.),poly(LENS[1],2.)); pale=np.clip(pale,0,1)*(1-keep)
        x=np.clip((508-(np.arange(BW)+BX)/2)/16,0,1)[None,:,None]; grow=np.clip(((f-43)/4*1.1-x)/.1,0,1); pale=np.where(poly(TAIL)>0,1-grow,pale)          # the thin end of the brow grows outward
        Z=Y.copy(); Z[...,:3]=q*(1-pale)+skin*pale
    w=1-V.REG[...,None]; return X*(1-w)+Y*w if ee<.5 else Z
EYES=[[(548,474),(562,452),(585,441),(610,438),(628,446),(636,462),(636,478),(622,487),(595,491),(570,488),(556,481)],[(712,462),(720,445),(738,434),(756,434),(768,446),(770,468),(764,478),(745,482),(728,480),(714,474)]]
_d=V.drawing; _key=V.key
def key(f): return ('B2',f) if 41<=f<=49 else ('W',round(float(ss((f-46)/6)),4),_key(f)) if f in (50,51) else _key(f)
def draw(k):
    if k[0]=='B2': return drawing(k[1])
    if k[0]=='W':
        global G; G=k[1]
        try: return _d(k[2])
        finally: G=1.
    return _d(k)
G=1.; V.P=lambda k:wet(G) if k=='D' else _P(k); V.key=key; V.drawing=draw; frame=V.frame; N=V.N
if __name__=='__main__':
    import subprocess; m,C=sys.argv[1:3]
    if m=='frames':
        os.makedirs(C,exist_ok=True)
        for f in range(int(sys.argv[3]),int(sys.argv[4])): cv2.imwrite(f'{C}/{f:04d}.png',frame(f),[cv2.IMWRITE_PNG_COMPRESSION,1])
    elif m=='still': cv2.imwrite(C,frame(int(sys.argv[3])))
    elif m=='faces':                                               # quick look: OUT.png x0 y0 x1 y1 (source px) cols f f f
        x0,y0,x1,y1,n=map(int,sys.argv[3:8]); L=[]
        for f in map(int,sys.argv[8:]): q=np.clip(draw(key(f))[...,:3],0,255).astype(np.uint8)[y0*2-BY:y1*2-BY,x0*2-BX:x1*2-BX].copy(); cv2.putText(q,str(f),(6,34),0,1.1,(0,0,220),3); L.append(q)
        while len(L)%n: L.append(np.full_like(L[0],255))
        cv2.imwrite(C,np.vstack([np.hstack(L[i:i+n]) for i in range(0,len(L),n)]))
    else: subprocess.run([sys.executable,'video/s6last/work/build.py','encode',C,sys.argv[3]],check=True)
