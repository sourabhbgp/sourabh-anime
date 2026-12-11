"""A4 v4: bring the approved faces (N1, N2, drawn on 820 px film crops) into A4's locked 1254 px face-crop space. Writes v4/*-c.png."""
import sys; sys.path.insert(0,'anim')
from figlib import *
D='anim/A4/'; V=D+'v4/'; k=KW/941; b=[round(v*k) for v in (240,330,720,810)]; kc=1254/(b[2]-b[0])
crop=bgr(D+'crop.png'); g=lambda i: cv2.GaussianBlur(cv2.cvtColor(i,cv2.COLOR_BGR2GRAY),(0,0),2).astype(np.float32)
def film(f):
    z=1.085+.04*f/165; B=W/KW*z; t=f/30; walk=1-ease((f-100)/23); bob=-5.5*np.cos(2*np.pi*f/34)*walk-1.6*np.sin(2*np.pi*t/3.2); sw=3.0*np.sin(2*np.pi*f/68)*walk
    return B,W*.5-KW*.5*B+sw,H*.37-KH*.36*B+bob+30
m=np.zeros((1254,1254),np.uint8); cv2.rectangle(m,(300,30),(980,1060),255,-1); cv2.rectangle(m,(215,230),(1030,640),0,-1); cv2.rectangle(m,(470,760),(830,960),0,-1); m[150:640,545:700]=255
def mat(f,img):
    B,tx,ty=film(f); s=1254/820                      # crop.png px -> N crop px (inverse map)
    M=np.float32([[B/kc*s,0,(b[0]*B+tx-130)*s],[0,B/kc*s,(b[1]*B+ty-150)*s]])
    cc,M=cv2.findTransformECC(g(crop),g(img),M,cv2.MOTION_AFFINE,(3,300,1e-7),m,5); print('ECC',f,round(cc,4),M.round(3).tolist()); return M
inv=lambda i,M: cv2.warpAffine(i,M,(1254,1254),flags=cv2.INTER_CUBIC|cv2.WARP_INVERSE_MAP,borderMode=cv2.BORDER_REPLICATE)
FM={'n1':['closed','half','ah','oh','ee','lid','shut'],'n2':['n2lid']}
BOX={'lid':[(380,540,950,760)],'shut':[(380,540,950,760)],'n2lid':[(380,540,950,760)]}
for base,f in (('n1',65),('n2',148)):
    n=bgr(V+base+'.png'); M=mat(f,n); cv2.imwrite(V+base+'-c.png',inv(n,M))
    for x in FM[base]:
        r,cc,w=register(bgr(V+x+'.png'),n,BOX.get(x,[(470,880,830,1110)])); print(x,round(cc,4),w.round(2).tolist()); cv2.imwrite(V+x+'-c.png',inv(r,M))
