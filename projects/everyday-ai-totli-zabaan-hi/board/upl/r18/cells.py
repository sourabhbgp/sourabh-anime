# split a 2x2 grid image into 4 cells by white gutters
import sys, numpy as np
from PIL import Image
im=Image.open(sys.argv[1]).convert('RGB'); a=np.array(im).astype(int); out=sys.argv[2]
white=(a.min(2)>235)
def runs(prof,n):
    # find gutter centre near middle
    m=len(prof)//2; best=None
    for i in range(int(len(prof)*.4),int(len(prof)*.6)):
        if prof[i]>0.97 and (best is None or abs(i-m)<abs(best-m)): best=i
    return best
cx=runs(white.mean(0),0); cy=runs(white.mean(1),0)
print('gutter',cx,cy,im.size)
def trim(x0,y0,x1,y1):
    w=white[y0:y1,x0:x1]
    cols=np.nonzero(w.mean(0)<0.9)[0]; rows=np.nonzero(w.mean(1)<0.9)[0]
    return (x0+cols[0],y0+rows[0],x0+cols[-1]+1,y0+rows[-1]+1)
W,H=im.size
boxes=[trim(0,0,cx,cy),trim(cx,0,W,cy),trim(0,cy,cx,H),trim(cx,cy,W,H)]
for i,b in enumerate(boxes):
    im.crop(b).save(f'{out}-c{i+1}.png'); print(i+1,b,b[2]-b[0],b[3]-b[1])
