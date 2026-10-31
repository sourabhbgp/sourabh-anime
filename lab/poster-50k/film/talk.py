import json, os, subprocess
from PIL import Image
os.chdir(os.path.dirname(os.path.abspath(__file__)))
st=json.load(open('../mouth/states.json')); S=st['states']; SF=st['fps']
base=Image.open('../S2.png').convert('RGB')
WIND=[f'../wind/{i:04d}.png' for i in range(240)]
def wind_base(f):
    k=f%478; k=k if k<240 else 477-k
    return Image.open(WIND[k]).convert('RGB').crop((0,0,941,1670))
M=[Image.open(f'../mouth/mouth{i}.png').convert('RGBA') for i in range(4)]
E=[None]+[Image.open(f'../eyes/eyes{i}.png').convert('RGBA') for i in range(0,4)]  # 1 half,2 closed,3 sorry,4 sincere
def blink(t,t0): # half,closed,half over 6 frames at 30fps
    d=(t-t0)*30
    return 1 if 0<=d<2 or 4<=d<6 else (2 if 2<=d<4 else None)
def eyes_at(t):
    for t0 in (13.6,16.6,31.9,34.2,39.6,43.2):
        b=blink(t,t0)
        if b: return b
    if 15.4<=t<18.9: return 3
    if 30.2<=t<35.6: return 4
    return None
FPS=30; X=0.3
# (seg index, start, end, crop box in S2, z0, z1, fx, fy)
jobs=[(5,12.4,18.6,(150,180,800,1330),1.0,1.15,.5,.35),(9,30.2,35.3,(250,250,700,1050),1.0,1.10,.5,.35),(11,38.0,44.83,(150,180,800,1330),1.0,1.18,.5,.3)]
SETS={5:'E1',9:'E2',11:'E3'}
for idx,a,b,box,z0,z1,fx,fy in jobs:
    FS=[Image.open(f'../expr/{SETS[idx]}/face{i}.png').convert('RGBA') for i in range(4)]
    MAP=[0,1,3,2]
    dur=(b-a)+X; n=int(round(dur*FPS)); d=f'tk{idx}'; os.makedirs(d,exist_ok=True)
    for f in range(n):
        t=a+f/FPS; tv=t-3.5; k=int(tv*SF)
        s=S[k] if 0<=k<len(S) else 0
        im=base.copy(); fc=FS[MAP[s]]
        im.paste(fc,(425,420),fc)
        if box: im=im.crop(box)
        w,h=im.size; tw=int(h*9/16)
        if tw<w: im=im.crop(((w-tw)//2,0,(w-tw)//2+tw,h))
        else: th=int(w*16/9); im=im.crop((0,(h-th)//2,w,(h-th)//2+th))
        w,h=im.size; z=z0+(z1-z0)*f/n; cw,ch=w/z,h/z
        x=(w-cw)*fx; y=(h-ch)*fy
        im.crop((int(x),int(y),int(x+cw),int(y+ch))).resize((1080,1920),Image.LANCZOS).save(f'{d}/{f:04d}.png')
    subprocess.run(['ffmpeg','-hide_banner','-loglevel','error','-y','-framerate',str(FPS),'-i',f'{d}/%04d.png','-c:v','libx264','-crf','18','-pix_fmt','yuv420p',f'seg{idx:02d}.mp4'],check=True)
    open(f'lock{idx:02d}','w').write('talk')
print('talk done')
