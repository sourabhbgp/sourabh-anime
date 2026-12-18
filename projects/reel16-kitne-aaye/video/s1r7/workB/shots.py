"""S1-04 r7 (film 471 to 542): r6 without the first drawing (r1b), and r2c with whole folds. (S1-05 stays r6.) Frames here: r6 film frames; r4's layers are at f - 6. Run from the project root:
shots.py 04|05 strip <out> <frames,> [height] [box]   or   write"""
import sys,os; A=sys.argv[:]; sys.argv=['x','none']; sys.path.insert(0,'video/s1r2/workB'); import importlib,cv2,numpy as np
m=importlib.import_module('r4_'+A[1]); cam,sharp,st,strip,write=m.cam,m.sharp,m.st,m.strip,m.write; D='video/s1r6/workB/'; D5='video/s1r5/workB/'; rd=lambda p:cv2.imread(p).astype(np.float32)
m.cam=lambda im,*a,**k:im; m.sharp=lambda im,*a,**k:im; raw=m.fn; D7='video/s1r7/workB/'; F=lambda n:rd((D7 if os.path.exists(D7+f'out/F-{n}.png') else D)+f'out/F-{n}.png')
def state(f,p):
    k=cv2.morphologyEx((np.abs(f-p).max(2)>1.5).astype(np.uint8),cv2.MORPH_CLOSE,np.ones((9,9))); return f,cv2.GaussianBlur(cv2.dilate(k,np.ones((5,5))).astype(np.float32),(0,0),.8)[:,:,None]
on=lambda im,s:im*(1-s[1])+s[0]*s[1]
if A[1]=='04':
    H=[h for _,h in m.HAND]; p0,p1=rd(D5+'in/p465.png'),rd(D5+'in/p530.png'); TURN=511
    ST={n:state(F(n),p0) for n in ('r2c','c1c','c2c')}; ST['take2']=state(rd(D5+'out/F-take2.png'),p0); ST.update({n:state(F(n),p1) for n in ('d6','d16','s30','d46','s62','d68','stand','l1','l2','lift')})
    # comes | at the handle | fingers over it | two closed | closed ... her hand lets go, the blade sinks | slow | fast | slow | toe on the rug | up, slow in, slow out
    TL=[(471,'r2c'),(478,'c1c'),(481,'c2c'),(483,'take2'),(511,'d6'),(514,'d16'),(516,'s30'),(518,'d46'),(520,'s62'),(522,'d68'),(525,'stand'),(533,'l1'),(535,'l2'),(537,'lift')]
    def base(f):
        m.HAND[:]=[(0,H[0] if f<TURN else H[1])]; her=m.HER; m.HER=her*0; im=raw(f-6); m.HER=her
        if f>=TURN: k=her[:,:,None]; im=im*(1-k)+m.r3*k
        return im
    def push(im,f): return cam(im,1+.032*(f-6-457)/88.,470,1672)
    a,b,name=471,543,'S1-04-r7'
else:
    q={d:rd(D+f'in/q{d}.png') for d in (141,131)}; q[150]=rd(D5+'in/p552.png'); r5=lambda n:rd(D5+f'out/F-{n}.png'); p537=rd(D5+'in/p537.png')
    ST={'pa':state(F('pa'),p537),'hold0':state(r5('hold0'),p537),'pb':state(F('pb'),p537),'hold1':state(r5('hold1'),rd(D5+'in/p545.png')),'hold':state(r5('hold'),q[150]),'pull141b':state(F('pull141b'),q[141])}; ST.update({n:state(F(n),q[131]) for n in ('pull131b','op1','op2','op3','sl1b','sl2b')}); SIS=state(F('sis'),q[150])
    # comes in | beside it | touches | closes | closed | up a finger's width, his fist with it ... a moment | first finger | second | open | slides ... r4's hands
    TL=[(543,'pa'),(545,'hold0'),(547,'pb'),(549,'hold1'),(551,'hold'),(554,'pull141b'),(556,'pull131b'),(562,'op1'),(564,'op2'),(566,'op3'),(568,'sl1b'),(570,'sl2b'),(572,None)]
    m.BAT[:]=[(0,150),(548,141),(550,131)]+[(f,d) for f,d in m.BAT if d<=121]; OP=m.OPEN; NO=dict(OP,m=OP['m']*0); FI=m.FIST; NF=dict(FI,m=FI['m']*0)
    HD=m.HANDS[:]
    def base(f):
        n=st(TL,f); g=f-6; m.HANDS[:]=[(0,'R0')] if n else HD; L=m.lay
        # which of Papa's hands lies under the still: open (537 plate), closing (545 plate), fist
        def lay(im,d,*a):
            if d is OP: return im
            if d is FI: return im
            return L(im,d,*a)
        m.lay=lay; im=raw(g); m.lay=L
        if n in ('pa','hold0','pb'): under=OP
        elif n=='hold1': under=FI
        else: under=None
        if under is not None: L(im,under)
        return on(im,SIS)
    def push(im,f): return cam(im,1+.022*(f-6-529)/57.,440,620)
    a,b,name=543,592,'S1-05-r6'
def plain(f):
    im=base(f); n=st(TL,f); return on(im,ST[n]) if n else im
fn=lambda f:sharp(push(plain(f),f))
if __name__=='__main__':
    if A[2]=='strip': strip(fn,[int(x) for x in A[4].split(',')],A[3],int(A[5]) if len(A)>5 else 640,eval(A[6]) if len(A)>6 else None)
    elif A[2]=='write':
        assert A[1]=='04'; o=f'video/s1r7/{name}.mp4'; assert not os.path.exists(o),'new name per render'; write(o,a,b,fn)
