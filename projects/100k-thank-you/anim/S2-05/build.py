import sys; sys.path.insert(0,__file__.rsplit('/',2)[0])
import os; os.chdir(__file__.rsplit('/',3)[0])
from fxb import *; from air import *
from PIL import ImageDraw, ImageFont, ImageFilter
D='anim/S2-05/'; R=D+'raw/'; N=123; LAND=12; HIT=11; WIND=-1; k=KW/941
plate=fitkey(load(up(R+'plate.png'))); yy,xx=np.mgrid[0:KH,0:KW].astype(np.float32); KY,KX=yy/k,xx/k
def fig(n): return premul(matte(fitkey(load(up(R+n+'.png')))))
def legless(p,xr=570):
    z=((KY>941)&(KX>344)&(KX<xr)).astype(np.float32); z=nd.gaussian_filter(z,1.2); return p*(1-z)[...,None]
pz=np.load(D+'patches.npz')
def wind(base,names,i):
    p=base.copy()
    for n in names:
        b=pz[n+'b']; j=i%8 if n in('hair','hem') else (i//2)%4; p[b[0]:b[1],b[2]:b[3]]=pz[f'{n}{j}']
    return p
F={n:fig(n) for n in ('sw0','swing1','sw1c','swing2','sw2b','hit','green')}
ALL=('hair','hem','kl','kr')
KEYW=[legless(wind(F['green'],ALL,i)) for i in range(8)]
SW={n:[legless(wind(F[n],('hair','kl') if n in('sw0','swing1','sw1c','hit') else ('kl',),i),537 if n=='sw0' else 570) for i in range(8)] for n in ('sw0','swing1','sw1c','swing2','sw2b','hit')}
def top(f):
    i=(f//3)%8
    for a,n in ((2,'sw0'),(4,'swing1'),(6,'sw1c'),(8,'swing2'),(HIT,'sw2b'),(HIT+3,'hit')):
        if f<a: return SW[n][i]
    return KEYW[i]
# the walk: 16 drawings, 2 steps
q=2; LX,LY,SX,SY=351.5,934.0,1.262,1.222; LS=[]
shA,shB=load(up(R+'legs8.png',w=3344)),load(up(R+'legs8b.png',w=3344))
for i in range(16):
    sh=(shA,shB)[i%2]; c=(i//2)%4; r=(i//2)//4; cell=sh[int(r*470.5*q)+2:int((r+1)*470.5*q)-2,c*418*q:(c+1)*418*q]; m=premul(matte(cell)); sx,sy=SX*k/q,SY*k/q
    LS.append(warp(m,sx,sy,(LX-131.3*SX)*k,(LY-9.5*SY)*k,KW,KH))
YF=[430,432,430,431,432,432,428,425,440,432,433,432,434,432,430,426]
CYC=40
def legidx(f): return int(((f-LAND)%CYC)/CYC*16)
def contact(L):
    a2=L[...,3]/255*(KY>1330); return 1-.5*np.clip(nd.gaussian_filter(np.roll(a2,int(6*k),0),(4*k,9*k)),0,1)
CS=[contact(l) for l in LS]
def text_layer():
    fo=ImageFont.truetype(D+'baloo2-latin-800.woff2',80); s='100K. Thank you.'; b=fo.getbbox(s); x=500-(b[0]+b[2])/2; y=338-(b[1]+b[3])/2
    sha=Image.new('RGBA',(W,H),(50,28,20,0)); ImageDraw.Draw(sha).text((x,y+2),s,font=fo,fill=(50,28,20,255),stroke_width=3,stroke_fill=(50,28,20,255)); sha=sha.filter(ImageFilter.GaussianBlur(5))
    im=Image.new('RGBA',(W,H),(0,0,0,0)); im.alpha_composite(sha); ImageDraw.Draw(im).text((x,y),s,font=fo,fill=(244,231,200,255)); return premul(np.asarray(im).astype(np.float32))
TXT=text_layer()
hue=((plate[...,1]>plate[...,2]*1.15)).astype(np.float32); fol=np.clip((330*k-yy)/(150*k),0,1)*np.clip((KX-400)/60,0,1)*nd.gaussian_filter(hue,10*k)
sway=Sway(plate,fol.astype(np.float32),8,2.3); leaf=np.load('anim/leaf.npy')
back=Stream(110,3,WIND,150,(1.2,2.7),.8); mid=Stream(95,4,WIND,320,(1.5,4.0),.95); bok=Bokeh(11,5,WIND,320,(18,50),.24,y=(500,1900))
cur=Curls(11,WIND,960,1560,200,.36); cur2=Curls(31,WIND,1350,1920,380,.34); rays=Rays('left',.28)
lv=Leaves(leaf,[('back',-.6,1150,420,-280,90,46,5,.3),('front',.2,1200,700,-470,120,88,6,2),('back',.9,1120,560,-260,110,42,4,1.1),('front',1.4,1210,1050,-520,90,74,5,.7),('back',2.0,1100,480,-250,120,44,5,2.2),('front',2.7,1200,820,-500,130,96,6,1.4)])
X=W*447/941; Y=H*880/1672
def fsc(f): return 1.0-.085*f/(N-1)
def footpos(f): return X+(0 if ((f-LAND)//20)%2 else -50)*fsc(f), Y+(1415-880)*k*W/KW*fsc(f)
BST=[(h,Burst(40+i,footpos(h)[0],footpos(h)[1],70 if i else 110,(.8 if i==0 else .55 if h==112 else .36),wind=-80,n=120 if h in(12,112) else 46)) for i,h in enumerate((12,32,52,72,92,112))]
for h,B in BST: B.k=.62 if h==12 else .5
def frame(f):
    t=f/30; u=ease(f/(N-1)*.94+.03); sx,sy=shake(f,[HIT],3); dx,dy=sx+3*np.sin(t*1.1),sy+2*np.sin(t*1.6)
    bg=cam(sway.at(t,WIND),1.02+.10*u,400/941,790/1672,dx,dy)
    rays.draw(bg,t); lv.draw(bg,t,'back'); back.draw(bg,t); cur.draw(bg,t)
    b=W/KW*fsc(f); px,py=447*k,880*k; tx,ty=X-px*b+dx,Y-py*b+dy; li=legidx(f)
    bob=-7*(.5-.5*np.cos(2*np.pi*((f-LAND)%20)/20)); g=f-HIT
    if g>=0: bob+=10*np.exp(-g/5)*np.cos(g/3.2)*min(1,(g+1)/2)
    L=warp(LS[li],b,b,tx,ty)
    s3=np.dstack([CS[li]*255]*3); sw=warp(s3,b,b,tx,ty); ins=warp(np.full((KH,KW,3),255.),b,b,tx,ty); bg=bg*(sw+(255-ins))/255
    yf=(LY+(YF[li]-9.5)*SY)*k*b+ty; qq=1.15/.15
    pad=Image.new('L',(W+900,H)); pad.paste(Image.fromarray(L[...,3].astype(np.uint8)),(900,0))
    m=pad.transform((W,H),Image.AFFINE,(1,qq,900-qq*yf,0,1/.15,yf-yf/.15),Image.BICUBIC); m=nd.gaussian_filter(np.asarray(m).astype(np.float32)/255,(3,9))*np.clip(1.05-(np.arange(W)[None,:]-X)/900,.25,1)
    bg=bg*(1-m[...,None]*np.array([.50,.48,.42]))
    for h,B in BST: B.draw(bg,(f-h)/30,0,(f-h)*1.6,part='back')
    bg=over(bg,L); bg=over(bg,warp(top(f),b,b,tx,ty+bob))
    for h,B in BST: B.draw(bg,(f-h)/30,0,(f-h)*1.6,part='front')
    cur2.draw(bg,t); mid.draw(bg,t); lv.draw(bg,t,'front'); bok.draw(bg,t)
    a=ease((f-45)/12)
    if a>0: bg=over(bg,TXT*a)
    return bg
if __name__=='__main__':
    if len(sys.argv)>1: strip([frame(int(x)) for x in sys.argv[1].split(',')],D+'test.png',cols=6,w=350)
    else: render(N,frame,'out/clips/S2-05.mp4',(0,2,4,6,8,10,11,14,17,20,22,25,27,30,32,35,37,40,42,45,47,52,60,70,84,98,112,122),D+'strip.png')
