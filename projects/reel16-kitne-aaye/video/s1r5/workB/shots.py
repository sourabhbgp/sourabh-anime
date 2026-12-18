"""S1-04 r5 (film 495 to 566) and S1-05 r5 (567 to 615): r4's layers at frame - 30, his hands and the bat from the approved stills. Run from the project root:
shots.py 04|05 strip <out> <frames,> [height] [box]   or   shots.py 04|05 write"""
import sys,os; A=sys.argv[:]; sys.argv=['x','none']; sys.path.insert(0,'video/s1r2/workB'); import importlib,cv2,numpy as np
m=importlib.import_module('r4_'+A[1]); cam,sharp,st,strip,write=m.cam,m.sharp,m.st,m.strip,m.write; D='video/s1r5/workB/'; rd=lambda p:cv2.imread(p).astype(np.float32)
m.cam=lambda im,*a,**k:im; m.sharp=lambda im,*a,**k:im; raw=m.fn           # r4's picture on the plate: no push, no sharpening
def state(n,plate):
    """what the still changes on its plate: picture and mask"""
    f,p=rd(D+f'out/F-{n}.png'),rd(D+f'in/{plate}.png'); k=cv2.morphologyEx((np.abs(f-p).max(2)>1.5).astype(np.uint8),cv2.MORPH_CLOSE,np.ones((9,9))); return f,cv2.GaussianBlur(cv2.dilate(k,np.ones((5,5))).astype(np.float32),(0,0),.8)[:,:,None]
if A[1]=='04':
    H=[h for _,h in m.HAND]; ST={n:state(n,'p465' if 'take' in n else 'p530') for n in ('take1','take2','s30','s62','stand','lift')}
    TL=[(495,'take1'),(501,'take2'),(537,'s30'),(540,'s62'),(543,'stand'),(561,'lift')]
    def base(f):
        """r4 at f - 30; his old hands never change; her hand leaves the blade when the bat turns (537), not before"""
        m.HAND[:]=[(0,H[0] if f<537 else H[1])]; her=m.HER; m.HER=her*0 if f<537 else her; im=raw(f-30); m.HER=her
        if 537<=f<552: k=her[:,:,None]; im=im*(1-k)+m.r3*k
        return im
    def push(im,f): return cam(im,1+.032*(f-30-457)/88.,470,1672)               # same push as r4, held at the bottom edge so the toe stays in
    a,b,name=495,567,'S1-04-r5'
else:
    ST={'hold0':state('hold0','p537'),'hold1':state('hold1','p545'),'hold':state('hold','p552'),'slip':state('slip','p552'),'slip2':state('slip2','p552'),'slip3':state('slip3','p552')}
    TL=[(567,'hold0'),(574,'hold1'),(578,'hold'),(582,'slip'),(585,'slip2'),(587,'slip3'),(588,None)]
    base=lambda f:raw(f-30)
    def push(im,f): return cam(im,1+.022*(f-30-529)/57.,440,620)
    a,b,name=567,616,'S1-05-r5'
def plain(f):
    im=base(f); n=st(TL,f)
    if n: i,k=ST[n]; im=im*(1-k)+i*k
    return im
fn=lambda f:sharp(push(plain(f),f))
if __name__=='__main__':
    if A[2]=='strip': strip(fn,[int(x) for x in A[4].split(',')],A[3],int(A[5]) if len(A)>5 else 640,eval(A[6]) if len(A)>6 else None)
    elif A[2]=='write':
        o=f'video/s1r5/{name}.mp4'; assert not os.path.exists(o),'new name per render'; write(o,a,b,fn)
