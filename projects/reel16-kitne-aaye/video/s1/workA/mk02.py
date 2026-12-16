from layers_a import *
L={}; n0=raw['S1-02'].copy(); d=reg('b2','c02b',[(627,600,600,590,0)],regall=True,thr=14,grow=5,feather=.8); put(n0,d); L['base']=ink(n0,Q02,B02,M02)
mouth=[(500,1035,215,140,-12)]
for n in('p2_0','p2_M1','p2_M2','p2_M4'): L[n]=reg(n,'c02p',mouth,thr=13,grow=5,feather=.8)
br=[(250,630,120,110,0),(520,580,190,120,0)]; L['p2_BP']=reg('p2_BP','c02p',[(400,650,340,205,-8)],thr=13,grow=5,feather=.8); L['p2_BJ']=reg('p2_BJ','c02p',br,thr=13,grow=5,feather=.8)
L['p2_EC']=reg('p2_EC','c02p',[(285,765,105,72,0),(512,728,125,78,-5)],auto=False,feather=.8)
L['m2_0']=reg('m2_0','c02m',[(705,900,190,160,-10)],thr=13,grow=5,feather=.8); L['m2_EC']=reg('m2_EC','c02m',[(505,675,135,100,0),(805,600,125,105,0)],thr=13,grow=5,feather=.8)
L['s2_EC']=reg('s2_EC','c02s',[(750,640,150,135,0),(1020,545,95,135,0)],thr=13,grow=5,feather=.8)
if os.path.exists('b2_EC.png'): L['b2_EC']=reg('b2_EC','c02b',[(735,715,130,90,0),(960,690,80,90,0)],thr=13,grow=5,feather=.8,src_im=n0)
pickle.dump(L,open('L02.pkl','wb'))
S='/private/tmp/claude-501/s/475202814710/scratchpad/'; c=lambda i,b:cv2.resize(i[b[1]:b[3],b[0]:b[2]],(480,480)); B=L['base']; w=lambda *k:[put(B.copy() if not i else o,L[n]) for i,n in enumerate(k) for o in [B.copy()]][-1]
def ap(*k):
    o=B.copy()
    for n in k: put(o,L[n])
    return o
P_=C['c02p'][1]; m=C['c02m'][1]; t=[c(B,P_)]+[c(ap(n),P_) for n in('p2_0','p2_M1','p2_M2','p2_M4')]+[c(ap('p2_BP','p2_0'),P_),c(ap('p2_BJ'),P_),c(ap('p2_BJ','p2_EC'),P_),c(ap('m2_0'),m),c(ap('m2_EC'),m)]+[c(B,C['c02b'][1]),c(ap(*(['b2_EC'] if 'b2_EC' in L else [])),C['c02b'][1]),c(B,m),c(B,C['c02s'][1]),c(ap('s2_EC'),C['c02s'][1])]
cv2.imwrite(S+'f02.png',np.vstack([np.hstack(t[i:i+5]) for i in(0,5,10)]))
