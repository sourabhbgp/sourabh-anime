"""Changed pixels outside each fix mask, on the saved 8-bit 1x files (mask 0 = outside). Must be 0 for every still."""
import numpy as np, cv2
rd=lambda p:cv2.imread(p).astype(int)
e2=np.load('masks/e2.npz'); e3=np.load('masks/e3.npz'); zone=np.load('masks/P-zone.npy'); mid=np.load('masks/P-mid.npy'); eyes=np.load('masks/P-eyes.npy'); br=np.load('masks/P-breath.npy')
M=np.maximum; talk=e2['eye']
J=[]
E2='../E2-master-b.png'
J+=[('E2b-base',E2,e2['eye']),('E2b-papa-talk','../out/E2b-papa-talk.png',e2['eye']),('E2b-armA','../out/E2b-armA.png',e2['eye']),('E2b-armB','../out/E2b-armB.png',e2['eye']),
 ('E2b-armC',E2,M(e2['eye'],e2['armC'])),('E2b-thumb',E2,M(e2['eye'],e2['arm'])),('E2b-thumb-smile','out/E2b-thumb.png',e2['smile']),('E2b-blink','out/E2b-thumb-smile.png',e2['blink'])]
J+=[('E3b-empty','../E3-master-f.png',np.load('masks/E3-room.npy'))]
J+=[('E3b-'+n,'out/E3b-empty.png',e3[k]) for n,k in [('base','neutral'),('papa-chin','chin'),('papa-smile','smile'),('papa-turn','turn'),('down1','down1'),('down2','down2'),('down3','down3')]]
J+=[('P-slide-mid','out/P-contact.png',mid),('P-slide-end','out/P-contact.png',M(zone,eyes)),('P-breath','out/P-slide-end.png',br)]
bad=0
for n,b,m in J:
    d=np.abs(rd(f'out/{n}.png')-rd(b)).max(2); o=int((d[m<=0]>0).sum()); bad+=o; print(f'{n:18s} vs {b:28s} mask {100*(m>0).mean():5.1f} %  changed px outside: {o}  (max {d[m<=0].max()})')
print('TOTAL outside',bad)
