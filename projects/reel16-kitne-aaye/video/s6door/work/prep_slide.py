"""n555: the arm layer of S6-2-05, whole, slid behind his chest half way to n56 (1x layers, then the stills' own 2x upscaler). No turning, no stretch."""
import cv2,numpy as np,subprocess,os
L='board/work-s6b/layers/'; X='video/s6door/work/x1/'; O='video/s6door/work/mid/'; H,W=1672,941; rd=lambda p,f=1:cv2.imread(p,f).astype(np.float32)
u=rd(L+'S62-under.png'); room=rd('board/work-s6b/film/S6-2-01.png'); a=rd(L+'S62-arm-twothird.png',-1); sh=rd(L+'S62-arm-twothird-shadow.png')/255; dx,dy=-62,24
al=(a[...,3]>100).astype(np.uint8); c=a[...,:3]; wood=(c[...,2]-c[...,0]>38)&(c[...,2]<190)&(c[...,2]>88)                       # the arm only: no loose bits, no rim of door wood round its ink
for _ in range(9): al[wood&(cv2.erode(al,np.ones((3,3)))==0)]=0
n,l,st,_=cv2.connectedComponentsWithStats(cv2.morphologyEx(al,cv2.MORPH_OPEN,np.ones((3,3))),connectivity=4); al=(l==1+np.argmax(st[1:,4])).astype(np.uint8); a[...,3]=np.minimum(a[...,3],255*cv2.GaussianBlur(al.astype(np.float32),(0,0),.7))
M=np.float32([[1,0,dx],[0,1,dy]])
k=(u*room).sum(2)/((room*room).sum(2)+1); d=np.abs(u-k[...,None]*room).max(2); body=((d>12)|(k<.5)|(k>1.15)).astype(np.uint8); body=cv2.morphologyEx(cv2.morphologyEx(body,cv2.MORPH_OPEN,np.ones((3,3))),cv2.MORPH_CLOSE,np.ones((9,9)))
n,l,st,_=cv2.connectedComponentsWithStats(1-body,connectivity=4)
for i in range(1,n):
    if st[i,4]<400: body[l==i]=1
n,l,st,_=cv2.connectedComponentsWithStats(body); body=(l==1+np.argmax(st[1:,4])).astype(np.float32); front=cv2.GaussianBlur(body,(0,0),.7)
A=cv2.warpAffine(a[...,3]/255,M,(W,H))*(1-front); C=cv2.warpAffine(a[...,:3],M,(W,H),borderMode=cv2.BORDER_REPLICATE); S=1-(1-cv2.warpAffine(sh,M,(W,H),borderValue=(1,1,1)))*(1-front[...,None])
skinny=(u[...,2]-u[...,0]>70); print('orange in the under layer near the chest',int(skinny[540:800,280:345].sum())); r=u*S; r=r*(1-A[...,None])+C*A[...,None]; cv2.imwrite(X+'n555.png',r.round().clip(0,255).astype(np.uint8)); cv2.imwrite(X+'body.png',(body*255).astype(np.uint8))
t=os.path.expanduser('~/tools/realesrgan/'); subprocess.run([t+'realesrgan-ncnn-vulkan','-i',X+'n555.png','-o',X+'n555-2x.png','-m',t+'models','-n','realesr-animevideov3','-s','2'],check=True,capture_output=True)
b=rd('board/frames/S6-2-06.png'); e=rd(X+'n555-2x.png'); z=np.zeros((2*H,2*W),np.float32); cv2.fillPoly(z,[np.int32([(540,1335),(600,1335),(618,1300),(740,1270),(800,1040),(1280,1040),(1280,1400),(1000,1500),(860,1640),(560,1640),(540,1500)])],1); z=cv2.GaussianBlur(z,(0,0),2)[...,None]
bz=cv2.resize(body,(2*W,2*H),interpolation=cv2.INTER_LINEAR); bz=cv2.dilate((bz>.5).astype(np.float32),cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(11,11))); z*=1-cv2.GaussianBlur(bz,(0,0),.8)[...,None]      # his chest with its ink edge stays the still's
q=np.abs(e-b).max(2); print('zone rim differs by',np.percentile(q[(z[...,0]>.05)&(z[...,0]<.95)],[50,95])); cv2.imwrite(O+'n555.png',(b*(1-z)+e*z).round().clip(0,255).astype(np.uint8))
