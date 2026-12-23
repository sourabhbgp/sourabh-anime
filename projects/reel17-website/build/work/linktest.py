"""Is the address bar centred, in the safe zone, and clear of his face, neck, hands and arms on every visible frame?"""
import sys; sys.argv=['x']; sys.path.insert(0,'build/work'); import render as r,numpy as np,cv2
A=r.addr[...,3]; ys,xs=np.where(A>250); x0,x1,y0,y1=xs.min(),xs.max()+1,ys.min(),ys.max()+1
print('bar x',x0,x1,'y',y0,y1,'centre',(x0+x1)/2,'of 540 | faint edge x',np.where(A>8)[1].min(),np.where(A>8)[1].max())
def skin(b):
    h=cv2.cvtColor(np.clip(b,0,255).astype(np.uint8),cv2.COLOR_BGR2HSV); H,S,V=[h[...,i].astype(int) for i in range(3)]
    return cv2.morphologyEx(((H>=4)&(H<=15)&(S>85)&(S<200)&(V>105)).astype(np.uint8),cv2.MORPH_OPEN,np.ones((9,9),np.uint8))
hit={};up=9999;dn=9999
for f in range(551,648):
    him=r.cam(f/30)[1]; j=r.HIMJ['frames'][f]['him']; s=j['scale']; p=j['pivot']; w=r.warp(r.himpic(f),r.mul(him,(s,p[0]*(1-s),p[1]*(1-s))),border=0)
    k=skin(w[...,:3])&(w[...,3]>200)
    d=24 if f<558 else 0; n=int(k[y0-6:y1+6+d,x0-6:x1+6].sum())
    if n: hit[f]=n
    c=k[:,300:x1]; a=np.where(c[:y0].any(1))[0]; b=np.where(c[y1:].any(1))[0]
    if len(a): up=min(up,y0-a.max())
    if len(b): dn=min(dn,b.min())
print('skin pixels under the bar (6 px margin):',hit,'| nearest skin above',up,'below',dn)
