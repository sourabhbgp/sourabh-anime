import sys, numpy as np, cv2; sys.path.insert(0,'../work-s2v5'); import comp as C
for n,m in (('day','d-master-1'),('night','n-master-3'),('day','d-empty')):
    if n=='day' and m=='d-empty': continue
    p=C.load(f'plates/{n}.png'); a=C.load(m+'.png'); e,w=C.align(a,p,[(0,.08,.72,1)]); d=np.abs(a-e).max(2); print(n,np.round(w,4).tolist(),'door/wall diff: med %.1f p95 %.1f'%tuple(np.percentile(d[200:1500,720:],[50,95])), 'signed',np.median((a-e)[200:1500,720:].reshape(-1,3),0))
    C.save(np.repeat(np.clip(d*4,0,255)[...,None],3,2),f'out/diff-{n}.png')
