"""S6-4b, the last picture: 78 frames (scene s6-r4 20.10 to 22.70), 1080x1920, 30 fps, silent. Run from the reel folder:
  build.py frames CACHE a b | build.py encode CACHE OUT n | build.py still OUT.png f
Same picture as S6-4a (video/s6face-r2/work/build.py: layers, camera, colour); new: the key drawings P5, P6, PD (board/work-s6-4b/prep.py), moved point to point; jaw outline moves with the mouth."""
import os,sys,subprocess,numpy as np,cv2
from functools import lru_cache
sys.path.insert(0,'video/s6last/work'); import a4 as A                  # a4.py = a frozen copy of the build of S6-4a
N=78; D4='board/work-s6-4b/'; BX,BY,BW,BH,H,W=A.BX,A.BY,A.BW,A.BH,A.H,A.W; pt,ss=A.pt,A.ss
@lru_cache(3)
def P(k): return cv2.imread(f'{D4}c/P{k}.png',-1)[BY:BY+BH,BX:BX+BW].astype(np.float32)
# ---- the same spot in the three drawings (source px): 5 grey face, 6 lips pressed, D the last face. Group: m = mouth, jaw, folds; e = brows, lids
T=[('m',a,b,c) for a,b,c in (
 ((550,721),(550,703),(550,732)),((580,739),(580,716),(580,748)),((600,748),(600,726),(600,757)),((620,754),(620,734),(620,763)),((640,757),(640,739),(640,767)),((665,756),(665,740),(665,769)),((690,754.5),(690,738),(690,766)),((712,748),(712,734),(712,759.5)),((722,735),(728,724),(730,741)),((730,718),(740,702),(740,718)),((743,696),(752,684),(750,693)),((757,658),(765,658),(762,658)),((766,628),(772,630),(769,630)),((775,595),(777,595),(776,595)),((783,560),(782,562),(782,562)),
 ((612,662),(600,634),(607,662)),((626,642),(620,625),(620,634)),((660,622),(655,616),(655,621)),((690,621),(690,614),(690,618)),((722,624),(722,616),(722,622)),((727,640),(740,627),(738,650)),                     # upper edge of the opening
 ((614,665),(601,638),(615,679)),((640,655),(620,630),(640,671.5)),((662,649),(655,620),(665,666.5)),((690,647.5),(690,618),(690,665)),((712,652),(720,620),(713,668)),((727,659),(741,631),(728,672.5)),                     # lower edge
 ((597,650),(593,641),(598,652)),((593,618),(589,610),(596,622)),((607,592),(605,591),(608,595)),((628,578),(628,578),(628,581)),((645,572),(645,571),(645,572)),((703,603),(703,604),(703,612)),((753,614),(760,611),(757,612)),((746,636),(748,632),(748,642)),((755,595),(757,592),(756,595)),     # moustache
 ((638,545),(642,548),(642,548)),((745,545),(745,547),(744,545)),((708,570),(710,573),(707,576)),((662,562),(663,564),(664,566)),
 ((632,540),(630,545),(635,545)),((610,575),(605,573),(610,580)),((590,612),(585,600),(590,605)),((577,650),(573,625),(573,640)),((575,680),(571,640),(568,670)),((583,705),(579,663),(574,699)),((758,585),(758,590),(757,590)),((760,628),(759,640),(762,620)),
 ((655,720),(660,695),(660,728)))]
T+=[('u',a,b,c) for a,b,c in (((645,680),(650,655),(645,692)),((682,671),(690,650),(685,686)),((712,678),(720,660),(715,690)))]          # the fold under his lip
T+=[('e',a,b,c) for a,b,c in (
 ((508,437),(504,438),(505,440)),((560,398),(560,392),(560,411)),((600,380),(600,376),(600,389)),((620,370),(620,365),(620,379)),((643,353),(638,350),(645,359)),((648,377),(637,382),(647,390)),((620,397),(620,395),(620,405)),((600,405),(600,405),(600,413)),((560,416),(560,413),(560,426)),
 ((701,355),(692,350),(699,362)),((709,386),(702,384),(706,394)),((720,372),(720,370),(720,377)),((720,393),(720,394),(720,402)),((740,384),(740,379),(740,393)),((740,406),(740,401),(740,411)),((777,462),(776,462),(779,462)),((784,490),(783.6,490),(784,490)),
 ((547,478.6),(543,474),(547,475)),((605,439),(605,438.5),(605,437.5)),((575,452),(575,450),(575,449)),((631,476),(634,478),(634,477)),((597,483),(597,488),(597,489)),((570,480),(568,484),(570,485)),
 ((717,472),(718,472),(713,472)),((746,433),(747,433),(744.5,434.5)),((767,466),(773,464.5),(768.4,472)),((745,475),(745,477),(740,480)),
 ((667,355),(654,358),(663,345)),((683,355),(678,355),(674,345)))]
PUP=[(610.5,465.5),(594,466),(627,466),(610.5,449),(610.5,481),(748,457.5),(736,457.5),(760,457.5)]                     # never moves
LOW={(550,721):.25,(580,739):.5,(600,748):.75,(757,658):.35,(743,696):.7}                                                # how much of a tremble of the jaw a point takes
JAW=[(620,754),(640,757),(665,756),(690,754.5),(712,748),(722,735),(730,718),(614,665),(640,655),(662,649),(690,647.5),(712,652),(727,659),(645,680),(682,671),(712,678),(655,720)]
IX={'5':1,'6':2,'D':3}
REG=np.zeros((BH,BW),np.float32); cv2.fillPoly(REG,[np.int32(pt([(380,150),(760,150),(779,372),(780,440),(780,505),(745,526),(640,530),(520,535),(380,545)]))],1); REG=cv2.GaussianBlur(REG,(0,0),6)
def drawing(k):
    """k = (a, b, mouth 0..1, eyes 0..1, where the mouth changes over, jaw px): both drawings led to one in-between place, then a gives way to b"""
    a,b,me,ee,s0,j=k; i,n=IX[a],IX[b]; S=A.STILL+PUP; src=[t[i] for t in T]; dst=[t[n] for t in T]
    at=[(p[0]+(q[0]-p[0])*(me if t[0]!='e' else ee),p[1]+(q[1]-p[1])*(me if t[0]!='e' else ee)+j*(LOW.get(t[1],1. if t[1] in JAW else 0.) if t[0]!='e' else 0)) for t,p,q in zip(T,src,dst)]
    S=[s for s in S if s not in ((712,573),(700,800),(560,850),(470,790),(480,560),(470,640),(430,640))]+[(430,640),(470,600),(470,640),(700,820),(560,850),(470,800),(840,700)]
    X=A.move(P(a),pt(S+src),pt(S+at)) if me<1 or ee<1 else None
    if me==0 and ee==0: return X
    if b=='D': u=[i for i,t in enumerate(T) if t[0]!='u' or a=='D']; dst,ay=[dst[i] for i in u],[at[i] for i in u]
    else: ay=at
    Y=A.move(P(b),pt(S+dst),pt(S+ay))
    if X is None: return Y
    w=(REG*(ee>=.5)+(1-REG)*(me>=s0))[...,None]; return X*(1-w)+Y*w            # one drawing at a time: the change falls between two frames
# ---- timing. 0 = scene 20.10
def ease(f,a,b): return ss((f-a)/(b-a))
TREM={9:1,10:1,13:1.4,14:1.4,15:.5,18:1.2,19:1.2}                                                                        # step 5: the jaw is not steady (source px)
SH=np.random.default_rng(16)
RX=SH.permutation(np.r_[np.linspace(-1,1,10)]); 
def shake(f):                                                      # the whole man, frames 50 to 77: irregular, more each time. px of 1080
    if f<50: return 0.,0.,0.
    g=((f-49)/28)**1.3; x=(np.sin(f*2.45)+.55*np.sin(f*1.31+1)+.35*np.sin(f*3.9+2))/1.5; y=(np.sin(f*2.05+.7)+.5*np.sin(f*3.3+2.2))/1.5
    j=(np.sin(f*2.8+.4)+.6*np.sin(f*1.7))/1.6
    if f==77: x,y,j=.6,1.,1.
    return 2.6*g*x,2.2*g*y,(1.+2.2*g)*max(-.35,j)*min(1,(f-49)/6)
def key(f):
    if f<21: return ('5','6',0.,0.,0.55,TREM.get(f,0.))
    if f<29: return ('5','6',round(ease(f,20,28),4),round(ease(f,20,28),4),0.55,0.)                                   # the lips come together
    if f<33: return ('6','6',0.,0.,0.,0.)                                                                              # and press
    if f<39: return ('6','D',round(.3*ease(f,32,38),4),0.,0.2,0.)                                                  # part, a little: no voice
    if f<42: return ('6','D',.3,0.,0.2,0.)
    if f<50: return ('6','D',round(.3+.7*ease(f,41,49),4),round(ease(f,41,49),4),0.2,0.)                          # the jaw drops
    return ('D','D',0.,0.,0.,round(shake(f)[2],2))
drain=lambda f:.5+.05*ease(f,41,49)
lean=lambda f:0. if f<42 else 9.*((f-41)/36)**1.2
@lru_cache(2)
def head(k):
    q=drawing(k); on=A.ONLY; o=A.K(0).astype(np.float32); o[BY:BY+BH,BX:BX+BW]=A.box(o)*(1-on)+q[...,:3]*on; c,a=A.matte(o.clip(0,255).round().astype(np.uint8))
    m=A.headmask().copy(); m[BY:BY+BH,BX:BX+BW]=np.clip(q[...,3]/255,0,1); a=a*m; p=lambda v:np.concatenate([v,np.zeros((H-W,)+v.shape[1:],np.float32)]); return p(c),p(a)[...,None]
@lru_cache(1)
def neck(): p=cv2.imread(D4+'neck.png',-1).astype(np.float32); return p[...,:3],p[...,3:]/255
@lru_cache(1)
def cloths():
    y0=A.LIFT; up=lambda Q:np.concatenate([Q[y0:],np.repeat(Q[-1:],y0,0)]); return tuple(up(c) for c in A.clothes())
def figure(f): g=drain(f); hc,ha=head(key(f)); nc,na=neck(); u,c=cloths(); return A.over(A.pm(A.grey(hc,g),ha),A.over(c,A.over(A.pm(A.grey(nc,g),na),u)))
# ---- camera: starts 2 percent closer than S6-4a ends, 7 percent more by the last frame, one straight even push, never eased
Z0,Z1=A.Z1*1.02,A.Z1*1.02*1.07
def cam(f):
    t=f/(N-1); z=Z0+(Z1-Z0)*t; u=(1/z-1/Z0)/(1/Z1-1/Z0); ax=lambda z,m:198-m/z; ay=lambda z,e:463-e*1920/z; return z,ax(Z0,66)*(1-u)+ax(Z1,38)*u,ay(Z0,.380)*(1-u)+ay(Z1,.372)*u
def frame(f,big=False,drop=0.):
    z,x0,y0=cam(f); k=z; ow,oh=2160,3840; sx,sy,_=shake(f); sx+=lean(f)
    o=cv2.warpAffine(figure(f),np.float32([[k,0,-x0*2*k+2*sx],[0,k,-y0*2*k+2*sy+drop*oh]]),(ow,oh),flags=cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE); s=(1+(z/A.Z0-1)*.55)*1.62
    b=cv2.warpAffine(A.bg(),np.float32([[s*.76,0,1000-1240*s*.76],[0,s,1450-1180*s]]),(ow,oh),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE)
    a=np.clip(o[...,3:],0,1); o=np.clip(b*(1-a)+o[...,:3],0,255); return np.clip(o if big else cv2.resize(o,(1080,1920),interpolation=cv2.INTER_AREA),0,255).round().astype(np.uint8)
FALL={73:0.,74:.01,75:.03,76:.06,77:.10}
if __name__=='__main__':
    m,C=sys.argv[1:3]
    if m in('frames','fall'):
        os.makedirs(C,exist_ok=True)
        for f in range(int(sys.argv[3]),int(sys.argv[4])): cv2.imwrite(f'{C}/{f:04d}.png',frame(f,drop=FALL.get(f,0.) if m=='fall' else 0.),[cv2.IMWRITE_PNG_COMPRESSION,1])
    elif m=='still': cv2.imwrite(C,frame(int(sys.argv[3])))
    else:
        o=sys.argv[3]; assert not os.path.exists(o),'never overwrite: '+o
        subprocess.run(['ffmpeg','-v','error','-threads','3','-framerate','30','-i',f'{C}/%04d.png','-frames:v',str(N),'-vf','scale=out_color_matrix=bt709:in_range=pc:out_range=tv:flags=lanczos+accurate_rnd+full_chroma_int+full_chroma_inp','-c:v','libx264','-preset','slow','-crf','14','-threads','3','-pix_fmt','yuv420p','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709',o],check=True)
