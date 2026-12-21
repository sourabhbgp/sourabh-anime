"""plates.py: the two empty doors at 941x1672. Night = door-night cut 1.28 closer (left 9.4 %, top 7 %), from a 2x enlargement so that it stays sharp."""
import subprocess, os, numpy as np
from PIL import Image
R='../refs/s6/'; T=os.path.expanduser('~/tools/realesrgan/')
for n in ('day-F','night-t1'):
    o=f'plates/door-{n}-2x.png'
    if not os.path.exists(o): subprocess.run([T+'realesrgan-ncnn-vulkan','-i',R+f'door-{n}.png','-o',o,'-m',T+'models','-n','realesr-animevideov3','-s','2'],check=True,stderr=subprocess.DEVNULL)
d=Image.open('plates/door-day-F-2x.png').convert('RGB'); d.resize((1882,3344),Image.LANCZOS).resize((941,1672),Image.LANCZOS).save('plates/day.png')
n=Image.open('plates/door-night-t1-2x.png').convert('RGB'); w,h=n.size; x,y=.094*w,.07*h
n.resize((941,1672),Image.LANCZOS,box=(x,y,x+w/1.28,y+h/1.28)).save('plates/night.png')
n.resize((941,1672),Image.LANCZOS).save('plates/night-wide.png')
