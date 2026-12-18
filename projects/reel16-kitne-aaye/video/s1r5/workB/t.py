from comp import *
P=rd('in/p465.png'); E=rd('in/p530.png'); C=(141,740,941,1540); D=(0,731,941,1672)
st=np.ones((H,Wd),np.uint8); st[890:1290,280:800]=0
for n in ('take2b','take1b'): S(f'in/reg-{n}.png',reg(f'out/{n}.png',P,C,st,n))
st=np.ones((H,Wd),np.uint8); st[800:1660,290:640]=0; st[900:1300,:]=0
r=reg('out/standd.png',E,D,st,'stand'); S('in/reg-standd.png',r)
H0=dict()
p=rd('in/p552.png'); Bx=(280,620,940,1280); st=np.ones((H,Wd),np.uint8); st[770:1280,340:860]=0
for n in ('holdb','slipb'): S(f'in/reg-{n}.png',reg(f'out/{n}.png',p,Bx,st,n))
for n,q in (('take2b',P),('take1b',P),('standd',E),('holdb',p),('slipb',p)):
    d=np.abs(rd(f'in/reg-{n}.png')-q).max(2); S(f'in/diff-{n}.png',np.minimum(d*4,255))
T='/tmp/claude-501/s/165746986297/scratchpad/'; cv2.imwrite(T+'diff.png',side(*[cv2.imread(f'in/diff-{n}.png')[620:] for n in ('take2b','take1b','standd','holdb','slipb')])[::2,::2])
c=bat.at((550,830),90-13-bat.ANG0); S(T+'batdiff.png',side(*[q[780:1672,250:640] for q in (r,bat.lay(r,c),np.abs(r-bat.lay(r,c))*3)]))
