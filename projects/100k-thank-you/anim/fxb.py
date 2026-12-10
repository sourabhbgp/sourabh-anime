"""Small shared kit for S1-01, S1-02, S2-05: green matte, affine paste, dust, encode. Canvas work is in key-hd px (1440x2559)."""
import numpy as np, subprocess, os
from PIL import Image
from scipy import ndimage as nd
W,H=1080,1920; KW=1188; KH=2111; S=KW/941
ESR=os.path.expanduser('~/tools/realesrgan/')
def up(path, w=KW):
    out=path[:-4]+f'-hd{w}.png'
    if not os.path.exists(out) or os.path.getmtime(out)<os.path.getmtime(path):
        subprocess.run([ESR+'realesrgan-ncnn-vulkan','-i',path,'-o',out+'.t.png','-m',ESR+'models','-n','realesr-animevideov3','-s','4'],check=True,capture_output=True)
        im=Image.open(out+'.t.png').convert('RGB'); im.resize((w,round(im.height*w/im.width)),Image.LANCZOS).save(out); os.remove(out+'.t.png')
    return out
def load(p): return np.asarray(Image.open(p).convert('RGB')).astype(np.float32)
def fitkey(a):
    return np.asarray(Image.fromarray(a.astype(np.uint8)).resize((KW,KH),Image.LANCZOS)).astype(np.float32) if a.shape[:2]!=(KH,KW) else a
def matte(a, erode=1.0):
    """RGBA from a drawing on pure green."""
    r,g,b=a[...,0],a[...,1],a[...,2]
    green=np.clip((g-np.maximum(r,b)-25)/75,0,1)
    al=1-green; al=nd.gaussian_filter(nd.minimum_filter(al,3),0.8) if erode else al
    out=a.copy(); m=np.maximum(r,b); out[...,1]=np.minimum(g,np.where(al<0.98,m,g))
    lab,n=nd.label(al>0.5)
    if n>1:
        sz=nd.sum(al>0.5,lab,range(1,n+1)); keep=np.isin(lab,[i+1 for i,z in enumerate(sz) if z>400]); keep=nd.maximum_filter(keep,7); al=al*keep
    return np.dstack([out,al*255])
def premul(L): p=L.copy(); p[...,:3]*=p[...,3:]/255; return p
def warp(img, sx, sy, tx, ty, ow=W, oh=H, order=1):
    """out(x,y)=img((x-tx)/sx,(y-ty)/sy), sub-pixel, via PIL affine bicubic on float-safe uint8."""
    ch=[]
    im=Image.fromarray(np.clip(img,0,255).astype(np.uint8), 'RGBA' if img.shape[2]==4 else 'RGB')
    return np.asarray(im.transform((ow,oh),Image.AFFINE,(1/sx,0,-tx/sx+0.5/sx-0.5,0,1/sy,-ty/sy+0.5/sy-0.5),Image.BICUBIC)).astype(np.float32)
def cam(img, z, fx=.5, fy=.5, dx=0, dy=0, ss=2):
    """push z around point (fx,fy) of the frame; img is key-hd sized. dx,dy in out px."""
    b=W/img.shape[1]; s=b*z
    tx=W*fx-img.shape[1]*fx*s+dx; ty=H*fy-img.shape[0]*fy*s+dy
    return warp(img,s,s,tx,ty)
def over(bg, pm): return bg*(1-pm[...,3:]/255)+pm[...,:3]
def ease(t): t=np.clip(t,0,1); return t*t*(3-2*t)
def eout(t): t=np.clip(t,0,1); return 1-(1-t)**3
def soft(x,y,r,cx,cy): return np.exp(-(((x-cx)/r)**2+((y-cy)/r)**2))
class Motes:
    def __init__(s,n,seed,vx=-6,vy=-5,box=(0,0,W,H),size=(1.2,3.2),col=(255,214,140),amax=.55):
        r=np.random.default_rng(seed); s.b=box; s.x=r.uniform(box[0],box[2],n); s.y=r.uniform(box[1],box[3],n); s.z=r.uniform(*size,n)
        s.p=r.uniform(0,6.28,n); s.vx=vx*r.uniform(.5,1.5,n); s.vy=vy*r.uniform(.4,1.6,n); s.a=r.uniform(.25,1,n)*amax; s.col=np.array(col,np.float32)
    def draw(s,f,t):
        w,h=s.b[2]-s.b[0],s.b[3]-s.b[1]
        for i in range(len(s.x)):
            x=s.b[0]+(s.x[i]-s.b[0]+s.vx[i]*t)%w+6*np.sin(t*1.1+s.p[i]); y=s.b[1]+(s.y[i]-s.b[1]+s.vy[i]*t)%h
            e=min((y-s.b[1])/60,(s.b[3]-y)/60,(x-s.b[0])/60,(s.b[2]-x)/60,1); a=s.a[i]*max(e,0)*(.65+.35*np.sin(t*1.7+s.p[i]*3)); spot(f,x,y,s.z[i],a,s.col)
def spot(f,x,y,r,a,col):
    R=int(r*3)+2; x0,x1,y0,y1=int(max(x-R,0)),int(min(x+R+1,W)),int(max(y-R,0)),int(min(y+R+1,H))
    if x0>=x1 or y0>=y1 or a<=0: return
    yy,xx=np.mgrid[y0:y1,x0:x1]; m=(a*np.exp(-((xx-x)**2+(yy-y)**2)/(r*r)))[...,None]
    f[y0:y1,x0:x1]=f[y0:y1,x0:x1]*(1-m)+col*m
def puff(f,t,cx,cy,half,seed,n=220,power=1.0,col=(246,196,110)):
    """gold dust kicked out from both sides of a sole. t seconds since landing. Slow-mo: 1.6 s life."""
    if t<0 or t>2.2: return
    r=np.random.default_rng(seed); col=np.array(col,np.float32)
    for i in range(n):
        sd=-1 if i%2 else 1; life=r.uniform(.8,2.1); v=r.uniform(40,250)*power; up_=r.uniform(20,170)*power; sz=r.uniform(1.3,3.6); st=r.uniform(.55,1.02); ph=r.uniform(0,6)
        if t>life: continue
        k=1-np.exp(-2.6*t); x=cx+sd*(half*st+v*k*.55)+5*np.sin(ph+t*2); y=cy-up_*k+18*t*t+r.uniform(-8,8)
        spot(f,x,y,sz,.85*(1-t/life)*min(1,t/.05),col)
    for i in range(16):   # soft cloud
        sd=-1 if i%2 else 1; k=1-np.exp(-2.2*t); x=cx+sd*(half*.95+r.uniform(10,120)*k*power); y=cy-r.uniform(5,60)*k*power; spot(f,x,y,(18+50*k)*r.uniform(.6,1.1),.16*power*max(0,1-t/1.5)*min(1,t/.06),col)
class Enc:
    def __init__(s,path): s.p=subprocess.Popen(['ffmpeg','-y','-v','error','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r','30','-i','-','-an','-c:v','libx264','-crf','12','-preset','medium','-pix_fmt','yuv420p','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-vf','scale=out_color_matrix=bt709:out_range=tv',path],stdin=subprocess.PIPE); s.n=0
    def add(s,f): s.p.stdin.write(np.clip(f+.5,0,255).astype(np.uint8).tobytes()); s.n+=1
    def close(s): s.p.stdin.close(); s.p.wait(); print('frames',s.n)
def strip(frames,path,cols=6,w=360):
    ims=[Image.fromarray(np.clip(f,0,255).astype(np.uint8)).resize((w,round(w*16/9)),Image.LANCZOS) for f in frames]; h=ims[0].height
    sh=Image.new('RGB',(cols*w,-(-len(ims)//cols)*h))
    for i,m in enumerate(ims): sh.paste(m,((i%cols)*w,(i//cols)*h))
    sh.save(path)
_FN=None
def _run(f): return np.clip(_FN(f)+.5,0,255).astype(np.uint8)
def render(n,fn,path,strip_at,strip_path,procs=4):
    """frames in parallel (fork), written in order"""
    global _FN; _FN=fn
    import multiprocessing as mp
    e=Enc(path); st=[]
    with mp.get_context('fork').Pool(procs) as p:
        for i,x in enumerate(p.imap(_run,range(n),chunksize=2)):
            e.p.stdin.write(x.tobytes()); e.n+=1
            if i in strip_at: st.append(x)
    e.close(); strip(st,strip_path)
