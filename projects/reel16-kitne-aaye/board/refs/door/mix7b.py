"""mix7b.py: lower face of 7b-t4 (slack jaw, smooth cheeks) + eyes and brows of another step, cut inside the glasses line. -> 7b-c1.png (eyes of step 7), 7b-c2.png (eyes of step 5)"""
import sys,numpy as np,cv2; sys.path.insert(0,'../../work-s2v5'); import comp as C, compose as K
ref=C.load('s1-t2.png'); L=lambda n:C.align(ref,C.load(n+'.png'),K.F)[0]; b=L('7b-t4')
UP=[(556,232),(600,214),(680,212),(735,235),(764,300),(782,405),(838,415),(838,512),(770,515),(722,506),(690,470),(655,488),(655,520),(545,522),(532,505),(528,452),(490,452),(486,430),(505,330),(530,300)]
for o,n in (('7b-c1','s7-t2'),('7b-c2','s5-t1')):
    a=L(n); z=np.zeros(b.shape[:2],bool); z[440:700,335:520]=1; s=(a[...,0]-a[...,2]>90)&(a[...,0]>225)&(b[...,0]-b[...,2]>90)&(b[...,0]>225)&z
    a=a+np.median((b-a)[s],0); m=K.mask(b.shape,UP,2.2)[...,None]; C.save(b*(1-m)+a*m,o+'.png')
