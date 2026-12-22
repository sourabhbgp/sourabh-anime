"""registers the sheet cells to the locked S4-3a head (1x crop 640 px at 130,140) and saves them as work-s4k/reg/<sheet>-<cell>.png"""
import sys; sys.path.insert(0,'/Users/sourabh/Desktop/sourabh-anime/projects/reel16-kitne-aaye/board/work-s4')
from lib4 import *
import lib4; os.makedirs('work-s4k/reg',exist_ok=True)
B=load('work-s4/out/film/S4-3a.png'); b=B[140:780,130:770]
for s in sys.argv[1:]:
    a=load(f'work-s4k/{s}.png'); w=(a.min(2)>232); n=a.shape[0]
    cs=[]
    for y0,y1 in ((0,n//2),(n//2,n)):
        for x0,x1 in ((0,n//2),(n//2,n)):
            q=w[y0:y1,x0:x1]; r=np.where(q.mean(1)<.8)[0]; c=np.where(q.mean(0)<.8)[0]; cs.append(a[y0+r[0]:y0+r[-1]+1,x0+c[0]:x0+c[-1]+1])
    for i,c in enumerate(cs):
        e=cv2.resize(c,(640,640),interpolation=cv2.INTER_CUBIC); o=fit(b,e,(40,40,560,600),[(160,220,480,430),(225,460,330,530)],s); save(o,f'work-s4k/reg/{s}-{i+1}.png')
