"""door.py CACHE a b [half] : DOOR, frames a..b-1 of the hook (135 frames, 30 fps). Run from the reel folder.
0 to 84 = the door shot (S6-3 round 5) with new times; 85 to 134 = his face (S6-4a round 3): smiling, the eyes die, the smile dies and the mouth CLOSES (only in this file), no grey."""
import sys,os; sys.path[:0]=['video/s6face-r3/work']
import importlib.util as iu, numpy as np, cv2
def load(n,p): s=iu.spec_from_file_location(n,p); m=iu.module_from_spec(s); s.loader.exec_module(m); return m
N,CUT=135,85
def T(s): return [(int(k),v) for k,v in (p.split(':') for p in s.split())]
_w=[None]
def wide():
    if _w[0] is None:
        W=load('door5','video/s6door-r5/work/build.py')                                             # its picture code; only the time tables are new. Words: "Beta..." 36 frames earlier, "ek over, mere saath?" 73 frames earlier
        W.HAND[:]=T('0:3-02 34:e-mid 39:e-rest 45:3-02 70:dA 72:dB 74:3-04 77:3-05 80:3-06')
        W.MOUTH[:]=T('0:- 6:h 8:W 10:h 12:W 18:h 21:- 31:h 33:W 35:h 37:o 41:h 42:W 45:h 48:- 60:W 62:h 67:W 70:h 75:-')
        W.EYE[:]=T('0:- 27:half 50:-'); W.TOSSES[:]=[dict(start=34,up=36.5,down=43.9,top=1270.,end=45,**{'from':'e-mid'})]; _w[0]=W
    return _w[0]
_f=[None]; CL=[0.]
def close():
    if _f[0] is None:
        B=load('face3','video/s6face-r3/work/build.py'); A=B.A; edge=B.edge
        def lens(u2,l2,u3,l3,t,tc):                                                                  # the same mouth, its two edges brought together by CL (0 open, 1 one closed line)
            E=[]
            for p2,p3 in ((u2,u3),(l2,l3)): a2,b2,d2=edge(p2); a3,b3,d3=edge(p3); a=a2*(1-tc)+a3*tc; b=b2*(1-tc)+b3*tc; E.append(np.c_[a[0]+(b[0]-a[0])*B.SX,a[1]+(b[1]-a[1])*B.SX+d2*(1-t)+d3*t])
            c=CL[0]; m=E[0]*.45+E[1]*.55; s=np.sin(np.linspace(0,np.pi,len(m)))[:,None]*np.float64([[0,1.9 if u2 is B.U2 else .15]]); U=E[0]*(1-c)+(m-s)*c; L=E[1]*(1-c)+(m+s)*c; return np.vstack([U,L[::-1]])
        B.lens=lens; W=A.REG[...,None]; old=A.face
        def face(k):
            if k[0]=='HK': CL[0]=k[2]; return old(('k',2))*W+B.lower(k[1])*(1-W)
            return old(k)
        A.face=face; A.drain=lambda f:0.; A.rise=lambda f:A.LIFT; _f[0]=A
    return _f[0]
def key(f):
    if f<102: return ('k',1)
    if f<109: return ('12',round((f-101)/8,4))                                                       # the eyes die
    if f<114: return ('k',2)
    if f<124: x=(f-113)/11; x=x*x*(3-2*x); return ('HK',round(.86*x,4),round(min(1,x*1.15),4))         # the smile goes, the lips close
    return ('HK',.86,1.)
def frame(f,out=(1080,1920)):
    if f<CUT: return wide().shoot(wide().still(f),1.0007+.03*f/105,.46,.36,out)
    A=close(); A.key=lambda _:key(f); im=A.frame(28+f-CUT); return im if out[0]==1080 else cv2.resize(im,out,interpolation=cv2.INTER_AREA)
if __name__=='__main__':
    C=sys.argv[1]; os.makedirs(C,exist_ok=True); out=(540,960) if 'half' in sys.argv else (1080,1920)
    for f in range(int(sys.argv[2]),int(sys.argv[3])): cv2.imwrite(f'{C}/{f:04d}.png',frame(f,out),[cv2.IMWRITE_PNG_COMPRESSION,1])
