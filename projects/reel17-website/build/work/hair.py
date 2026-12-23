import sys; sys.argv=['x']; sys.path.insert(0,'build/work'); import render as r,numpy as np
o=[]
for f in range(325,653,4):
    room,him=r.cam(f/30); a=r.himpic(f)[...,3]>100; j=r.HIMJ['frames'][f]['him']; s=j['scale']; p=j['pivot']
    g=r.mul(him,(s,p[0]*(1-s),p[1]*(1-s))); x1=room[0]*r.SCR[2]+room[1]; y0=room[0]*r.SCR[1]+room[2]; y1=room[0]*r.SCR[3]+room[2]
    A=a[int((y0-g[2])/g[0]):int((y1-g[2])/g[0])]; x=np.where(A.any(0))[0].min()*g[0]+g[1]; o.append((f,int(max(0,x1-x))))
print('hair over the glass, px:',o)
