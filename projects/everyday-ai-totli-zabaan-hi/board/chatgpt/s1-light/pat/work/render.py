# Test render: S-G1 plate + pat layers, 4 pats, contacts at 0.25, 0.85, 1.52, 2.25 s, 30 fps, 1080x1920.
import json, subprocess, numpy as np
from PIL import Image
FPS=30; N=90
A=['p01','p02','p03','p04','p05']; B=['p06','p07','p08','p09','p10']
HOLD=[3,5,3,3]          # lift, peak, mid, CONTACT (frames); settle holds until the next lift
CONTACTS=[0.25,0.85,1.52,2.25]
cyc=[A,B,A,B]
seq=[None]*N
for n,(c,cy) in enumerate(zip(CONTACTS,cyc)):
    cf=int(c*FPS)                       # frame showing time c
    start=cf-sum(HOLD[:3])
    if start<0:                         # first pat: shot opens mid-lift, approach squeezed to fit
        h=[2,3,2]; start=cf-sum(h)
    else: h=HOLD[:3]
    f=start
    for d,(dur,name) in enumerate(zip(h+[None],cy[:4])):
        end=cf if d<3 else N
        dur=dur if d<3 else None
        for k in range(f,(f+dur) if dur else N): seq[k]=name
        f=f+(dur or 0)
    for k in range(cf+HOLD[3],N): seq[k]=cy[4]
pl=Image.open('../S-G1.png').convert('RGB')
lay={n:Image.open(f'layers/{n}.png') for n in A+B}
comp={}
for n in A+B:
    c=pl.copy(); c.alpha_composite if False else c.paste(lay[n],(0,0),lay[n]); comp[n]=c.resize((1080,1920),Image.LANCZOS)
ff=subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','rawvideo','-pix_fmt','rgb24','-s','1080x1920','-r',str(FPS),'-i','-',
    '-c:v','libx264','-crf','16','-pix_fmt','yuv420p','-movflags','+faststart','pat-test.mp4'],stdin=subprocess.PIPE)
for n in seq: ff.stdin.write(np.asarray(comp[n]).tobytes())
ff.stdin.close(); ff.wait()
runs=[];
for k,n in enumerate(seq):
    if not runs or runs[-1][0]!=n: runs.append([n,k,1])
    else: runs[-1][2]+=1
json.dump([dict(layer=n,start_s=round(k/FPS,3),frames=c) for n,k,c in runs],open('work/render-seq.json','w'),indent=0)
print(' '.join(f'{n}@{k}x{c}' for n,k,c in runs))
