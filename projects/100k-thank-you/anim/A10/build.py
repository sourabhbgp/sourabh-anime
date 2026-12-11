"""A10: 25.4 to 31.4, 8 frames head handle, no tail handle = 188 frames. t_abs = 25.4+(f-8)/30; bag lands on f 29 (26.1). Thighs up, from behind."""
import sys; sys.path.insert(0,'anim')
from figlib import *
from air import *
from PIL import ImageDraw, ImageFont, ImageFilter
D='anim/A10/'; R=D+'raw/'; N=188; HIT=29; WIND=-1; k=KW/941; yy,xx=np.mgrid[0:KH,0:KW].astype(np.float32); ky,kx=yy/k,xx/k
g=lambda n: fitkey(load(up(R+n+'.png')))
key=fitkey(load(up(D+'key.png'))); gr=g('green'); z0=matte2(gr)[...,3]>250
gr=affine_to(key,gr,nd.binary_erosion(z0,iterations=4).astype(np.float32)); qg=matte2(gr); Ag=qg[...,3]
base=premul(np.dstack([np.where(nd.minimum_filter(Ag,7)[...,None]<250,qg[...,:3],key),Ag]))
left=((kx>100)&(kx<480)&(ky>670)&(ky<1640)).astype(np.float32)*nd.binary_erosion(z0,iterations=4)
seam=np.clip((kx-478)/24,0,1)[...,None]
BD={'key':base}
for n in ('sw0','sw05','sw1','sw15','sw2','sw25','sw3','hit'):
    p=R+n+'.png'
    if not os.path.exists(p): print('missing',n); continue
    a=affine_to(gr,g(n),left); q=matte2(a); gm=nd.maximum_filter(((q[...,1]>q[...,0]*1.04)&(q[...,1]>q[...,2]*1.25)&(q[...,1]>60)).astype(np.uint8),3)>0; q[...,3]*=1-gm*((q[...,1]>q[...,0]*.97)&(q[...,1]>q[...,2]*1.15)); BD[n]=base*(1-seam)+premul(q)*seam
BD.setdefault('sw25',BD['sw3'])
# left bag, its own layer
bz=((kx<277)&(ky>1463)).astype(np.float32); bz=nd.gaussian_filter(bz,.8)[...,None]; LB=base*bz
bz2=nd.gaussian_filter(((kx<277)&(ky>1480)).astype(np.float32),.8)[...,None]
for n in BD: BD[n]=BD[n]*(1-bz2)
def box(x0,y0,x1,y1): return int(y0*k),int(y1*k),int(x0*k),int(x1*k)
def cells(name,w3=3):
    from_=up(R+name+'.png',w=1672*2); sh=load(from_); h,w=sh.shape[0]//2,sh.shape[1]//3
    return [sh[r*h+4:(r+1)*h-4,c*w+4:(c+1)*w-4] for r in range(2) for c in range(3)]
def fit(cell,ref,bx,scales,maskbox):
    """find the cell in the key canvas: template = key patch maskbox, searched in the scaled cell"""
    y0,y1,x0,x1=maskbox; gray=lambda a: cv2.cvtColor(np.clip(a,0,255).astype(np.uint8),cv2.COLOR_RGB2GRAY); T=gray(ref)[y0:y1,x0:x1]; best=(-1,)
    for s in scales:
        c=cv2.resize(gray(cell),None,fx=s,fy=s,interpolation=cv2.INTER_AREA)
        if c.shape[0]<T.shape[0] or c.shape[1]<T.shape[1]: continue
        _,v,_,l=cv2.minMaxLoc(cv2.matchTemplate(c,T,cv2.TM_CCOEFF_NORMED))
        if v>best[0]: best=(v,s,l)
    v,s,l=best; M=np.float32([[s,0,x0-l[0]],[0,s,y0-l[1]]]); out=cv2.warpAffine(np.clip(cell,0,255),M,(KW,KH),flags=cv2.INTER_AREA,borderMode=cv2.BORDER_CONSTANT,borderValue=(0,255,0)); return out,best
def patchset(name,scales,tbox,zone):
    out=[]
    ys,xs=np.where(zone>.005); b=(ys.min(),ys.max()+1,xs.min(),xs.max()+1); s0=None
    for c in cells(name):
        a,bst=fit(c,gr,None,scales if s0 is None else [s0],box(*tbox)); s0=bst[1]; print(name,bst)
        q=matte2(a); ins=(q[...,3]>200)&(Ag>250); rg=ins&(nd.binary_erosion(ins,iterations=3)); d=np.median(base[...,:3][rg&(zone>.5)]-q[...,:3][rg&(zone>.5)],0); print('  tone',d.round(1)); q[...,:3]=np.clip(q[...,:3]+d*(q[...,3:]>0),0,255); out.append(premul(q)[b[0]:b[1],b[2]:b[3]])
    st=[]; n=len(out)
    for i in range(n):
        F=flows(out[i],out[(i+1)%n],scale=1,smooth=5); st+= [out[i],mid(out[i],out[(i+1)%n],F,.5)]
    return b,zone[b[0]:b[1],b[2]:b[3]][...,None],st
G=lambda v,a,b: np.clip((v-a)/(b-a),0,1)
hz=G(kx,296,304)*G(kx,604,596)*G(ky,612,596); core=np.clip((1-np.hypot((kx-462)/92,(ky-570)/92))/.25,0,1); hz=hz*(1-core)
ez=G(kx,246,252)*G(kx,668,660)*G(ky,1150,1200)*G(ky,1334,1326)
HZ=patchset('hair6',np.arange(.320,.342,.002)*k,(400,500,540,640),hz.astype(np.float32))
EZ=patchset('hem6',np.arange(.400,.435,.0025)*k,(275,1060,500,1215),ez.astype(np.float32))
SW=[(13,'sw0'),(15,'sw05'),(18,'sw1'),(20,'sw15'),(23,'sw2'),(26,'sw25'),(29,'sw3'),(32,'hit'),(9999,'key')]
def body(f):
    for a,n in SW:
        if f<a: break
    L=BD[n].copy()
    for P_,hold,use in((HZ,3,True),(EZ,5,False)):
        b,z,st=P_; st=st if use else st[::2]; s=st[(f//hold)%len(st)]
        zz=z.copy()
        if P_ is EZ and n not in('key','hit'): continue
        if P_ is HZ and n in('sw15','sw2','sw25','sw3'): zz=zz*G(kx[b[0]:b[1],b[2]:b[3]],545,530)[...,None]
        if P_ is EZ: zz=zz*(1-BAGM[n][b[0]:b[1],b[2]:b[3]])
        L[b[0]:b[1],b[2]:b[3]]=L[b[0]:b[1],b[2]:b[3]]*(1-zz)+s*zz
    return L
# where the shoulder bag covers the hem, keep the body drawing
bp=np.zeros((KH,KW),np.uint8); cv2.fillPoly(bp,[(np.float32([(512,1000),(524,1062),(546,1142),(593,1203),(648,1239),(700,1250),(720,1000)])*k).astype(np.int32)],255); bagk=nd.gaussian_filter(bp.astype(np.float32)/255,1.5)[...,None]; BAGM={n:bagk for n in BD}
pl=g('plate'); vis=nd.binary_dilation(Ag>40,iterations=10)
pl=affine_to(key,pl,(~vis).astype(np.float32)); pl=np.clip(pl,0,255)
hue=(pl[...,1]>pl[...,2]*1.15).astype(np.float32); fol=np.clip((330-ky)/150,0,1)*np.clip((kx-400)/60,0,1)*nd.gaussian_filter(hue,10*k)
sway=Sway(pl,fol.astype(np.float32),8,2.3); leaf=np.load('anim/leaf.npy')
back=Stream(80,3,WIND,110,(1.2,2.7),.75); midS=Stream(60,4,WIND,230,(1.5,3.8),.8); bok=Bokeh(8,5,WIND,230,(18,46),.11,y=(700,1900))
cur=Curls(11,WIND,980,1560,150,.32); rays=Rays('left',.24)
lv=Leaves(leaf,[('back',-.6,1150,420,-210,70,46,4,.3),('front',.6,1200,760,-330,90,80,5,2),('back',1.6,1120,560,-200,80,42,4,1.1),('front',3.2,1210,900,-340,80,74,4,.7),('back',4.0,1100,480,-190,90,44,4,2.2)])
def text_layer():
    fo=ImageFont.truetype('anim/S2-05/baloo2-latin-800.woff2',80); s='100K. Thank you.'; b=fo.getbbox(s); x=497-(b[0]+b[2])/2; y=326-(b[1]+b[3])/2
    sha=Image.new('RGBA',(W,H),(50,28,20,0)); ImageDraw.Draw(sha).text((x,y+2),s,font=fo,fill=(50,28,20,255),stroke_width=3,stroke_fill=(50,28,20,255)); sha=sha.filter(ImageFilter.GaussianBlur(5))
    im=Image.new('RGBA',(W,H),(0,0,0,0)); im.alpha_composite(sha); ImageDraw.Draw(im).text((x,y),s,font=fo,fill=(244,231,200,255)); return premul(np.asarray(im).astype(np.float32))
TXT=text_layer(); ST=24.
side=np.clip((kx-440)/56,0,1); side=(side*side*(3-2*side)*2-1); down=np.clip((ky-1335)/337,0,1.2)
def A3(m): return np.vstack([np.float32(m),[0,0,1]])
def rot(deg,px,py): c,s=np.cos(np.radians(deg)),np.sin(np.radians(deg)); return A3([[c,-s,px-c*px+s*py],[s,c,py-s*px-c*py]])
def put(bg,L,M): return over(bg,np.clip(cv2.warpAffine(L,M[:2].astype(np.float32),(W,H),flags=cv2.INTER_CUBIC,borderMode=cv2.BORDER_CONSTANT,borderValue=(0,0,0,0)),0,255))
def frame(f):
    t=f/30; u=f/(N-1); bz_=1.02+.09*u; bg=cam(sway.at(t,WIND),bz_,416/941,808/1672)
    rays.draw(bg,t); back.draw(bg,t); cur.draw(bg,t)
    s=W/KW*(1.045+.035*u); ax,ay=.47*KW,.30*KH
    ph=np.pi*f/ST; bob=-9*(.5-.5*np.cos(2*ph)); swx=5*np.sin(ph); gk=f-HIT
    if gk>=0: bob+=13*np.exp(-gk/5)*np.cos(gk/3.2)*min(1,(gk+1)/2)
    ang=.35*np.sin(ph)
    C=A3([[s,0,W*.47-ax*s+swx],[0,s,H*.30-ay*s+bob]])@rot(ang,462*k,1500*k)
    L=body(f); dy=(15*k*np.sin(ph))*side*down          # one thigh comes forward (its hem rises) while the other goes back
    L=cv2.remap(L,xx,(yy+dy).astype(np.float32),cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE)
    bg=put(bg,np.clip(L,0,255),C)
    bg=put(bg,LB,C@rot(1.7*np.sin(ph-.9)+(1.2*np.exp(-gk/14)*np.sin(gk/5) if gk>0 else 0),122*k,1470*k))
    midS.draw(bg,t); bok.draw(bg,t)
    a=float(ease((f-71)/12))
    if a>0: bg=over(bg,TXT*a)
    return bg
if __name__=='__main__':
    if len(sys.argv)>1: strip([frame(int(x)) for x in sys.argv[1].split(',')],D+'test.png',cols=5,w=420)
    else: encode(N,frame,'out/clips2/A10.mp4',3)
