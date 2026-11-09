import cv2, numpy as np, sys, glob
fs = sys.argv[2].split(','); ims = []
for f in fs:
    im = cv2.resize(cv2.imread('build/s6g2/strip/f%03d.png' % int(f)), (270, 480), interpolation=cv2.INTER_AREA)
    cv2.putText(im, f, (6, 22), 0, .7, (0, 255, 255), 2); ims.append(im)
while len(ims) % 7: ims.append(np.zeros_like(ims[0]))
rows = [np.hstack(ims[i:i + 7]) for i in range(0, len(ims), 7)]
cv2.imwrite(sys.argv[1], np.vstack(rows))
