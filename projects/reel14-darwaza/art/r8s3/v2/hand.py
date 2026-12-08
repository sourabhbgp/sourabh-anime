import sys; sys.path.insert(0,'..')
from reg import *
o=load('../../../board/frames/S3-01a.png'); H,Wd=o.shape[:2]
def skin(a):
    hsv=cv2.cvtColor(a.astype(np.uint8),cv2.COLOR_RGB2HSV)
    m=((hsv[...,0]>=5)&(hsv[...,0]<=32)&(hsv[...,1]>95)&(hsv[...,2]>150)).astype(np.uint8)*255
    r=np.zeros((H,Wd),np.uint8); r[1120:1672,470:800]=255; m&=r
    m=cv2.morphologyEx(m,cv2.MORPH_CLOSE,np.ones((11,11),np.uint8))
    n,lab,st,_=cv2.connectedComponentsWithStats(m)
    i=1+np.argmax(st[1:,cv2.CC_STAT_AREA]); m=(lab==i).astype(np.uint8)*255
    cn,_=cv2.findContours(m,cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_SIMPLE); f=np.zeros_like(m); cv2.drawContours(f,cn,-1,255,-1)
    return f
h0=skin(o)
# include the ink outline and the arm going out of the frame bottom
h0=cv2.dilate(h0,np.ones((7,7),np.uint8))
for k in ['w1','w2','w3']:
    a=load(f'S3-01a-{k}.png')
    hk=cv2.dilate(skin(a),np.ones((7,7),np.uint8))
    out=paste(a,o,h0,r=1.5)
    extra=cv2.bitwise_and(hk,255-h0)
    print(k,'hand px',int((h0>0).sum()),'leftover old-hand px',int((extra>0).sum()))
    save(out,f'S3-01a-{k}.png'); cv2.imwrite(f'{k}-extra.png',extra)
