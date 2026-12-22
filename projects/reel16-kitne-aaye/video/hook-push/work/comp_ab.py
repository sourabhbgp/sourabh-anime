"""Shot 1 (pull, push, stumble): every whole drawing put on ONE locked room (room3-b = the desk of picture 2c). comp_ab.py [names]. Writes work/cel/<name>.png, 941x1672."""
import sys; sys.path.insert(0,'video/hook-push/work'); from reg import *
from concurrent.futures import ThreadPoolExecutor
C='video/hook-push/work/cel/'; W,H=941,1672; yy,xx=np.mgrid[0:H,0:W]
def L(n):
    im=cv2.imread(P+n+'.png'); return (cv2.resize(im,(W,H),interpolation=cv2.INTER_CUBIC) if im.shape[:2]!=(H,W) else im).astype(np.float32)
def poly(p): m=np.zeros((H,W),np.uint8); cv2.fillPoly(m,[np.int32(p)],1); return m
ell=lambda k:cv2.getStructuringElement(2,(2*k+1,2*k+1))
def snap(im,m,k=3): ink=(im.max(2)<80).astype(np.uint8); return cv2.erode(m,ell(k))|(cv2.dilate(m,ell(k))&(ink|m&(cv2.dilate(ink,ell(k)))))
soft=lambda m,s=.8:cv2.GaussianBlur(m.astype(np.float32),(0,0),s)[...,None]
f1=L('f1-a'); st=np.zeros((H,W),bool); st[200:700,440:900]=1; st[1100:,480:]=1; st[1050:,:350]=1; st[560:640,280:440]=1
FR=st.copy(); FR[1050:,:]=0; FR[860:1040,0:270]=1; FR[1100:,480:]=1
ROOM,_i=align(L('anim/room3-b'),f1,FR); ROOM=tone(ROOM,f1); print('room',_i)
_b,_i=align(L('anim/b5-a'),f1,FR); _b=tone(_b,ROOM); _k=soft(poly([(0,1101),(386,1101),(386,1671),(0,1671)]),.8); ROOM=ROOM*(1-_k)+_b*_k                       # the desk side of the narrow desk, as drawn
two=L('f2p'); two,_i=align(two,f1,st); two=tone(two,f1); print('2p',_i)
_g=cv2.medianBlur(two.clip(0,255).astype(np.uint8),31).astype(np.float32); _t=_g[935:950,700:740].reshape(-1,3).mean(0); two=two-(_g-_t).clip(0,60)*cv2.GaussianBlur(cv2.ellipse(np.zeros((H,W),np.float32),(690,893),(40,34),0,0,360,1,-1),(0,0),9)[...,None]     # the pale smudge on her top in 2p
PL=[(278,1010),(283,1057),(300,1081),(333,1097),(365,1104),(400,1106),(450,1101),(483,1092),(517,1076),(537,1057),(545,1036),(545,1000),(537,983),(517,962),(483,942),(450,932),(400,928),(350,933),(317,947),(293,968),(280,993)]
def rim():                                                                                         # the plate's own outer ink line, ray by ray, smoothed
    from scipy.ndimage import median_filter,gaussian_filter1d
    g=cv2.GaussianBlur(f1,(0,0),.5).max(2); cx,cy=412.,1015.; B=poly(PL); R=[]; T=np.linspace(0,2*np.pi,721)[:-1]
    for t in T:
        c,s=np.cos(t),np.sin(t); r0=next(r for r in np.arange(200,40,-.5) if B[int(cy+r*s),int(cx+r*c)]); rs=np.arange(r0-9,r0+9,.25); v=cv2.remap(g,np.float32([cx+rs*c]),np.float32([cy+rs*s]),1)[0]
        i=int(np.argmin(v[:int(60)]+.8*np.abs(rs[:60]-r0))); j=i
        while j<len(v)-1 and v[j]<95 and j-i<9: j+=1
        R.append(rs[j])
    R=gaussian_filter1d(median_filter(np.array(R),31,mode='wrap'),3,mode='wrap'); return poly(np.c_[cx+R*np.cos(T),cy+R*np.sin(T)].round())
pl=rim(); PLM=soft(pl)
sh=cv2.GaussianBlur(cv2.warpAffine(pl.astype(np.float32),np.float32([[1,0,-3],[0,1,9]]),(W,H)),(0,0),1.2)*(ROOM[...,0]>95)*(ROOM[...,2]>110)*(xx<470); SH=1-.33*sh[...,None]      # its shadow, on the desk top only
DOOR=poly([(440,930),(563,930),(563,1140),(440,1140)]); E1=poly([(484,1060),(484,1671),(60,1671),(60,1500),(250,1060)])|poly([(440,882),(520,886),(520,962),(440,962)])                # where the drawings of the wide desk differ from this one
HAND={'anim/b3-a':[(486,842),(470,858),(470,872),(482,874),(471,884),(473,893),(484,899),(510,899),(520,902),(537,898),(556,898),(568,898),(570,840)],'anim/b4-a':[(470,903),(462,912),(472,916),(492,903),(480,922),(484,931),(498,926),(516,911),(530,913),(513,937),(518,949),(530,946),(546,925),(570,915),(600,860),(500,860)],'f2p':None}
B4=('anim/b2-a','anim/b3-a','anim/b4-a','f2p'); HIM=soft(poly([(0,300),(345,300),(345,560),(300,610),(268,640),(262,700),(262,880),(0,880)]),2)
def him(o): return o*(1-HIM)+two*HIM
TOP=poly([(262,870),(350,870),(480,886),(520,886),(520,962),(330,1060),(0,1060),(0,882),(262,882)]); BOOK=poly([(0,872),(205,872),(330,925),(262,1050),(0,1020)]); CX={'anim/a3-b':398,'anim/a25-a':409}
def wide(n):
    im=f1 if n=='f1-a' else two if n=='f2p' else None
    if im is None: im,i=align(L(n),f1,st); im=tone(im,two if n in B4 else f1)
    else: i='-'
    z=E1.copy()|(TOP if n in B4 else poly([(CX.get(n,419),879),(480,886),(520,886),(520,962),(CX.get(n,419),962)])); w=12 if n in B4 else 2
    if n=='anim/b1-a': arm=((im[...,2]>190)&(im[...,2]-im[...,0]>60)).astype(np.uint8); arm=cv2.dilate(cv2.morphologyEx(arm,cv2.MORPH_OPEN,ell(3)),ell(4)); arm[:,452:]=0; arm[935:]=0; z=E1|(TOP&(1-arm)); w=12
    if n=='anim/b4-a': z|=poly([(855,1166),(925,1166),(925,1190),(855,1190)])
    gy=((im[...,2]>205)&(im[...,2]-im[...,0]>35)).astype(np.uint8); gy=cv2.dilate(cv2.morphologyEx(gy,cv2.MORPH_OPEN,ell(2)),ell(4)); gy[:1000]&=(yy[:1000]<0).astype(np.uint8)|(np.uint8(n in B4)*(yy[:1000]<962)).astype(np.uint8)|(xx[:1000]>505).astype(np.uint8); z|=DOOR&(1-gy)
    if HAND.get(n): z&=1-snap(im,poly(HAND[n]),2)
    if n=='anim/b3-a': im=im.copy(); cv2.polylines(im,[np.int32([(484,897),(495,899),(509,896)])],False,(14,12,14),2,cv2.LINE_AA); z|=poly([(540,899),(552,897),(552,908),(538,908)])
    z=z|cv2.dilate(pl,ell(w))
    if n=='anim/b3-a': z|=poly([(533,899),(556,899),(553,930),(533,930)])
    m=matte(im,ROOM); m=m if n in B4+('anim/b1-a',) else np.maximum(m,cv2.GaussianBlur(BOOK.astype(np.float32),(0,0),1)); m=m*(1-cv2.GaussianBlur(z.astype(np.float32),(0,0),.8)); o=ROOM*(1-m[...,None])+im*m[...,None]
    if n in B4: o=him(o)
    over=cv2.dilate(pl,ell(w))&(1-pl)                                                         # just round the plate: her clothes and hands, else the room
    skin=((im[...,2]>205)&(im[...,2]-im[...,0]>35)).astype(np.uint8); skin=cv2.morphologyEx(skin,cv2.MORPH_OPEN,ell(2)); body=cv2.dilate(skin,ell(4))&(xx>500).astype(np.uint8)&(1-E1)
    k=soft(over&body,.6); o=o*(1-k)+im*k; o=o*SH; return o*(1-PLM)+f1*PLM,i
def narrow(n):
    im,i=align(L(n),f1,FR); im=tone(im,two)
    if n=='anim/b6-a':
        z=np.zeros((H,W),np.uint8); z|=snap(im,cv2.ellipse(np.zeros((H,W),np.uint8),(365,1167),(55,130),0,0,360,1,-1),1); z|=snap(im,cv2.ellipse(np.zeros((H,W),np.uint8),(353,1355),(44,50),0,0,360,1,-1),1)
        nb=((im[...,2]>im[...,0]+25)&(im[...,2]>120)|(im.min(2)>120)).astype(np.uint8)&poly([(322,1380),(400,1380),(400,1580),(322,1580)]); z|=cv2.dilate(cv2.morphologyEx(nb,cv2.MORPH_OPEN,ell(1)),ell(2))
        d=(matte(im,ROOM)>.5).astype(np.uint8); d[:,:378]=0; d&=1-poly([(378,780),(565,780),(565,1125),(515,1138),(480,1168),(378,1168)]); d&=1-poly([(0,0),(635,0),(635,915),(0,915)]); z|=d
        z|=snap(im,poly([(478,1035),(492,1003),(520,1004),(548,1022),(580,1052),(600,1050),(600,1140),(555,1090),(530,1072),(487,1060)]),2)
        m=soft(z,.8); base=cv2.imread(C+'f2c-r5.png').astype(np.float32); b=ROOM.copy(); h=soft(poly([(0,300),(640,300),(640,905),(500,905),(490,880),(0,880)]),1); b=b*(1-h)+base*h
        g=soft(poly([(560,860),(941,860),(941,300),(660,300),(660,860)]),1.); b=b*(1-g)+ROOM*g                                        # no girl of 2c
        o=b*(1-m)+im*m; return o,i
    m=matte(im,ROOM); m[1101:,:372]=1 if n=='f2c-r5' else 0; m=m[...,None]       # 2c keeps its own desk side whole: no step, no stain
    o=ROOM*(1-m)+im*m; return (him(o) if n!='f2c-r5' else him(o)),i
WIDE=['anim/a1-a','anim/a15-a','anim/a2-a','f1-a','anim/a25-a','anim/a3-b','anim/b1-a','anim/b2-a','anim/b3-a','f2p','anim/b4-a']; NARROW=['anim/b5-a','f2c-r5','anim/b6-a']
BALL={'f2p':[(881,1066,38,38)],'anim/b4-a':[(882,1137,38,38)],'anim/b5-a':[(851,1264,40,40),(855,1383,44,20)],'f2c-r5':[(853,1314,40,40),(857,1385,44,20)],'anim/b6-a':[(825,1507,42,42),(827,1552,46,20)]}   # drawn balls out: the ball moves in build.py
def do(n):
    o,i=(wide if n in WIDE else narrow)(n)
    for x,y,a,b in BALL.get(n,[]): q=soft(cv2.ellipse(np.zeros((H,W),np.uint8),(x,y),(a,b),0,0,360,1,-1),1.); o=o*(1-q)+ROOM*q
    cv2.imwrite(C+n.split('/')[-1]+'.png',o.clip(0,255).round().astype(np.uint8)); print(n,i,flush=True)
if __name__=='__main__':
    t=sys.argv[1:] or WIDE+NARROW; cv2.imwrite(C+'room.png',ROOM.clip(0,255).astype(np.uint8))
    with ThreadPoolExecutor(3) as e: list(e.map(do,[n for n in t if n!='anim/b6-a']))
    if 'anim/b6-a' in t: do('anim/b6-a')
