import sys; sys.path.insert(0,'.'); from s2lib import *
s=Shot('S2-04',585,627); C=(85,250,685,850); B=[(600,730,1000,960),(380,400,1060,680)]
for k in 'AB': s.patch('m'+k,(k,'crop.png'),C,B,[('e',800,852,208,124,-10)],8)
s.patch('blink',('A','crop.png'),C,B,[('e',535,528,158,122,-10),('e',926,482,130,106,-10)],8)
m=mouths(585,627,['04c-2']); MM={0:(),1:('mA',),2:('mA',),3:('mB',),'o':('mB',)}
s.render([MM[m[f]]+(('blink',) if 3<=f<6 else ()) for f in range(s.n)],1.03,(.45,.34))
