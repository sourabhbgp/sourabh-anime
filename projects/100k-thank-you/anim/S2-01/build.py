import sys; sys.path.insert(0,'.'); from s2lib import *
s=Shot('S2-01',192,282); C=(130,440,690,1000); B=[(930,270,1170,400),(180,380,310,490)]
for k in 'AB':
    s.patch('eye'+k,(k,'crop.png'),C,B,[('e',1046,335,106,62)],6)
    s.patch('mum'+k,(k,'crop.png'),C,B,[('e',243,432,62,48)],5)
m=mouths(192,282,['02c-1','02c-2']); MM={0:('mumA',),1:('mumB',),2:('mumB',),3:(),'o':()}   # key = the open laugh
def eyes(f):
    if 14<=f<17 or 64<=f<66: return ('eyeA',)     # blink; blink into the side look
    return ('eyeB',) if f>=66 else ()              # "Jaldi chal": caught, eyes slide to her
s.render([MM[m[f]]+eyes(f) for f in range(s.n)],1.03,(.5,.45))
