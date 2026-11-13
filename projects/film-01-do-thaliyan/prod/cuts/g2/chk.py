"""frame-by-frame self-check helper: dump frames, print the frame-step difference, save strips.
usage: chk.py <cut> [x0,y0,x1,y1 scale cols f1,f2,...]..."""
import sys, os, subprocess, shutil, numpy as np
from PIL import Image
R='/Users/sourabh/Desktop/sourabh-anime/projects/film-01-do-thaliyan/'
cut=sys.argv[1]; fd=R+'prod/cuts/%s/chk/f'%cut; shutil.rmtree(fd,ignore_errors=True); os.makedirs(fd)
subprocess.run(['ffmpeg','-v','error','-i',R+'render/cuts/%s.mp4'%cut,fd+'/%03d.png'],check=True)
n=len(os.listdir(fd)); prev=None; out=[]
for i in range(1,n+1):
    a=np.asarray(Image.open(fd+'/%03d.png'%i).convert('L').resize((480,270)),np.float32)
    if prev is not None: out.append(np.abs(a-prev).mean())
    prev=a
print(cut,n,'frames', Image.open(fd+'/001.png').size); print('step diff x100:',' '.join('%d'%(v*100) for v in out)); print('identical pairs:',[i+1 for i,v in enumerate(out) if v==0])
k=0
args=sys.argv[2:]
while args:
    box=[int(v) for v in args[0].split(',')]; sc=float(args[1]); cols=int(args[2]); fr=[int(v) for v in args[3].split(',')]; args=args[4:]
    w,h=int((box[2]-box[0])*sc),int((box[3]-box[1])*sc); rows=(len(fr)+cols-1)//cols; s=Image.new('RGB',(cols*w,rows*h))
    for i,f in enumerate(fr): s.paste(Image.open(fd+'/%03d.png'%(f+1)).crop(box).resize((w,h),Image.LANCZOS),((i%cols)*w,(i//cols)*h))
    s.save(R+'prod/cuts/%s/chk/strip%d.jpg'%(cut,k),quality=90); k+=1
