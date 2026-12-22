"""The inside of Papa's last mouth (drawing D), in code: lip of skin under the moustache, thin ink, dark red, tongue. Shape, size, ink outline and moustache stay.
paint(im): BGR float picture of the whole plate (2508 px) or any crop with its origin (ox, oy) -> new picture; only pixels inside the old black opening change."""
import numpy as np,cv2
X0,Y0,X1,Y1=1190,1215,1490,1370; Q=4                                    # plate px box round the mouth
SKIN=(100,152,226); INK=(8,10,20); BACK=(54,62,124); TONGUE=(70,86,186); EDGE=(60,72,152)
LIP,LINE=16.,3.                                                          # plate px (2 per source px)
def masks(c):
    d=np.abs(c-np.float32([10,14,29])).max(2); m=(d<9).astype(np.uint8); m=cv2.morphologyEx(m,cv2.MORPH_OPEN,np.ones((9,9),np.uint8)); n,l,s,_=cv2.connectedComponentsWithStats(m); m=(l==1+np.argmax(s[1:,4])).astype(np.uint8); m=cv2.morphologyEx(m,cv2.MORPH_CLOSE,np.ones((7,7),np.uint8))
    M=cv2.GaussianBlur(cv2.resize(m.astype(np.float32),None,fx=Q,fy=Q,interpolation=cv2.INTER_CUBIC),(0,0),Q*1.8)>.5
    h,w=M.shape; on=M.any(0); xs=np.where(on)[0]; a,b=xs[0],xs[-1]; top=np.argmax(M,0).astype(float); bot=h-1-np.argmax(M[::-1],0).astype(float); x=np.arange(w)
    k=np.linspace(-1,1,xs.size); t=np.full(w,1e9); t[xs]=np.polyval(np.polyfit(k,top[xs],4,w=np.clip((1-np.abs(k))*8,.15,1)),k); bb=np.full(w,-1e9); bb[xs]=np.polyval(np.polyfit(k,bot[xs],4),k); return M,t,bb,a,b
def paint(im,ox=0,oy=0):
    o=im.copy(); x0,y0=X0-ox,Y0-oy; c=o[y0:Y1-oy,x0:X1-ox,:3].copy(); M,t,bb,a,b=masks(c); h,w=M.shape; y=np.arange(h)[:,None]; x=np.arange(w); u=((x-a)/(b-a))[None]
    e=np.clip(np.minimum(u,1-u)/.10,0,1); lipb=t[None]+LIP*Q*(.55+.45*e); lined=lipb+LINE*Q
    P=np.zeros((h,w,3),np.float32)+BACK
    # the tongue: a low hill on the floor of the mouth, its far edge a little darker
    hill=np.clip(1-((u-.46)/.43)**2,0,1)**.8; room=bb[None]-lined; tt=bb[None]-room*.68*hill
    P=np.where((y>tt)[...,None]&(hill>0)[...,None],np.float32(EDGE),P); P=np.where((y>tt+5*Q)[...,None]&(hill>0)[...,None],np.float32(TONGUE),P)
    P=np.where((y<lined)[...,None],np.float32(INK),P); P=np.where((y<lipb)[...,None],np.float32(SKIN),P)
    A=M.astype(np.float32); p=cv2.resize(P*A[...,None],None,fx=1/Q,fy=1/Q,interpolation=cv2.INTER_AREA); al=cv2.resize(A,None,fx=1/Q,fy=1/Q,interpolation=cv2.INTER_AREA)[...,None]
    o[y0:Y1-oy,x0:X1-ox,:3]=c*(1-al)+p; return o
