"""lens.py: p-mum-1 and p-khud-2 have his picture-left lens 9 to 13 px (of 1254) off. The still is registered to p-level-1: shifts measured along the rim, smooth field, zero at bridge, brows, ear, nose. -> p-mumR.png, p-khudR.png"""
from lib import *
ref=C.load('p-level-1.png'); PT=[(345,680),(420,725),(470,745),(486,700),(490,790),(530,848),(590,866),(660,855),(730,830),(780,780),(800,720),(790,665),(740,645),(660,652),(580,672),(520,690),(845,662),(890,700)]
ZERO=[(420,600),(520,520),(620,500),(700,500),(760,560),(250,640),(300,800),(350,900),(500,980),(620,960),(740,920),(800,900),(850,800),(900,600),(1000,560),(1000,780),(1150,560),(780,880)]
def shifts(e,h=26,sr=22):
    r=ref.mean(2).astype(np.float32); g=e.mean(2).astype(np.float32); out=[]
    for x,y in PT:
        t=r[y-h:y+h,x-h:x+h]; m=cv2.matchTemplate(g[y-h-sr:y+h+sr,x-h-sr:x+h+sr],t,cv2.TM_CCOEFF_NORMED); m=m-1e-3*np.hypot(*np.mgrid[-sr:sr+1,-sr:sr+1]); p=np.unravel_index(m.argmax(),m.shape); out.append((p[1]-sr,p[0]-sr,float(m.max())))
    return out
def field(s):
    yy,xx=np.mgrid[0:1254:2,0:1254:2].astype(np.float32); n=np.zeros(xx.shape+(2,),np.float32); d=np.full(xx.shape,1e-4,np.float32)
    for (x,y),(dx,dy,c) in list(zip(PT,s))+[((x,y),(0,0,1)) for x,y in ZERO]:
        if c<.55: continue
        w=np.exp(-((xx-x)**2+(yy-y)**2)/(2*45**2)); n+=w[...,None]*np.float32([dx,dy]); d+=w
    return cv2.GaussianBlur(cv2.resize(n/d[...,None],(1254,1254)),(0,0),12)
if __name__=='__main__':
    T='/private/tmp/claude-501/s/254018834301/scratchpad/'; v=[ref]
    for a,b in (('p-mum-1','p-mumR'),('p-khud-2','p-khudR')):
        e=C.load(a+'.png'); e,_=C.align(ref,e,[(.3,.3,.95,.92)]); s=shifts(e); f=field(s); yy,xx=np.mgrid[0:1254,0:1254].astype(np.float32); o=cv2.remap(e,xx+f[...,0],yy+f[...,1],cv2.INTER_LANCZOS4); print(a,[x[:2] for x in s]); print('  after',[x[:2] for x in shifts(o)]); C.save(o,b+'.png'); v.append(o)
    C.save(np.hstack([i[380:1120,300:1180] for i in v])[:, :],T+'k4.png')
