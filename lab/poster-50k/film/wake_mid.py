import os, math, subprocess
from PIL import Image
os.chdir(os.path.dirname(os.path.abspath(__file__)))
FPS=30; X=0.3
def nine16(p):
    im=Image.open(p).convert('RGB'); w,h=im.size; tw=int(h*9/16)
    if tw<w: im=im.crop(((w-tw)//2,0,(w-tw)//2+tw,h))
    else: th=int(w*16/9); im=im.crop((0,(h-th)//2,w,(h-th)//2+th))
    return im.resize((1080,1920),Image.LANCZOS)
k1=nine16('al_s1.png'); k2=nine16('al_s2.png'); W=[nine16(f'al_w{i}.png') for i in range(1,9)]; Mm=[nine16(f'al_m{i}.png') for i in range(1,10)]
# timeline: asleep hold 0-1.0, in-betweens eased (holds in frames), then END key
orig=[k1]+W+[k2]
seq=[(k1,28)]
hold=[2,2,2,1,1,1,1,1,1,2,2,2,2,2,2,2,2,2]
inter=[]
for i in range(9): inter += [Mm[i], orig[i+1]]
inter=inter[:-1]
seq += list(zip(inter, hold[:len(inter)]))
frames=[]
for im,n in seq: frames+= [im]*n
# END key until 3.4+X
while len(frames)<int((3.4+X)*FPS): frames.append(k2)
jolt_start=sum(n for _,n in seq)-8  # shake from frame 7 into the END key
os.makedirs('wk',exist_ok=True)
for f,im in enumerate(frames):
    k=max(0,1-(f-jolt_start)/14) if f>=jolt_start else 0
    dx=0; dy=0
    z=1.16; w,h=im.size; cw,ch=int(w/z),int(h/z); x=(w-cw)//2+dx; y=(h-ch)//2+dy
    im.crop((x,y,x+cw,y+ch)).resize((1080,1920),Image.BILINEAR).save(f'wk/{f:04d}.png')
n0=int(round((1.3+0.04)*FPS))
subprocess.run(['ffmpeg','-hide_banner','-loglevel','error','-y','-framerate','30','-i','wk/%04d.png','-frames:v',str(n0),'-c:v','libx264','-crf','18','-pix_fmt','yuv420p','seg00.mp4'],check=True)
subprocess.run(['ffmpeg','-hide_banner','-loglevel','error','-y','-framerate','30','-start_number',str(int(1.3*FPS)),'-i','wk/%04d.png','-c:v','libx264','-crf','18','-pix_fmt','yuv420p','seg01.mp4'],check=True)
for i in (0,1): open(f'lock{i:02d}','w').write('wake')
subprocess.run(['rm','-rf','wk'])
print('wake done', len(frames))
