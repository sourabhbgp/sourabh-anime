"""between.py [05b] [14b]: the two drawings of round 2 (video) on the locked pictures. -> out/s53s-left-b.png (S5-3-05b, before the bat layer), layers/s51b-pass.npz (S5-1b-4b)"""
import sys, os, numpy as np, cv2; sys.path.insert(0, '../work-s2v5'); import comp as C
def back(edit, crop, box, change):                                    # register the enlarged edit to its crop, then to picture size
    e, w = C.align(C.load(crop), C.load(edit), [change]); print(edit, 'scale %.4f %.4f shift %.1f %.1f' % (w[0, 0], w[1, 1], w[0, 2], w[1, 2])); return cv2.resize(e, (box[2]-box[0], box[3]-box[1]), interpolation=cv2.INTER_AREA)
def hand():
    A = (440, 660, 860, 1406); p = C.load('out/s53s-left.png'); e = p.copy(); e[A[1]:A[3], A[0]:A[2]] = back('d05b-1.png', 'c05b-a.png', A, (.18, .24, .56, .74)); v = lambda P: np.int32([(440+x/478*420, 660+y/850*746) for x, y in P])
    z = np.s_[930:1060, 650:740]; k = np.abs(p[z]-e[z]).max(2) < 25; o = np.median((p[z]-e[z])[k], 0); y = cv2.GaussianBlur(np.clip((e[..., 1]-e[..., 2]-55)/20, 0, 1), (0, 0), .7)[..., None]; e = e+o*y; print('cloth tone', o)      # her cloth in the edit to the tone of the locked picture
    m = np.zeros(p.shape[:2], np.float32); cv2.fillPoly(m, [v([(100, 214), (158, 214), (170, 212), (200, 222), (240, 236), (262, 243), (257, 300), (226, 462), (228, 492), (234, 622), (228, 634), (165, 634), (160, 480), (158, 440), (158, 330), (150, 317), (100, 317)])], 1); m = cv2.GaussianBlur(cv2.erode(m, np.ones((3, 3))), (0, 0), 1.0)
    w = np.s_[900:1000, 590:610]; ring = (m > .05) & (m < .95); print('step on the mask edge', np.percentile(np.abs(p-e).max(2)[ring], [50, 90])); r = C.paste(p, e, m); C.save(r, 'out/s53s-left-b.png'); return r
def walk():
    import s51b as B; G = (500, 540, 894, 1240); e = C.load('film/S5-1b-4.png'); e[G[1]:G[3], G[0]:G[2]] = back('d14b-1.png', 'c14b-a.png', G, (.28, .10, .80, .93)); e, m = B.lay(e); np.savez_compressed('layers/s51b-pass.npz', e=e, m=m); print('pass px', int(m.sum())); return e, m
if __name__ == '__main__':
    if '05b' in sys.argv: hand()
    if '14b' in sys.argv: walk()
