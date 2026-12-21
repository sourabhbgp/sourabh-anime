"""Scene 3 round 3: 426 frames, 1080x1920, 30 fps, silent. = round 2 (../../s3r2/work/build.py) with "Papa... agar entrance mein fail ho gaya toh?"; everything from the end of the question on is D = 18 frames later. Sound sound/s3-r3/, cues-s3-r3.json. Run from the reel folder:
  build.py frames CACHE a b [scale]   scene frames a..b-1 to CACHE/%04d.png (skips frames already there; run parts side by side)
  build.py encode CACHE OUT a b       encodes a..b-1 (refuses to overwrite)
Every frame = one approved still (2x), or a state made from its approved layers (../../s3r1/work/prep.py, comp.py, rise.py, s33.py), under one slow camera push."""
import os, sys, subprocess, importlib.util
import numpy as np, cv2
cv2.setNumThreads(2); sys.dont_write_bytecode = True
F = 'board/frames/S3-'; W = 'video/s3r1/work/src2x/'; W2 = 'video/s3r2/work/src2x/'; D = 18; N = 408 + D; C2, C3 = 125, 330 + D; DIN = 12
SHAWL = [(243, W2 + 'shawl-a.png'), (246, W2 + 'rise-1.png'), (248, W2 + 'rise-2.png'), (250, W2 + 'rise-3.png')]; LEAN = [(282, W2 + 'bend-0.png'), (284, W2 + 'lean-q.png'), (286, W2 + 'lean-a.png')]
_c = {}
def S(p):
    if p not in _c:
        if len(_c) > 6: _c.pop(next(iter(_c)))
        im = cv2.imread(p); assert im is not None, p; _c[p] = im
    return _c[p]
def pick(T, f): return [t for t in T if t[0] <= f][-1][1]
def sm(x): x = min(max(x, 0.), 1.); return x * x * (3 - 2 * x)
def shoot(im, s, cx, cy):       # window = plate / s, (cx, cy) = the point of the plate that never moves on screen
    H, Wd = im.shape[:2]; w = Wd / s; h = w * 16 / 9; k = 2160 / w; x0, y0 = cx * (Wd - w), cy * (H - h)
    big = cv2.warpAffine(im, np.float32([[k, 0, -x0 * k], [0, k, -y0 * k]]), (2160, 3840), flags=cv2.INTER_CUBIC, borderMode=cv2.BORDER_REPLICATE)
    return np.clip(cv2.resize(big, (1080, 1920), interpolation=cv2.INTER_AREA).astype(np.float32), 0, 255)

# ---------- S3-1, his own eyes on the desk; Papa comes only in the sound
T1 = [(0, F + '1a.png')] + [(f, f'{W}1-f{f:03d}.png') for f in range(14, 26, 2)] + [(26, F + '1c.png')] + [(f, f'{W}1-f{f:03d}.png') for f in (51, 52, 53, 54, 55)] + [(56, F + '1d.png')] \
   + [(f, f'{W}1-f{f:03d}.png') for f in range(57, 69)] + [(60, F + '1e.png'), (63, F + '1f.png'), (66, F + '1g.png'), (69, F + '1h.png')]
T1.sort(key=lambda t: t[0])     # stable: at 60, 63, 66 the approved still wins
def shot_1(f): return shoot(S(pick(T1, f)), 1 + .015 * f / 30, .28, .41)

# ---------- S3-2, tight, from above: his face already up, Papa already bent to the shawl
j, aa, oo, sl = '2j', '2k', '2l', '2m'; p, q, r, s = '2p', '2q', '2r', '2s'; v, w, x = '2v', '2w', '2x'
ASK = [(C2, j), (130, aa), (134, j), (136, aa), (144, sl), (148, j),                                          # Pa-pa...
       (158, W + '2-bend-blink.png'), (161, j),
       (168, aa), (172, sl), (174, aa), (178, sl), (182, j),                                                 # agar
       (188, sl), (189, aa), (191, sl), (196, aa), (199, sl), (202, j), (204, aa), (206, sl),                # en-t-ran-ce mein
       (207, j), (214, aa), (217, sl), (219, oo), (224, sl), (226, aa), (230, sl), (233, oo), (237, sl)]     # f-ail ho ga-ya toh?  (f = lips shut)
AFTER = [(221, j),                                                                                           # frames of round 2: his raised face holds
      (227, '2n'),                                                                                          # only a smile
      (234, W2 + 'lift-talk-lo.png'), (237, W2 + 'lift-smile-lo.png'), (239, W2 + 'lift-talk-lo.png')] + SHAWL + [(252, p), (256, r), (261, W + '2-shawl-talk-blink.png'), (264, s), (266, p), (270, s), (272, q), (275, p), (278, s), (280, p)] \
   + LEAN + [(288, '2t'), (291, '2u'), (295, v),                                                            # the book; his eyes are down 288 to 294 only
      (298, x), (304, v), (310, w), (316, x), (321, v), (323, w), (328, v)]                                 # Tum kar loge
T2 = ASK + [(t + D, n) for t, n in AFTER]
LIPS = 316 + D                       # his lips part to go on (S3-2y); only that small box, Papa keeps talking
def shot_2(f):
    n = pick(T2, f); im = S(n if '/' in n else F + n + '.png')
    if f >= LIPS: im = im.copy(); im[1530:1576, 1144:1227] = S(F + '2y.png')[1530:1576, 1144:1227]
    return shoot(im, 1 + .06 * (f - C2) / (C3 - 1 - C2), .50, .52)

# ---------- S3-3, from the door side (desk edge cleaned, one slow blink: s33.py)
T3 = [(330, '3a'), (342, '3b'), (361, '3b-half'), (363, '3b-shut'), (367, '3b-half'), (370, '3b'), (378, '3c'), (384, '3d')]; T3 = [(t + D, n) for t, n in T3]
def shot_3(f): return shoot(S(W2 + pick(T3, f) + '.png'), 1 + .04 * (f - C3) / (N - 1 - C3), .52, .36)

_p = None
def scene2(f):                   # scene 2's last shot runs on under the dissolve (its own code and still)
    global _p
    if _p is None: sp = importlib.util.spec_from_file_location('b2', 'video/s2r3d/work/build.py'); _p = importlib.util.module_from_spec(sp); sp.loader.exec_module(_p)
    return _p.shot_P(572 + f)
def frame(f):
    o = shot_1(f) if f < C2 else shot_2(f) if f < C3 else shot_3(f)
    if f < DIN: m = sm((f + 1) / (DIN + 1)); o = scene2(f) * (1 - m) + o * m
    return np.clip(o, 0, 255).round().astype(np.uint8)

if __name__ == '__main__':
    mode, C = sys.argv[1:3]
    if mode == 'frames':
        os.makedirs(C, exist_ok=True); k = float(sys.argv[5]) if len(sys.argv) > 5 else 1
        for f in range(int(sys.argv[3]), int(sys.argv[4])):
            if os.path.exists(f'{C}/{f:04d}.png'): continue
            im = frame(f); im = im if k == 1 else cv2.resize(im, None, fx=k, fy=k, interpolation=cv2.INTER_AREA)
            cv2.imwrite(f'{C}/t{f:04d}.png', im, [cv2.IMWRITE_PNG_COMPRESSION, 1]); os.replace(f'{C}/t{f:04d}.png', f'{C}/{f:04d}.png')
    else:
        out, a, b = sys.argv[3], int(sys.argv[4]), int(sys.argv[5]); assert not os.path.exists(out), 'never overwrite: ' + out
        FL = 'flags=lanczos+accurate_rnd+full_chroma_int+full_chroma_inp'
        subprocess.run(['ffmpeg', '-v', 'error', '-framerate', '30', '-start_number', str(a), '-i', f'{C}/%04d.png', '-frames:v', str(b - a), '-vf', f'scale=out_color_matrix=bt709:in_range=pc:out_range=tv:{FL}',
            '-c:v', 'libx264', '-preset', 'slow', '-crf', '14', '-threads', '3', '-pix_fmt', 'yuv420p', '-colorspace', 'bt709', '-color_primaries', 'bt709', '-color_trc', 'bt709', out], check=True)
