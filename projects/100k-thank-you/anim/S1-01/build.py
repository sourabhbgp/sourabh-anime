import sys; sys.path.insert(0,__file__.rsplit('/',2)[0])
import os; os.chdir(__file__.rsplit('/',3)[0])
from fxb import *; from air import *
D='anim/S1-01/'; R=D+'raw/'; N=71; H1,H2=15,49; k=KW/941; WIND=1   # wind from the house side (picture left) to picture right, as in S1-02
plate=fitkey(load(up(R+'plate.png'))); key=fitkey(load(D+'key-hd.png'))
def leg(n,s=1.0):
    L=premul(matte(fitkey(load(up(R+n+'.png')))))
    if s!=1.0: L=warp(L,s,s,KW*.60*(1-s),0,KW,KH)
    return L
Rn={n:leg('R-'+n) for n in ('up','a0','a','b2','b','mid','flat','settle')}
Ln={'up':leg('L-up'),'a':leg('L-a'),'b':leg('L-b',1.043)}; Ln['flat']=leg('L-flat2',1.043)
# leaf sprite from the key
d=np.abs(key-plate).max(2); yy,xx=np.mgrid[0:KH,0:KW]; a,b,c,e=[int(v*k) for v in (1025,1125,630,740)]
crop=key[a:b,c:e]; sat=(crop[...,0]>150)&(crop[...,1]>120)&(crop[...,0]-crop[...,2]>70)
lab,n=nd.label(nd.binary_closing(sat,iterations=2)); sz=nd.sum(sat,lab,range(1,n+1)); m=nd.binary_fill_holes(nd.binary_dilation(lab==1+int(np.argmax(sz)),iterations=2)).astype(np.float32); m=nd.gaussian_filter(m,.7)
leaf=np.dstack([crop*m[...,None],m*255]); np.save('anim/leaf.npy',leaf)
# foliage mask (top left tree) for a soft sway
hue=(plate[...,1]>plate[...,2]*1.15)&(yy<900*k)&(xx<850*k)&~((xx>500*k)&(yy>300*k))
fol=np.clip((300*k-yy)/(140*k),0,1)*nd.gaussian_filter(hue.astype(np.float32),10*k)
sway=Sway(plate,fol.astype(np.float32),7,2.4)
back=Stream(46,3,WIND,120,(1.0,2.2),.6,y0=500,y1=1560); mid=Stream(60,4,WIND,260,(1.3,3.0),.8,y0=300,y1=1900); bok=Bokeh(9,5,WIND,300,(16,44),.22)
cur=Curls(11,WIND,1030,1480,190,.34); cur2=Curls(31,WIND,1380,1900,330,.26); rays=Rays('right',.22)
b1=Burst(21,.38*W,.772*H-6,165,1.0,wind=70); b2=Burst(22,.60*W,.805*H-6,220,1.35,wind=90,n=320)
lv=Leaves(leaf,[('front',-.9,-120,380,400,170,62,5,0.3),('front',.35,-130,640,460,120,84,6,2),('back',-.5,-100,820,240,60,40,4,1.1),('front',1.0,-120,260,520,190,56,7,.7),('back',.5,-60,960,260,30,38,5,2.2),('jump',.5,700,1290,170,-190,74,6,.4)])
Y1=np.mgrid[0:H,0:W].astype(np.float32)
def shadow(bg,cx,cy,rw,k_,ox,oy):
    """contact shadow + the long low-sun shadow to picture left"""
    x,y=Y1[1]-ox,Y1[0]-oy
    m=.62*k_*np.exp(-(((x-cx)/rw)**4+((y-cy)/(20+18*(1-k_)))**2))
    t=np.clip((cx-x)/(cx+60),0,1); w=30+40*t; m2=.55*k_*np.exp(-((y-(cy-62+10*t))/w)**4)*(x<cx)*np.clip((cx-x)/60,0,1)*(1-.5*t)
    m=np.maximum(m,m2); return bg*(1-m[...,None]*np.array([.95,.92,.85]))
def rpose(f):
    if f<9: u=f/9; return 'up',-120*(1-u)**.8*(1-.15*u) if False else -115*(1-u**2.2)
    return {9:'up',10:'a0',11:'a',12:'b2',13:'b',14:'mid',15:'settle',16:'settle',17:'settle'}.get(f,'flat'),0
def lpose(f):
    if f<26: return None,0
    if f<44: u=(f-26)/17; return 'up',-1480*(1-u)**2.1
    return {44:'up',45:'up',46:'a',47:'a',48:'b'}.get(f,'flat'),0
def frame(f):
    t=f/30; u=f/(N-1); z=1.0+.06*ease(u*.9+.05)/ease(.95); sx,sy=shake(f,[H1,H2],3); dx,dy=sx+5*np.sin(t*1.3),sy+3*np.sin(t*1.7+1)
    fx,fy=.40,.60; Z=z*1.012; tf=lambda x,y:((x-W*fx)*Z+W*fx+dx,(y-H*fy)*Z+H*fy+dy)
    bg=cam(sway.at(t,WIND),Z,fx,fy,dx,dy)
    rays.draw(bg,t); back.draw(bg,t); cur.draw(bg,t); lv.draw(bg,t,'back')
    rp,ry=rpose(f); kx=min(1,1+ry/170)
    cx,cy=tf(.38*W,.770*H); bg=shadow(bg,cx,cy,180,max(.25,kx),0,0)
    ox,oy=dx,dy
    bsc=W/KW*Z; TX=W*fx-KW*fx*bsc+dx; TY=H*fy-KH*fy*bsc+dy
    ry2=ry+(5 if f==15 else 2 if f==16 else 0)
    if f>=H1: b1.draw(bg,(f-H1)/30,cx-.38*W,cy-.770*H,'back')
    bg=over(bg,warp(Rn[rp],bsc,bsc,TX,TY+ry2*Z))
    if f>=H1: b1.draw(bg,(f-H1)/30,cx-.38*W,cy-.770*H,'front')
    lp,ly=lpose(f)
    if lp:
        sc=1 if lp=='flat' else 1; cx2,cy2=tf(.60*W,.803*H); kk=float(np.clip(1+ly/700,0,1)); bg=shadow(bg,cx2,cy2,225,kk,0,0)
        s2=1+.00008*ly; ly2=ly+(6 if f==49 else 3 if f==50 else 0)
        if f>=H2: b2.draw(bg,(f-H2)/30,cx2-.60*W,cy2-.805*H,'back')
        bg=over(bg,warp(Ln[lp],bsc,bsc,TX,TY+ly2*Z))
        if f>=H2: b2.draw(bg,(f-H2)/30,cx2-.60*W,cy2-.805*H,'front')
    cur2.draw(bg,t,1+.6*np.exp(-max(0,f-H1)/14)*(f>=H1)); mid.draw(bg,t); lv.draw(bg,t,'front'); lv.draw(bg,t,'jump'); bok.draw(bg,t)
    return bg
if __name__=='__main__':
    if len(sys.argv)>1: strip([frame(int(x)) for x in sys.argv[1].split(',')],D+'test.png',cols=5,w=420)
    else:
        render(N,frame,'out/clips/S1-01.mp4',(0,4,8,9,10,11,12,13,14,15,17,20,28,32,36,40,44,46,48,49,51,55,62,70),D+'strip.png')
