import sys, numpy as np, cv2
sys.path.insert(0, 'build/f2'); import s2d
from j2ref import ref
fr = [int(a) for a in sys.argv[1].split(',')]; rows=[]
for nj in fr:
    o = ref(nj).astype(np.uint8); n = s2d.frame(nj)
    for im in (o, n):
        cv2.line(im, (0, 1500), (1080, 1500), (0, 0, 255), 3); cv2.line(im, (0, 1536), (1080, 1536), (0, 255, 255), 2)
    rows.append(np.hstack([cv2.resize(o, (270, 480)), cv2.resize(n, (270, 480))]))
cv2.imwrite(sys.argv[2], np.hstack(rows))
