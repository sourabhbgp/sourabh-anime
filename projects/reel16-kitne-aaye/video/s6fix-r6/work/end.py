"""S6-6-r2 with the new mouth: video/s6end/work/build_r2.py; the close and standing pictures come from last.py, the six drawings of the way down get (new head - old head) at the place of their own head."""
import sys,os; sys.path[:0]=['video/s6fix-r6/work']; import cv2,numpy as np,last,importlib.util as U
from functools import lru_cache; from mouth import paint,X0,Y0,X1,Y1
s_=U.spec_from_file_location('r2','video/s6end/work/build_r2.py'); R=U.module_from_spec(s_); s_.loader.exec_module(R); B=R.B
SC=4.72; RX=(700,950,1650,1400)                                         # canvas (plate) box of the still features used to find the head: glasses to moustache
def heads():
    """premultiplied last face, old and new, plate px, as in master.py: greyed as at the cut"""
    V=B.last(); A=V.A; g=V.drain(B.F0); o=[]
    for d in (last._D(),paint(last._D(),last.B.BX,last.B.BY)):
        full=A.K(0).astype(np.float32); full[A.BY:A.BY+A.BH,A.BX:A.BX+A.BW]=A.box(full)*(1-A.ONLY)+d[...,:3]*A.ONLY; o.append(A.grey(full,g))
    return o
@lru_cache(1)
def small():
    r=[]
    for h in heads(): r.append(cv2.GaussianBlur(h,(0,0),1.6))
    return r
def place(P):
    """where the head lies in a drawing: translation (sheet px of plate 0,0)"""
    h=small()[0]; x0,y0,x1,y1=RX; t=cv2.warpAffine(h,np.float64([[1/SC,0,-x0/SC],[0,1/SC,-y0/SC]]),(int((x1-x0)/SC),int((y1-y0)/SC)),flags=cv2.INTER_AREA); q=np.clip(P[...,:3]+225*(1-P[...,3:]),0,255).astype(np.float32); m=cv2.matchTemplate(q,t,cv2.TM_CCOEFF_NORMED); _,v,_,(px,py)=cv2.minMaxLoc(m)
    f=lambda a,b,c:.5*(a-c)/(a-2*b+c); dx=f(m[py,px-1],m[py,px],m[py,px+1]); dy=f(m[py-1,px],m[py,px],m[py+1,px]); return px+dx-x0/SC,py+dy-y0/SC,v
_pose=B.pose
@lru_cache(6)
def pose(k):
    P=_pose(k).copy(); tx,ty,v=place(P); a,b=small(); h,w=P.shape[:2]; T=np.float64([[1/SC,0,tx],[0,1/SC,ty]]); d=cv2.warpAffine(b-a,T,(w,h),flags=cv2.INTER_AREA); old=cv2.warpAffine(a,T,(w,h),flags=cv2.INTER_AREA); z=np.abs(d).max(2)>1
    print('pose',k,'match %.4f'%v,'place %.2f %.2f'%(tx,ty),'old mouth, mean error %.2f'%np.abs(old-P[...,:3])[z].mean(),flush=True); P[...,:3]+=d*P[...,3:]; return P
if not os.environ.get('OLD'): B.pose=pose
if __name__=='__main__':
    m,C=sys.argv[1:3]; cv2.setNumThreads(2)
    if m=='frames':
        os.makedirs(C,exist_ok=True)
        for f in range(int(sys.argv[3]),int(sys.argv[4])): cv2.imwrite(f'{C}/{f:04d}.png',B.frame(f),[cv2.IMWRITE_PNG_COMPRESSION,1])
    elif m=='pick':
        os.makedirs(C,exist_ok=True)
        for f in map(int,sys.argv[3:]): cv2.imwrite(f'{C}/{f:04d}.png',B.frame(f))
