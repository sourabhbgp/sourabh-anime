"""round 4 layers, by hand -> work/him/layers. python build4.py (after fix3/build3.py)"""
import sys,json; W='projects/reel17-website/board/work/'; sys.path[:0]=[W+'src',W+'fix2',W+'fix3',W+'mo']
import numpy as np; from PIL import Image,ImageDraw,ImageFilter
import build2; from key import key,layer; from build3 import match,mix,poly,Q,Y
L=W+'him/layers/'; X=W+'fix4/'; pf=W+'mo/pos-all.json'; P=json.load(open(pf)); A=lambda n:np.asarray(Image.open(L+n+'.png').convert('RGBA')).astype(float)
def save(a,n): Image.fromarray(a.clip(0,255).astype('uint8'),'RGBA').save(L+n+'.png')
# 1 face and mouth overlays that stop inside the jaw, so the neck and chin of the drawing itself show
for pre,right in (('in-',[(776,898),(806,884),(835,859),(858,833),(867,812)]),('inr-',[(772,896),(798,880),(825,855),(848,830),(858,812)])):      # look, rise (its jaw sits 3 px higher on the right)
    m=Image.new('L',(1080,1920),0); d=ImageDraw.Draw(m); d.rectangle((0,0,1080,812 if pre=='inr-' else 818),fill=255); d.polygon([(645,812),(655,838),(676,866),(706,887),(740,899)]+right,fill=255)
    m=np.asarray(m.filter(ImageFilter.GaussianBlur(1.4))).astype(float)/255
    for n in ['face-C']+[f'C-m{i}' for i in range(6)]:
        a=A(n).copy(); x,y=P[n]; a[...,3]*=m[y:y+a.shape[0],x:x+a.shape[1]]; save(a,pre+n); P[pre+n]=[x,y]
json.dump(P,open(pf,'w'))
# 3 sleeve and elbow of lean-m, from the clean drawing: inside of the cuff in mustard, specks under one flat shadow colour
build2.body(('lean-m',W+'fix2/m1-raw.png',(1.03,168,14))); a=A('lean-m').copy(); mus=np.median(A('turn-7')[1472:1480,530:540,:3].reshape(-1,3),0); print('mustard',mus)
b=(slice(1340,1480),slice(370,580)); c=a[b]; g=(c[...,1]>c[...,0]*.86)&(c[...,1]>c[...,2]*1.25)&(c[...,1]>45)&(c[...,3]>30)
k=np.asarray(Image.fromarray((g*255).astype('uint8')).filter(ImageFilter.GaussianBlur(.8))).astype(float)[...,None]/255; v=c[...,:3].max(2,keepdims=True); c[...,:3]=c[...,:3]*(1-k)+mus*np.clip(v/np.median(v[g]),0,1.05)*k; a[b]=c
sh=np.median(a[1455:1463,482:490,:3].reshape(-1,3),0); print('shadow',sh); q=lambda x,y:(370+x/3.5,1330+(y-420)/3.5)
z=Image.new('L',(1080,1920),0); ImageDraw.Draw(z).polygon([q(*p) for p in ((285,715),(515,780),(470,862),(440,858),(385,800),(300,745))],fill=255); z=np.asarray(z.filter(ImageFilter.GaussianBlur(1.5))).astype(float)[...,None]/255
z=z*np.clip((a[...,0:1]-150)/25,0,1); a[...,:3]=a[...,:3]*(1-z)+sh*z; save(a,'lean-m')
# 4 small smile on the way back to us
def smile(src,out,box,p0,p1,p2,w=3.4):
    a=A(src).copy(); x0,y0,x1,y1=box; sk=np.median(a[y0-7:y0-2,x0+6:x1-6,:3].reshape(-1,3),0); e=Image.new('L',(1080,1920),0); ImageDraw.Draw(e).rounded_rectangle(box,4,fill=255); e=np.asarray(e.filter(ImageFilter.GaussianBlur(1.3))).astype(float)[...,None]/255; a[...,:3]=a[...,:3]*(1-e)+sk*e
    n=4; i=Image.new('L',(1080*n,1920*n),0); D=ImageDraw.Draw(i)
    for t in np.linspace(0,1,160):
        u=1-t; x,y=[(u*u*p0[j]+2*u*t*p1[j]+t*t*p2[j])*n for j in (0,1)]; r=w*n/2*(.72+.28*np.sin(np.pi*t)); D.ellipse((x-r,y-r,x+r,y+r),fill=255)
    i=np.asarray(i.resize((1080,1920),Image.BOX)).astype(float)[...,None]/255; a[...,:3]=a[...,:3]*(1-i)+np.array([22,12,12.])*i; save(a,out)
smile('turn-3bn','turn-3bs',(609,833,666,845),(611,838),(640,843),(668,826)); smile('turn-4n','turn-4s',(691,831,748,842),(690,836),(718,842),(750,825))
# 5 relaxed hand on the way up
b2=match(*key(Y+'b2-raw.png'),key(Q+'front-raw.png'),(600,950,850,1400)); h=match(*key(X+'h-raw.png'),b2,(600,950,800,1400)); layer(*mix(b2,h,poly([(-40,760),(-40,1720),(652,1720),(652,860),(560,760)],4))).save(L+'turn-3e.png')
