import os, subprocess
from PIL import Image
os.chdir(os.path.dirname(os.path.abspath(__file__)))
FPS=30
def L(p): return Image.open(p).convert('RGB').resize((1080,1920),Image.LANCZOS)
keys=[L('al_s1.png')]+[L(f'al_w{i}.png') for i in range(1,9)]+[L('al_s2.png')]
# key times (s): hold asleep, eased move, land awake at 1.30
times=[0.0,0.95,1.02,1.08,1.13,1.18,1.23,1.28,1.34,1.42]
total=int((3.4+0.3)*FPS); os.makedirs('wk',exist_ok=True)
for f in range(total):
    t=f/FPS
    if t<=times[0]: im=keys[0]
    elif t>=times[-1]: im=keys[-1]
    else:
        i=max(j for j in range(len(times)) if times[j]<=t)
        a=(t-times[i])/(times[i+1]-times[i]); a=a*a*(3-2*a)
        im=Image.blend(keys[i],keys[i+1],a) if i>0 or t>times[0] else keys[0]
        if i==0 and t<times[0]+0.0: im=keys[0]
    if i==0 if times[0]<t<times[1] else False: im=keys[0] if t<times[1]-0.12 else Image.blend(keys[0],keys[1],(t-(times[1]-0.12))/0.12)
    im.crop((14,24,824,1464)).resize((1080,1920),Image.BILINEAR).save(f'wk/{f:04d}.png')
n0=int(round((1.3+0.04)*FPS))
subprocess.run(['ffmpeg','-hide_banner','-loglevel','error','-y','-framerate','30','-i','wk/%04d.png','-frames:v',str(n0),'-c:v','libx264','-crf','18','-pix_fmt','yuv420p','seg00.mp4'],check=True)
subprocess.run(['ffmpeg','-hide_banner','-loglevel','error','-y','-framerate','30','-start_number',str(int(1.3*FPS)),'-i','wk/%04d.png','-c:v','libx264','-crf','18','-pix_fmt','yuv420p','seg01.mp4'],check=True)
for k in (0,1): open(f'lock{k:02d}','w').write('wake2')
subprocess.run(['rm','-rf','wk']); print('wake2 done')
