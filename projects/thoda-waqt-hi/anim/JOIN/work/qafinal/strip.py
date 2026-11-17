# strip.py OUT f0 f1 [step] [crop x,y,w,h] [tilew] [fps] [file]
import sys, subprocess, numpy as np
from PIL import Image, ImageDraw
out=sys.argv[1]; f0=int(sys.argv[2]); f1=int(sys.argv[3]); step=int(sys.argv[4]) if len(sys.argv)>4 else 1
crop=[int(v) for v in sys.argv[5].split(',')] if len(sys.argv)>5 and sys.argv[5]!='-' else [0,0,1080,1920]
tw=int(sys.argv[6]) if len(sys.argv)>6 else 270
fps=float(sys.argv[7]) if len(sys.argv)>7 else 24
src=sys.argv[8] if len(sys.argv)>8 else '../../thoda-waqt-FULL.mp4'
x,y,w,h=crop
n=f1-f0+1
p=subprocess.run(['ffmpeg','-v','error','-ss',f'{max(0,f0/fps-1):.3f}','-i',src,'-ss',f'{(f0/fps)-max(0,f0/fps-1):.4f}','-frames:v',str(n),'-vf',f'crop={w}:{h}:{x}:{y}','-f','rawvideo','-pix_fmt','rgb24','-'],capture_output=True)
a=np.frombuffer(p.stdout,np.uint8)
k=len(a)//(w*h*3); a=a[:k*w*h*3].reshape(k,h,w,3)
idx=list(range(0,k,step)); th=int(h*tw/w); cols=min(len(idx),8); rows=(len(idx)+cols-1)//cols
sheet=Image.new('RGB',(cols*tw,rows*th))
for j,i in enumerate(idx):
    im=Image.fromarray(a[i]).resize((tw,th)); d=ImageDraw.Draw(im); t=(f0+i)/fps
    d.rectangle([0,0,120,14],fill='black'); d.text((2,2),f"f{f0+i} {int(t//60)}:{t%60:06.3f}",fill='yellow')
    sheet.paste(im,((j%cols)*tw,(j//cols)*th))
sheet.save(out,quality=88); print(out,k,'frames')
