import sys,numpy as np; sys.path.insert(0,'video/s6last/work'); import build as B
S='/private/tmp/claude-501/s/122544047081/scratchpad/'; OX,OY,CW,CH=260,60,2900,7700
hc,ha=B.head(B.key(77)); p=B.A.pm(B.A.grey(hc,B.drain(77)),ha); C=np.zeros((CH,CW,4),np.float32); C[OY:OY+2840,OX:OX+2508]=p; np.save(S+'head.npy',C)
