import sys,cv2,numpy as np,pickle; from breath import *
S='/private/tmp/claude-501/s/438157822115/scratchpad/'; o=[]
for s in ('03','01'):
    b=pickle.load(open(f'../../s1/workA/L{s}.pkl','rb'))['base']; B=build(b,s,S+f'bd{s}.png'); o.append(np.hstack([breathe(b,B,d)[690:1480,0:640] for d in(3.5,2,-2.5)]))
cv2.imwrite(S+'br.png',np.vstack(o).clip(0,255).astype(np.uint8))
