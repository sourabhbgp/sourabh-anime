# mid over stand, tinted to the close-up's kurta -> c/below.npy (float16, premultiplied, canvas). Uses the scratch files of master.py
import cv2,numpy as np
S='/private/tmp/claude-501/s/122544047081/scratchpad/'; M,N=[np.load(S+n+'.npy') for n in 'MN']
def tint(Q,gain): f=Q[...,:3]; m=(Q[...,3]>.5)&(f[...,0]>f[...,2]+6); m=cv2.GaussianBlur(m.astype(np.float32),(0,0),2)[...,None]; Q[...,:3]=f*(1+(np.float32(gain)-1)*m); return Q
M=tint(M,np.float32([195,176,174])/np.float32([197,179,175.2])); N=tint(N,np.float32([195,176,174])/np.float32([203.1,183,177.6]))
w=np.clip((5250+60-np.arange(M.shape[0]))/14+.5,0,1)[:,None,None].astype(np.float32); np.save('board/work-s6-6/c/below.npy',(M*w+N*(1-w)).astype(np.float16))
