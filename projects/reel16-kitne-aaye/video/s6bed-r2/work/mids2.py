"""mids2.py: sa, sb = still 03 (warm, eyes open) with the talking mouths of 09a and 09b"""
import cv2,numpy as np
O='video/s6bed-r2/work/'; JAW=[(585,900),(821,900),(821,950),(815,985),(795,1008),(779,1033),(762,1072),(720,1090),(640,1084),(585,1040)]
def make(s3):
    m=np.zeros(s3.shape[:2],np.uint8); cv2.fillPoly(m,[np.int32(JAW)],255); m[:985]=0; a=cv2.GaussianBlur(cv2.erode(m,np.ones((7,7))),(0,0),2)[...,None]/255.
    for n,k in (('sa','09a'),('sb','09b')): t=cv2.imread(O+f'fixed/S6-1-{k}.png'); d=np.abs(t.astype(int)-s3).max(2); print(n,'line at the seam',int(((d>30)&(a[...,0]>.02)&(a[...,0]<.98)).sum()),'px'); cv2.imwrite(O+f'mid/{n}.png',(s3*(1-a)+t*a).round().astype(np.uint8))
