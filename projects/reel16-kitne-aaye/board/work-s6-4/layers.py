"""layers.py: all layers of S6-4 at plate size 1882 x 3344 (frame x 1.7426). Run here after guide.py, faces.py, keys.py.
layers/body.png (BGRA, kurta and both arms, 80 px longer than the plate at the foot), layers/K0..K3.png (locked head on plain grey), layers/bg.png (20 % larger than the plate)"""
import numpy as np, cv2, guide
W,H=1882,3344; cv2.setNumThreads(4); BG=None
def bgcol(im): return np.median(im[60:300,1500:1850].reshape(-1,3),0).astype(np.float32)
def matte(im,tol=11,holes=250):
    """grey ground -> alpha. Ground = flat colour near the ground's; its edge pixels are un-mixed from the ink beside them"""
    f=im.astype(np.float32); b=bgcol(im); d=np.abs(cv2.GaussianBlur(f,(0,0),.7)-b).max(2); g=(d<tol).astype(np.uint8); n,l,s,_=cv2.connectedComponentsWithStats(g,connectivity=4); keep=np.where(s[:,4]>holes,1,0).astype(np.uint8); cx,cy=(s[:,0]+s[:,2]/2)*1882/im.shape[1],(s[:,1]+s[:,3]/2)*3344/im.shape[0]
    if holes<1000: keep|=((s[:,4]>14)&(((cx<530)&(cy<1290))|((cx>1015)&(cx<1125)&(cy>950)&(cy<1130)))).astype(np.uint8)      # loops of the hair, the clear end of the far lens
    keep[0]=0; g=keep[l]
    near=cv2.dilate(g,np.ones((7,7),np.uint8))-g; ink=cv2.erode(im,np.ones((7,7),np.uint8)).astype(np.float32); den=np.maximum(b-ink,1).sum(2); a=np.clip((b-f).sum(2)/den,0,1); al=np.where(g>0,0,np.where(near>0,a,1)).astype(np.float32); col=np.where((near>0)[...,None],ink,f); return col,al
if __name__=='__main__':
    for i in range(4):
        k=cv2.imread(f'c/K{i}.png'); m=guide.M(W)@np.float32([[.5,0,0],[0,.5,0],[0,0,1]]); g=np.median(k[20:120,1800:2400].reshape(-1,3),0); p=cv2.warpAffine(k,m,(W,H),flags=cv2.INTER_AREA,borderValue=g.tolist()); y0=int((288-28*.703)*W/1080); p[:y0+4]=g; p[int((1254-28)*.703*W/1080+288*W/1080)-6:]=g; x0=int(40*.703*W/1080)+4; p[:,:x0]=g; p[:,int((1254+40)*.703*W/1080)-6:]=g; cv2.imwrite(f'layers/K{i}.png',p)
    K0=cv2.imread('layers/K0.png'); B=cv2.resize(cv2.imread('c/body-3-2x.png'),(W,H),interpolation=cv2.INTER_CUBIC)
    gr=lambda i:cv2.cvtColor(i,cv2.COLOR_BGR2GRAY).astype(np.float32)/255; mk=np.zeros((H,W),np.uint8); mk[480:1380,250:1100]=1; w=np.eye(2,3,dtype=np.float32)
    c,w=cv2.findTransformECC(gr(K0),gr(B),w,cv2.MOTION_AFFINE,(3,200,1e-6),mk,5); print('body onto head: cc',round(c,4),w.round(4).tolist())
    B=cv2.warpAffine(B,w,(W,H),flags=cv2.INTER_CUBIC|cv2.WARP_INVERSE_MAP,borderMode=cv2.BORDER_REPLICATE)
    col,al=matte(B,holes=6000); hsv=B.astype(int); r,g_,b_=hsv[...,2],hsv[...,1],hsv[...,0]
    blue=((b_-r)>14)&(b_>95); n,l,s,_=cv2.connectedComponentsWithStats(cv2.morphologyEx(blue.astype(np.uint8),cv2.MORPH_CLOSE,np.ones((9,9),np.uint8))); ku=(l==1+np.argmax(s[1:,4]))
    for i in range(1,n):
        if s[i,4]>300 and s[i,1]>1150: ku|=(l==i)
    hole=(~ku).astype(np.uint8); n,l,s,_=cv2.connectedComponentsWithStats(hole,connectivity=4)
    for i in range(1,n):
        if s[i,4]<9000 : ku[l==i]=1                                     # buttons, folds, ink inside the cloth
    ku=cv2.dilate(ku.astype(np.uint8),cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(15,15)))     # its own ink line
    lum=B.max(2); skin=(r-b_>45); ku[(skin&(lum>120))&(ku>0)&(np.arange(H)[:,None]<1700)]=0
    n,l,s,_=cv2.connectedComponentsWithStats((ku==0).astype(np.uint8),connectivity=4)
    for i in range(1,n):
        if s[i,4]<2500: ku[l==i]=1; col[(l==i)&skin]=(134,120,116)          # specks of neck inside the collar
    arms=np.zeros((H,W),np.uint8); arms[1650:2250,1540:]=1; arms[2900:,60:420]=1; ku=np.maximum(ku,arms)
    a=cv2.GaussianBlur(ku.astype(np.float32),(0,0),1.0)*al; a[arms>0]=al[arms>0]
    # forearms: the skin of his face
    fs=np.median(K0[1130:1180,650:700].reshape(-1,3),0); m=(arms>0)&skin&(r>225); a0=np.median(B[m],0); print('skin face',fs,'arm',a0); gain=fs/a0; ks=((arms>0)&(r-b_>30)); col[ks]=np.clip(col[ks]*gain,0,255)
    cl=((col[...,0]-col[...,2])>-6)&(col.max(2)>60); col=np.where(cl[...,None],col*np.float32([.945,.94,.965]),col)          # the kurta's morning colour in S6-3
    L=np.dstack([col,a*255]).clip(0,255).round().astype(np.uint8); y=np.float32(np.clip(np.arange(H+80),0,None)); y=np.where(y<3150,y,3150+(y-3150)*(H-1-3150)/(H+79-3150)); L=cv2.remap(L,np.tile(np.arange(W,dtype=np.float32),(H+80,1)),np.tile(y[:,None].astype(np.float32),(1,W)),cv2.INTER_LINEAR)
    # the collar: its inside (behind the neck) apart from its front, and carried on a little behind the neck, so that the shoulders can rise as one piece
    bk=np.zeros((H+80,W),np.uint8); cv2.fillPoly(bk,[np.int32([(496,1323),(500,1311),(480,1280),(600,1280),(600,1400),(524,1357),(508,1341)]),np.int32([(790,1390),(853,1390),(865,1425),(867,1447),(859,1465),(844,1481),(828,1489),(790,1500)])],1)
    F=L.copy(); F[bk>0]=0; F[1380:1489,790:832]=0; Q=L.copy(); Q[bk==0]=0
    for y in range(1290,1358): x=int(np.interp(y,[1290,1310,1330,1350,1358],[526,522,518,512,508])); Q[y,x:x+46]=Q[y,x]
    for y in range(1410,1483): x=int(np.interp(y,[1410,1430,1450,1465,1482],[858,854,850,849,849])); Q[y,x-46:x+1]=L[y,x]
    Q[1336:1405,508:562]=L[1325,512]; Q[1455:1530,800:856]=L[1440,854]
    Q=np.where(F[...,3:]>250,0,Q).astype(np.uint8)
    cv2.imwrite('layers/body.png',F); cv2.imwrite('layers/collar-inside.png',Q)
    # behind him: his own passage (S6-3-01), out of focus
    d=cv2.imread('../frames/S6-3-01.png').astype(np.float32); w2,h2=round(W*1.2),round(H*1.2); wall=np.median(d[300:900,680:730].reshape(-1,3),0); g=np.full((h2,w2,3),wall,np.float32); fx=lambda v:v*W+.1*W; fy=lambda v:v*H+.1*H
    al_g=np.median(d[1200:2000,200:600].reshape(-1,3),0); dk=np.median(d[2300:2600,200:600].reshape(-1,3),0); print('wall',wall,'almirah',al_g,dk); x1=int(fx(.255)); yt=fy(.165); poly=np.int32([(-5,yt-90),(x1,yt),(x1,h2+5),(-5,h2+5)]); cv2.fillPoly(g,[poly],al_g.tolist()); cv2.line(g,(-5,int(yt-60)),(x1,int(yt+30)),(al_g*.72).tolist(),14); cv2.line(g,(x1-4,int(yt)),(x1-4,h2),(al_g*.7).tolist(),12)
    fr=np.median(d[1400:2400,1755:1795].reshape(-1,3),0); xs=int(fx(.935)); g=cv2.GaussianBlur(g,(0,0),17); g=g+(wall-g)*.26
    s_=np.zeros((h2,w2),np.float32); s_[:,xs:]=1; s_=cv2.GaussianBlur(s_,(0,0),9)[...,None]; st=np.full_like(g,fr); st[:,xs+34:xs+44]=fr*.72; st=cv2.GaussianBlur(st,(0,0),7); st=st+(wall-st)*.16; g=g*(1-s_)+st*s_; print('frame',fr)
    cv2.imwrite('layers/bg.png',g.clip(0,255).round().astype(np.uint8))
