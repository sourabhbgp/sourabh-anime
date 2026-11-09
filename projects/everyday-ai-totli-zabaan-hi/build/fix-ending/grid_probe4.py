import cv2, numpy as np
from grid_probe2 import woodmask
from grid_probe3 import vbar, hbar
m=woodmask(cv2.imread('build/up-s78/S9-house.png'))
ys=list(range(1625,2010,25))
for nm,x in (('Lstile',612),('Lmull',726),('C',826),('Rstile',1054)): print(nm, vbar(m,x,ys,half=6,th=0.45))
xsL=list(range(635,800,20)); xsR=list(range(850,1035,20))
for nm,y in (('top',1603),('rail1',1740),('rail2',1865),('bot',2025)): print(nm,'L',hbar(m,y,xsL,half=6,th=0.45),'\n   R',hbar(m,y,xsR,half=6,th=0.45))
