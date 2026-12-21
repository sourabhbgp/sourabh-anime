"""Round 2 (FIXES-S2V5-V1 B4): video-only removal of the ghost fingertips on the table corner in E1-bitemid / E1-bite
(where the master's resting hand lies). E1-pick could not be the source: its plate sits a little differently and its
arm crosses the box. Instead the marks (pixels off the local wood colour by > 14) are inpainted from the wood round them,
inside a box that ends above the plate rim and left of his knee. Writes video/s2v5/work/clean-r2/E1-{bitemid,bite}.png."""
import os, numpy as np, cv2
OUT = 'video/s2v5/work/clean-r2'
y0, y1, x0, x1 = 1966, 2032, 428, 566
for n in ('bitemid', 'bite'):
    p = f'{OUT}/E1-{n}.png'; assert not os.path.exists(p), 'never overwrite: ' + p
    A = cv2.imread(f'board/frames/S2-E1-{n}.png')
    box = np.zeros(A.shape[:2], np.uint8); box[y0:y1, x0:x1] = 1
    bg = cv2.medianBlur(A, 31).astype(np.float32)
    hsv = cv2.cvtColor(A, cv2.COLOR_BGR2HSV)
    mark = ((np.abs(A.astype(np.float32) - bg).max(2) > 14) & (box > 0)).astype(np.uint8)
    # never the plate: its steel (grey, bright) grown by 5 px, which takes in its ink rim
    plate = cv2.dilate((((hsv[..., 1] < 70) & (hsv[..., 2] > 90))).astype(np.uint8), np.ones((11, 11), np.uint8)) & box
    mark &= (1 - plate)
    mark = cv2.dilate(mark, np.ones((5, 5), np.uint8)) & box & (1 - plate)
    # the inpaint must not draw from the steel rim or the table's ink edge: those neighbours become plain wood first
    T = A.copy(); near = cv2.dilate(box, np.ones((25, 25), np.uint8)) > 0
    wood = np.median(A[y0:y1, x0:x1][~mark[y0:y1, x0:x1].astype(bool)], 0)
    T[near & ((hsv[..., 1] < 90) | (hsv[..., 2] < 70)) & (box == 0)] = wood
    R = A.copy(); I = cv2.inpaint(T, mark, 6, cv2.INPAINT_TELEA); R[mark > 0] = I[mark > 0]
    ch = np.abs(R.astype(int) - A).max(2) > 0
    print(n, 'marked px', int(mark.sum()), 'changed px', int(ch.sum()), 'outside box', int((ch & (box == 0)).sum()))
    cv2.imwrite(p, R)
