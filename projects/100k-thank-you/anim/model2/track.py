# track.py <clip> x y w h (percent): shift of a box against drawing 1, in 1080 px (phase correlation)
import sys,cv2,glob,numpy as np
c=sys.argv[1]; x,y,w,h=[float(v)/100 for v in sys.argv[2:6]]
fs=[cv2.cvtColor(cv2.resize(cv2.imread(f),(1080,1920)),cv2.COLOR_BGR2GRAY).astype(np.float32) for f in sorted(glob.glob(f'work/{c}/b/*.png'))]
X,Y,W,H=int(x*1080),int(y*1920),int(w*1080),int(h*1920); cut=lambda f:f[Y:Y+H,X:X+W]
win=cv2.createHanningWindow((W,H),cv2.CV_32F); d=[cv2.phaseCorrelate(cut(fs[0]),cut(f),win)[0] for f in fs]
print('dx',' '.join('%.0f'%a for a,b in d)); print('dy',' '.join('%.0f'%b for a,b in d))
