# round 2, builder B: shared pieces. Film frames everywhere. Run from projects/reel16-kitne-aaye
import sys,os; sys.path[:0]=['video/s1/workB','video/s1/workR2']
from common import *; import pickle
R2='video/s1r2/workB/'; OUT='video/s1r2/shots/'; FL=pickle.load(open('video/s1/workR2/layers.pkl','rb'))
ROOM=lambda f:(1+.075*(f-655)/245.,300.,600.)                  # one camera for the room of 06 and 07
def lay(im,d,k=1.):
    x,y,X,Y=d['box']; m=d['m'][:,:,None]*k; im[y:Y,x:X]=im[y:Y,x:X]*(1-m)+d['img']*m; return im
def run(name,a,b,fn):
    if sys.argv[1]=='strip': strip(fn,[int(x) for x in sys.argv[3].split(',')],sys.argv[2],int(sys.argv[4]) if len(sys.argv)>4 else 640,eval(sys.argv[5]) if len(sys.argv)>5 else None)
    else: os.makedirs(OUT,exist_ok=True); write(OUT+name+'.mp4',a,b,fn)
