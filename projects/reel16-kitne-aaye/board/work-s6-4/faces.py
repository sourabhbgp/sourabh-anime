"""faces.py: the approved faces, composed exactly as refs/door/sheet.py does it (one locked skull), without grey, 1254 px -> c/f0.png f1.png f2.png f3.png. Run here with .venv-parler/bin/python"""
import sys,os,numpy as np,cv2
D=os.path.abspath('../refs/door'); W=os.getcwd(); sys.path[:0]=[D,os.path.abspath('../work-s2v5')]; os.chdir(D)
import comp as C, compose as K
ref=C.load('s1-t2.png'); low=K.body('low-t1',ref,[(0.5,0.5,1,1)])
for n,s in (('f0','s0-t1'),('f1','s1-t2'),('f2','s2-t3'),('f3','s3-t1')): K.face(low,ref,s,0).save(f'{W}/c/{n}.png')
C.save(ref,f'{W}/c/ref.png'); C.save(low,f'{W}/c/low.png')
