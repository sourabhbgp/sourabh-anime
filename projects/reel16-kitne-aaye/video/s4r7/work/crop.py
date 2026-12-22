import cv2
a=cv2.imread('board/frames/S4-3a.png'); cv2.imwrite('video/s4r7/work/art/plate-crop.png',a[1180:2360,702:1882])
d=cv2.imread('board/frames/S4-2d.png'); cv2.imwrite('video/s4r7/work/art/ref-wide-arm.png',cv2.resize(d[1620:2320,660:1360],(1050,1050),interpolation=cv2.INTER_CUBIC))
