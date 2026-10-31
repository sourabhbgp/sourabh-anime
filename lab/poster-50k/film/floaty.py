import os, subprocess
from PIL import Image, ImageFilter, ImageEnhance
os.chdir(os.path.dirname(os.path.abspath(__file__)))
FPS=30; X=0.3
def tall(p, fx=0.5):   # crop 9:16 from square around fx
    im=Image.open(p).convert('RGB'); w,h=im.size; tw=int(h*9/16); x=int((w-tw)*fx)
    return im.crop((x,0,x+tw,h)).resize((1080,1920),Image.LANCZOS)
def boxed(p):
    sq=Image.open(p).convert('RGB')
    bg=sq.resize((1920,1920)).crop((420,0,1500,1920)).filter(ImageFilter.GaussianBlur(30)); bg=ImageEnhance.Brightness(bg).enhance(0.55)
    bg.paste(sq.resize((1080,1080),Image.LANCZOS),(0,380)); return bg
def write(idx, frames, zoom=(1.0,1.06)):
    d=f'fl{idx}'; os.makedirs(d,exist_ok=True); n=len(frames)
    for f,im in enumerate(frames):
        z=zoom[0]+(zoom[1]-zoom[0])*f/n; w,h=im.size; cw,ch=int(w/z),int(h/z)
        im.crop(((w-cw)//2,(h-ch)//3,(w-cw)//2+cw,(h-ch)//3+ch)).resize((1080,1920),Image.BILINEAR).save(f'{d}/{f:04d}.png')
    subprocess.run(['ffmpeg','-hide_banner','-loglevel','error','-y','-framerate','30','-i',f'{d}/%04d.png','-c:v','libx264','-crf','18','-pix_fmt','yuv420p',f'seg{idx:02d}.mp4'],check=True)
    open(f'lock{idx:02d}','w').write('float'); subprocess.run(['rm','-rf',d])
# shot 7: sheets floating (22.5-25.9 + X), ping-pong on 6s
A=[tall(f'up_f1_{i}.png',0.5) for i in range(1,9)]
order=list(range(8))+list(range(6,0,-1))
frames=[]
while len(frames)<int((25.9-22.5+X)*FPS):
    for k in order: frames+= [A[k]]*6
frames=frames[:int((25.9-22.5+X)*FPS)]
write(7,frames)
# shot 10: final throw (35.3-44.83), forward on 5s then hold last
B=[boxed(f'up_f2_{i}.png') for i in range(1,9)]
frames=[]
for k in range(8): frames+=[B[k]]*(5 if k<6 else 8)
while len(frames)<int((44.83-35.3)*FPS): frames.append(B[7])
write(10,frames,(1.0,1.08))
print('floaty done')
