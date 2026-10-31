import os, math, random, subprocess
from PIL import Image, ImageDraw, ImageEnhance
os.chdir(os.path.dirname(os.path.abspath(__file__)))
FPS=30; X=0.3; random.seed(7)
def frame_crop(im,z,fx,fy,dx=0,dy=0):
    w,h=im.size; cw,ch=w/z,h/z; x=(w-cw)*fx+dx; y=(h-ch)*fy+dy
    x=max(0,min(w-cw,x)); y=max(0,min(h-ch,y))
    return im.crop((int(x),int(y),int(x+cw),int(y+ch))).resize((1080,1920),Image.BILINEAR)
def render(idx,img,a,b,z0,z1,fx,fy,fx_fn=None,last=False):
    base=Image.open(img).convert('RGB'); dur=(b-a)+(0 if last else X); n=int(round(dur*FPS)); d=f'an{idx}'; os.makedirs(d,exist_ok=True)
    for f in range(n):
        t=a+f/FPS; z=z0+(z1-z0)*f/n
        im,dx,dy=(fx_fn(base,t,f) if fx_fn else (base,0,0))
        frame_crop(im,z,fx,fy,dx,dy).save(f'{d}/{f:04d}.png')
    subprocess.run(['ffmpeg','-hide_banner','-loglevel','error','-y','-framerate',str(FPS),'-i',f'{d}/%04d.png','-c:v','libx264','-crf','18','-pix_fmt','yuv420p',f'seg{idx:02d}.mp4'],check=True)
    open(f'lock{idx:02d}','w').write('anim'); subprocess.run(['rm','-rf',d])
# shot 2 (awake): jolt shake at its start, decaying
def jolt(base,t,f):
    k=max(0,1-(t-1.3)/0.45); s=60*k
    return base, s*math.sin(f*2.7), s*math.cos(f*3.1)
render(1,'s2.png',1.3,3.4,1.04,1.10,.55,.3,jolt)
# shot 3 (phone): buzz shake in two bursts + screen glow pulse
def buzz(base,t,f):
    on=(3.4<=t<3.75) or (3.95<=t<4.3)
    g=1+0.08*math.sin(t*9)
    im=ImageEnhance.Brightness(base).enhance(g)
    s=14 if on else 0
    return im, s*math.sin(f*4.0), s*math.cos(f*5.3)
render(2,'s3.png',3.4,6.4,1.0,1.10,.5,.5,buzz)
# shot 4 (30M monitor): falling confetti
W,H=Image.open('s4.png').size
conf=[[random.uniform(0,W),random.uniform(-H,H*0.6),random.uniform(260,520),random.choice([(255,90,140),(90,200,255),(255,220,60),(140,255,140)]),random.uniform(0,6.28)] for _ in range(90)]
def confetti(base,t,f):
    im=base.copy(); d=ImageDraw.Draw(im); tt=t-6.4
    for x,y,v,c,ph in conf:
        yy=(y+v*tt*2)%(H*1.2)-H*0.1; xx=x+40*math.sin(tt*2+ph); r=abs(math.sin(tt*5+ph))
        d.rectangle([xx,yy,xx+28,yy+10+40*r],fill=c)
    return im,0,0
render(3,'s4.png',6.4,8.9,1.0,1.10,.55,.4,confetti)
print('anim done')
