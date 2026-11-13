"""Render check: extract every frame of render/cuts/<CUT>.mp4, report size, count, identical neighbours and the biggest
frame-to-frame steps (whole frame and per 8x8 block max), write a contact strip of chosen frames.
usage: rcheck.py CUT [f1,f2,...]   (cwd = projects/film-01-do-thaliyan)"""
import sys, os, subprocess, glob, numpy as np
from PIL import Image
cut=sys.argv[1]; D='prod/cuts/%s/check/frames'%cut; os.makedirs(D,exist_ok=True)
for f in glob.glob(D+'/*.png'): os.remove(f)
subprocess.run(['ffmpeg','-v','error','-i','render/cuts/%s.mp4'%cut,D+'/%04d.png'],check=True)
fs=sorted(glob.glob(D+'/*.png')); print(cut,'frames',len(fs),Image.open(fs[0]).size)
prev=None; rows=[]
for i,f in enumerate(fs):
    a=np.asarray(Image.open(f).convert('L').resize((480,270)),np.float32)
    if prev is not None:
        d=np.abs(a-prev); b=d.reshape(27,10,48,10).mean((1,3)); rows.append((i,d.mean(),b.max()))
    prev=a
m=np.array([r[1] for r in rows]); bm=np.array([r[2] for r in rows])
print('identical neighbours:',[r[0] for r in rows if r[1]<1e-4])
print('mean step %.3f; block-max median %.1f'%(m.mean(),np.median(bm)))
print('biggest block steps (frame:blockmax):',' '.join('%d:%.0f'%(rows[i][0],bm[i]) for i in np.argsort(-bm)[:14]))
if len(sys.argv)>2:
    pick=[int(x) for x in sys.argv[2].split(',')]; ims=[Image.open(fs[p]).resize((960,540)) for p in pick]
    cols=2; sh=Image.new('RGB',(960*cols,540*((len(ims)+1)//cols)))
    for i,im in enumerate(ims): sh.paste(im,((i%cols)*960,(i//cols)*540))
    sh.save('prod/cuts/%s/check/strip.jpg'%cut,quality=88)
