"""keys4b.py: steps 5, 6 and D at 2508 px on the same pair of glasses as K0 (keys.py of work-s6-4). -> c/K5.png K6.png KD.png"""
import os,sys,cv2,numpy as np
W=os.getcwd(); os.chdir('../work-s6-4'); sys.path.insert(0,'.'); import keys as Q
Q.f=[Q.f[0]]+[cv2.imread(f'{W}/c/{n}-2x.png') for n in ('s5','s6','rD')]
for k,n in ((1,'K5'),(2,'K6'),(3,'KD')): cv2.imwrite(f'{W}/c/{n}.png',Q.register(k))
