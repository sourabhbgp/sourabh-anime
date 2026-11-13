"""S1-17 (WIDE-N, 4.5 s): GIF approach. Motion guide = ChatGPT GIF (32 frames, gif/guide2.gif); each frame redrawn by Codex
as an in-place edit of K17b on gen-W (a 1.6x crop of the master). Here: each drawing registered on the plate, Amma cut as
one whole cel (difference from the plate, drawn wall shadows left out), cels swapped on the timeline; a soft floor shadow in
code follows her feet. Upright drawings are brought to one standing height by scaling the WHOLE cel about its feet."""
import sys, json; sys.path.insert(0,'prod/cuts/g2'); import comp, lib
import numpy as np
from PIL import Image
from scipy import ndimage as ndi
D='prod/cuts/S1-17/'; A=comp.assets('S1-17')
N=lib.load('prod/cuts/g2/plates/gen-W.png'); H,W=N.shape[:2]
lib.save(lib.load('prod/cuts/g2/plates/WIDE-N-2x.png'),A+'/plate.jpg',95)
GX,GY,GS=1200,360,2090/1672
ST=[(100,100,800,560),(820,60,960,200),(1500,150,1660,700),(60,760,300,870)]
region=lib.box((440,0,1640,941),N.shape)      # fix round 1: no hard exclusion boxes (they clipped the standing head)
E=lib.load(D+'EMPTY17.png',(W,H)); E,_=lib.register(E,N,ST); E=lib.calib(E,N,ST); BULB=lib.box((800,0,1000,230),N.shape)>0.5
LOW=lib.box((0,785,1672,941),N.shape)>0.5
SRC={'F22':'F22n','F23':'F23n'}                    # fix round 1: redrawn with one plate
names=['K17b']+['F%02d'%i for i in range(2,33)]
# Cel mattes: open-source anime matting (rembg, model isnet-anime; rb.py) on each drawing, then cleaned: bulb zone out,
# holes filled, largest piece only. (Difference mattes failed here: every edit redraws wall shadow, mat and door a little.)
info={}; chk=[]; XS={}
for n in names:
    src=SRC.get(n,n); X=lib.load(D+src+'.png',(W,H)); X,sh=lib.register(X,N,ST); X=lib.calib(X,N,ST)
    r=np.asarray(Image.open(D+'rb-%s.png'%src).convert('L'),np.float32)/255; r=ndi.shift(r,(sh[1],sh[0]),order=1)
    same=lib.dm(X,E)        # what equals the empty drawing is background, not her: the bulb beside her head, the mat under her feet
    notfig=(BULB&(same<45)&(lib.lum(E)>140))|(LOW&(same<(34 if n in ('F28','F29','F30','F31','F32') else 13)))   # fix round 2 (R1): the last walk drawings carried a sliver of mat edge under her feet
    if n in ('F30','F31','F32'): notfig|=LOW&(lib.lum(lib.blur(X,2.5))<78)      # and the dark mat-border patch between her feet (thin ink lines come back in the closing)
    c=(r>0.35)&(region>0.5)&~notfig; c=ndi.binary_fill_holes(ndi.binary_closing(c,iterations=3))&~ndi.binary_dilation(notfig&BULB,iterations=2); c=ndi.binary_opening(c,iterations=2)
    lab,k=ndi.label(c); c=lab==1+int(np.argmax(ndi.sum(c,lab,range(1,k+1))))
    m=np.clip(ndi.gaussian_filter(c.astype(np.float32),1.2),0,1)
    lib.save(lib.mix(N,X,m),D+'tmp.png'); lib.esrgan(D+'tmp.png',D+'tmp-2x.png'); U=lib.load(D+'tmp-2x.png')
    m2=np.asarray(Image.fromarray((m*255).astype(np.uint8)).resize((2*W,2*H),Image.BICUBIC),np.float32)/255
    b=lib.bbox(m2); lib.rgba(U,m2,b,A+'/%s.png'%n)
    ys,xs=np.where(m>0.5); y1=ys.max(); fx=xs[ys>y1-25]; info[n]={'b':[v/2 for v in b],'top':int(ys.min()),'bot':int(y1),'fx':float((fx.min()+fx.max())/2),'cx':float(xs.mean()),'sh':[round(v,2) for v in sh]}
    chk.append((n,lib.mix(np.full_like(N,[255,0,255]),lib.mix(N,X,m),m)))
json.dump(info,open(D+"cels.json","w"))
lib.sheet(chk,(470,40,1570,905),0.3,8,D+'chk-mattes.jpg')
# ---- composite ----
HT=640.0                                             # standing height in gen px = 0.93 of the doorway (as K19 in S1-19)
hs=[info['F%02d'%i]['bot']-info['F%02d'%i]['top'] for i in range(16,25)]; S0=HT/float(np.median(hs)); print('rise scale %.3f'%S0)
imgs={}; place={}
for k,n in enumerate(names):
    i=k+1; v=info[n]; h=v['bot']-v['top']
    s=S0 if i<=24 else min(1.0,max(S0*0.94,HT*0.97/h))                 # walking drawings: each to the same height (stride dips 3%)
    ax,ay=v['fx'],v['bot']; dx=0.0; dy=0.0
    if i>=22:                                    # fix round 1: she ends IN the door opening (centre 1240, feet at the sill line), a touch smaller (further back)
        u=min(1.0,(i-21)/10.0); w2=min(1.0,max(0.0,(i-26)/5.0)); s*=1-0.045*w2      # fix round 2: F31 is the last drawing (F32 stood on a drawn mat piece), so the path ends on F31
        want=791+(1240-791)*u; dx=want-(ax+(v['cx']-ax)*s); dy=(862-58*w2)-ay
    b=v['b']; x=ax+(b[0]-ax)*s+dx; y=ay+(b[1]-ay)*s+dy
    imgs[n]=[n+'.png',GX+x*GS,GY+y*GS,(b[2]-b[0])*s*GS,(b[3]-b[1])*s*GS]; place[n]=(GX+(ax+dx)*GS,GY+(ay+dy)*GS,s)
holds=[('K17b',14)]+[('F%02d'%i,h) for i,h in zip(range(2,18),[5,5,4,4,4,4,4,3,3,3,3,3,3,3,3,4])]+[('F%02d'%i,h) for i,h in zip(range(18,32),[2,2,2,2,3,2,2,3,3,2,3,3,2,5])]   # F18 to F31; F31 held 5 f as she stops in the doorway
frames=[]; f=0
for n,h in holds: frames.append([f,n]); f+=h
print('frames used',f)
# soft floor shadow under her feet (code), following the drawings
sh=Image.new('RGBA',(360,70),(0,0,0,0)); a=np.zeros((70,360),np.float32); yy,xx=np.mgrid[0:70,0:360]; a=np.clip(1-((xx-180)/170.0)**2-((yy-35)/30.0)**2,0,1)**0.8*150
Image.fromarray(np.dstack([np.zeros((70,360,3),np.uint8)+np.array([20,10,4],np.uint8),a.astype(np.uint8)]),'RGBA').save(A+'/fshadow.png')
sl=[]
for (fr,n) in frames:
    px,py,s=place[n]; w=(info[n]['b'][2]-info[n]['b'][0])*s*GS*0.8
    sl+= [[fr,px-200,py-38],[fr+0.999,px-200,py-38]]
C={'dur':4.5,'iw':3344,'ih':1882,'plate':'plate.jpg','cam':[[0,1.0*1.012,0.5,0.5],[4.5,1.06*1.012,0.525,0.5,'lin']],
   'seqs':[{'id':'fsh','imgs':{'s':['fshadow.png',0,0,400,76]},'frames':[[0,'s']],'slide':sl},
           {'id':'amma','imgs':imgs,'frames':frames}],
   'glow':[2320,524,540,0.085],'moths':[[2300,470,60,35,0.0,24],[2380,455,50,40,2.4,20]],'dust':[1700,500,3000,1400,6]}
comp.build('S1-17',C)
if '--render' in sys.argv: comp.render('S1-17')
