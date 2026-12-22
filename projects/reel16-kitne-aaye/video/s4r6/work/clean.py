"""3a-3u-70: a blot of moved hair line beside his brow; 3a's own hair and skin there -> 3a-3u-70c"""
import cv2,numpy as np
p='video/s4r6/work/mid/'; a,u=cv2.imread(p+'3a-3u-70.png').astype(np.float32),cv2.imread('board/frames/S4-3a.png').astype(np.float32); m=np.zeros(a.shape[:2],np.float32); m[792:842,1040:1073]=1; m[792:823,1073:1086]=1; m[822:833,1073:1077]=1; m=cv2.GaussianBlur(m,(0,0),1)[...,None]
cv2.imwrite(p+'3a-3u-70c.png',(a*(1-m)+u*m).round().astype(np.uint8))
