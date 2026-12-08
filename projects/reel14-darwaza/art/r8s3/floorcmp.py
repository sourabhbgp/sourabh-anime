import sys; sys.path.insert(0,'.')
from reg import *
import cv2
F='../../board/frames/'
a=load(sys.argv[1]); b=load(sys.argv[2]); out=sys.argv[3]
# edges overlay: ref edges red, test edges cyan
def e(x): return cv2.Canny(cv2.cvtColor(x.astype(np.uint8),cv2.COLOR_RGB2GRAY),40,120)
ea,eb=e(a),e(b)
o=np.full(a.shape,255,np.float32); o[eb>0]=[255,0,0]; o[ea>0]=[0,160,255]; o[(ea>0)&(eb>0)]=[0,0,0]
Image.fromarray(o.astype(np.uint8)).save(out)
