"""Scene 4 mouth sets from sheet A (3x2, C-E) and sheet BC (4x2: top C-F, bottom C-G). Each cell: x4, ECC-aligned to its plate crop with the mouth masked out, skin matched in a ring, graded like the plate, kept only inside a feathered mouth and chin ellipse (or eyes for the blink).
Writes video-lip/mouths/<plate>/<state>.png (RGBA, box size), box.json [x, y, size] on build/up/<plate>.png, check.png. Run with lab/draw-test/.venv/bin/python <sheet png names>."""
import os, sys, json, subprocess
import numpy as np, cv2
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import s4_night as n, s4_frames as f
K = 1404 / 941; DX, DY = -4.3, 72.6
def cgrade(o): return n.grade(o, [(1270, 880, 340, 390, 1.0)], gain=(.76, .63, .65), lift=(20, 11, 11), warm=(.97, 1.0, 1.02), extra=[(670, 1130, 300, 360, .96)])
def cells(name, nc, nr):
    g = cv2.imread(os.path.join(f.K, name + '.png')); w = g.min(2) > 235
    def runs(fr, L):
        idx = np.where(fr < .9)[0]; o = [[idx[0], idx[0]]]
        for i in idx[1:]:
            if i - o[-1][1] <= 2: o[-1][1] = i
            else: o.append([i, i])
        return [r for r in o if r[1] - r[0] > L / 8]
    XS = runs(w.mean(0), g.shape[1]); YS = runs(w.mean(1), g.shape[0]); print(name, g.shape, XS, YS); assert len(XS) == nc and len(YS) == nr
    return [[g[a + 1:b, c + 1:d] for c, d in XS] for a, b in YS]
def up4(c, tag):
    s = os.path.join(f.T, tag + '.png'); u = s[:-4] + '-x4.png'; cv2.imwrite(s, c)
    subprocess.run(['./realesrgan-ncnn-vulkan', '-i', s, '-o', u, '-m', 'models', '-n', 'realesr-animevideov3-x4', '-s', '4'], cwd=os.path.expanduser('~/tools/realesrgan'), check=True, capture_output=True); return cv2.imread(u)
def do(plate_raw, plate, crop, cell, tag, mouth, eyes=None):
    """plate_raw: aligned ungraded frame; crop raw (x, y, S); returns RGBA graded patch on the box"""
    x, y, S = crop; X, Y, W = int(x * K + DX), int(y * K + DY), int(S * K); P = plate_raw[Y:Y + W, X:X + W]
    c = up4(cell, tag); c = cv2.resize(c, (W, round(W * c.shape[0] / c.shape[1])), interpolation=cv2.INTER_AREA)
    if c.shape[0] < W: c = cv2.copyMakeBorder(c, 0, W - c.shape[0], 0, 0, cv2.BORDER_REPLICATE)
    c = c[:W]; m = np.full((W, W), 255, np.uint8); cv2.ellipse(m, (mouth[0] - X, mouth[1] - Y), (mouth[2] + 30, mouth[3] + 30), mouth[4], 0, 360, 0, -1)
    if eyes:
        for e in eyes: cv2.ellipse(m, (e[0] - X, e[1] - Y), (e[2] + 20, e[3] + 20), e[4], 0, 360, 0, -1)
    wmat = np.array([[1, 0, 0], [0, 1, 0]], np.float32); g0 = cv2.cvtColor(P, cv2.COLOR_BGR2GRAY).astype(np.float32); g1 = cv2.cvtColor(c, cv2.COLOR_BGR2GRAY).astype(np.float32)
    try: cv2.findTransformECC(g0, g1, wmat, cv2.MOTION_AFFINE, (cv2.TERM_CRITERIA_COUNT + cv2.TERM_CRITERIA_EPS, 200, 1e-6), m, 5)
    except cv2.error as e: print('ecc fail', tag)
    a = cv2.warpAffine(c, wmat, (W, W), flags=cv2.INTER_CUBIC | cv2.WARP_INVERSE_MAP, borderMode=cv2.BORDER_REPLICATE).astype(np.float32)
    k = np.zeros((W, W), np.float32)
    if eyes:
        for e in eyes: cv2.ellipse(k, (e[0] - X, e[1] - Y), (e[2], e[3]), e[4], 0, 360, 1, -1)
    else: cv2.ellipse(k, (mouth[0] - X, mouth[1] - Y), (mouth[2], mouth[3]), mouth[4], 0, 360, 1, -1)
    ring = (cv2.dilate(k, np.ones((25, 25), np.uint8)) - k) > 0; gain = (P.astype(np.float32)[ring].mean(0) + 1) / (a[ring].mean(0) + 1); a = np.clip(a * gain, 0, 255)
    k = cv2.GaussianBlur(k, (0, 0), 7)[..., None]
    fr = plate_raw.astype(np.float32).copy(); fr[Y:Y + W, X:X + W] = P * (1 - k) + a * k
    gr = np.clip(cgrade(fr)[Y:Y + W, X:X + W] + .5, 0, 255).astype(np.uint8)
    return np.dstack([gr, np.clip(k[..., 0] * 255, 0, 255).astype(np.uint8)]), (X, Y, W), float(np.abs(wmat - [[1, 0, 0], [0, 1, 0]]).max())
def raw(n_): return cv2.imread(os.path.join(n.UP, n_ + '-raw.png'))
def aligned(r): return cv2.warpAffine(r, np.float32([[1, 0, DX], [0, 1, DY]]), (r.shape[1], r.shape[0]), flags=cv2.INTER_CUBIC, borderMode=cv2.BORDER_REPLICATE)
def write(plate, states):
    D = os.path.join(n.PRJ, 'video-lip/mouths', plate); os.makedirs(D, exist_ok=True); base = cv2.imread(os.path.join(n.UP, plate + '.png')); strip = []
    for name, (rgba, box, err) in states.items():
        cv2.imwrite(os.path.join(D, name + '.png'), rgba); X, Y, W = box; p = base[Y:Y + W, X:X + W].astype(np.float32); a = rgba[..., 3:4] / 255.; strip.append(np.clip(p * (1 - a) + rgba[..., :3] * a, 0, 255).astype(np.uint8)); print(plate, name, 'affine err', round(err, 3))
    json.dump({'panel': plate + '.png', 'box': list(box), 'states': list(states)}, open(os.path.join(D, 'box.json'), 'w'), indent=1); cv2.imwrite(os.path.join(D, 'check.png'), np.hstack(strip))
M = (722, 1222, 140, 118, -12)
EYES = [(600, 1100, 95, 52, -8), (765, 1072, 82, 50, -6)]
if 'A' in sys.argv:
    C = cells('RA-sheet-A', 3, 2); r = aligned(cv2.imread(os.path.join(n.UP, 'N4-11-C-E-dry-raw.png')))
    A = (330, 590, 320); st = {}
    for nm, c in zip(('closed', 'press', 'aa', 'ee', 'tremble'), C[0] + C[1][:2]): st[nm] = do(r, 'N4-11-C-E', A, c, 'A-' + nm, M)
    st['blink'] = do(r, 'N4-11-C-E', A, C[1][2], 'A-blink', M, EYES); write('N4-11-C-E', st)
if 'BC' in sys.argv:
    C = cells('RBC-sheet', 4, 2); B = (350, 640, 280)
    rf = aligned(cv2.imread(os.path.join(n.UP, 'N4-11-C-F-raw.png'))); st = {}
    for nm, c in zip(('closed', 'aa', 'ee', 'ai'), C[0]): st[nm] = do(rf, 'N4-11-C-F', B, c, 'B-' + nm, M)
    write('N4-11-C-F', st)
    rg = aligned(cv2.imread(os.path.join(n.UP, 'N4-11-C-G-raw.png'))); st = {}
    for nm, c in zip(('closed', 'ee', 'ai', 'oo'), C[1]): st[nm] = do(rg, 'N4-11-C-G', B, c, 'C-' + nm, M)
    write('N4-11-C-G', st)
