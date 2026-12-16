import cv2,numpy as np,sys
W='video/s1/workR2/'; S='/private/tmp/claude-501/s/891374620254/scratchpad/'; rd=lambda p:cv2.imread(p).astype(np.float32); K=lambda n:cv2.getStructuringElement(2,(n,n))
def build(n='05-H2',save=True):
    b=rd(W+'in/05-low.png'); x,y,X,Y=230,560,830,1160; bs=b[y:Y,x:X]; st=cv2.resize(rd(W+f'out/{n}.png'),(600,600),interpolation=cv2.INTER_AREA)
    g=lambda i:cv2.GaussianBlur(cv2.cvtColor(i.clip(0,255).astype(np.uint8),6),(0,0),.8); keep=np.zeros((600,600),np.uint8); keep[:330,120:590]=1
    cc,M=cv2.findTransformECC(g(bs),g(st),np.eye(2,3,dtype=np.float32),cv2.MOTION_AFFINE,(3,300,1e-7),keep,5); st=cv2.warpAffine(st,M,(600,600),flags=cv2.INTER_CUBIC|cv2.WARP_INVERSE_MAP,borderMode=cv2.BORDER_REPLICATE); print('ecc',cc,M.round(3).tolist())
    d=np.abs(st-bs).max(2); cv2.imwrite(S+'d05.png',np.hstack([bs,st,np.repeat(d[:,:,None]*3,3,2)]).clip(0,255)); return b,st,(x,y,X,Y),d
if __name__=='__main__':
    b,st,(x,y,X,Y),d=build()
    poly=lambda p:cv2.fillPoly(np.zeros((600,600),np.uint8),[np.array(p,np.int32)],1)
    # boy: torso, arms, hands (never his head, Papa's hand on the shoulder or the girl); Papa's forearm edge; the second handle
    z=poly([(325,392),(398,338),(402,372),(440,405),(480,400),(496,352),(512,372),(505,405),(530,425),(570,395),(599,380),(599,599),(232,599),(236,552),(170,548),(172,470),(236,440),(243,400)])|poly([(128,445),(156,445),(156,525),(128,525)])
    z|=poly([(44,60),(60,150),(88,185),(112,222),(128,205),(118,170),(92,130),(66,60)])|poly([(43,85),(60,85),(64,145),(43,145)])|poly([(104,200),(124,200),(124,330),(104,330)])
    m=cv2.GaussianBlur(z.astype(np.float32),(0,0),1.)[:,:,None]; o=b.copy(); o[y:Y,x:X]=o[y:Y,x:X]*(1-m)+st*m; cv2.imwrite(W+'in/05-hands0.png',o.clip(0,255))
    cv2.imwrite(S+'j.png',cv2.resize(o[860:1460,380:900],None,fx=2,fy=2,interpolation=2).clip(0,255))
