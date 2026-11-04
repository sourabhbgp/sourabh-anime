"""Mouth sheets: identical cells cut from the wet C frames, edited in place by ChatGPT. Sheet A: 3x2 of the R13d crop. Sheet BC: 4x2, top row R14 (C-F) lower face, bottom row R15 (C-G)."""
import os, numpy as np, cv2
D = os.path.dirname(os.path.abspath(__file__)); K = os.path.join(D, '../../s4-keys')
def cut(n, x0, y0, S, k): return cv2.resize(cv2.imread(os.path.join(K, n + '.png'))[y0:y0 + S, x0:x0 + S], None, fx=k, fy=k, interpolation=cv2.INTER_CUBIC)
def sheet(rows, g=14):
    R = []
    for r in rows:
        c = []
        for i, a in enumerate(r): c += [a] + ([np.full((a.shape[0], g, 3), 255, np.uint8)] if i < len(r) - 1 else [])
        R.append(np.hstack(c))
    o = [R[0], np.full((g, R[0].shape[1], 3), 255, np.uint8), R[1]]; return np.vstack(o)
a = cut('R13d-C-E', 330, 590, 320, 1.9); cv2.imwrite(os.path.join(D, 'sheet-A.png'), sheet([[a] * 3, [a] * 3]))
f = cut('R14-C-F', 350, 640, 280, 1.7); cv2.ellipse(f, (225, 195), (88, 60), -10, 0, 360, (128, 128, 128), -1, cv2.LINE_AA); g = cut('R15-C-G', 350, 640, 280, 1.7); cv2.imwrite(os.path.join(D, 'sheet-BC.png'), sheet([[f] * 4, [g] * 4]))
