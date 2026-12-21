"""S6-4a, his face: 120 frames (scene frames 537 to 656), 1080x1920, 30 fps, silent. Spec ../TIMING.md. Run from the reel folder:
  build.py frames CACHE a b | build.py sheet OUT.jpg [w] f f ... | build.py encode CACHE OUT | build.py still OUT.png f     (still = the plate without push or door, 1882x3344)
Every frame = background + neck + body (one whole layer) + locked head; only features change, moved point to point between approved faces."""
import os,sys,subprocess,numpy as np,cv2
from functools import lru_cache
cv2.setNumThreads(1); R=os.getcwd(); L='board/work-s6-4/layers/'; sys.path.insert(0,'board/work-s6-4'); import guide
from layers import matte,bgcol
W,H,N=1882,3344,120; q=W/1080; LIFT=round(21*q); BX,BY,BW,BH=440,520,860,1010                       # face box on the plate
def pt(P): return [(((x+40)*.703)*q-BX,((y-28)*.703+288)*q-BY) for x,y in P]
ss=lambda t:(lambda t:t*t*(3-2*t))(min(1,max(0,t)))
def solve(src,dst):                                                # thin-plate: for each point of the new picture, where to read
    s,d=np.float64(src),np.float64(dst); U=lambda r:np.where(r>0,.5*r*np.log(r+1e-12),0); n=len(d); K=U(((d[:,None]-d[None])**2).sum(-1))+np.eye(n)*1e-2; P=np.c_[np.ones(n),d]; A=np.zeros((n+3,n+3)); A[:n,:n]=K; A[:n,n:]=P; A[n:,:n]=P.T
    c=np.linalg.solve(A,np.r_[s-d,np.zeros((3,2))]); st=10; gx,gy=np.meshgrid(np.arange(0,BW+st,st),np.arange(0,BH+st,st)); g=np.c_[gx.ravel(),gy.ravel()].astype(float); v=(U(((g[:,None]-d[None])**2).sum(-1))@c[:n]+np.c_[np.ones(len(g)),g]@c[n:]).reshape(gx.shape+(2,)).astype(np.float32)
    yy,xx=np.mgrid[0:BH,0:BW].astype(np.float32); m=cv2.remap(v,xx/st,yy/st,cv2.INTER_LINEAR); return xx+m[...,0],yy+m[...,1]
def move(im,src,dst): x,y=solve(src,dst); return cv2.remap(im,x,y,cv2.INTER_LANCZOS4,borderMode=cv2.BORDER_REPLICATE).astype(np.float32)
@lru_cache(8)
def K(i): return cv2.imread(f'{L}K{i}.png')
box=lambda im:im[BY:BY+BH,BX:BX+BW]
# ---- points (source px): the same spot in the two pictures. Third column: m = goes with the mouth, e = goes with the eyes
STILL=[(531,455),(533,480),(540,508),(555,522),(585,526),(620,523),(650,512),(662,490),(664,460),(655,440),(630,432),(600,430),(565,434),(540,441),(690,446),(708,440),(725,427),(755,421),(800,420),(824,432),(822,470),(815,495),(795,506),(755,513),(735,509),(500,456),(455,450),(572,433),(585,431),(610,430),(620,430.5),(642,434),(650,437),(660,449),(712,573),(395,300),(395,520),(430,640),(470,640),(480,560),(440,400),(560,205),(700,205),(765,320),(840,300),(850,560),(850,700),(700,800),(560,850),(470,790)]
NOSE=[(648,545),(742,547),(690,570)]
M01=[(p,p) for p in NOSE]+[((601,607.6),(605,609)),((736,607.6),(738,602.4)),((677,631),(682.8,639)),((677,621.6),(679,621)),((637.6,624),(641,629)),((716,624),(719,628)),((657,652.5),(659,659)),((685,655),(686,664)),((713,648.5),(718,656)),((665.7,739.4),(669.6,748)),((741,694.5),(742.6,697)),((716,728),(723,734)),((564.7,708.6),(563,711)),((581,601),(581,601)),((571,588),(571,588)),((588,569),(588,569)),((627.6,565.5),(627.6,565.5)),((755,557.6),(755,557.6)),((768,576.5),(768,576.5)),((757,591),(757,591)),((791,530),(791,530)),((781,605),(781,605))]
M23=[((581,600.7),(602.8,639.3)),((570.7,588.6),(590.7,626.5)),((588,569),(613,592)),((627.6,565.5),(647.6,576.5)),((755,557.6),(735.5,573)),((768,576.5),(760,606)),((757,591),(751,625.5)),((707,603.4),(704.5,607.6)),((662,609),(663,618)),((613.8,606),(628.6,628)),((610,614.5),(639,648)),((738,602.4),(727,641)),((679,621),(687,626.5)),((682.8,639),(683.8,646)),((641,629),(659.6,647)),((719,628),(708,644)),((720.7,619.6),(718,626.5)),((659,659),(656,678)),((686,664),(687,672)),((718,656),(718,672)),((781,605),(776,605)),((759,655),(765.5,655)),((746,705),(746,705)),((733,730),(735.5,730)),((672,748),(672,754)),((600,735),(601,737)),((550,706),(550,708)),((791,530),(785.5,530)),((789.5,505),(785,505)),((784,480),(781,480)),((781,455),(780.5,455)),((790,560),(783.5,560)),((786,590),(779,590)),((648,545),(650,547)),((742,547),(740.5,549)),((690,570),(693,571))]
E23=[((506,438),(507,423)),((530,414),(530,404)),((565,396),(565,390)),((600,388),(600,383)),((625,387),(630,375)),((645,408),(645,391)),((610,407),(610,398)),((560,414),(560,406)),((525,430),(525,413)),((706,403),(705,398)),((712,386),(700,376)),((735,380),(735,382)),((760,381),(765,384)),((775,400),(778,401)),((745,398),(745,397)),
 ((550,472),(549,467)),((575,460),(575,447)),((605,450),(608,436)),((628,456),(630,445)),((636,467),(634,461)),((631,473),(632,470)),((610,482),(613,484)),((590,484),(595,488)),((565,480),(568,482)),((610,466),(609,462)),((595,466),(594,462)),((627,466),(625,462)),((610,451),(609,447)),((610,482.5),(609,479)),
 ((716,470),(718,468)),((712,462),(716,452)),((735,445),(730,438)),((750,441),(749,432)),((768,447),(770,441)),((766,465),(767,465)),((750,474),(747,478)),((725,470),(728,474)),((750,457),(748,455)),((737,457),(736,455)),((762,457),(760,455)),((655,481),(657,479))]
def region(fe=14):                                                 # 1 = the eyes' part of the face, 0 = the mouth's
    m=np.zeros((BH,BW),np.float32); cv2.fillPoly(m,[np.int32(pt([(380,150),(760,150),(779,372),(780,440),(780,505),(745,528),(640,530),(520,533),(380,545)]))],1); return cv2.GaussianBlur(m,(0,0),4)
REG=region()
ONLY=np.zeros((BH,BW),np.float32); cv2.fillPoly(ONLY,[np.int32(pt([(452,318),(476,300),(530,296),(556,262),(556,232),(600,214),(680,212),(735,235),(764,300),(778,372),(800,400),(845,415),(845,520),(800,540),(792,735),(715,779),(672,781),(652,815),(626,895),(590,895),(560,842),(470,800),(392,745),(400,690),(436,610),(446,520),(420,470),(440,425),(455,380)]))],1); ONLY=cv2.GaussianBlur(ONLY,(0,0),3)[...,None]      # nothing outside his face ever changes: hair, ear, glasses arm stay
mix=lambda e:ss((e-.33)/.34)
def pair(a,b,me,ee,pts):                                           # both faces moved to the same in-between place, then changed over
    A=[s for s in STILL]+[p for p,_,_ in pts]; B=[s for s in STILL]+[p for _,p,_ in pts]; D=[s for s in STILL]+[tuple(np.add(p,np.multiply(np.subtract(r,p),me if k=='m' else ee))) for p,r,k in pts]
    w=(REG*mix(ee)+(1-REG)*mix(me))[...,None]; return move(box(a),pt(A),pt(D))*(1-w)+move(box(b),pt(B),pt(D))*w
LIPB=[(683.8,646),(659.6,647),(708,644),(656,678),(687,672),(718,672)]; LIPS=[(639,648),(727,641),(687,626.5),(718,626.5),(663,618),(704,607),(603,639),(751,625),(672,754),(601,737),(735.5,730),(765.5,655),(660,632)]
LIP={}                                                             # 6.90: the lower lip is not steady. frame -> px (source), two drawings only
for a,b in ((102,105),(109,111),(114,118)): LIP.update({f:1 for f in range(a,b)})
def key(f):
    if f<20: return ('k',0)
    if f<28: return ('01',round(ss((f-19)/9),4))
    if f<53: return ('k',1)
    if f<60: return ('12',round((f-52)/8,4))
    if f<70: return ('k',2)
    if f<88: me,ee=ss((f-69)/9),ss((f-78)/9); return ('k',3) if ee>=1 else ('23',round(me,4),round(ee,4))
    return ('lip',1) if LIP.get(f) else ('k',3)
@lru_cache(3)
def face(k):
    if k[0]=='k': return K(k[1])
    if k[0]=='01': o,p=K(0),pair(K(0),K(1),k[1],0,[(a,b,'m') for a,b in M01])
    if k[0]=='12': o,p=K(1),box(K(1))*(1-k[1])+box(K(2)).astype(np.float32)*k[1]
    if k[0]=='23': o,p=K(2),pair(K(2),K(3),k[1],k[2],[(a,b,'m') for a,b in M23]+[(a,b,'e') for a,b in E23])
    if k[0]=='lip': o=K(3); p=move(box(o),pt(STILL+LIPS+LIPB),pt(STILL+LIPS+[(x,y+(3.4 if y<660 else 2.2)) for x,y in LIPB]))
    r=o.copy(); fe=ONLY; r[BY:BY+BH,BX:BX+BW]=np.clip(box(o)*(1-fe)+p*fe,0,255).round(); return r
@lru_cache(1)
def cloth():                                                       # the old collar on the head drawings: taken out, the neck runs on under the new collar
    k=K(0).astype(int); b=((k[...,0]-k[...,2])>14)&(k[...,0]>95)&(np.arange(H)[:,None]>1100); n,l,s,_=cv2.connectedComponentsWithStats(cv2.morphologyEx(b.astype(np.uint8),cv2.MORPH_CLOSE,np.ones((9,9),np.uint8))); m=(l==1+np.argmax(s[1:,4])).astype(np.uint8)
    for i in range(1,n):
        if s[i,4]>250 and s[i,1]>1250: m[l==i]=1
    m=cv2.dilate(m,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(17,17))); m[1990:]=1; return m
@lru_cache(3)
def head(k):
    im=face(k); col,al=matte(im); c=cloth(); al=al*(1-c); sk=((im[...,2].astype(int)-im[...,0])>70)&(im[...,2]>170)&(c==0); sk[:1330]=0; sk=cv2.erode(sk.astype(np.uint8),np.ones((5,5),np.uint8))
    d,lab=cv2.distanceTransformWithLabels(1-sk,cv2.DIST_L2,5,labelType=cv2.DIST_LABEL_PIXEL); ys,xs=np.where(sk>0); lut=np.zeros((lab.max()+1,3),np.float32); lut[lab[ys,xs]]=im[ys,xs]
    un=((c>0)&(POLY>0)); col=np.where(un[...,None],lut[lab],col); al=np.where(un,1,al).astype(np.float32); al[1300:][POLY[1300:]==0]=np.where(np.arange(1300,H)[:,None]<1398,al[1300:],0)[POLY[1300:]==0]
    z=np.zeros((H,W),np.float32)
    for P in (NL[1:],NR[1:]): t=np.zeros((H,W),np.uint8); cv2.polylines(t,[np.int32(np.float64(P)*16)],False,255,4,cv2.LINE_AA,4); z=np.maximum(z,t/255.)
    z[:1285]=0; col=col*(1-z[...,None])+z[...,None]*np.float32([4,4,6]); al=np.maximum(al,z)
    fl=((im.max(2)>125)&(c==0)).astype(np.uint8); n,l,s,_=cv2.connectedComponentsWithStats(fl,connectivity=4); neck=np.zeros((H,W),np.uint8); ids=[i for i in set(l[1440:1470,700:760].ravel()) if i]; neck[np.isin(l,ids)]=1; neck=cv2.dilate(neck,np.ones((3,3),np.uint8))
    assert not neck[:1100].any(),'neck runs into the face'
    neck[1402:]=1; return col,al,np.maximum(neck,np.maximum(un,z>0)).astype(np.uint8)
NL=[(543,1262),(540,1275),(537,1290),(533,1310),(529,1330),(521,1350),(505,1372)]; NR=[(858,1378),(851,1393),(848,1407),(843,1425),(838,1443),(832,1457),(827,1472),(825,1487),(832,1502)]      # the two outlines of his neck
POLY=np.zeros((H,W),np.uint8); cv2.fillPoly(POLY,[np.int32(NL+[(500,1600),(850,1600)]+NR[::-1])],1)
def grey(a,k):                                                     # refs/door/grey.py on BGR: the blood leaves the skin, darker and cooler, never lighter
    B,G,Rr=a[...,0],a[...,1],a[...,2]; m=np.clip((Rr-B-35)/40,0,1)*np.clip((Rr-140)/40,0,1)*np.clip((G-85)/25,0,1); m=cv2.GaussianBlur(m,(0,0),1.2)[...,None]; Y=(a@np.array([.114,.587,.299],np.float32))[...,None]; g=Y+(a-Y)*(1-k); g=g*(1-.10*k)+np.array([5,0,-3],np.float32)*k*1.5; return np.clip(a+(g-a)*m,0,255)
KEND=.33; drain=lambda f:0. if f<70 else KEND*((f-69)/50)
rise=lambda f:LIFT*ss((f-18)/10)
@lru_cache(1)
def body(): b=cv2.imread(L+'body.png',-1).astype(np.float32); return b[...,:3],b[...,3]/255
@lru_cache(1)
def inside(): b=cv2.imread(L+'collar-inside.png',-1).astype(np.float32); return np.dstack([b[...,:3]*b[...,3:]/255,b[...,3]/255])
def figure(f):                                                     # premultiplied, plate size: inside of the collar, neck, body, head
    col,al,neck=head(key(f)); g=drain(f); bc,ba=body()
    if g: col=grey(col,g); bc=grey(bc,g)
    dy=rise(f); y0=int(np.floor(dy)); t=dy-y0; up=lambda P:P[y0:y0+H]*(1-t)+P[y0+1:y0+1+H]*t if t else P[y0:y0+H]
    over=lambda a,b:a+b*(1-a[...,3:]); o=np.dstack([col*al[...,None],al]); n=neck[...,None].astype(np.float32); return over(o*(1-n),over(up(np.dstack([bc*ba[...,None],ba])),over(o*n,up(inside()))))
@lru_cache(1)
def bg(): return cv2.imread(L+'bg.png').astype(np.float32)
CX,CY=.43,.29
def warpto(im,s,ox=0.,oy=0.,ow=2160):
    k=ow/W*s; oh=ow*16//9; return cv2.warpAffine(im,np.float32([[k,0,CX*ow*(1-s)-ox*k],[0,k,CY*oh*(1-s)-oy*k]]),(ow,oh),flags=cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE)
push=lambda f:1.0004+(1.06-1.0004)*f/(N-1)
DOOR=[.40,.315,.235,.16,.09,.03,-.03]
def frame(f,plain=False):
    if plain: o=figure(f); b=bg()[334:334+H,188:188+W]; return np.clip(b*(1-o[...,3:])+o[...,:3],0,255).round().astype(np.uint8)
    s=push(f); o=warpto(figure(f),s); b=warpto(bg(),1+(s-1)*.6,188.2,334.4); o=np.clip(b*(1-np.clip(o[...,3:],0,1))+o[...,:3],0,255); o=cv2.resize(o,(1080,1920),interpolation=cv2.INTER_AREA)
    if f<len(DOOR):                                                # the door leaf leaves over the left edge, out of focus
        x=np.arange(1080,dtype=np.float32); e=DOOR[f]*1080; a=1/(1+np.exp((x-e)/13)); c=np.float32([38,94,176])*(1-.20/(1+np.exp(-(x-e+58)/12)))[:,None]; o=o*(1-a[None,:,None])+c[None]*a[None,:,None]
    return np.clip(o,0,255).round().astype(np.uint8)
if __name__=='__main__':
    m,C=sys.argv[1:3]
    if m=='frames':
        os.makedirs(C,exist_ok=True)
        for f in range(int(sys.argv[3]),int(sys.argv[4])): cv2.imwrite(f'{C}/{f:04d}.png',frame(f),[cv2.IMWRITE_PNG_COMPRESSION,1])
    elif m=='still': cv2.imwrite(C,frame(int(sys.argv[3]),True))
    else:
        o=sys.argv[3]; assert not os.path.exists(o),'never overwrite: '+o
        subprocess.run(['ffmpeg','-v','error','-threads','3','-framerate','30','-i',f'{C}/%04d.png','-frames:v',str(N),'-vf','scale=out_color_matrix=bt709:in_range=pc:out_range=tv:flags=lanczos+accurate_rnd+full_chroma_int+full_chroma_inp','-c:v','libx264','-preset','slow','-crf','14','-threads','3','-pix_fmt','yuv420p','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709',o],check=True)
