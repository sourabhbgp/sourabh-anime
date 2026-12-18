import sys; sys.path.insert(0,'video/s1r5/workG'); import glide as g, numpy as np
L=np.array([g.light(f)[60:1900:150,60:1080:160].mean(2)*90 for f in range(120,208)])
for th in(6,9):
    w=0; W=None
    for i in range(L.shape[1]):
        for j in range(L.shape[2]):
            x=L[:,i,j]; ext=x[0]; s=0; t=[]
            for k,y in enumerate(x):
                if s==0:
                    if abs(y-x[0])>th: s=np.sign(y-x[0]); ext=y
                elif (y-ext)*s>0: ext=y
                elif abs(y-ext)>th: s=-s; ext=y; t.append(120+k)
            c=max([sum(a<=b<a+30 for b in t) for a in t] or [0])
            if c>w: w=c; W=(i,j,t)
    print('threshold',th,'worst spot turns in a second',w,W)
