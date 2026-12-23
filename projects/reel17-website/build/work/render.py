"""Reel 17 renderer. usage: render.py OUT.mp4 [--half] [--from A --to B] [--still f,f,..  DIR] [--wm N]
Plate space = plate-room.png pixels. Every layer is one zoom and shift of that space, so nothing can slide apart."""
import cv2,numpy as np,json,math,subprocess,sys,os,random
sys.path.insert(0,os.path.dirname(__file__))
from geom import *
cv2.setNumThreads(2)
W,H,N,FPS=1080,1920,684,30
arg=lambda k,d=None:(sys.argv[sys.argv.index(k)+1] if k in sys.argv else d)
HALF='--half' in sys.argv; R=.5 if HALF else 1.; OW,OH=int(W*R),int(H*R)
FILM=(SCR[0]+.39688*(SCR[2]-SCR[0]),SCR[1]+.02871*(SCR[3]-SCR[1]),.20625*(SCR[2]-SCR[0]),.67368*(SCR[3]-SCR[1]))
T_PULL=(1.18,3.98); T_PUSH=(3.6,21.95); T_IN=(21.733,22.767); PUSH=1.10
KDEP=.20                                   # how much nearer than the screen he sits (parallax on the two big moves)

# ---------- camera: returns room (z,tx,ty) and him (z,tx,ty); x' = z*x + t
def homo(r,q): return (r,q[0]*(1-r),q[1]*(1-r))
def mul(a,b): return (a[0]*b[0],a[0]*b[1]+a[1],a[0]*b[2]+a[2])        # a after b
def near(r): return (1-KDEP)/max(1/r-KDEP,1e-3) if 1/r>KDEP+.02 else 1e3
def pushes(t):
    u=min(1,max(0,(t-T_PUSH[0])/(T_PUSH[1]-T_PUSH[0])))
    e=u*u*(3-2*u)*.45+(u if u<1 else 1)*.55 if 0<u<1 else u           # near steady, soft ends
    a=ss(0,.12,u); p=1+(PUSH-1)*e*(a+(1-a)*a)
    return p
def cam(t):
    p=pushes(t)
    room=homo(p,(0,730))
    hs=1+(p-1)*.3; him=(hs,757*(1-hs)+(p-1)*486,1000*(1-hs))
    r=math.exp(math.log(Z0)*(1-ss(*T_PULL,t)))
    if r>1.00001:
        room=mul(homo(r,(PX,PY)),room); him=mul(homo(near(r),(PX,PY)),him)
    k=ss(*T_IN,t)
    if k>0:
        full=(Z0,PX*(1-Z0),PY*(1-Z0)); A=room; rr=Z0/A[0]
        q=((full[1]-rr*A[1])/(1-rr),(full[2]-rr*A[2])/(1-rr)); r=math.exp(math.log(rr)*k)
        room=mul(homo(r,q),A); him=mul(homo(near(r),q),him)
    return room,him

# ---------- pictures
rd=lambda p,f=cv2.IMREAD_COLOR:cv2.imread(p,f)
plate=rd('board/work/plate-room.png'); mon=rd('build/work/mon2x.png')
film17=rd('screen/film-frame-17.png'); addr=rd('link/link.png',-1).astype(np.float32)
HIMJ=json.load(open('board/work/him/frames.json')); HD='board/work/him/'
_c={}
def himpic(f):
    ls=HIMJ['frames'][f]['layers']; key=json.dumps(ls)
    if key in _c: return _c[key]
    out=np.zeros((H,W,4),np.float32)
    for l in ls:
        k='F'+l['file']
        if k not in _c:
            a=cv2.imread(HD+l['file'],-1).astype(np.float32); a[...,:3]*=a[...,3:]/255; _c[k]=a
        a=_c[k]; s=l.get('scale',1); x,y=l.get('x',0),l.get('y',0); o=l.get('opacity',1)
        if s!=1 or x or y or a.shape[:2]!=(H,W):
            a=cv2.warpAffine(a,np.float32([[s,0,x],[0,s,y]]),(W,H),flags=cv2.INTER_CUBIC)
        a=np.clip(a,0,255)*o; out=out*(1-a[...,3:]/255)+a
    for k in [k for k in _c if k[0]!='F'][:-3]: del _c[k]
    if len(_c)>40:
        for k in list(_c)[:15]: del _c[k]
    _c[key]=out; return out
PADL=40
KX=lambda f:int(HIMJ['frames'][f]['layers'][0].get('x',0))
def knee(pic,f):
    """the goodbye drawings end at x 0 on his knee; carry its outline on, down and out of the picture, so no straight cut shows"""
    if not any('/bye' in l['file'] for l in HIMJ['frames'][f]['layers']) or not (pic[1700:,2+KX(f),3]>128).any(): return pic,(0,0)
    d=KX(f); k=('K',id(pic),d)           # d: the drawing slides in from d px on 597 to 599, so its edge starts there
    if k!=_k.get('k'):
        a=pic[...,3]>128; T=[np.where(a[1700:,x])[0].min() for x in (2+d,26+d)]; sl=(T[0]-T[1])/24
        o=np.zeros((H,W+PADL,4),np.float32); o[:,PADL:]=pic; y=np.arange(H)
        for i in range(1,PADL+d+1):
            q=y-sl*i*(1+.012*i); q0=np.floor(q).astype(int); w=(q-q0)[:,None].astype(np.float32); c=pic[:,1+d].copy(); c[:1700]=0
            o[:,PADL+d-i]=c[np.clip(q0,0,H-1)]*(1-w)+c[np.clip(q0+1,0,H-1)]*w
        _k.update(k=k,o=o,p=pic)
    return _k['o'],(-PADL,0)
_k={}
def warp(img,m,flags=cv2.INTER_CUBIC,border=cv2.BORDER_REPLICATE,src=1.,off=(0,0)):
    """src: pixels of img per plate pixel; off: plate position of img's corner"""
    z,tx,ty=m; s=z/src*R
    M=np.float32([[s,0,(z*off[0]+tx)*R+(s-1)/2],[0,s,(z*off[1]+ty)*R+(s-1)/2]])
    return cv2.warpAffine(img,M,(OW,OH),flags=flags,borderMode=border)

# ---------- rain: runs on its own clock, only inside the panes
random.seed(17); PANES=[(655,219,802,875),(826,219,851,875),(877,219,897,875)]
STREAM=[]
for (x0,y0,x1,y1),n in zip(PANES,(13,3,3)):
    for i in range(n):
        STREAM.append(dict(x=x0+5+(x1-x0-10)*((i+random.random()*.8)/n),y0=y0,y1=y1,v=random.uniform(70,210),ph=random.uniform(0,1),
          L=random.uniform(35,110),w=random.uniform(.9,1.9),a=random.uniform(.35,.8),k=random.uniform(.6,1.5),s=random.uniform(0,6)))
def rain(img,t,m):
    z=m[0]*R; ov=np.zeros((OH,OW),np.float32)
    P=lambda x,y:(int(round((m[0]*x+m[1])*R*16)),int(round((m[0]*y+m[2])*R*16)))
    if P(PANES[0][0],0)[0]>OW*16: return img
    for s in STREAM:
        run=s['y1']-s['y0']+s['L']+60; d=t*s['v']+s['ph']*run+14*math.sin(t*2.1*s['k']+s['s'])     # slows and lets go, never stops
        y=s['y0']+d%run; n=9; wob=lambda yy:s['x']+1.8*math.sin(yy*.045+s['s'])+.8*math.sin(yy*.13+s['s']*2)
        for i in range(n):
            ya=y-s['L']*i/n; yb=y-s['L']*(i+1)/n
            c=s['a']*(1-i/n)**1.4
            cv2.line(ov,P(wob(ya),ya),P(wob(yb),yb),c,max(1,int(round(s['w']*z))),cv2.LINE_AA,4)
        cv2.circle(ov,P(wob(y),y),int(max(1.,s['w']*1.25*z)*16),min(1,s['a']*1.25),-1,cv2.LINE_AA,4)
    mask=np.zeros((OH,OW),np.float32)
    for x0,y0,x1,y1 in PANES: cv2.rectangle(mask,P(x0,y0),P(x1,y1),1,-1,cv2.LINE_AA,4)
    ov=(ov*mask)[...,None]; return img*(1-ov*.75)+np.float32([255,190,120])*ov*.75

# ---------- the screen's own light: colour follows what it shows
def soft(cx,cy,rx,ry):
    y,x=np.mgrid[0:H,0:W].astype(np.float32); return np.exp(-(((x-cx)/rx)**2+((y-cy)/ry)**2))
desk=soft(259,1050,300,75); desk[:1022]*=0; desk[1022:1030]*=np.linspace(0,1,8)[:,None]; desk[1180:]*=np.exp(-np.arange(H-1180)/8.)[:,None]
desk[:,:]*=1; desk=desk.astype(np.float32)
cheek=np.clip(1-(np.mgrid[0:H,0:W][1]-500)/230.,0,1).astype(np.float32)**1.5*soft(560,800,400,330)
LIGHT=None
def lights():
    """mean colour of the screen per frame, eased over about 0.25 s so nothing flickers"""
    c='build/work/lights.npy'
    if os.path.exists(c) and os.path.getmtime(c)>os.path.getmtime('screen/screen.mp4'): return np.load(c)
    raw=subprocess.run(['ffmpeg','-v','error','-i','screen/screen.mp4','-vf','scale=16:9:flags=area','-pix_fmt','bgr24','-f','rawvideo','-'],capture_output=True).stdout
    a=np.frombuffer(raw,np.uint8).reshape(-1,144,3).astype(np.float32).mean(1); k=np.exp(-.5*(np.arange(-9,10)/3.5)**2); k/=k.sum()
    o=np.stack([np.convolve(np.pad(a[:,i],9,'edge'),k,'valid') for i in range(3)],1); np.save(c,o); return o
COOL=np.float32([1.12,1.0,.86])

def sample(f,t,scr,film):
    room,him=cam(t); z=room[0]
    if z>6.9 and film is not None and (z*FILM[0]+room[1])<=1 and (z*(FILM[0]+FILM[2])+room[1])>=W-1: pass
    # room
    a=min(1,max(0,(math.log(z)-math.log(1.45))/(math.log(2.7)-math.log(1.45)))); a=a*a*(3-2*a)
    img=None
    seen=z*489+room[1]<W          # the plate shows beside the close drawing
    if a<1 or seen: img=warp(plate,room).astype(np.float32)
    if a>0:
        b=warp(mon,room,src=MON*2,off=(0,MONY)).astype(np.float32)
        if a<1 or seen:
            # the close drawing has edges at plate x 500, y 334 and 1223: fade out before them
            e=warp(EDGE,room,cv2.INTER_LINEAR,cv2.BORDER_CONSTANT,src=.5)[...,None]*a; img=img*(1-e)+b*e
        else: img=b
    if z<2.5: img=rain(img,t,room)
    base=LIGHT[200]; L=np.clip(base+(LIGHT[f]-base)*2.4,30,170)*COOL       # the change of picture reads as a change of light
    if z<6: img=img+warp(desk,room,cv2.INTER_LINEAR)[...,None]*L*.42
    # screen
    s=z*R*(SCR[2]-SCR[0])/3840; lv=0
    while s*2**lv<.5 and lv<len(scr)-1: lv+=1
    src=scr[lv]; sw=src.shape[1]/(SCR[2]-SCR[0]); 
    pic=warp(src,room,cv2.INTER_CUBIC,cv2.BORDER_REPLICATE,src=sw,off=SCR[:2]).astype(np.float32)
    x0,y0,x1,y1=[v*R for v in (z*SCR[0]+room[1],z*SCR[1]+room[2],z*SCR[2]+room[1],z*SCR[3]+room[2])]
    def box(x0,y0,x1,y1):
        X=np.clip(np.arange(OW)+1-x0,0,1)*np.clip(x1-np.arange(OW),0,1); Y=np.clip(np.arange(OH)+1-y0,0,1)*np.clip(y1-np.arange(OH),0,1)
        return (Y[:,None]*X[None]).astype(np.float32)[...,None]
    m=box(x0,y0,x1,y1); img=img*(1-m)+pic*m
    # the film itself, at full size, laid over its own place when we are close
    fa=min(1,max(0,(z-3)/2.5))
    if film is not None and fa>0:
        fw=W/FILM[2]; fx=warp(film,room,cv2.INTER_CUBIC,cv2.BORDER_REPLICATE,src=fw,off=FILM[:2]).astype(np.float32)
        q=(z*FILM[0]+room[1],z*FILM[1]+room[2],z*(FILM[0]+FILM[2])+room[1],z*(FILM[1]+FILM[3])+room[2])
        if z>Z0*.9995: q=(-9,-9,W+9,H+9)
        m=box(*[v*R for v in q])*fa; img=img*(1-m)+fx*m
    # him
    h=him[0]
    if h<9:
        hj=HIMJ['frames'][f]['him']; p=hj['pivot']; own=(hj['scale'],p[0]*(1-hj['scale'])+hj['x'],p[1]*(1-hj['scale'])+hj['y'])
        if 118<f: own=(hj['scale'],p[0]*(1-hj['scale']),own[2])         # the slide with the push is done by our camera
        g=mul(him,own); kp,ko=knee(himpic(f),f); b=warp(kp,g,cv2.INTER_CUBIC,cv2.BORDER_CONSTANT,off=ko)
        b[...,:3]+=warp(cheek,g,cv2.INTER_LINEAR,cv2.BORDER_CONSTANT)[...,None]*L*.26*(b[...,3:]/255)*(1 if 125<f<655 else .5)
        if h>1.6: b=cv2.GaussianBlur(b,(0,0),min(9,(h-1.6)*3.2)*R+.01)
        al=np.clip(b[...,3:]/255,0,1); img=img*(1-al)+b[...,:3]
    return np.clip(img,0,255)
EDGE=np.ones((960,540),np.float32); yy,xx=np.mgrid[0:960,0:540]*2.
EDGE=(np.clip((499-xx)/9,0,1)*np.clip((yy-335)/60,0,1)*np.clip((1222-yy)/14,0,1)).astype(np.float32)

def frame(f,scr,film):
    t=f/FPS; z=cam(t)[0]; z2=cam(t+1/FPS)[0]; z1=cam(max(0,t-1/FPS))[0]
    sh=.32 if t<21.5 else .17      # the way in: shorter shutter and soft-ended blur, or small text looks doubled
    sp=max(abs(z2[0]/z[0]-1),abs(z[0]/z1[0]-1))*960*sh; n=min(36,max(1,int(math.ceil(sp/1.25)))) if f not in (0,683) else 1
    if 655<=f<=674: n=max(n,18)
    if HALF: n=max(1,min(n,5))
    if n==1: img=sample(f,t,scr,film)
    else:
        w=np.ones(n) if t<21.5 else np.sin(np.pi*(np.arange(n)+.5)/n); w=w/w.sum(); k=sh if t<21.5 else sh*1.3
        img=sum(float(w[i])*sample(f,t+((i+.5)/n-.5)*k/FPS,scr,film) for i in range(n))
    # web address bar: rises 24 px and fades in over 551 to 558 ("Link bio mein"), still, fades out over 640 to 647, before he turns
    u=min(1,max(0,(f-550)/8)); o=1-(1-u)**3; dy=24*(1-o); o*=1-min(1,max(0,(f-639)/8))**2
    if o>0:
        a=addr.copy(); a[...,:3]*=a[...,3:]/255
        if dy or R!=1: a=cv2.warpAffine(a,np.float32([[R,0,(R-1)/2],[0,R,dy*R+(R-1)/2]]),(OW,OH),flags=cv2.INTER_LINEAR if R==1 else cv2.INTER_AREA)
        img=img*(1-a[...,3:]/255*o)+a[...,:3]*o
    return np.clip(img+.5,0,255).astype(np.uint8)

def reader(p,w,h,a):
    return subprocess.Popen(['ffmpeg','-v','error','-ss',f'{max(0,(a-.5)/30):.4f}','-i',p,'-pix_fmt','bgr24','-f','rawvideo','-'],stdout=subprocess.PIPE,bufsize=w*h*3)
def pull(pr,w,h):
    b=pr.stdout.read(w*h*3); return np.frombuffer(b,np.uint8).reshape(h,w,3)
def pyr(s):
    o=[s]
    for _ in range(4 if not HALF else 5): o.append(cv2.resize(o[-1],None,fx=.5,fy=.5,interpolation=cv2.INTER_AREA))
    return o
def run(a,b,sink):
    global LIGHT; LIGHT=lights(); S=reader('screen/screen.mp4',3840,2090,a); F=reader('screen/film-full.mp4',W,H,a) if a<103 else None
    for f in range(a,b):
        s=pull(S,3840,2090); film=pull(F,W,H) if f<103 else (film17 if f>=660 else None); sink(f,frame(f,pyr(s),film))
    S.kill(); F and F.kill()
if __name__=='__main__':
    if '--still' in sys.argv:
        d=arg('--dir'); 
        for f in map(int,arg('--still').split(',')): run(f,f+1,lambda f,i:cv2.imwrite(f'{d}/r{f:04d}.png',i))
    else:
        a,b=int(arg('--from',0)),int(arg('--to',N))
        ff=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','bgr24','-s',f'{OW}x{OH}','-r','30','-i','-','-vf','scale=out_color_matrix=bt709:out_range=tv','-c:v','libx264','-preset','veryfast' if HALF else 'medium','-crf','18' if HALF else '10','-pix_fmt','yuv420p','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-g','30',sys.argv[1]],stdin=subprocess.PIPE)
        run(a,b,lambda f,i:ff.stdin.write(i.tobytes())); ff.stdin.close(); ff.wait()
