import cv2,numpy as np
F='board/frames/S4-'
def I(n): return cv2.imread(F+n+'.png').astype(int)
P={'1':'1b 1a|1a 1c|1a 1d|1a 1e|1e 1f|1f 1g|1g 1h|1b 1c','2':'2d 2e|2e 2f|2f 2g|2f 2h|2d 2h','3':'3a 3b|3a 3l|3a 3c|3c 3d|3d 3e|3e 3f|3f 3g|3g 3h|3h 3i|3i 3j|3h 3k|3h 3a','4':'4a 4b|4b 4c|4b 4d|4b 4e|4e 4f|4f 4g|4g 4h|4h 4j','5':'5c 5d|5c 5e'}
for s in P.values():
  for p in s.split('|'):
    a,b=p.split(); d=np.abs(I(a)-I(b)).max(2); r=[]
    for th in (3,24):
        m=(d>th); ys,xs=np.nonzero(m)
        r.append((round(m.mean()*100,2), [round(v,0) for v in (xs.min()/18.82,xs.max()/18.82,ys.min()/33.44,ys.max()/33.44)] if len(xs) else None))
    print(p,r)
