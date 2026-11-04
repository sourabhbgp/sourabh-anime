"""The first tear. ChatGPT's line on R13 is 1 to 2 px and vanishes at phone size, so one wet line is drawn along its path, the same on every wet frame.
R13f-C-E.png = wet raw (uploaded for R14 on); R13d-C-E.png = same face, line painted out, for the dry hold before 25.60. tear(a, scale, dx, dy) paints it on any frame; reveal is the plan's 25.60 to 26.80: tear(..., upto=0..1) draws only that part of the path."""
import os
import numpy as np, cv2
HERE = os.path.dirname(os.path.abspath(__file__)); PRJ = os.path.dirname(os.path.dirname(HERE)); K = os.path.join(PRJ, 'board/chatgpt/s4-keys')
PATH = np.float32([(376, 700), (373, 725), (371, 750), (373, 775), (382, 800), (392, 825), (403, 848)])
def pts(s=1.0, dx=0, dy=0, upto=1.0):
    t = np.linspace(0, len(PATH) - 1, 120); x = np.interp(t, range(len(PATH)), PATH[:, 0]); y = np.interp(t, range(len(PATH)), PATH[:, 1]); n = max(2, int(120 * upto))
    return np.stack([x[:n] * s + dx, y[:n] * s + dy], 1)
def tear(a, s=1.0, dx=0, dy=0, upto=1.0):
    p = pts(s, dx, dy, upto); H, W = a.shape[:2]; SS = 4; x0, y0 = (p.min(0) - 30 * s).astype(int); x1, y1 = (p.max(0) + 30 * s).astype(int); x0 = max(x0, 0); y0 = max(y0, 0)
    w, h = x1 - x0, y1 - y0; q = ((p - (x0, y0)) * SS).astype(np.int32)
    core = np.zeros((h * SS, w * SS), np.float32); edge = core.copy(); sh = core.copy()
    cv2.polylines(core, [q], False, 1, int(2.2 * s * SS), cv2.LINE_AA); cv2.polylines(edge, [q + (int(.5 * s * SS), 0)], False, 1, max(1, int(.8 * s * SS)), cv2.LINE_AA); cv2.polylines(sh, [q + (int(1.8 * s * SS), int(.6 * s * SS))], False, 1, int(1.6 * s * SS), cv2.LINE_AA)
    r = lambda m: cv2.resize(m, (w, h), interpolation=cv2.INTER_AREA)[..., None]; core, edge, sh = r(core), r(edge), r(sh)
    o = a.astype(np.float32); c = o[y0:y1, x0:x1]
    c = c * (1 - .3 * sh) + c * .7 * .3 * sh                                 # thin shadow on the cheek side
    c = c * (1 - .42 * core) + np.float32((205, 222, 245)) * .42 * core          # wet body
    c = c * (1 - .55 * edge) + np.float32((245, 248, 252)) * .55 * edge          # highlight
    o[y0:y1, x0:x1] = c; return np.clip(o + .5, 0, 255).astype(a.dtype)
if __name__ == '__main__':
    a = cv2.imread(os.path.join(K, 'R13-C-E.png')); cv2.imwrite(os.path.join(K, 'R13f-C-E.png'), tear(a))
    m = np.zeros(a.shape[:2], np.uint8); cv2.polylines(m, [pts().astype(np.int32)], False, 255, 7, cv2.LINE_AA); cv2.imwrite(os.path.join(K, 'R13d-C-E.png'), cv2.inpaint(a, m, 5, cv2.INPAINT_TELEA))
    # reveal map for the render: N4-11-tear-reveal.png in build/up, 0 outside the tear, 1 to 255 = progress down the line; show the wet C-E where map <= progress
    up = os.path.join(PRJ, 'build/up'); w = cv2.imread(os.path.join(up, 'N4-11-C-E.png')).astype(np.int16); d = cv2.imread(os.path.join(up, 'N4-11-C-E-dry.png')).astype(np.int16)
    if w.shape == d.shape:
        m = (np.abs(w - d).sum(2) > 10); ys, xs = np.nonzero(m); s = 1404 / 941; P = pts(s, 0, 72.6 + 0, 1.0); out = np.zeros(m.shape, np.uint8)
        dist = ((xs[:, None] - P[None, :, 0]) ** 2 + (ys[:, None] - P[None, :, 1]) ** 2); out[ys, xs] = 1 + (dist.argmin(1) * 254 // (len(P) - 1)).astype(np.uint8)
        cv2.imwrite(os.path.join(up, 'N4-11-tear-reveal.png'), out); print('tear px', int(m.sum()))
