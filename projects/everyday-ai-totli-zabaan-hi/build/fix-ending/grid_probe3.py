import cv2, numpy as np, sys
from grid_probe2 import woodmask, around
def vbar(m, x0, ys, half=10, th=0.5):
    out=[]
    for y in ys:
        p=m[y-half:y+half].mean(0); c=int(np.argmax(p[x0-8:x0+9]))+x0-8
        out.append(around(p,c,40,th) if p[c]>th else None)
    return out
def hbar(m, y0, xs, half=10, th=0.5):
    out=[]
    for x in xs:
        p=m[:,x-half:x+half].mean(1); c=int(np.argmax(p[y0-8:y0+9]))+y0-8
        out.append(around(p,c,40,th) if p[c]>th else None)
    return out
if __name__=='__main__':
    m=woodmask(cv2.imread('build/up-s78/S9-window.png'))
    ys=list(range(1030,2170,60))
    for nm,x in (('Lstile',310),('Lmull',621),('C',940),('Rstile',1558)): print(nm, vbar(m,x,ys))
    xsL=list(range(350,900,50)); xsR=list(range(980,1530,50))
    for nm,y in (('top',985),('rail1',1372),('rail2',1735),('bot',2200)): print(nm,'L',hbar(m,y,xsL),'\n   R',hbar(m,y,xsR))
