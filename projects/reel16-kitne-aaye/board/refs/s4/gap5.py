# pose 5: a hand's width of sofa between them: split between the two bodies, move him left, fill the gap with each row's own background colour
import os,cv2,numpy as np
os.chdir('/Users/sourabh/Desktop/sourabh-anime/projects/reel16-kitne-aaye/board/refs/s4')
a=cv2.imread('lean5-t1.png'); H,W=a.shape[:2]; D=62; f=a.astype(int)
sofa=(f[...,2]>185)&(f[...,1]>125)&(f[...,0]<60)&(f[...,2]-f[...,1]<95)&(f[...,2]-f[...,1]>25); gry=(f.min(2)>190); ok=sofa|gry
seam=np.full(H,-1)
for y in range(H):
    hi=432 if 1070<y<1190 else 470
    c=[x for x in range(405,hi) if ok[y,x-1:x+2].all()]
    if c: seam[y]=min(c,key=lambda x:abs(x-(424 if 1000<y<1200 else 442)))
bad=np.where(seam<0)[0]; print('rows without background at the seam:',len(bad),bad[:5],bad[-5:])
good=np.where(seam>=0)[0]; s=np.round(np.interp(np.arange(H),good,seam[good])).astype(int)
col=a[np.arange(H),s].astype(float); dark=col.max(1)<150; sm=col.copy()
for y in range(H):
    n=[k for k in range(max(0,y-14),min(H,y+15)) if not dark[k] and np.abs(col[k]-col[y]).max()<45]
    if not dark[y] and n: sm[y]=np.mean(col[n],0)
for z0,z1 in ((500,1004),(1011,1299),(1306,H)):
    k=[y for y in range(z0,z1) if not dark[y]]; sm[k]=np.percentile(col[k],62,axis=0)
o=np.zeros((H,W+D,3),np.uint8)
for y in range(H):
    x=s[y]; o[y,:x]=a[y,:x]; o[y,x:x+D]=sm[y]; o[y,x+D:]=a[y,x:]
q=cv2.GaussianBlur(o,(0,0),9)
for y in range(500,H):
    if dark[y]: continue
    for e in (s[y],s[y]+D):
        for x in range(e-12,e+12):
            c=o[y,x].astype(int)
            if c[2]>170 and c[0]<70 and 20<c[2]-c[1]<100: w=1-abs(x-e)/12; o[y,x]=(c*(1-w)+(sm[y]*.5+c*.5)*w).astype(np.uint8)
cv2.imwrite('lean5-t1b.png',o); cv2.imwrite('/private/tmp/claude-501/s/297108560245/scratchpad/l5.png',o)
