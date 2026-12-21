"""mouthD.py <in raw> <out> <drop px>: D-t2's drawn mouth, its lower edge hangs <drop> px lower with soft corners, inside nearly black. Upper edge, moustache, chin, cheek lines untouched; the thin line under the lip moves down with it."""
import sys,numpy as np,cv2
from PIL import Image
a=np.asarray(Image.open(sys.argv[1]).convert('RGB')).astype(np.float32); d=int(sys.argv[3]); R,G,B=a[...,0],a[...,1],a[...,2]; S=4
z=np.zeros(R.shape,np.uint8); z[614:664,596:745]=1; i=((R-G>18)&(R<120)&(G<60)).astype(np.uint8)*z; i=cv2.morphologyEx(i,cv2.MORPH_OPEN,np.ones((5,5))); n,l,s,_=cv2.connectedComponentsWithStats(i); i=(l==1+np.argmax(s[1:,4])).astype(np.uint8); i=cv2.morphologyEx(i,cv2.MORPH_CLOSE,np.ones((9,9)))
x0,y0,w,h,area=cv2.boundingRect(i)+(int(i.sum()),); print('drawn mouth',x0,y0,w,h,area); cx=x0+w/2+2
big=cv2.resize(cv2.GaussianBlur(i.astype(np.float32),(0,0),1),None,fx=S,fy=S,interpolation=cv2.INTER_CUBIC); m=np.zeros(big.shape,np.uint8)
for k in range(0,d*S+1):                                              # every step a little lower and a little narrower
    t=k/(d*S); q=1-.10*t**2; m|=(cv2.warpAffine(big,np.float32([[q,0,cx*S*(1-q)],[0,1,k]]),big.shape[::-1])>.5).astype(np.uint8)
low=cv2.GaussianBlur(m.astype(np.float32),(0,0),3.2*S)>.5; yy=np.arange(m.shape[0])[:,None]; cut=(y0+h-6)*S; m=np.where(yy>cut,low&(m>0),m>0).astype(np.uint8)            # round the hanging corners
ink=cv2.dilate(m,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(2*10+1,)*2)); f=lambda q:cv2.resize(q.astype(np.float32),(1254,1254),interpolation=cv2.INTER_AREA)[...,None]; m1,ink=f(m),f(ink)
c0=np.array([np.where(i[:,x])[0].min() if i[:,x].any() else 9999 for x in range(1254)]); ink=ink*((np.arange(1254)[:,None]>=np.minimum(c0,y0+h-10)[None]+3)[...,None])   # no new ink over the hair
o=a.copy(); py,px=slice(y0+h+2,y0+h+20),slice(644,712); patch=a[py,px].copy(); skin=np.median(a[712:735,620:700].reshape(-1,3),0); o[py,px]=np.where((patch.sum(2)<skin.sum()-12)[...,None]&True,skin,patch)
q=o[py.start+d-2:py.stop+d-2,px]; o[py.start+d-2:py.stop+d-2,px]=np.minimum(q,patch)
o=o*(1-ink)+np.array([6,3,2],np.float32)*ink; o=o*(1-m1)+np.array([30,13,9],np.float32)*m1; t=((o[...,0]<125)&(o[...,0]-o[...,1]>14)); b=np.zeros(t.shape,bool); b[651:668,597:609]=1; t=cv2.GaussianBlur((t&b).astype(np.float32),(0,0),.7)[...,None]; o=o*(1-t)+np.array([14,7,5],np.float32)*t; r,c=np.where(m1[...,0]>.5); print('mouth now',np.ptp(c)+1,np.ptp(r)+1,len(r)); Image.fromarray(np.clip(o,0,255).astype(np.uint8)).save(sys.argv[2])
