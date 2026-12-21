"""up.py: shoulders at their highest: the raised body of up-t3, 48 px lower (about 6 percent up instead of 10), under the locked head. -> up-F.png"""
import sys,numpy as np,cv2; sys.path.insert(0,'../../work-s2v5'); import comp as C; import compose as K
ref=C.load('s1-t2.png'); low=K.body('low-t1',ref,[(0.5,0.5,1,1)]); up=K.body('up-t3',ref,[(0,.58,1,1)]); H=up.shape[0]; DY=int(sys.argv[1]) if len(sys.argv)>1 else 48
def km(a):
    k=((a[...,2]-a[...,0]>6)&(np.arange(H)[:,None]>560)).astype(np.uint8); bg=np.median(a[5:60,900:1240].reshape(-1,3),0); d=(np.abs(a-bg).max(2)>28)&(np.arange(H)[:,None]>560); sk=(a[...,0]-a[...,2]>45)
    k=((d&~sk)|(k>0)).astype(np.uint8); k=cv2.morphologyEx(k,cv2.MORPH_OPEN,np.ones((5,5))); n,l,s,_=cv2.connectedComponentsWithStats(k); k=(l==1+np.argmax(s[1:,4])).astype(np.uint8); k=cv2.morphologyEx(k,cv2.MORPH_CLOSE,np.ones((9,9)))
    return k
kl,ku=km(low),km(up); cv2.imwrite('out-km.png',np.hstack([kl,ku])*255)
ku[:660,:425]=0; ku[:600]=0
def raise_(im,dy=DY):                                               # im: finished picture on the low body, RGB float
    M=np.float32([[1,0,0],[0,1,dy]]); u=cv2.warpAffine(up,M,(H,H),borderMode=cv2.BORDER_REPLICATE); k=cv2.warpAffine(ku,M,(H,H),borderMode=cv2.BORDER_REPLICATE)
    bg=cv2.GaussianBlur(np.repeat(np.median(im[:,1180:1250],1)[:,None],H,1).astype(np.float32),(0,0),9); r=im.copy()
    old=cv2.dilate(kl,np.ones((7,7)))*(1-k); yy,xx=np.mgrid[0:H,0:H]; out=(old>0)&((xx<330)|(xx>690)); r[out]=bg[out]
    m=cv2.GaussianBlur(cv2.erode(k,np.ones((3,3))).astype(np.float32),(0,0),.9)[...,None]; return r*(1-m)+u*m
if __name__=='__main__':
    for n in sys.argv[2:]: C.save(raise_(C.load('g/'+n+'-low.png')),'g/'+n+'-up.png')
