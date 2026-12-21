"""S6-6 round 2: same as build.py, only the fall is new (frames 82 to 112). Frozen until 95 (3.17), then gravity on ones: 7 frames, knees on the tile at 102 (3.40), body sinks a little too deep at 104 and 105, still from 107 (3.57). Same commands as build.py, run from the reel folder."""
import sys,os,importlib.util as U
s_=U.spec_from_file_location('s6end_build','video/s6end/work/build.py'); B=U.module_from_spec(s_); s_.loader.exec_module(B)   # by path: video/s6last/work has a build.py too
old=B.sink; START,HIT=95,102
# impact: the knees stay, the body goes on down, a little below the end pose, and comes back
LAND={102:('4',190.),103:('4',222.),104:('5',258.),105:('5',263.),106:('5',256.)}
USE={96:'1',97:'2',98:'2',99:'25',100:'3',101:'35'}
def sink(f):
    if f<=81 or f>=113: return old(f)
    if f<=START: return old(81)                                          # the hair of give he already has at 2.67 to 2.70, held
    if f<HIT: y=old(81)[1]+(190-old(81)[1])*((f-START)/(HIT-START))**2; k=USE[f]
    elif f in LAND: k,y=LAND[f]
    else: k='5'; y=sum(old(113)[1:])+B.NAT['5']
    return k,y-B.NAT[k]
B.sink=sink
if __name__=='__main__':
    m,C=sys.argv[1:3]; import cv2
    if m=='frames':
        os.makedirs(C,exist_ok=True); cv2.setNumThreads(2)
        for f in range(int(sys.argv[3]),int(sys.argv[4])): cv2.imwrite(f'{C}/{f:04d}.png',B.frame(f),[cv2.IMWRITE_PNG_COMPRESSION,1])
    elif m=='plan':
        for f in range(78,116): k,d=sink(f); print(f,round(f/30,2),k,round(B.NAT[k]+d,1),'| old',old(f)[0],round(B.NAT[old(f)[0]]+old(f)[1],1))
