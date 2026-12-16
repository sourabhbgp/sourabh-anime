"""S1-02 round 2: his left palm on the sheet's far corner (out/02-Ld.png). Run in workA -> L02r.pkl (round 1 layers, new base)"""
import cv2,numpy as np,pickle,sys
R='/Users/sourabh/Desktop/sourabh-anime/projects/reel16-kitne-aaye/'; S='/private/tmp/claude-501/s/438157822115/scratchpad/'
L=pickle.load(open(R+'video/s1/workA/L02.pkl','rb')); B=L['base'].astype(np.float32).clip(0,255); x,y,X,Y=20,600,450,1030; n=430; k=n/800; K=lambda q:cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(q,q)); g=lambda i:cv2.GaussianBlur(cv2.cvtColor(i.clip(0,255).astype(np.uint8),6),(0,0),.8)
b=B[y:Y,x:X]; st=cv2.resize(cv2.imread('out/02-Ld.png'),(n,n),interpolation=cv2.INTER_AREA).astype(np.float32)
P=lambda p:cv2.fillPoly(np.zeros((n,n),np.uint8),[(np.array(p)*k).round().astype(np.int32)],1)
up=P([(478,60),(500,120),(506,300),(496,420),(496,604),(474,622),(336,622),(322,560),(300,470),(310,430),(290,395),(330,330),(345,290),(380,200),(440,130)])   # sleeve, arm, what stands behind the old arm
hd=P([(400,590),(520,590),(556,670),(556,690),(506,712),(400,724),(336,690),(334,665)])
keep=(cv2.dilate(np.maximum(up,hd),K(9))==0).astype(np.uint8); cc,M=cv2.findTransformECC(g(b),g(st),np.eye(2,3,dtype=np.float32),cv2.MOTION_AFFINE,(3,300,1e-7),keep,5); st=cv2.warpAffine(st,M,(n,n),flags=cv2.INTER_CUBIC|cv2.WARP_INVERSE_MAP,borderMode=cv2.BORDER_REPLICATE); print('ecc %.4f'%cc,M.round(3).tolist())
wd=lambda i:(i[...,2]>125)&(i[...,2]<195)&(i[...,0]<85)&(i[...,2]-i[...,0]>70); e=int(598*k); yy=np.arange(n)[:,None]; zo=np.zeros((n,n),bool); zo[e+2:int(650*k),int(300*k):int(700*k)]=1; w=zo&wd(b)&wd(st)&(up==0)&(hd==0); off=np.median(b[w]-st[w],0); print('wood',w.sum(),off)
sk=((st[...,2]>180)&(st[...,0]<150)&(st[...,2]-st[...,0]>85)).astype(np.uint8)*hd; _,lab,q,_=cv2.connectedComponentsWithStats(sk); sk=(lab==1+q[1:,4].argmax()).astype(np.uint8); hand=cv2.dilate(cv2.morphologyEx(sk,cv2.MORPH_CLOSE,K(3)),K(6))
st=st+off*((yy>=e+1)&wd(st)&(hand==0))[:,:,None]
d=np.abs(st-b).max(2); c=((cv2.GaussianBlur(d,(0,0),.8)>14)&(up>0)).astype(np.uint8); c=cv2.morphologyEx(c,cv2.MORPH_OPEN,K(2)); c=cv2.dilate(cv2.morphologyEx(c,cv2.MORPH_CLOSE,K(31)),K(5))*up
m=np.maximum(c,hand).astype(np.float32); m=cv2.GaussianBlur(m,(0,0),.8); o=b*(1-m[:,:,None])+st*m[:,:,None]; N=B.copy(); N[y:Y,x:X]=o; L['base']=N; pickle.dump(L,open('L02r.pkl','wb'))
z=lambda i:cv2.resize(i.clip(0,255).astype(np.uint8),(1000,1000),interpolation=2); cv2.imwrite(S+'L2.png',np.hstack([z(o),z(np.repeat(m[:,:,None]*255,3,2))]))
