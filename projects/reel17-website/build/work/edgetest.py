"""Frames where his drawing is cut off at its own left, right or bottom edge inside the picture."""
import sys; sys.argv=['x']; sys.path.insert(0,'build/work'); import render as r,numpy as np
o=[]
for f in range(103,664):
    him=r.cam(f/30)[1]; j=r.HIMJ['frames'][f]['him']; s=j['scale']; p=j['pivot']; g=r.mul(him,(s,p[0]*(1-s)+(0 if f>118 else j['x']),p[1]*(1-s)+j['y']))
    a=r.himpic(f)[...,3]>60; L=np.where(a[:,0])[0]; R=np.where(a[:,-1])[0]; B=a[-1].any()
    l=g[1] if len(L) else 0; rr=1080-(g[0]*1080+g[1]) if len(R) else 0; b=1920-(g[0]*1920+g[2]) if B else 0
    if max(l,rr,b)>.6: o.append((f,str([q['file'] for q in r.HIMJ['frames'][f]['layers']][:1]),round(l,1),round(rr,1),round(b,1),(int(L.min()),int(L.max())) if len(L) else None))
p=None
for v in o:
    if v[1]!=p or v is o[-1]: print(v)
    p=v[1]
