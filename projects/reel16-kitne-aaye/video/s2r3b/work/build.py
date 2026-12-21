"""Scene 2 round 3b: 572 frames + 12 spare, 1080x1920, 30 fps, silent. Spec ../TIMING.md, director/PLAN-S2-R3b.md. Run from the reel folder:
  build.py frames CACHE a b     renders scene frames a..b-1 to CACHE/%04d.png (run shots side by side)
  build.py encode CACHE OUT a b encodes a..b-1 (refuses to overwrite)
Every frame = approved stills (2x) + one camera window (always a downscale). E1 comes from the approved r3 build, imported."""
import os, sys, subprocess
import numpy as np, cv2
cv2.setNumThreads(2)
F = 'board/frames/S2-'; W2 = 'video/s2r3b/work/src2x/'; N, SPARE = 572, 12
# shot starts (first frame of each dissolve) and full-in frames
E1, M1, E2, M2, E3, P = 0, 164, 215, 332, 383, 506; D = 15
_c = {}
def S(p):
    if p not in _c:
        im = cv2.imread(p); assert im is not None and im.shape[1] == 1882, p
        if im.shape[0] < 3344: im = cv2.copyMakeBorder(im, 0, 3344 - im.shape[0], 0, 0, cv2.BORDER_REPLICATE)
        _c[p] = im
    return _c[p]
def pick(T, f): return [t for t in T if t[0] <= f][-1][1]
def sm(x): x = min(max(x, 0.), 1.); return x * x * (3 - 2 * x)
def shoot(im, s, cx, cy):       # window = plate / s, (cx, cy) = the point of the plate that never moves on screen
    H, Wd = 3344, 1882; w = Wd / s; h = w * 16 / 9; k = 2160 / w
    x0, y0 = cx * (Wd - w), cy * (H - h)
    big = cv2.warpAffine(im, np.float32([[k, 0, -x0 * k], [0, k, -y0 * k]]), (2160, 3840), flags=cv2.INTER_CUBIC, borderMode=cv2.BORDER_REPLICATE)
    return np.clip(cv2.resize(big, (1080, 1920), interpolation=cv2.INTER_AREA).astype(np.float32), 0, 255)

# ---------- E1 (approved, r3 build)
_b = None
def b3():
    global _b
    if _b is None:
        sys.path.insert(0, 'video/s2v5/work'); a = sys.argv; sys.argv = ['x', '/nonexistent/never.mp4']; sys.dont_write_bytecode = True
        import build_r3; sys.argv = a; _b = build_r3
    return _b
def shot_E1(f):
    B = b3()
    if f >= 164: return B.shoot(B.compose(163), f)                 # the same drawing and camera run on under the dissolve
    o = B.shoot(B.picture(f), f)
    if f <= 20:
        a = B.sm((f + 1) / 22); k = B.PM * B.sm((f + 1) / 6)
        o = (B.S1[min(f, 11)].astype(np.float32) * (1 - k) + B.S1BG[min(f, 11)] * k) * (1 - a) + o * a
    return o

# ---------- mornings
def shot_M1(f):
    im = S(F + 'M1.png').astype(np.float32); t = (f - M1) / 30; u = (f - M1) / (E2 + D - M1)
    im = im * np.float32([1 + .015 * u, 1 + .04 * u, 1 + .055 * u])   # bgr: the light warms by about 5 %
    o = shoot(im, 1 / .91, .5, (.012 + .02 * .91 * t) / .09)             # tilt down 2 % of the frame a second
    rng = np.random.default_rng(7); L = np.zeros((1920, 1080), np.float32)
    for i in range(34):                                               # dust in the sun between the window and the table
        x, y, r = rng.uniform(140, 900), rng.uniform(420, 1330), rng.uniform(2.4, 5.0); vx, vy = rng.uniform(-9, 14), rng.uniform(5, 16); ph = rng.uniform(0, 6.3)
        X, Y = x + vx * t + 5 * np.sin(1.3 * t + ph), y + vy * t - 34 * t
        cv2.circle(L, (int(X * 16), int(Y * 16)), int(r * 16), float(.30 + .18 * np.sin(1.7 * t + ph)), -1, cv2.LINE_AA, 4)
    L = cv2.GaussianBlur(L, (0, 0), 2.2)[..., None]
    return np.clip(o * (1 - L) + np.float32([225, 246, 255]) * L, 0, 255)
_yx = np.mgrid[0:1920, 0:1080].astype(np.float32)
def shot_M2(f):
    t = (f - M2) / 30
    o = shoot(S(F + 'M2.png'), 1 / .91, (.012 + .02 * .91 * t) / .09, 1.0)   # slides 2 % of the frame a second; low window: E2's and E3's arch and bat never sit on M2's
    d = (_yx[1] + .55 * _yx[0]) / 1080 - (.62 + .30 * t)               # one soft cloud edge of light creeping over the sofa arm
    g = 1 + .045 / (1 + np.exp(-d / .10))
    return np.clip(o * g[..., None], 0, 255)

# ---------- E2, rain
E2T = [(0, 'base'), (282, 'armA'), (286, 'armB'), (290, 'armC'), (294, 'thumb'), (306, 'thumb-smile'), (315, 'blink'), (318, 'thumb-smile')]
MOUTH = set(range(242, 244)) | set(range(245, 253)) | set(range(259, 261)) | set(range(262, 268))      # Aur, / taiyaari? : one frame before the sound
_r = None
def rain(im, f):
    global _r
    if _r is None:
        z = np.load('video/s2r3b/work/rain2x.npz'); g = cv2.imread('board/work-s2r3b/r1/layers/E2-glass-mask.png', 0)
        g = cv2.resize(g, (1882, 3344), interpolation=cv2.INTER_CUBIC).astype(np.float32) / 255; ys, xs = np.nonzero(g > .01)
        b = (ys.min(), ys.max() + 1, xs.min(), xs.max() + 1); rng = np.random.default_rng(3)
        _r = (z['T'], z['R'], g[b[0]:b[1], b[2]:b[3]], b, rng.integers(0, 1882, 40))
    T, R, g, (y0, y1, x0, x1), roll = _r; H = 3344
    d = int(round(1.1 * H * (f - E2) / 30)); q = np.arange(y0, y1) - d; n = np.floor_divide(q, H)     # endless fall: each new sheet sits at another sideways place, so it never loops
    cols = (np.arange(x0, x1)[None] - int(round(.12 * d)) + roll[n + 20][:, None]) % 1882
    A = np.clip(T[(q % H)[:, None], cols], 0, 1); d2 = int(round(.05 * H * (f - E2) / 30))             # drops creeping down the glass, slow
    A = np.clip(A + R[((np.arange(y0, y1) - d2) % H)[:, None], np.arange(x0, x1)[None]], 0, .6) * g
    o = im.astype(np.float32).copy(); o[y0:y1, x0:x1] = o[y0:y1, x0:x1] * (1 - A[..., None]) + np.float32([240, 210, 190]) * A[..., None]
    return o
_m = None
def shot_E2(f):
    global _m
    im = S(W2 + f'E2b-{pick(E2T, f)}.png')
    if f in MOUTH:
        if _m is None:
            R1 = 'board/work-s2r3b/r1/out/E2b-'; d = (np.abs(cv2.imread(R1 + 'base.png').astype(int) - cv2.imread(R1 + 'papa-talk.png')).max(2) > 3).astype(np.uint8)
            _m = cv2.GaussianBlur(cv2.resize(cv2.dilate(d, np.ones((7, 7), np.uint8)), (1882, 3344)).astype(np.float32), (9, 9), 2)[..., None]
        im = im * (1 - _m) + S(W2 + 'E2b-papa-talk.png') * _m
    return shoot(rain(im, f), 1 + .05 * (f - E2) / (M2 + D - E2), .42, .42)

# ---------- E3
E3T = [(0, F + 'E3b-base-r1.png'), (410, W2 + 'papa-nc-33.png'), (413, W2 + 'papa-nc-67.png'), (416, F + 'E3b-papa-chin-r1.png'), (431, W2 + 'papa-cs-50.png'), (433, F + 'E3b-papa-smile-r1.png'),
       (443, F + 'E3b-papa-turn-r1.png'), (458, F + 'E3b-empty-r1.png'), (482, W2 + 'E3b-down0a.png'), (486, W2 + 'E3b-down0b.png'), (490, F + 'E3b-down1-r1.png'), (495, F + 'E3b-down2-r1.png'), (500, F + 'E3b-down3-r1.png')]
def shot_E3(f):
    im = S(pick(E3T, f))
    if 452 <= f < 458:                                                # Papa's layer: gone behind the left wall in 6 frames, stepping out on twos while it fades
        k = f - 452; dx = [120, 240, 360][k // 2]; a = 1 - (k + 1) / 7
        m = cv2.resize(cv2.imread('board/work-s2r3b/r1/masks/E3-turn.png', 0), (1882, 3344), interpolation=cv2.INTER_CUBIC).astype(np.float32) / 255
        M = np.float32([[1, 0, -dx], [0, 1, 0]]); wp = lambda i: cv2.warpAffine(i, M, (1882, 3344))
        m2 = np.clip(wp(m), 0, 1)[..., None] * a; im = S(F + 'E3b-empty-r1.png') * (1 - m2) + wp(im).astype(np.float32) * m2
    return shoot(np.clip(im, 0, 255), 1 + .05 * (f - E3) / (P - 1 - E3), .60, .40)

# ---------- P
PT = [(0, F + 'P-contact-r1.png'), (512, W2 + 'P-k1.66.png'), (514, W2 + 'P-k1.33.png'), (516, F + 'P-slide-mid-r1.png'), (518, W2 + 'P-k0.66.png'), (520, W2 + 'P-k0.33.png'), (522, F + 'P-slide-end-r1.png')]
def breath_w(f):                # 17.85 to 18.85: in 12 f, held 4, out 14
    if f < 536 or f > 566: return 0.
    return sm((f - 536) / 12) if f < 548 else 1. if f <= 552 else 1 - sm((f - 552) / 14)
_br = None
def breath(w):                  # the art agent's lift (work-s2r3b/r1/p_breath.py) at 2x and at any height, so it moves on every frame with no mixing of two drawings
    global _br
    A = S(F + 'P-slide-end-r1.png'); H, Wd = A.shape[:2]; YS, YT = .305 * H, .455 * H
    if _br is None:
        L = .010 * H; yy, xx = np.mgrid[0:H, 0:Wd].astype(np.float32)
        wy = np.clip((YT - yy) / (YT - YS), 0, 1); wy = np.where(yy < YS, np.clip((yy - (YS - 2.5 * L)) / (2.5 * L), 0, 1), wy)
        gx = np.clip((np.abs(xx - .655 * Wd) - .10 * Wd) / (.12 * Wd), 0, 1); wt = cv2.GaussianBlur((wy * gx).astype(np.float32), (61, 61), 16); wt[yy > YT] = 0
        hsv = cv2.cvtColor(A, cv2.COLOR_BGR2HSV); h, s, v = cv2.split(hsv); K = lambda n: np.ones((n, n), np.uint8)
        sh = (((h < 14) | (h > 168)) & (s > 45) & (v > 45)).astype(np.uint8); sh = cv2.morphologyEx(sh, cv2.MORPH_OPEN, K(5))
        sh |= (A.mean(2) < 32).astype(np.uint8) & cv2.dilate(sh, K(17)); sh[:int(YS - 3 * L)] = 0; sh[int(YT):] = 0
        n, lab, st, _ = cv2.connectedComponentsWithStats(sh, 8); seeds = {lab[int(.36 * H), int(.35 * Wd)], lab[int(.36 * H), int(.92 * Wd)]} - {0}
        body = cv2.morphologyEx(np.isin(lab, list(seeds)).astype(np.uint8), cv2.MORPH_CLOSE, K(17)).astype(np.float32)
        arm = ((h > 8) & (h < 20) & (s > 95) & (v > 185)).astype(np.uint8); arm[:int(.40 * H)] = 0; arm[:, int(.45 * Wd):] = 0
        keep = cv2.dilate(cv2.morphologyEx(arm, cv2.MORPH_OPEN, K(9)), K(17)).astype(np.float32); keep[int(YT):] = 1
        _br = (wt, body, cv2.GaussianBlur(keep, (5, 5), 1), yy, xx)
    wt, body, keep, yy, xx = _br; my = yy + .010 * H * w * wt
    mv = cv2.remap(A, xx, my, cv2.INTER_CUBIC, borderMode=cv2.BORDER_REPLICATE).astype(np.float32)
    tk = np.clip(np.maximum(cv2.remap(body, xx, my, cv2.INTER_LINEAR), body), 0, 1); tk = (cv2.GaussianBlur(tk, (3, 3), .8) * (1 - keep))[..., None]
    return A * (1 - tk) + mv * tk
def shot_P(f):
    im = breath(breath_w(f)) if breath_w(f) > 0 else S(pick(PT, f))
    return shoot(np.clip(im, 0, 255), 1 + .04 * (f - P) / (N - P), .48, .42)

def frame(f):
    L = [(E1, shot_E1), (M1, shot_M1), (E2, shot_E2), (M2, shot_M2), (E3, shot_E3), (P, shot_P)]
    i = max(k for k, (a, _) in enumerate(L) if a <= f); a, fn = L[i]; o = fn(f)
    if i in (1, 2, 3, 4) and f < a + D:
        m = sm((f - a + 1) / (D + 1)); o = L[i - 1][1](f) * (1 - m) + o * m
    return np.clip(o, 0, 255).round().astype(np.uint8)

if __name__ == '__main__':
    mode, C = sys.argv[1:3]
    if mode == 'frames':
        os.makedirs(C, exist_ok=True)
        for f in range(int(sys.argv[3]), int(sys.argv[4])): cv2.imwrite(f'{C}/{f:04d}.png', frame(f), [cv2.IMWRITE_PNG_COMPRESSION, 1])
    else:
        out, a, b = sys.argv[3], int(sys.argv[4]), int(sys.argv[5]); assert not os.path.exists(out), 'never overwrite: ' + out
        FL = 'flags=lanczos+accurate_rnd+full_chroma_int+full_chroma_inp'
        subprocess.run(['ffmpeg', '-v', 'error', '-framerate', '30', '-start_number', str(a), '-i', f'{C}/%04d.png', '-frames:v', str(b - a), '-vf', f'scale=out_color_matrix=bt709:in_range=pc:out_range=tv:{FL}',
            '-c:v', 'libx264', '-preset', 'slow', '-crf', '14', '-pix_fmt', 'yuv420p', '-colorspace', 'bt709', '-color_primaries', 'bt709', '-color_trc', 'bt709', out], check=True)
