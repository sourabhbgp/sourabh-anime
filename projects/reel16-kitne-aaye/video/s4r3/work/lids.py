"""His closed and half closed lids on the locked heads of S4-1a and S4-4h, in code: the eye is filled with his own skin and the lash is drawn as one
smooth tapered stroke, shaped like the closed eyes of still S4-3b. 1h2 = the eased brows of S4-1h on 1a, without 1h's cut fringe tip.
Output work/mid/<name>.png (2x plates); nothing outside the eye boxes changes."""
import cv2, numpy as np
F='board/frames/S4-'; O='video/s4r3/work/mid/'; H,W=3344,1882; Q=8
rd=lambda n:cv2.imread(F+n+'.png')
def disp(x0,y0,x1,wd): k=(x1-x0)/100*W/wd; f=lambda p:(np.float32(p)*k+np.float32([x0/100*W,y0/100*H])); f.k=k; return f
D1=disp(36,17,56,800); D4=disp(14,30,42,800)
def area(p,s=.6):       # anti-aliased polygon, soft by s px
    m=np.zeros((H,W),np.float32); p=np.float32(p); x0,y0=np.floor(p.min(0)).astype(int)-6; x1,y1=np.ceil(p.max(0)).astype(int)+6
    t=np.zeros(((y1-y0)*Q,(x1-x0)*Q),np.uint8); cv2.fillPoly(t,[np.int32(np.round((p-[x0,y0])*Q))],255); m[y0:y1,x0:x1]=cv2.GaussianBlur(cv2.resize(t,(x1-x0,y1-y0),interpolation=cv2.INTER_AREA),(0,0),s).astype(np.float32)/255; return m[...,None]
def lash(p0,c,p1,w0,wm,w1):   # quadratic stroke, thickness w0 > wm > w1
    t=np.linspace(0,1,60)[:,None]; p0,c,p1=map(np.float32,(p0,c,p1)); q=(1-t)**2*p0+2*t*(1-t)*c+t*t*p1; d=np.gradient(q,axis=0); n=np.c_[-d[:,1],d[:,0]]/np.hypot(*d.T)[:,None]
    u=t[:,0]; w=np.where(u<.5,w0+(wm-w0)*np.sin(u*np.pi),w1+(wm-w1)*np.sin(u*np.pi)); return np.vstack([q+n*w[:,None]/2,(q-n*w[:,None]/2)[::-1]])
def make(n,D,eyes,skin):
    A=rd(n).astype(np.float32); C,Hf=A.copy(),A.copy(); x,y=D(skin).astype(int); col=np.median(A[y-6:y+6,x-6:x+6].reshape(-1,3),0); ink=np.float32([6,6,8])
    for eye,shut,half,line in eyes:
        m=area(D(eye)); C=C*(1-m)+col*m; a=area(D(lash(*shut)),.5); C=C*(1-a)+ink*a
        up=eye[:3]; L=np.float32(line); m=area(D(np.vstack([np.float32(up),L[::-1]]))); Hf=Hf*(1-m)+col*m; a=area(D(lash(*half)),.5); Hf=Hf*(1-a)+ink*a
    for t,i in (('shut',C),('half',Hf)): cv2.imwrite(f'{O}{n}-{t}.png',i.clip(0,255).round().astype(np.uint8))
# eye outline incl. lash | closed stroke | half closed stroke | lower edge of the skin in the half closed state
make('1a',D1,[([(184,207),(250,212),(384,215),(384,250),(352,275),(290,277),(238,264),(205,246),(184,222)],((198,236),(262,282),(372,262),3,11,5),((192,228),(265,248),(374,246),3,11,8),[(186,226),(205,234),(265,242),(376,246)]),
              ([(506,215),(560,211),(640,206),(639,232),(612,273),(560,277),(528,266),(506,246)],((516,262),(575,286),(630,240),4,10,3),((512,246),(575,246),(636,226),8,10,3),[(508,246),(575,243),(638,226)])],(440,300))
make('4h',D4,[([(106,388),(200,386),(330,388),(330,416),(300,440),(270,451),(225,456),(180,450),(140,430),(106,404)],((118,412),(205,478),(316,434),4,15,7),((112,410),(215,430),(320,424),4,15,10),[(108,406),(150,418),(215,424),(322,424)]),
              ([(464,386),(560,382),(664,386),(660,404),(628,430),(600,448),(552,456),(505,446),(478,424),(464,410)],((478,436),(575,480),(652,410),7,15,4),((472,424),(565,430),(656,408),10,15,4),[(466,424),(560,425),(640,412),(660,406)])],(400,470))
a,h=rd('1a').astype(np.float32),rd('1h').astype(np.float32); m=np.zeros((H,W,1),np.float32)
for b in ([(270,104),(394,104),(392,150),(386,200),(248,200),(254,150)],[(508,100),(600,100),(652,140),(648,200),(508,200)]): m=np.maximum(m,area(D1(b),1.2))
cv2.imwrite(O+'1h2.png',(a*(1-m)+h*m).round().astype(np.uint8))
