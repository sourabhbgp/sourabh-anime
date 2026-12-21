"""S6-4a round 2, his face close: 120 frames (scene s6-r4 13.50 to 17.50), 1080x1920, 30 fps, silent. Run from the reel folder:
  build.py frames CACHE a b | build.py encode CACHE OUT | build.py still OUT.png f     (still = one finished frame at 2x)
Every frame = hall + cloth behind the neck + neck + cloth + locked head; only his features change, moved point to point between approved faces.
Source px = the approved 1254 px pictures; plate = 2 plate px per source px (layers-r2)."""
import os,sys,subprocess,numpy as np,cv2
sys.path.insert(0,'board/work-s6-4'); from layers_r2 import matte,FACE
from functools import lru_cache
cv2.setNumThreads(1); L='board/work-s6-4/layers-r2/'
W,H,N=2508,2840,120; LIFT=44; BX,BY,BW,BH=640,280,1400,1340                    # shoulders up: 22 source px; the box of his features on the plate
def pt(P): return [(x*2-BX,y*2-BY) for x,y in P]
ss=lambda t:(lambda t:t*t*(3-2*t))(min(1,max(0,t)))
def solve(src,dst):                                                # thin-plate: for each point of the new picture, where to read
    s,d=np.float64(src),np.float64(dst); U=lambda r:np.where(r>0,.5*r*np.log(r+1e-12),0); n=len(d); K=U(((d[:,None]-d[None])**2).sum(-1))+np.eye(n)*1e-2; P=np.c_[np.ones(n),d]; A=np.zeros((n+3,n+3)); A[:n,:n]=K; A[:n,n:]=P; A[n:,:n]=P.T
    c=np.linalg.solve(A,np.r_[s-d,np.zeros((3,2))]); st=10; gx,gy=np.meshgrid(np.arange(0,BW+st,st),np.arange(0,BH+st,st)); g=np.c_[gx.ravel(),gy.ravel()].astype(float); v=(U(((g[:,None]-d[None])**2).sum(-1))@c[:n]+np.c_[np.ones(len(g)),g]@c[n:]).reshape(gx.shape+(2,)).astype(np.float32)
    yy,xx=np.mgrid[0:BH,0:BW].astype(np.float32); m=cv2.remap(v,xx/st,yy/st,cv2.INTER_LINEAR); return xx+m[...,0],yy+m[...,1]
def rm(im,x,y): return cv2.remap(im,x,y,cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE).astype(np.float32)
def move(im,src,dst): return rm(im,*solve(src,dst))
@lru_cache(8)
def K(i): return cv2.imread(f'{L}K{i}.png')
box=lambda im:im[BY:BY+BH,BX:BX+BW]
# ---- points (source px): the same spot in the two pictures. Third column: m = goes with the mouth, e = goes with the eyes
STILL=[(781,440),(795,440),(783,421),(740,424),(770,420.5),(548,437),(553,436.5),(531,455),(533,480),(540,508),(555,522),(585,526),(620,523),(650,512),(662,490),(664,460),(655,440),(630,432),(600,430),(565,434),(540,441),(690,446),(708,440),(725,427),(755,421),(800,420),(824,432),(822,470),(815,495),(795,506),(755,513),(735,509),(500,456),(455,450),(572,433),(585,431),(610,430),(620,430.5),(642,434),(650,437),(660,449),(712,573),(395,300),(395,520),(430,640),(470,640),(480,560),(440,400),(560,205),(700,205),(765,320),(840,300),(850,560),(850,700),(700,800),(560,850),(470,790)]
NOSE=[(648,545),(742,547),(690,570)]
M01=[(p,p) for p in NOSE]+[((601,607.6),(605,609)),((736,607.6),(738,602.4)),((677,631),(682.8,639)),((677,621.6),(679,621)),((637.6,624),(641,629)),((716,624),(719,628)),((657,652.5),(659,659)),((685,655),(686,664)),((713,648.5),(718,656)),((665.7,739.4),(669.6,748)),((741,694.5),(742.6,697)),((716,728),(723,734)),((564.7,708.6),(563,711)),((581,601),(581,601)),((571,588),(571,588)),((588,569),(588,569)),((627.6,565.5),(627.6,565.5)),((755,557.6),(755,557.6)),((768,576.5),(768,576.5)),((757,591),(757,591)),((791,530),(791,530)),((781,605),(781,605))]
M23=[((581,600.7),(602.8,639.3)),((570.7,588.6),(590.7,626.5)),((588,569),(613,592)),((627.6,565.5),(647.6,576.5)),((755,557.6),(735.5,573)),((768,576.5),(760,606)),((757,591),(751,625.5)),((707,603.4),(704.5,607.6)),((662,609),(663,618)),((613.8,606),(628.6,628)),((610,614.5),(639,648)),((738,602.4),(727,641)),((679,621),(687,626.5)),((682.8,639),(683.8,646)),((641,629),(659.6,647)),((719,628),(708,644)),((720.7,619.6),(718,626.5)),((659,659),(656,678)),((686,664),(687,672)),((718,656),(718,672)),((781,605),(776,605)),((759,655),(765.5,655)),((746,705),(746,705)),((733,730),(735.5,730)),((672,748),(672,754)),((600,735),(601,737)),((550,706),(550,708)),((791,530),(785.5,530)),((789.5,505),(785,505)),((784,480),(781,480)),((781,455),(780.5,455)),((790,560),(783.5,560)),((786,590),(779,590)),((648,545),(650,547)),((742,547),(740.5,549)),((690,570),(693,571))]
E23=[((506,438),(507,423)),((530,414),(530,404)),((565,396),(565,390)),((600,388),(600,383)),((625,387),(630,375)),((645,408),(645,391)),((610,407),(610,398)),((560,414),(560,406)),((525,430),(525,413)),((706,403),(705,398)),((712,386),(700,376)),((735,380),(735,382)),((760,381),(765,384)),((775,400),(778,401)),((745,398),(745,397)),
 ((550,472),(549,467)),((575,460),(575,447)),((605,450),(608,436)),((628,456),(630,445)),((636,467),(634,461)),((631,473),(632,470)),((610,482),(613,484)),((590,484),(595,488)),((565,480),(568,482)),((610,466),(609,462)),((595,466),(594,462)),((627,466),(625,462)),((610,482.5),(609,479)),
 ((716,470),(718,468)),((712,462),(716,452)),((735,445),(730,438)),((750,441),(749,432)),((768,447),(770,441)),((766,465),(767,465)),((750,474),(747,478)),((725,470),(728,474)),((750,457),(748,455)),((737,457),(736,455)),((762,457),(760,455)),((655,481),(657,479))]
def region():                                                      # 1 = the eyes' part of the face, 0 = the mouth's
    m=np.zeros((BH,BW),np.float32); cv2.fillPoly(m,[np.int32(pt([(380,150),(760,150),(779,372),(780,440),(780,505),(745,528),(640,530),(520,533),(380,545)]))],1); return cv2.GaussianBlur(m,(0,0),6)
REG=region()
mix=lambda e:1. if e>=.5 else 0.                                      # one drawing at a time: at the half way one clean drawing gives way to the next, never two on top of each other
E12=[((506.5,434),(506,438)),((531,410.5),(530,414)),((566,394),(565,396)),((599.5,386.5),(600,388)),((625,385.5),(625,387)),((608,404.5),(610,407)),((558.5,411),(560,414)),((524.5,426.5),(525,430)),((706.5,398.5),(706,403)),((712,383),(712,386)),((732.5,377.5),(735,380)),((759.5,379),(760,381)),((774.5,398),(775,400)),((744,394.5),(745,398))]     # the brows come down a little as the smile leaves his eyes
def ring():                                                        # his glasses: always the locked pair, never bent by a moving lid
    m=np.zeros((BH,BW),np.float32)
    for P in ([(531,455),(533,480),(540,508),(555,522),(585,526),(620,523),(650,512),(662,490),(664,460),(655,440),(630,432),(600,430),(565,434),(540,441)],[(708,440),(725,427),(755,421),(800,420),(824,432),(822,470),(815,495),(795,506),(755,513),(735,509),(716,490),(708,465)]): cv2.polylines(m,[np.int32(pt(P))],True,1,17)
    for P in ([(664,456),(678,448),(690,446),(708,446)],[(395,440),(455,450),(531,458)]): cv2.polylines(m,[np.int32(pt(P))],False,1,24)
    z=np.zeros_like(m); cv2.fillPoly(z,[np.int32(pt([(380,400),(764,400),(764,452),(700,462),(672,470),(560,476),(380,470)]))],1); return (cv2.GaussianBlur(m,(0,0),2)*cv2.GaussianBlur(z,(0,0),6))[...,None]          # only their upper half: below, cheek and nose lines cross them
RING=ring()
def pair(a,b,me,ee,pts,w=None):                                           # both faces moved to the same in-between place, then changed over
    A=STILL+[p for p,_,_ in pts]; B=STILL+[p for _,p,_ in pts]; D=STILL+[tuple(np.add(p,np.multiply(np.subtract(r,p),me if k=='m' else ee))) for p,r,k in pts]
    w=(REG*mix(ee)+(1-REG)*mix(me))[...,None] if w is None else w; o=move(box(a),pt(A),pt(D))*(1-w)+move(box(b),pt(B),pt(D))*w; g=REG[...,None]*(ee>=.5); return o*(1-RING)+(box(a)*(1-g)+box(b)*g)*RING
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
@lru_cache(2)
def face(k):
    if k[0]=='k': return box(K(k[1])).astype(np.float32)
    if k[0]=='01': return pair(K(0),K(1),k[1],0,[(a,b,'m') for a,b in M01])
    if k[0]=='12': return pair(K(1),K(2),0,k[1],[(a,b,'e') for a,b in E12],k[1])
    if k[0]=='23': return pair(K(2),K(3),k[1],k[2],[(a,b,'m') for a,b in M23]+[(a,b,'e') for a,b in E23])
    if k[0]=='lip': return move(box(K(3)),pt(STILL+LIPS+LIPB),pt(STILL+LIPS+[(x,y+(2.6 if y<660 else 1.7)) for x,y in LIPB]))
def grey(a,k):                                                     # refs/door/grey.py on BGR: the blood leaves the skin, darker and cooler, never lighter
    B,G_,Rr=a[...,0],a[...,1],a[...,2]; m=np.clip((Rr-B-35)/40,0,1)*np.clip((Rr-140)/40,0,1)*np.clip((G_-85)/25,0,1); m=cv2.GaussianBlur(m,(0,0),1.6)[...,None]; Y=(a@np.array([.114,.587,.299],np.float32))[...,None]; g=Y+(a-Y)*(1-k); g=g*(1-.10*k)+np.array([5,0,-3],np.float32)*k*1.5; return np.clip(a+(g-a)*m,0,255)
KEND=.33; drain=lambda f:0. if f<70 else KEND*((f-69)/50)
rise=lambda f:LIFT*ss((f-18)/10)
ONLY=np.zeros((BH,BW),np.float32); cv2.fillPoly(ONLY,[np.int32(pt(FACE))],1); ONLY=cv2.GaussianBlur(ONLY,(0,0),4)[...,None]      # nothing outside his face ever changes: hair, ear, glasses arm stay
@lru_cache(1)
def core(): return cv2.imread(L+'neck-core.png',0).astype(np.float32)[...,None]/255          # the neck's skin comes from the same drawing as the face: one shadow
@lru_cache(1)
def headmask(): return cv2.imread(L+'head-mask.png',0).astype(np.float32)/255
@lru_cache(3)
def head(k):                                                       # cut out anew for every drawing: his cheek and chin move with the mouth
    o=K(0).astype(np.float32); o[BY:BY+BH,BX:BX+BW]=box(o)*(1-ONLY)+face(k)*ONLY; c,a=matte(o.clip(0,255).round().astype(np.uint8)); a=a*headmask(); p=lambda v:np.concatenate([v,np.zeros((H-W,)+v.shape[1:],np.float32)]); n=lay('neck')[0].copy(); n[:W]=n[:W]*(1-core())+o*core(); return p(c),p(a)[...,None],n
@lru_cache(8)
def lay(n): p=cv2.imread(f'{L}{n}.png',-1).astype(np.float32); return p[...,:3],p[...,3:]/255
over=lambda a,b:a+b*(1-a[...,3:]); pm=lambda c,a:np.dstack([c*a,a])
@lru_cache(1)
def clothes(): return tuple(pm(*lay(n)) for n in ('cloth-under','cloth-front'))
def figure(f):                                                     # premultiplied, plate size
    g=drain(f); hc,ha,nc=head(key(f)); na=lay('neck')[1]
    if g: hc=grey(hc,g); nc=grey(nc,g)
    dy=rise(f); y0=int(dy); t=dy-y0; sh=lambda P:np.concatenate([P[y0:],np.repeat(P[-1:],y0,0)]); up=lambda P:sh(P) if t==0 else sh(P)*(1-t)+np.concatenate([P[y0+1:],np.repeat(P[-1:],y0+1,0)])*t; u,c=clothes()
    return over(pm(hc,ha),over(up(c),over(pm(nc,na),up(u))))
@lru_cache(1)
def bg(): return cv2.imread(L+'bg.png').astype(np.float32)
# ---- camera: z = frame px (of 1080) per source px; his face from the ear's front edge (432) to the far cheek (792), his eyes (627, 463) and the left hair edge (198) say where
FACEW=360.; Z0,Z1=.42*1080/FACEW,.474*1080/FACEW
def cam(f):
    t=f/(N-1); z=Z0+(Z1-Z0)*t; u=(1/z-1/Z0)/(1/Z1-1/Z0)               # a fixed point of the picture: straight, even push
    ax=lambda z,m:198-m/z; ay=lambda z,e:463-e*1920/z; x0=ax(Z0,108)*(1-u)+ax(Z1,72)*u; y0=ay(Z0,.398)*(1-u)+ay(Z1,.382)*u; return z,x0,y0
def frame(f,big=False):
    z,x0,y0=cam(f); k=z; ow,oh=2160,3840                              # plate 2/source px, picture 2x: k plate->picture = z*2/2
    o=cv2.warpAffine(figure(f),np.float32([[k,0,-x0*2*k],[0,k,-y0*2*k]]),(ow,oh),flags=cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE); s=(1+(z/Z0-1)*.55)*1.62; b=cv2.warpAffine(bg(),np.float32([[s*.76,0,1000-1240*s*.76],[0,s,1450-1180*s]]),(ow,oh),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE)
    a=np.clip(o[...,3:],0,1); o=np.clip(b*(1-a)+o[...,:3],0,255)
    return np.clip(o if big else cv2.resize(o,(1080,1920),interpolation=cv2.INTER_AREA),0,255).round().astype(np.uint8)
if __name__=='__main__':
    m,C=sys.argv[1:3]
    if m=='frames':
        os.makedirs(C,exist_ok=True)
        for f in range(int(sys.argv[3]),int(sys.argv[4])): cv2.imwrite(f'{C}/{f:04d}.png',frame(f),[cv2.IMWRITE_PNG_COMPRESSION,1])
    elif m=='still': cv2.imwrite(C,frame(int(sys.argv[3]),True))
    else:
        o=sys.argv[3]; assert not os.path.exists(o),'never overwrite: '+o
        subprocess.run(['ffmpeg','-v','error','-threads','3','-framerate','30','-i',f'{C}/%04d.png','-frames:v',str(N),'-vf','scale=out_color_matrix=bt709:in_range=pc:out_range=tv:flags=lanczos+accurate_rnd+full_chroma_int+full_chroma_inp','-c:v','libx264','-preset','slow','-crf','14','-threads','3','-pix_fmt','yuv420p','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709',o],check=True)
