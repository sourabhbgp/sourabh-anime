"""Scene 8 frame 7: try "Bai.. bai.." mouth states on S8-07b2 (and 07a2) from board/chatgpt/s8-final/mouths-S8 (2x2: closed, slight, ba, ai).
Local affine from 4 landmarks (nose tip, mouth corners, chin), mouth+chin patch only, colour matched on a ring. Writes build/s78/m-<plate>-<i>.png (2x plate, 3 states) and a debug strip."""
import cv2, numpy as np, sys
U='build/up-s78/'; O='build/s78/'
S=cv2.imread(U+'mouths-S8.png').astype(np.float32); C=1254
cells=[S[(i//2)*C:(i//2+1)*C,(i%2)*C:(i%2+1)*C] for i in range(4)]
# align cells 1..3 to cell 0 on everything but the mouth (translation)
g=lambda a: cv2.GaussianBlur(cv2.cvtColor(cv2.resize(a,(627,627)),cv2.COLOR_BGR2GRAY),(0,0),1.5)/255
m=np.ones((627,627),np.uint8); cv2.ellipse(m,(458,345),(80,70),0,0,360,0,-1)
for i in (1,2,3):
    W=np.eye(2,3,dtype=np.float32)
    _,W=cv2.findTransformECC(g(cells[0]),g(cells[i]),W,cv2.MOTION_TRANSLATION,(3,100,1e-6),m,5)
    W[:,2]*=2; cells[i]=cv2.warpAffine(cells[i],W,(C,C),flags=cv2.INTER_CUBIC|cv2.WARP_INVERSE_MAP,borderMode=cv2.BORDER_REPLICATE)
    print('cell',i,'shift',W[:,2].round(1))
src=np.float32([[909,549],[862,690],[948,643],[940,768]])          # cell: nose tip, mouth L, mouth R, chin
PL={'S8-07b2-rise':np.float32([[325,1797],[300,1845],[342,1825],[345,1867]]),
    'S8-07a2-wake':None}
def build(name,dst,dxy=(0,0)):
    P=cv2.imread(U+name+'.png').astype(np.float32); H,Wd=P.shape[:2]
    dst=dst+np.float32(dxy)
    X=np.hstack([src,np.ones((len(src),1),np.float32)]); A=np.linalg.lstsq(X,dst,rcond=None)[0].T.astype(np.float32)
    print(name,'affine',A.round(3).tolist())
    wc=[cv2.warpAffine(c,A,(Wd,H),flags=cv2.INTER_AREA if False else cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE) for c in cells]
    mc=dst[1:3].mean(0)
    lim=np.zeros((H,Wd),np.float32); cv2.ellipse(lim,(int(mc[0]+3),int(mc[1]+6)),(34,22),-25,0,360,1,-1)
    lim=cv2.GaussianBlur(lim,(0,0),5)
    ring=np.zeros((H,Wd),np.uint8); cv2.ellipse(ring,(int(mc[0]),int(mc[1])),(60,45),-25,0,360,1,-1); cv2.ellipse(ring,(int(mc[0]),int(mc[1])),(38,28),-25,0,360,0,-1)
    rb=ring>0
    out=[]
    for i in range(4):
        c=wc[i].copy()
        for ch in range(3):  # colour match on the ring (skin around the mouth)
            ms,ss=c[...,ch][rb].mean(),c[...,ch][rb].std(); mp,sp=P[...,ch][rb].mean(),P[...,ch][rb].std()
            c[...,ch]=(c[...,ch]-ms)*(sp/max(ss,1))+mp
        out.append(P*(1-lim[...,None])+c*lim[...,None])
    return P,out,mc
if __name__=='__main__':
    n='S8-07b2-rise'; P,out,mc=build(n,PL[n])
    x,y=int(mc[0]),int(mc[1])
    tiles=[cv2.resize(np.clip(o[y-90:y+90,x-130:x+130],0,255).astype(np.uint8),None,fx=3,fy=3,interpolation=cv2.INTER_CUBIC) for o in [P]+out]
    cv2.imwrite(O+'mdbg.png',np.vstack([np.hstack(tiles[:3]),np.hstack(tiles[3:]+[tiles[0]*0])]))
    for i,o in enumerate(out): cv2.imwrite(O+'m-%s-%d.png'%(n,i),np.clip(o+.5,0,255).astype(np.uint8))
