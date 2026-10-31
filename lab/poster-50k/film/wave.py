import os, subprocess
from PIL import Image
os.chdir(os.path.dirname(os.path.abspath(__file__)))
def tall(p):
    im=Image.open(p).convert('RGB'); w,h=im.size; tw=int(h*9/16)
    if tw<w: im=im.crop(((w-tw)//2,0,(w-tw)//2+tw,h))
    return im.resize((1080,1920),Image.LANCZOS)
F=[tall(f'wv{i}-up.png') for i in range(1,9)]
frames=[]
for cyc in range(4):
    for k in range(8): frames.append(F[k]); frames.append(F[k])  # on twos: 0.53 s per wave
    if len(frames)>=int((40.8-38.0)*30): break
while len(frames)<int((44.83-38.0)*30): frames.append(F[0])
d='wv'; os.makedirs(d,exist_ok=True); n=len(frames)
for f,im in enumerate(frames):
    z=1.0 if f<84 else 1.0+0.12*min(1,(f-84)/(n-84)); w,h=im.size; cw,ch=int(w/z),int(h/z)
    im.crop(((w-cw)//2,int((h-ch)*0.25),(w-cw)//2+cw,int((h-ch)*0.25)+ch)).resize((1080,1920),Image.BILINEAR).save(f'{d}/{f:04d}.png')
subprocess.run(['ffmpeg','-hide_banner','-loglevel','error','-y','-framerate','30','-i',f'{d}/%04d.png','-c:v','libx264','-crf','18','-pix_fmt','yuv420p','seg11.mp4'],check=True)
open('lock11','w').write('wave'); subprocess.run(['rm','-rf',d]); print('wave done',n)
