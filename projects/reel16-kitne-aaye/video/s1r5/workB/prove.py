"""Proofs before compression. prove.py 04|05"""
import sys; sys.argv=['shots.py',sys.argv[1],'none']; exec(open('video/s1r5/workB/shots.py').read().split("if __name__")[0]); u=lambda i:np.clip(i,0,255).round().astype(np.uint8)
if A[1]=='05':
    R=importlib.import_module('r4_05'); bad=0
    for f in range(588,616):
        o=sharp(cam(raw(f-30),1+.022*(f-30-529)/57.,440,620)); bad=max(bad,int(np.abs(u(fn(f)).astype(int)-u(o)).max()))
    print('588..615 against r4 558..585: biggest difference',bad)
G=0; seen=set(); prev=None
for f in range(a,588 if A[1]=='05' else b):
    r=raw(f-30); d=np.abs(plain(f)-r).max(2)>2.0; n=st(TL,f); ys,xs=np.where(d); z=np.zeros(d.shape,np.uint8)
    if A[1]=='04': cv2.fillPoly(z,[np.int32([(0,790),(430,790),(470,700),(590,700),(941,800),(941,1400),(560,1400),(560,1672),(260,1672),(60,1400),(0,1180)])],1)
    else: z[740:1300,370:870]=1
    out=int((d&(z==0)).sum()); G+=out
    if n not in seen: seen.add(n); print(f,n,'box x %d-%d y %d-%d'%(xs.min(),xs.max(),ys.min(),ys.max()),'outside the arm, hand and bat zone:',out)
print('all frames, pixels changed outside the zone:',G)
