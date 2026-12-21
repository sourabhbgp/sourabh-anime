"""r2.py <try> ...: step 7b on the locked head of the low body, longer jaw allowed: the chin of the edit lies IN FRONT of collar and shoulder. -> g/<try>-raw.png (no grey)"""
import sys,numpy as np,cv2; sys.path.insert(0,'../../work-s2v5'); import comp as C, compose as K
from PIL import Image
ref=C.load('s1-t2.png'); low=K.body('low-t1',ref,[(0.5,0.5,1,1)])
def make(n):
    e,_=C.align(ref,C.load(n+'.png'),K.F); f=np.asarray(K.face(low,ref,n,0)).astype(np.float32)
    sk=((e[...,0]-e[...,2]>45)&(e[...,0]>150)).astype(np.uint8); sk[:560]=0; sk[:,:560]=0; sk[:,840:]=0          # chin skin below the old mask
    n_,l,s,_=cv2.connectedComponentsWithStats(sk); sk=(l==1+np.argmax(s[1:,4])).astype(np.uint8); out=cv2.dilate(sk,np.ones((13,13)))                    # with its ink line
    up=np.zeros_like(out); up[700:860,640:800]=1; m=cv2.GaussianBlur((out*up).astype(np.float32),(0,0),1.0)[...,None]
    y0=int(np.where(sk[:,700:740].any(1))[0].max()); print(n,'chin bottom',y0)
    q=(sk>0)&(K.mask(sk.shape,K.FACE,0)>0)&(cv2.erode(sk,np.ones((9,9)))>0); e=e+np.median((f-e)[q],0)*cv2.GaussianBlur(sk.astype(np.float32),(0,0),1.5)[...,None]      # same skin colour as the pasted face
    r=f*(1-m)+e*m; bg=np.median(low[5:60,900:1240].reshape(-1,3),0); b=(np.abs(cv2.GaussianBlur(r,(0,0),1.5)-bg).max(2)<14)&(np.abs(cv2.GaussianBlur(low,(0,0),1.5)-bg).max(2)<14); b=cv2.GaussianBlur(cv2.erode(b.astype(np.uint8),np.ones((5,5))).astype(np.float32),(0,0),1.5)[...,None]      # one even background
    return np.clip(r*(1-b)+low*b,0,255)
if __name__=='__main__':
    for n in sys.argv[1:]: C.save(make(n),f'g/{n}-raw.png')
