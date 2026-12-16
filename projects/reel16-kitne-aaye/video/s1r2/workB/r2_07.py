# S1-07, film frames 757..900 (765 to 888, 8 before, 12 spare after)
from com2 import *; from feats import patch,put
def lay07(far):
    import s06; q=far.copy(); put(q,s06.L['P0']); return q
def build():
    d=np.load(W+'boy2.npz'); near=d['c'].astype(np.float32); a=d['a'].astype(np.float32)/255; L={}; n_,l_,s_,_=cv2.connectedComponentsWithStats((a>.02).astype(np.uint8)); a*=(l_==1+s_[1:,4].argmax())
    for n in ('M1','M4'): L[n]=patch('07-'+n,'07f',[(704,1199,41,26,4)])
    L['D2']=patch('07-MW','07f',[(704,1199,41,26,4)])
    for n in ('07D1','07N2','07N3'): L[n[2:]]=patch(n,'07f',[(704,1199,41,26,4)],src=R2+f'out/{n}.png')
    for n in ('EC','EH'): L[n]=patch('07-'+n,'07f',[(757,1108,58,30,0),(655,1098,29,30,10)],1.0)
    far=rd('board/refs/s107-far.png'); soft=rd('board/refs/s107-far-soft.png'); sg=min((np.abs(cv2.GaussianBlur(far,(0,0),s)-soft)[200:1300,50:560].mean(),s) for s in np.arange(.6,4,.2))[1]
    p0=lay07(far); soft=soft+cv2.GaussianBlur(p0-far,(0,0),sg); far0=far; far=p0     # Papa: the closed smile of the end of 06
    B=__import__('mkjobs1').B['07h'][1]; x,y,X,Y=B; hb=far.copy(); t=cv2.resize(rd(W+'out/07-hand.png'),(X-x,Y-y),interpolation=cv2.INTER_AREA)
    g=lambda q:cv2.cvtColor(q.clip(0,255).astype(np.uint8),cv2.COLOR_BGR2GRAY); mk=np.ones((Y-y,X-x),np.uint8); cv2.fillPoly(mk,[np.array([[45,15],[130,15],[240,180],[240,240],[70,240]])],0)
    cc,T=cv2.findTransformECC(g(far[y:Y,x:X]),g(t),np.eye(2,3,dtype=np.float32),cv2.MOTION_AFFINE,(3,300,1e-6),mk,5); t=cv2.warpAffine(t,T,(X-x,Y-y),flags=cv2.INTER_CUBIC|cv2.WARP_INVERSE_MAP,borderMode=cv2.BORDER_REPLICATE)
    h=np.zeros((Y-y,X-x),np.uint8); cv2.fillPoly(h,[np.array([[40,14],[135,14],[160,70],[190,140],[208,178],[178,214],[160,232],[150,232],[40,125]])],255); h=cv2.GaussianBlur(h,(0,0),2).astype(np.float32)[:,:,None]/255
    hb[y:Y,x:X]=hb[y:Y,x:X]*(1-h)+t*h; L['hand']=soft+cv2.GaussianBlur(hb-far,(0,0),sg)
    L['near']=lay(near,FL['07_speak_eyes']); L['a']=a; L['soft']=soft; return L
L=build()
#            Pa        -        p       aa          (he waits)    k         i s i      k        o         d        e         n        aa        m       a          t
MOUTH=[(0,0),(775,'M1'),(777,'N2'),(780,0),(783,'N2'),(791,'M1'),(794,0),(807,'M1'),(809,'N3'),(815,'M1'),(816,'M4'),(819,'M1'),(820,'N3'),(823,'M1'),(824,'N2'),(827,0),(828,'N2'),(830,'M1'),(833,0),(868,'D1'),(874,'D2'),(880,'last')]
EYES=[(0,0),(797,'EH'),(798,'EC'),(801,'EH'),(803,0)]
HAND=[(0,0),(852,1),(856,0)]
sm=lambda f,a,b:ease((f-a)/(b-a))
def fn(f):
    im=L['near'].copy(); m=st(MOUTH,f); e=st(EYES,f)
    if m=='last': lay(im,FL['07_last_mouth'])
    elif m: put(im,L[m] if m in L else L['D2'])
    if e: put(im,L[e])
    # one breath: in while he waits, out with the words; a small sink when the smile goes
    br=-3.5*sm(f,794,808)+3.5*sm(f,810,836)+4.5*sm(f,866,886)
    s=1+.05*(f-757)/143.; far=cam(L['hand'] if st(HAND,f) else L['soft'],*ROOM(f))
    n=cam(np.dstack([im*L['a'][:,:,None],L['a']]),s,770,1120,0,br); al=np.clip(n[:,:,3:],0,1); return sharp(far*(1-al)+n[:,:,:3])
if __name__=='__main__': run('S1-07',757,900,fn)
