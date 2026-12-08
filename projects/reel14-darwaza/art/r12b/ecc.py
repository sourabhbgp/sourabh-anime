"""Measure residual misregistration of a pasted result vs plate outside zone: ECC translation (px)."""
import sys,cv2,numpy as np
P=cv2.imread(sys.argv[1],0).astype(np.float32); O=cv2.imread(sys.argv[2],0).astype(np.float32)
W=np.eye(2,3,dtype=np.float32)
try:
    _,W=cv2.findTransformECC(P,O,W,cv2.MOTION_TRANSLATION,(cv2.TERM_CRITERIA_EPS|cv2.TERM_CRITERIA_COUNT,100,1e-5),None,5)
except cv2.error as e: print('ecc fail')
print('ecc shift px', round(float(W[0,2]),3), round(float(W[1,2]),3))
