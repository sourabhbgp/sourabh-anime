import subprocess, os
from PIL import Image
os.chdir(os.path.dirname(os.path.abspath(__file__)))
def prep(src, out, box=None):
    im=Image.open(src).convert('RGB')
    if box: im=im.crop(box)
    w,h=im.size; tw=int(h*9/16)
    if tw<w: im=im.crop(((w-tw)//2,0,(w-tw)//2+tw,h))
    else:
        th=int(w*16/9); im=im.crop((0,(h-th)//2,w,(h-th)//2+th))
    im.resize((2160,3840),Image.LANCZOS).save(out)
import sys
if 'skip' not in sys.argv:
  pass
prep('g1-up.png','s1.png'); prep('g2-up.png','s2.png'); prep('g3-up.png','s3.png'); prep('g4-up.png','s4.png')
prep('../T3.png','s5.png',(0,0,941,1480)); prep('../S2.png','s6.png'); 
prep('../P1.png','s8.png'); prep('../D3.png','s9.png',(0,0,941,1480)); prep('../S2.png','s10.png',(250,250,700,1050)); prep('../Q2.png','s11.png')
# (img, start, end, zoom_from, zoom_to, focus_x, focus_y)
shots=[('s1.png',0,1.3,1.0,1.06,.5,.4),('s2.png',1.3,3.4,1.04,1.10,.55,.3),('s3.png',3.4,6.4,1.0,1.10,.5,.5),
('s4.png',6.4,8.9,1.0,1.10,.55,.4),('s5.png',8.9,12.4,1.0,1.08,.5,.3),('s6.png',12.4,18.6,1.0,1.15,.45,.3),
('s7.png',18.6,22.5,1.0,1.25,.3,.45),('s8.png',22.5,25.9,1.0,1.08,.5,.35),('s9.png',25.9,30.2,1.0,1.10,.6,.3),
('s10.png',30.2,35.3,1.0,1.10,.5,.35),('s11.png',35.3,38.0,1.10,1.0,.45,.35),('s11.png',38.0,44.83,1.0,1.0,.5,.5)]
FPS=30; X=0.3; parts=[]
for i,(img,a,b,z0,z1,fx,fy) in enumerate(shots):
    dur=(b-a)+(X if i<len(shots)-1 else 0); n=int(round(dur*FPS))
    z=f"{z0}+({z1}-{z0})*on/{n}"
    vf=(f"zoompan=z='{z}':x='(iw-iw/zoom)*{fx}':y='(ih-ih/zoom)*{fy}':d={n}:s=1080x1920:fps={FPS},format=yuv420p")
    out=f'seg{i:02d}.mp4'; parts.append((out,dur))
    if os.path.exists(f'lock{i:02d}'): continue
    subprocess.run(['ffmpeg','-hide_banner','-loglevel','error','-y','-loop','1','-i',img,'-vf',vf,'-frames:v',str(n),'-c:v','libx264','-crf','18',out],check=True)

inputs=[]
for p,_ in parts: inputs+=['-i',p]
fc=''; prev='[0:v]'
for i in range(1,len(parts)):
    a=shots[i][1]
    d=0.04 if i==1 else X
    off=a if i==1 else a-X/2
    fc+=f"{prev}[{i}:v]xfade=transition=fade:duration={d}:offset={off:.3f}[v{i}];"
    prev=f'[v{i}]'
n=len(parts)
fc+=f"{prev}[{n}:v]overlay=0:0:enable='gte(t,40)'[vo]"
subprocess.run(['ffmpeg','-hide_banner','-loglevel','error','-y',*inputs,'-loop','1','-i','credit.png','-i','../audio/FINAL-audio-born-of-the-sky.m4a','-filter_complex',fc,'-map','[vo]','-map',f'{n+1}:a','-c:v','libx264','-crf','19','-pix_fmt','yuv420p','-c:a','aac','-b:a','192k','-t','44.83','../story-50k-v1.mp4'],check=True)
print('done')
