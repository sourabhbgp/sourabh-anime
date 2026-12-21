"""fold.py OUT: the bat of S5-3 laid on the quilt and the quilt's fold over its end, all in code. 1254 crop at (100,1560)."""
import sys; sys.path.insert(0,'video/s6bed-r2/work'); import cv2,numpy as np
from scipy.interpolate import splprep,splev
f32=np.float32; src=open('video/s6bed-r2/work/guide.py').read(); exec(src[:src.index("F=f32([at(500")])
def cur(p,n=160,per=0): p=f32(p); p=np.vstack([p,p[:1]]) if per else p; return np.stack(splev(np.linspace(0,1,n),splprep(p.T,s=0,per=per)[0]),1)
Q=4
def fill(p,soft=.6): t=np.zeros((1254*Q,1254*Q),np.uint8); cv2.fillPoly(t,[np.int32(np.round((f32(p)-[CX,CY]+.5)*Q))],255); r=np.zeros((H,W),f32); r[CY:CY+1254,CX:CX+1254]=cv2.GaussianBlur(cv2.resize(t,(1254,1254),interpolation=cv2.INTER_AREA).astype(f32)/255,(0,0),soft); return r[...,None]
def ink(p,w): q=f32(p); d=np.gradient(q,axis=0); n=np.c_[-d[:,1],d[:,0]]/np.hypot(*d.T)[:,None]; w=np.interp(np.linspace(0,1,len(q)),np.linspace(0,1,len(w)),w)[:,None]/2; return fill(np.vstack([q+n*w,(q-n*w)[::-1]]),.45)
put=lambda o,m,c:o*(1-m)+f32(c)*m
hem=cur([at(470,-128),at(478,-96),at(486,-70),at(489,-25),at(481,30),at(484,72),at(502,104),at(540,136),at(596,166),at(650,186)])     # the hem: from above the blade, over it, and away into the quilt
far=[at(900,186),at(900,-128)]; body=np.vstack([hem,f32(far)]); bm=fill(body,.5)
top=np.linspace(0,1,1)
A32=A.astype(f32); q0=A32.copy()                                                                            # beyond the hem: the still's own clean quilt
K=f32([.775,.735,.735])                       # the still's own fold shade against its cloth
g=lambda P,k,s=.5:1-(1-K)*k*fill(np.vstack([cur(P[:len(P)//2+1],90),cur(P[len(P)//2:]+P[:1],90)[1:]]),s)
sh=f32([.80,.80,.82])
lens=lambda a,b,h1,h2:np.vstack([bz(a,b,h1),bz(a,b,h2)[::-1]])
def bz(a,b,h): a,b=f32(a),f32(b); t=np.linspace(0,1,90)[:,None]; n=f32([-(b-a)[1],(b-a)[0]]); return a+(b-a)*t+n*h*4*t*(1-t)*(1-.45*t)
for a,b,h1,h2 in ((at(478,-50),at(745,14),-.075,-.015),(at(478,66),at(735,120),-.07,-.01)): q0=np.minimum(q0,A32*(1-(1-K)*fill(lens(a,b,h1,h2),.5)))
cast=cv2.GaussianBlur(cv2.warpAffine(bm[...,0],f32([[1,0,13],[0,1,5]]),(W,H)),(0,0),1.2)[...,None]
near=(fill([at(500,-120),at(440,-120),at(440,150),at(620,190)],8)); o=o*(1-(1-K)*.85*cast*near)
bl=C+.575*((P[:,:1]-1006)*r-(P[:,1:]-2271)*u)
for a,b in ((0,1),(1,2),(3,4),(4,5),(5,0)): t=np.linspace(0,1,60)[:,None]; o=put(o,ink(bl[a]*(1-t)+bl[b]*t,[5,5]),(14,11,11))
o=o*(1-bm)+q0*bm
o=put(o,ink(hem,[.6,2.6,4.8,5.4,5.4,5.4,5.2,4.6,2.8,.5]),(14,11,11))
o=o.clip(0,255).round().astype(np.uint8)
if __name__=='__main__': cv2.imwrite(sys.argv[1],o[CY:CY+1254,CX:CX+1254])
