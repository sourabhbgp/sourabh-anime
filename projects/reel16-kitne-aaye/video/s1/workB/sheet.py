# contact sheet of outputs: python sheet.py out.png id id ...
import cv2,sys,numpy as np
I=[cv2.resize(cv2.imread(f'out/{n}.png') if not n.startswith('in/') else cv2.imread(n+'.png'),(480,480),interpolation=cv2.INTER_AREA) for n in sys.argv[2:]]
while len(I)%4: I.append(I[0]*0)
cv2.imwrite(sys.argv[1],np.vstack([np.hstack(I[i:i+4]) for i in range(0,len(I),4)]))
