import os, sys
import numpy as np
from PIL import Image, ImageDraw
P='/Users/sourabh/Desktop/sourabh-anime/projects/thoda-waqt-hi/'
def pp(n):
    p=P+f'board/frames/{n}.png'
    return p if os.path.exists(p) else P+f's1-recut/frames/{n}.png'
out=sys.argv[1]; ns=sys.argv[2:]
s=0.55
tw,th=int(941*s),int(1672*s)
sh=Image.new('RGB',(tw*len(ns),th+20),'black'); d=ImageDraw.Draw(sh)
for i,n in enumerate(ns):
    im=Image.open(pp(n)).convert('RGB').resize((tw,th))
    dd=ImageDraw.Draw(im)
    for x in range(100,941,100):
        dd.line([(x*s,0),(x*s,th)],fill=(0,255,0),width=1); dd.text((x*s+2,2),str(x),fill='yellow')
    for y in range(100,1672,100):
        dd.line([(0,y*s),(tw,y*s)],fill=(0,255,0),width=1); dd.text((2,y*s+2),str(y),fill='yellow')
    sh.paste(im,(i*tw,0)); d.text((i*tw+4,th+4),n,fill='yellow')
sh.save(out)
