"""checks.py CACHE : per-frame motion, brightness steps, still runs; room and locked parts against the first frame with the push taken out."""
import sys,cv2,numpy as np
from concurrent.futures import ThreadPoolExecutor
C=sys.argv[1]; N=276; rd=lambda f:cv2.imread(f'{C}/{f:04d}.png'); cv2.setNumThreads(1)
def back(f,im):                                   # the push taken out: frame f laid on the still, 1080 wide
    s=1.0007+(1.08-1.0007)*f/(N-1); k=1080/1882; w=1882/s; h=w*16/9; z=1080/w; x0,y0=.46*(1882-w),.40*(3344-h); return cv2.warpAffine(im,np.float32([[k/z,0,x0*k],[0,k/z,y0*k]]),(1080,1920),flags=cv2.INTER_LINEAR)
Z={'wall':(500,100,680,650),'Papa hair':(160,290,430,440),'his hand+ball':(225,930,370,1125),'her head':(740,930,960,1130),'fists':(560,1125,690,1210),'bat blade':(390,1210,455,1260),'Mummy hair, shawl':(760,560,1050,900),'bed edge':(100,1610,900,1690)}
ref=back(0,rd(0)).astype(np.int16)
def one(f):
    a,b=rd(f-1),rd(f); d=np.abs(a.astype(np.int16)-b).max(2); q=np.abs(back(f,b).astype(np.int16)-ref).max(2); return f,float((d>4).mean()*100),float((d>40).mean()*100),float(b.mean())-float(a.mean()),{k:float((q[y0:y1,x0:x1]>60).mean()*100) for k,(x0,y0,x1,y1) in Z.items()}
with ThreadPoolExecutor(3) as p: R=list(p.map(one,range(1,N)))
still=[r[0] for r in R if r[1]<.02]; print('frames without any change:',still)
print('least moving:',[(r[0],round(r[1],2)) for r in sorted(R,key=lambda r:r[1])[:4]]); print('biggest brightness steps:',[(r[0],round(r[3],3)) for r in sorted(R,key=lambda r:-abs(r[3]))[:5]]); print('biggest changes:',[(r[0],round(r[2],2)) for r in sorted(R,key=lambda r:-r[2])[:10]])
for k in Z: v=[r[4][k] for r in R]; print(f'{k:18s} changed against frame 0, push out: worst {max(v):.2f} % at {R[int(np.argmax(v))][0]}, median {np.median(v):.2f} %')
