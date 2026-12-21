import film as F, numpy as np, comp as C, sys
S='/private/tmp/claude-501/s/702078665007/scratchpad/'; K=sys.argv[1]; R=F.room(K); C.save(R,f'out/room-{K}.png'); o=[]; BS,_,_=F.base(K,R); C.save(BS,f'out/base-{K}.png')
if K=='day': L=[(n,'L') for n in ('d-wait-2','d-half-1','d-near-1','d-palm-1')]+[('d-empty-1','R'),('d-lift-1','R')]; B=(400,900,200,760)
else: L=[(n,'L') for n in ('n-low-2','n-twothird-1','n-third-1')]; B=(420,1000,200,760)
for n,z in L:
    e=F.fit(K,n,'arm',[(.05,.0,1,.63)] if z=='L' else [(0,.5,.6,.95)]); r,m=F.over(BS,e,R,F.CR(K,F.ZL[K] if z=='L' else F.ZR),n,K); o.append(r[B[0]:B[1],B[2]:B[3]])
C.save(np.vstack([np.hstack(o[:3]),np.hstack(o[3:])]) if K=='day' else np.hstack(o),S+f'z-{K}.png')
