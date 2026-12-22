import cv2,sys,numpy as np
S='/private/tmp/claude-501/s/809866425157/scratchpad/';C='video/hook-push/work/cel/'
b=[int(v) for v in sys.argv[2].split(',')];k=float(sys.argv[3]);c=int(sys.argv[4]);r=[cv2.resize(cv2.imread(C+n+'.png')[b[1]:b[3],b[0]:b[2]],None,fx=k,fy=k,interpolation=3) for n in sys.argv[5:]]
while len(r)%c:r.append(r[0]*0)
cv2.imwrite(S+sys.argv[1],np.vstack([np.hstack(r[i:i+c]) for i in range(0,len(r),c)]))
