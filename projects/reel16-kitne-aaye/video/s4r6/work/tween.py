"""In-betweens of the new faces with s4r3's morph (one drawing's lines only). tween.py A B x0 y0 x1 y1 t.. ; reads S4 stills or video/s4r6/work/mid, writes there."""
import sys,os; sys.path.insert(0,'video/s4r3/work'); import cv2, morph
N='video/s4r6/work/mid/'; _r=cv2.imread
def rd(p,*a): q=N+os.path.basename(p).replace('S4-',''); return _r(q if os.path.exists(q) else p)
morph.cv2=type('cvx',(),{k:getattr(cv2,k) for k in dir(cv2) if not k.startswith('__')}); morph.cv2.imread=staticmethod(rd); morph.O=N
a,b=sys.argv[1:3]; morph.pair(a,b,[float(v) for v in sys.argv[7:]],tuple(float(v) for v in sys.argv[3:7]),5)
