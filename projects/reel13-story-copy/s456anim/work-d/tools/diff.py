import numpy as np
from PIL import Image
F=lambda n: np.asarray(Image.open(f'projects/reel13-story-copy/board/frames/{n}.png').convert('RGB'),np.float32)
def regions(a,b,name):
    d=np.abs(a-b).max(2)
    print(name,'mean diff',d.mean())
    for (y0,y1) in [(0,300),(300,700),(700,1100),(1100,1400),(1400,1672)]:
        for (x0,x1) in [(0,300),(300,640),(640,941)]:
            print(f'  y{y0}-{y1} x{x0}-{x1}: {d[y0:y1,x0:x1].mean():5.1f}',end='')
        print()
regions(F('S5-01a'),F('S5-01b'),'01a-01b')
regions(F('S5-03a'),F('S5-03b'),'03a-03b')
regions(F('S5-03a'),F('S5-03c'),'03a-03c')
