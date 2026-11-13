"""Round 1 (check-F4 item 6): paint the dark moles that sheet 3 added on the picture-left cheek out of the registered
smile cells (reg/smile.png, reg/smile_ib3.png; base space, 2x). Telea inpaint inside small fixed ellipses; the
originals are kept in /tmp/s1lib/f4/reg-r0/. Only these spots change. Run in prod/cuts/S1-30."""
import numpy as np, cv2
SPOTS = [(194, 640, 13, 24), (174, 618, 5, 9), (187, 624, 6, 7), (204, 670, 5, 6), (212, 674, 5, 7)]   # cx, cy, rx, ry (2x base px)
for n in ('smile', 'smile_ib3'):
    im = cv2.imread('/tmp/s1lib/f4/reg-r0/%s.png' % n)
    m = np.zeros(im.shape[:2], np.uint8)
    for cx, cy, rx, ry in SPOTS: cv2.ellipse(m, (cx, cy), (rx, ry), 15, 0, 360, 255, -1)
    out = cv2.inpaint(im, m, 6, cv2.INPAINT_TELEA)
    out = cv2.GaussianBlur(out, (0, 0), 1.2) * (m[..., None] > 0) + out * (m[..., None] == 0)   # soften the fill a hair
    cv2.imwrite('reg/%s.png' % n, out.astype(np.uint8))
    print(n, 'changed px', int((np.abs(out.astype(int) - im).max(2) > 3).sum()))
