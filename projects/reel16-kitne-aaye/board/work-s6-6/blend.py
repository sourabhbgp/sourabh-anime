import cv2,numpy as np
S='/private/tmp/claude-501/s/122544047081/scratchpad/'; OX,OY=260,60; C,M,N=[np.load(S+n+'.npy') for n in 'CMN']
over=lambda a,b:a+b*(1-a[...,3:])
yy,xx=np.mgrid[0:M.shape[0],0:M.shape[1]].astype(np.float32); X=xx-OX; Y=yy-OY
def tint(P,gain): Q=P.copy(); f=Q[...,:3]; m=(Q[...,3]>.5)&(f[...,0]>f[...,2]+6); m=cv2.GaussianBlur(m.astype(np.float32),(0,0),2)[...,None]; Q[...,:3]=f*(1+(np.float32(gain)-1)*m); return Q
M=tint(M,np.float32([195,176,174])/np.float32([197,179,175.2])); N=tint(N,np.float32([195,176,174])/np.float32([203.1,183,177.6]))
f=lambda v:np.clip(v/14+.5,0,1)[...,None]                                # 14 px of cross-over
seam=np.interp(X[0],[-300,250,700,1300,1560,1650,3000],[2250,2250,2300,2420,2200,1880,1880]).astype(np.float32)
w1=f(seam[None]-Y); w2=f(5250-Y)                                       # close | mid | stand
O=C*w1+M*(1-w1); O=O*w2+N*(1-w2)
np.save(S+'master.npy',O); a=O[...,3:]; pre=np.clip(O[...,:3]+225*(1-a),0,255).astype(np.uint8)
cv2.imwrite(S+'m-all.png',cv2.resize(pre,None,fx=.2,fy=.2,interpolation=3)); cv2.imwrite(S+'m-seam1.png',cv2.resize(pre[1700:2900,100:2400],None,fx=.6,fy=.6,interpolation=3)); cv2.imwrite(S+'m-seam2.png',cv2.resize(pre[4900:5700,300:2300],None,fx=.6,fy=.6,interpolation=3))
