import sys; sys.path[:0]=['../work-s2r3b','../work-s2v5']; from lib import *
# z.py name:x0,y0,x1,y1 ...  zoom grid 2 across
A=sys.argv[1:]; n=len(A); w=np.zeros((505*((n+1)//2),1420,3),np.float32)
for i,a in enumerate(A):
    f,b=a.split(':'); x0,y0,x1,y1=map(int,b.split(',')); p=load(f)[y0:y1,x0:x1]; r=min(700/p.shape[1],500/p.shape[0]); p=cv2.resize(p,None,fx=r,fy=r,interpolation=cv2.INTER_CUBIC); y=(i//2)*505; x=(i%2)*710; w[y:y+p.shape[0],x:x+p.shape[1]]=p
save(w,'/private/tmp/claude-501/s/456546152358/scratchpad/hh.png')
