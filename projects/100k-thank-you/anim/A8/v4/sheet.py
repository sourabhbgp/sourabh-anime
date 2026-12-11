import cv2,numpy as np
S='/private/tmp/claude-501/s/131093220843/scratchpad/'
f=lambda p:cv2.imread(p)
a=[f(f'anim/A8/v4/{n}.png')[560:1230,240:960] for n in('N4-base','closed','half','ah','oo','ee','lid','shut','left','n2')]
b=[cv2.resize(f(f'anim/A6/v4/{n}.png')[450:950,280:820],(720,667)) for n in('N3-base','us','shut','lid')]
a=[cv2.resize(i,(480,447)) for i in a]; b=[cv2.resize(i,(480,445)) for i in b]
cv2.imwrite(S+'s8.png',np.vstack([np.hstack(a[:5]),np.hstack(a[5:])])); cv2.imwrite(S+'s6.png',np.hstack(b))
