import sys; sys.path.insert(0,__file__.rsplit('/',2)[0])
import os; os.chdir(__file__.rsplit('/',3)[0])
from fxb import *
from PIL import ImageDraw, ImageFont, ImageFilter
D='anim/S2-05/'; R=D+'raw/'; N=123; LAND=12
k=KW/941
plate=fitkey(load(up(R+'plate.png')))
def fig(n): return matte(fitkey(load(up(R+n+'.png'))))
yy,xx=np.mgrid[0:KH,0:KW].astype(np.float32)
# legs zone: everything of the figure below the tee hem, between the hanging bag and the shoulder bag
def toplayer(L):
    z=((yy/k>941)&(xx/k>344)&(xx/k<570)).astype(np.float32)
    z=np.clip(nd.gaussian_filter(z,1.2)*1.0,0,1)
    o=L.copy(); o[...,3]*=1-z; return premul(o)
Tkey=toplayer(fig('green')); T1=toplayer(fig('swing1')); T2=toplayer(fig('swing2'))
# legs cells
sheet=load(up(R+'legs8.png',w=3344)); q=3344/1672; LS=[]
YF=[425,430,432,428,445,433,434,430]
cw,chh=418,470.5
LX,LY,SX,SY=351.5,934.0,1.262,1.222   # cell shorts top-left (131,10) -> key px
for i in range(8):
    c,r=i%4,i//4
    cell=sheet[int(r*chh*q):int((r+1)*chh*q)-2,int(c*cw*q):int((c+1)*cw*q)]
    m=matte(cell)
    sx,sy=SX*k/q,SY*k/q
    LS.append(warp(premul(m),sx,sy,(LX-131.3*SX)*k,(LY-10.5*SY)*k,KW,KH))
if 0: pass
plant={0:'L',1:'L',2:'L',3:'L',4:'R',5:'R',6:'R',7:'R'}
def legidx(f): return ((f-LAND)//5)%8
# contact shadows under the planted/raised feet, drawn per leg drawing
def contact(L):
    a=L[...,3]/255; b=np.zeros_like(a); a2=a*(yy/k>1330)
    prof=nd.gaussian_filter(np.roll(a2,int(6*k),0),(4*k,9*k)); return 1-.55*np.clip(prof,0,1)
CS=[contact(l) for l in LS]
mot=Motes(70,7,vx=-14,vy=-7,box=(0,500,W,1700),amax=.5)
font=ImageFont.truetype(D+'baloo2-latin-800.woff2',72) if 0 else None
def text_layer():
    fo=ImageFont.truetype(D+'baloo2-latin-800.woff2',80)
    s='100K. Thank you.'; b=fo.getbbox(s)
    im=Image.new('RGBA',(W,H),(0,0,0,0)); d=ImageDraw.Draw(im); x=500-(b[0]+b[2])/2; y=338-(b[1]+b[3])/2
    sha=Image.new('RGBA',(W,H),(50,28,20,0)); sd=ImageDraw.Draw(sha); sd.text((x,y+2),s,font=fo,fill=(50,28,20,255),stroke_width=3,stroke_fill=(50,28,20,255)); sha=sha.filter(ImageFilter.GaussianBlur(5))
    im.alpha_composite(sha); d=ImageDraw.Draw(im); d.text((x,y),s,font=fo,fill=(244,231,200,255)); print('text px',b[2]-b[0],b[3]-b[1],x,y)
    return premul(np.asarray(im).astype(np.float32))
TXT=text_layer()
def frame(f):
    t=f/30; u=f/(N-1)
    z=1.02+.10*u            # lane push, around the far end of the road
    vx,vy=400/941,790/1672
    bg=cam(plate,z,vx,vy)
    fs=1.0-.085*u            # he draws away: figure slowly smaller
    top=T1 if f<5 else T2 if f<LAND-1 else Tkey
    li=legidx(f)
    ph=((f-LAND)%20)/20; bob=-7*(.5-.5*np.cos(2*np.pi*ph))   # lowest at the foot landing, 7 px rise at passing
    g=f-(LAND-1)
    if g>=0: bob+=9*np.exp(-g/5)*np.cos(g/3.2)*min(1,(g+1)/2)
    b=W/KW*fs; px,py=447*k,(880)*k; X=W*447/941; Y=H*880/1672
    tx,ty=X-px*b,Y-py*b
    # shadows on the road
    L=warp(LS[li],b,b,tx,ty)
    s3=np.dstack([CS[li]*255]*3); sw=warp(s3,b,b,tx,ty); inside=warp(np.full((KH,KW,3),255.),b,b,tx,ty)
    bg=bg*(sw+(255-inside))/255
    yf=(LY+(YF[li]-10.5)*SY)*k*b+ty; q=1.15/.15      # cast shadow: the legs laid on the road toward the right
    im=Image.fromarray(L[...,3].astype(np.uint8)); pad=Image.new('L',(W+900,H)); pad.paste(im,(900,0))
    m=pad.transform((W,H),Image.AFFINE,(1,q,900-q*yf,0,1/.15,yf-yf/.15),Image.BICUBIC)
    m=nd.gaussian_filter(np.asarray(m).astype(np.float32)/255,(3,9))
    xo=np.arange(W)[None,:]-X; m=m*np.clip(1.05-xo/900,.25,1)
    bg=bg*(1-m[...,None]*np.array([.50,.48,.42]))
    bg=over(bg,L)
    bg=over(bg,warp(top,b,b,tx,ty+bob))
    if g>=0:
        puff(bg,g/30,X+20,Y+(1400-880)*k*b,70,3,n=70,power=.6)
    mot.draw(bg,t)
    a=ease((f-45)/12)
    if a>0: T=TXT*a; bg=over(bg,T)
    return bg
if __name__=='__main__':
    if len(sys.argv)>1:
        strip([frame(int(x)) for x in sys.argv[1].split(',')],D+'test.png',cols=5,w=420)
    else:
        e=Enc('out/clips/S2-05.mp4'); st=[]
        for f in range(N):
            x=frame(f); e.add(x)
            if f in(0,3,5,9,11,12,17,22,27,32,37,42,47,52,60,80,100,122): st.append(x)
        e.close(); strip(st,D+'strip.png')
