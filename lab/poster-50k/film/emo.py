import os, subprocess
from PIL import Image
os.chdir(os.path.dirname(os.path.abspath(__file__)))
FPS=30
parts=[('x0-up.png',25.9,27.2),('x1-up.png',27.2,28.45),('x2-up.png',28.45,30.5)]
os.makedirs('em',exist_ok=True); f=0
for img,a,b in parts:
    im=Image.open(img).convert('RGB').resize((1080,1920),Image.LANCZOS); n=int(round((b-a)*FPS))
    for k in range(n):
        p=min(1,k/6); z=1.10-0.10*(1-(1-p)**3) + 0.04*k/n   # punch-in settle then slow push
        w,h=im.size; cw,ch=int(w/z),int(h/z); x=(w-cw)//2; y=int((h-ch)*0.4)
        im.crop((x,y,x+cw,y+ch)).resize((1080,1920),Image.BILINEAR).save(f'em/{f:04d}.png'); f+=1
subprocess.run(['ffmpeg','-hide_banner','-loglevel','error','-y','-framerate','30','-i','em/%04d.png','-c:v','libx264','-crf','18','-pix_fmt','yuv420p','seg08.mp4'],check=True)
open('lock08','w').write('emo'); subprocess.run(['rm','-rf','em']); print('emo done',f)
