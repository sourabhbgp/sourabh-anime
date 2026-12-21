"""faces4b.py: raw (no grey) faces of steps 5 and 6 on the one locked skull, as refs/door/sheet.py does it, and D. -> c/r5.png r6.png rD.png (1254 px)"""
import sys,os,numpy as np
from PIL import Image
D=os.path.abspath('../refs/door'); W=os.getcwd(); sys.path[:0]=[D,os.path.abspath('../work-s2v5')]; os.chdir(D)
import comp as C, compose as K
from grey import grey
for n in ('D3','D3a','D2'):
    r=Image.open(f'g/{n}-raw.png').convert('RGB')
    for k in (.5,.55,.6,.65): print(n,k,np.abs(np.asarray(grey(r,k)).astype(int)-np.asarray(Image.open('g/D.png').convert('RGB'))).mean().round(3))
ref=C.load('s1-t2.png'); low=K.body('low-t1',ref,[(0.5,0.5,1,1)])
for n,s in (('r5','s5-t1'),('r6','s6-t1')): K.face(low,ref,s,0).save(f'{W}/c/{n}.png')
