"""In-betweens of the new faces: s4r3's morph (one drawing's lines only, moved by flow), written into s4r5/work/mid. tween.py A B x0 y0 x1 y1 t.. ; names may be stills or files in mid."""
import sys,os; sys.path.insert(0,'video/s4r3/work'); import cv2,numpy as np, morph
N='video/s4r5/work/mid/'; F=morph.F
_r=cv2.imread
def rd(p,*a): q=N+os.path.basename(p).replace('S4-',''); return _r(q if os.path.exists(q) else p)
class C: pass
morph.cv2=type('cvx',(),{k:getattr(cv2,k) for k in dir(cv2) if not k.startswith('__')}); morph.cv2.imread=staticmethod(rd); morph.O=N
a,b=sys.argv[1:3]; morph.pair(a,b,[float(v) for v in sys.argv[7:]],tuple(float(v) for v in sys.argv[3:7]),5)
