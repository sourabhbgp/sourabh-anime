from layers_a import *
L={}; b0=raw['S1-03'].copy()
w=reg('w3','c03w',[(225,450,210,215,0),(1075,450,210,215,0)],thr=10,grow=5,feather=.8); put(b0,w); L['base']=sage(ink(b0,tr(Q01,Hm),B01,M03),SR['S1-03'])
eye=[(395,470,290,235,-4),(840,470,200,235,6)]; mo=[(600,960,270,215,-4)]
for n in('b3_A','b3_B','b3_H','b3_D','b3_D2','b3_D3'): L[n]=reg(n,'c03',eye+mo,grow=9)
L['A_mo']=reg('b3_A','c03',eye+mo,grow=9,use=mo); L['B_mo']=reg('b3_B','c03',eye+mo,grow=9,use=mo); L['B_ey']=reg('b3_D2','c03',eye+mo,grow=9,use=eye); L['b3_H2']=reg('b3_EC','c03',[(385,560,290,160,-4),(845,560,170,140,6)],grow=9)
pm=[(850,525,165,140,-12)]; pe=[(790,335,200,95,-12)]; mm=[(325,660,145,125,-8)]; me=[(285,485,175,80,-5)]
for s,e in(('T1','g3_T1'),('T2','g3_T2')): L['pa_'+s]=reg(e,'c03bg',pm,grow=3,feather=.8,thr=13); L['mu_'+s]=reg(e,'c03bg',mm,grow=3,feather=.8,thr=13)
L['pa_L2m']=reg('g3_L2','c03bg',pm,grow=3,feather=.8,thr=13); L['pa_L2']=reg('g3_L2','c03bg',pm+pe,grow=3,feather=.8,thr=13); L['mu_L2']=reg('g3_L2','c03bg',mm+me,grow=3,feather=.8,thr=13)
pickle.dump(L,open('L03.pkl','wb'))
S='/private/tmp/claude-501/s/475202814710/scratchpad/'; c=lambda i,b:cv2.resize(i[b[1]:b[3],b[0]:b[2]],(480,480)); B=L['base']
def ap(*k):
    o=B.copy()
    for n in k: put(o,L[n])
    return o
f=C['c03'][1]; g=C['c03bg'][1]; t=[c(ap(n),f) for n in('b3_A','b3_B','b3_H')]+[c(B,f)]+[c(ap(n),f) for n in('b3_H2','b3_D2','b3_D','b3_D3')]+[c(ap('pa_T1','mu_T1'),g),c(ap('pa_T2','mu_T2'),g),c(ap('pa_L2','mu_L2'),g),c(B,g)]
cv2.imwrite(S+'f03.png',np.vstack([np.hstack(t[i:i+4]) for i in(0,4,8)])); cv2.imwrite(S+'f03b.png',np.hstack([c(ap('b3_B'),f),c(ap('B_ey','B_mo'),f)]+[cv2.copyMakeBorder(cv2.resize(c(ap(*k),f),(150,150),interpolation=cv2.INTER_AREA),0,330,0,0,cv2.BORDER_CONSTANT) for k in(['b3_A'],['b3_B'],['B_ey','B_mo'],['b3_D'])])); cv2.imwrite(S+'f03w.png',c(B,C['c03w'][1]))
