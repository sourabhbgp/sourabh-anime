import sys; sys.path.insert(0,'.'); from s2lib import *
s=Shot('S2-03',357,585); C=(350,180,890,720); M=(90,450,310,670)
BH=[(400,1010,800,1190),(280,680,920,920)]; BM=[(520,770,820,960),(340,530,890,730)]
hm=('e',600,1100,200,82)                                                  # his mouth
s.patch('mA',('himA','crop-him.png'),C,BH,[hm],9); s.patch('mD',('himD','crop-him.png'),C,BH,[('e',600,1095,232,84)],8)
s.patch('mB',('himB','crop-him.png'),C,BH,[('e',600,1106,122,66)],7,fix=(600,1040,.85,.72,12))   # the laugh-size "ah", made a talking size
s.patch('mC',('himC','crop-him.png'),C,BH,[hm],9,fix=(598,1085,1.45,1.35,0))
for k in 'BD': s.patch('e'+k,('him'+k,'crop-him.png'),C,BH,[('e',398,812,118,86),('e',786,812,130,86)],8)
s.patch('eA',('himA','crop-him.png'),C,BH,[('e',392,775,125,128),('e',788,765,158,148)],8)
for k in 'ABC': s.patch('M'+k,('mum'+k,'crop-mum.png'),M,BM,[('e',660,862,166,104,-10)],9)
for k in 'AC': s.patch('E'+k,('mum'+k,'crop-mum.png'),M,BM,[('e',470,640,112,84,-10),('e',775,598,106,84,-10)],8)
h=mouths(357,585,['03'])
for f in range(s.n):                                                      # round lips only on you / mujh / rahunga
    if h[f]=='o' and not(54<=f<60 or 166<=f<176): h[f]=2
h[46:50]=['o']*4; h[92:94]=[3,3]
mu=mouths(357,585,['04c-1']); HM={1:'mA',2:'mA',3:('mC','mB'),'o':'mC'}; MM={1:'MA',2:'MA',3:'MB','o':'MA'}
st=[]
for f in range(s.n):
    t=[]
    if f<18 or f>=206: t.append('eB')                                      # caught: eyes to her; at the end back to her
    elif f in(18,19,20,74,75,76,105,106,107,158,159,160,203,204,205): t.append('eA')
    elif f>=108: t.append('eD')                                            # warmer from "Aise hi"
    if h[f]: t+=[HM[h[f]]] if isinstance(HM[h[f]],str) else HM[h[f]]
    elif 108<=f<206: t.append('mD')
    if f in(60,61,62,150,151,152): t.append('EA')
    elif 120<=f<150: t.append('EC')
    if 120<=f<153: t.append('MC')                                          # she looks away, waiting
    elif mu[f]: t.append(MM[mu[f]])
    st.append(tuple(t))
s.render(st,1.12,(.60,.34))      # the nod was dropped (Sourabh's round 2): no clean cut round the hair
