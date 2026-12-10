import sys; sys.path.insert(0,'.'); from s2lib import *
s=Shot('S2-02',282,357); C=(215,130,685,600); B=[(550,790,960,1040),(370,560,1000,790)]
for k in 'ABC': s.patch('m'+k,(k,'crop.png'),C,B,[('e',757,926,228,134,-12)],8)
m=mouths(282,357,['02c-3']); MM={0:('mA',),1:('mB',),2:('mB',),3:(),'o':()}   # no o/u vowel in this line: 'o' = the open laugh
s.render([MM[m[f]] for f in range(s.n)],1.05,(.47,.34))
