# the wool on all scene 4 singles graded to the approved S2-knitting-r3b. usage: wool.py <file.png[:x0,y0,x1,y1 of the head, kept]> ... -> <file>-g.png
import os,sys,cv2,numpy as np
os.chdir('/Users/sourabh/Desktop/sourabh-anime/projects/reel16-kitne-aaye/board')
def weight(f):
    b,g,r=f[...,0],f[...,1],f[...,2]; mx=np.maximum(g,b)
    return np.clip((r-mx-22)/30,0,1)*np.clip((.46-mx/np.maximum(r,1))/.10,0,1)
def stats(f,w): p=f[w>.95]; p=p[p[:,2]>60]; return np.median(p,0),p.mean(0),len(p)
ref=cv2.imread('frames/S2-knitting-r3b.png').astype(np.float32); T,TM,_=stats(ref,weight(ref)); print('approved r3b, median and mean RGB',T[::-1],TM[::-1].round())
for a in sys.argv[1:]:
    n,_,bx=a.partition(':'); f=cv2.imread('refs/s4/'+n).astype(np.float32); w=weight(f)
    if bx:
        for q in bx.split('/'): x0,y0,x1,y1=map(int,q.split(',')); w[y0:y1,x0:x1]=0
    m,mm,k=stats(f,w); gain=TM/mm; o=f*(1-w[...,None])+f*gain*w[...,None]; o=np.clip(o,0,255); m2=stats(o,w)[1]
    cv2.imwrite('refs/s4/'+n[:-4]+'-g.png',o.astype(np.uint8)); print(n,'median',m[::-1],'mean',mm[::-1].round(),'->',m2[::-1].round(),'px',k)
