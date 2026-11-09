"""Reel eight hook: opening camera move S1-01 to S1-03 (frames 0..119, 0.0 to 4.0 s).

Run with lab/draw-test/.venv/bin/python (cv2, numpy, PIL). No video models, no shake.
Notes and the decisions behind the numbers: DIVE-NOTES.md (same folder).

S1-01 (f 0..44)  A1-hd in 3 layers (far sky, mid, near house) pushing in, log-scale rates 0.3 / 0.6 / 1.0.
S1-02 (f 45..83) A2-hd facade; match-dissolve A1 -> A2 (f 45..53) aligned on the window frame; A2's own drawn
                 room -> the warm empty-window glass (f 56..64); the room S1-03a-hd behind the glass, revealed as
                 the glass clears and its blur sharpens (f 66..81); the facade flies past (gone by f 84).
S1-03 (f 84..119) the room plate S1-03a, camera decelerating to a stop at f 119 (ease-out).
One dolly drives both depths (facade plane and the room behind it): facade scale = s_f0/(1-d), room scale =
K/(Zr-d), d(t) a C1 Hermite curve with d'(119) = 0.
"""
import json, os, subprocess, sys
import numpy as np, cv2

HERE = os.path.dirname(os.path.abspath(__file__))
HT = os.path.dirname(HERE)
ART = os.path.join(HT, 'art/final')
OUT = os.path.join(HT, 'render')
FR = os.path.join(HERE, 'dive-frames')
W, H, FPS, N = 1080, 1920, 30, 120
C = np.array([W / 2, H / 2])


def load(n):
    return cv2.imread(os.path.join(ART, n)).astype(np.float32) / 255.0


A1 = load('A1-hd.png'); A2 = load('A2-hd.png'); A2E = load('A2-empty-window-hd.png'); RM = load('S1-03a-hd.png')
SH, SW = A1.shape[:2]                       # 2160 x 1440 for every source
S0 = H / SH                                  # 0.8889: full-height 9:16 crop of a source

# ---------------------------------------------------------------- masks (hd source coords)
def feather(m, sig):
    return cv2.GaussianBlur(m.astype(np.float32), (0, 0), sig)

# near: our house, roof tank and heater, palm, compound, and everything in front (below y 1520)
NEAR_POLY = np.array([(80, 1520), (80, 1000), (95, 880), (110, 760), (170, 690), (240, 640), (320, 575),
                      (378, 555), (380, 492), (395, 372), (565, 365), (588, 466), (616, 420), (818, 420),
                      (824, 484), (972, 484), (1052, 592), (1072, 750), (1074, 1092), (1150, 1100),
                      (1242, 1170), (1256, 1290), (1256, 1520), (1440, 1520), (1440, 2160), (0, 2160), (0, 1520)],
                     np.int32)
near_m = np.zeros((SH, SW), np.uint8); cv2.fillPoly(near_m, [NEAR_POLY], 1)
NEAR_A = feather(near_m, 4)

# far: sky and the distant skyline at the top; mid = everything else
hsv_top = A1[:400]
b, g, r = hsv_top[..., 0], hsv_top[..., 1], hsv_top[..., 2]
sky = ((b > g + 0.04) & ((b + g + r) / 3 > 0.40)).astype(np.uint8)
# keep only sky connected to the top edge
nlab, lab = cv2.connectedComponents(sky)
keep = set(np.unique(lab[0])) - {0}
sky = np.isin(lab, list(keep)).astype(np.uint8)
sky = cv2.morphologyEx(sky, cv2.MORPH_OPEN, np.ones((3, 3), np.uint8))
# fill enclosed non-sky islands (lit windows in distant buildings) so they ride with the far layer
nlab2, lab2 = cv2.connectedComponents((1 - sky).astype(np.uint8))
touch_bottom = set(np.unique(lab2[-1])) - {0}
sky = np.where(np.isin(lab2, list(touch_bottom)), 0, 1).astype(np.uint8)
sky_full = np.zeros((SH, SW), np.uint8); sky_full[:400] = sky
MID_A = 1.0 - feather(sky_full, 2)

# A2 window hole: the glass opening (inside the frame bars, under the transom), minus rail bars and palm leaves
hole = np.zeros((SH, SW), np.uint8); hole[809:1447, 273:1252] = 1
e8 = (A2E * 255).astype(np.uint8)
dark = e8.max(2) < 75
eb, eg, er = [A2E[..., i] for i in range(3)]
palm = (eg > 0.85 * er) & (eg > eb + 0.08)
solid = (dark | palm).astype(np.uint8)
solid = cv2.morphologyEx(solid, cv2.MORPH_CLOSE, np.ones((3, 3), np.uint8))
solid = cv2.dilate(solid, np.ones((3, 3), np.uint8))
hole = hole & (1 - solid)
hole = cv2.morphologyEx(hole, cv2.MORPH_OPEN, np.ones((3, 3), np.uint8))
HOLE_A = feather(hole, 1.2)

# ---------------------------------------------------------------- camera curves
# window match A1 -> A2 (outer window frame: A1 x 537..962, top 830; A2 x 251..1272, top 695)
KM = (1272 - 251) / (962 - 537)                      # 2.402
def m_a1_to_a2(p):
    return np.array([251 + KM * (p[0] - 537), 695 + KM * (p[1] - 830)])
PF = np.array([720.0, 1085.0])                       # dolly axis on the facade (window, near its centre)
SF0 = 0.90                                           # A2 scale at the hand-off (covers the frame: y 18..2152)
PA45 = np.array([537 + (PF[0] - 251) / KM, 830 + (PF[1] - 695) / KM])   # same axis point in A1
PA0 = np.array([SW / 2, SH / 2])
L45 = np.log(KM * SF0 / S0)                          # 0.889: A1 push in log scale over S1-01
V1 = 0.031                                           # log rate at the hand-off (per frame)
V0 = 2 * L45 / 45 - V1                               # 0.0085: already moving on frame 0, ease-in
T0, T1 = 45, 119
D_END = 1.0
PR = np.array([SW / 2, SH / 2])                      # room point on the axis (centre of S1-03a)
S_END = 0.96                                         # room scale at the stop (native 9:16 crop is 0.889)

def L_s101(t):
    return V0 * t + (V1 - V0) * t * t / (2 * 45)

def dolly(t):
    """camera travel d (facade at distance 1) and its derivative per frame, for t >= 45"""
    T = T1 - T0; u = min(max((t - T0) / T, 0), 1); m = V1 * T
    d = D_END * (3 * u * u - 2 * u ** 3) + m * (u - 2 * u * u + u ** 3)
    dd = (D_END * (6 * u - 6 * u * u) + m * (1 - 4 * u + 3 * u * u)) / T
    return d, dd

def s_facade(t):
    d, _ = dolly(t)
    return SF0 / max(1 - d, 1e-6)

# timeline (frames)
DIS0, DIS1 = 45, 52          # A1 -> A2 match dissolve, 7 steps of 0.143
AMB0, AMB1 = 56, 65          # A2 drawn room -> empty warm glass, 9 steps
GL0, GL1 = 66, 81            # glass clears over the room, 15 steps of 0.067
BL0, BL1 = 64, 84            # room blur sigma 7 -> 0 (output px)

def ramp(t, a, b):
    return float(np.clip((t - a) / (b - a), 0, 1))

def smooth(x):
    return x * x * (3 - 2 * x)

# room depth: smallest Zr whose room covers the visible hole on every frame where the room is drawn
def hole_extent_screen(t):
    s = s_facade(t)
    return dict(l=(PF[0] - 273) * s, r=(1252 - PF[0]) * s, u=(PF[1] - 809) * s, dn=(1447 - PF[1]) * s)

def room_scale(t, Zr):
    d, _ = dolly(t)
    return S_END * (Zr - D_END) / (Zr - d)

def room_covers(t, Zr, margin=6):
    s = room_scale(t, Zr); e = hole_extent_screen(t)
    need_l = min(W / 2, e['l']) + margin; need_r = min(W / 2, e['r']) + margin
    need_u = min(H / 2, e['u']) + margin; need_d = min(H / 2, e['dn']) + margin
    return (s * PR[0] >= need_l and s * (SW - PR[0]) >= need_r and s * PR[1] >= need_u
            and s * (SH - PR[1]) >= need_d)

ZR = None
for z in np.arange(1.2, 40, 0.01):
    if all(room_covers(t, z) for t in range(BL0, N)):
        ZR = float(z); break
assert ZR is not None
K_ROOM = S_END * (ZR - D_END)

def camera(t):
    """per-frame transforms: dict of layer -> (scale, look-at point in source coords)"""
    cam = {}
    if t <= 45:
        L = L_s101(t)
        u = t / 45; h = 2 * u - u * u
        pa = PA0 + (PA45 - PA0) * h
    else:
        L = np.log(KM * s_facade(t) / S0)
        pa = PA45
    for name, k in (('far', 0.3), ('mid', 0.6), ('near', 1.0)):
        cam[name] = (S0 * np.exp(k * L), PA0 + k * (pa - PA0))
    if t >= 45:
        cam['facade'] = (s_facade(t), PF)
        cam['room'] = (room_scale(t, ZR), PR)
    return cam

# ---------------------------------------------------------------- render
def warp(img, s, p, flags=cv2.INTER_CUBIC):
    M = np.array([[s, 0, C[0] - s * p[0]], [0, s, C[1] - s * p[1]]], np.float32)
    return cv2.warpAffine(img, M, (W, H), flags=flags, borderMode=cv2.BORDER_CONSTANT, borderValue=0)

ONES = np.ones((SH, SW), np.float32)

def layer(img, alpha, s, p):
    """premultiplied warp: returns colour (premultiplied) and alpha"""
    a = alpha if alpha is not None else ONES
    pm = img * a[..., None]
    if s > 1.6:   # upscaling: linear avoids cubic ringing on hard cel lines
        fl = cv2.INTER_LINEAR
    else:
        fl = cv2.INTER_AREA if s < 1 else cv2.INTER_CUBIC
    if s < 1:   # downscale: pre-blur lightly so INTER_LINEAR does not alias, then warp
        fl = cv2.INTER_LINEAR
        pm = cv2.GaussianBlur(pm, (0, 0), 0.35 / s)
        a = cv2.GaussianBlur(a, (0, 0), 0.35 / s)
    return np.clip(warp(pm, s, p, fl), 0, None), np.clip(warp(a, s, p, fl), 0, 1)

def over(dst_c, dst_a, src_c, src_a):
    return src_c + dst_c * (1 - src_a[..., None]), src_a + dst_a * (1 - src_a)

def render(t):
    cam = camera(t)
    col = np.zeros((H, W, 3), np.float32); al = np.zeros((H, W), np.float32)
    info = {}
    w_a1 = 1.0 - ramp(t, DIS0, DIS1) if t >= DIS0 else 1.0
    # --- S1-02 world (facade + room) under the A1 dissolve
    if t >= 45:
        g = 1.0 - ramp(t, GL0, GL1)                  # glass opacity over the room
        a2e = ramp(t, AMB0, AMB1)                    # A2 drawn room -> empty warm glass
        sf, pf = cam['facade']
        facade_vis = True
        if g < 1.0:
            sr, pr = cam['room']
            rc, ra = layer(RM, None, sr, pr)
            sig = 7.0 * (1 - smooth(ramp(t, BL0, BL1)))
            if sig > 0.05:
                rc = cv2.GaussianBlur(rc, (0, 0), sig); ra = cv2.GaussianBlur(ra, (0, 0), sig)
            col, al = rc, ra
            info['room_scale'] = sr; info['room_blur'] = sig
        # facade plane in ONE layer: wall, frame, rail, palm and the glass in the hole (A2 drawn interior or the
        # empty warm glass); the glass part has opacity g, so the room shows through as the glass clears
        glass_img = A2 * (1 - a2e) + A2E * a2e
        fc, fa = (None, np.zeros(1)) if dolly(t)[0] > 0.86 else layer(glass_img, 1.0 - HOLE_A * (1 - g), sf, pf)
        if fa.max() < 1e-4:
            facade_vis = False
        else:
            col, al = over(col, al, fc, fa)
        info.update(facade_scale=sf, glass=g, a2_to_empty=a2e, facade_visible=facade_vis)
    # --- S1-01 world (A1 layers)
    if w_a1 > 0:
        c1 = np.zeros((H, W, 3), np.float32); a1 = np.zeros((H, W), np.float32)
        for name, alpha in (('far', None), ('mid', MID_A), ('near', NEAR_A)):
            s, p = cam[name]
            lc, la = layer(A1, alpha, s, p)
            c1, a1 = over(c1, a1, lc, la)
            info[name + '_scale'] = s
        col, al = over(col, al, c1 * w_a1, a1 * w_a1)
        info['a1_weight'] = w_a1
    gaps = int((al < 0.995).sum())
    info['gap_px'] = gaps
    mag = np.array([1.0, 0.0, 1.0], np.float32)       # BGR magenta shows any gap
    out = col + mag * (1 - al[..., None])
    return np.clip(out * 255 + 0.5, 0, 255).astype(np.uint8), info

def main():
    os.makedirs(FR, exist_ok=True); os.makedirs(OUT, exist_ok=True)
    only = [int(x) for x in sys.argv[1:]] if len(sys.argv) > 1 else range(N)
    log = []
    for t in only:
        img, info = render(t)
        cv2.imwrite(os.path.join(FR, f'f{t:03d}.png'), img)
        info['frame'] = t
        log.append({k: (round(float(v), 5) if isinstance(v, (float, np.floating)) else v) for k, v in info.items()})
        print(t, 'gap', info['gap_px'], flush=True)
    curves = []
    for t in range(N):
        cam = camera(t); row = {'t': t}
        for k, (s, p) in cam.items():
            row[k + '_s'] = float(s); row[k + '_px'] = float(p[0]); row[k + '_py'] = float(p[1])
        d, dd = dolly(t) if t >= 45 else (0.0, 0.0)
        row['d'] = float(d); row['dd'] = float(dd)
        curves.append(row)
    meta = dict(ZR=ZR, K_ROOM=K_ROOM, S_END=S_END, V0=V0, V1=V1, L45=float(L45), KM=KM, SF0=SF0,
                PF=PF.tolist(), PA45=PA45.tolist(), PR=PR.tolist())
    json.dump(dict(meta=meta, curves=curves, frames=log), open(os.path.join(HERE, 'dive-curves.json'), 'w'), indent=1)
    print(json.dumps(meta))
    if len(only) == N:
        bad = [f['frame'] for f in log if f['gap_px'] > 0]
        print('frames with gaps:', bad)
        mp4 = os.path.join(OUT, 'dive-v1.mp4')
        wav = os.path.join(OUT, 'hook-audio-v3.wav')
        subprocess.run(['ffmpeg', '-y', '-v', 'error', '-framerate', str(FPS), '-i', os.path.join(FR, 'f%03d.png'),
                        '-i', wav, '-t', '4.0', '-map', '0:v', '-map', '1:a', '-c:v', 'libx264', '-crf', '14',
                        '-preset', 'slow', '-pix_fmt', 'yuv420p', '-c:a', 'aac', '-b:a', '256k', '-ar', '48000',
                        '-movflags', '+faststart', mp4], check=True)
        make_strip(range(0, N, 6), os.path.join(OUT, 'dive-v1-strip.png'))
        make_strip(range(40, 58), os.path.join(HERE, 'dive-v1-strip-handoff.png'))
        make_strip(range(60, 96, 2), os.path.join(HERE, 'dive-v1-strip-glass.png'))
        print('wrote', mp4)

def make_strip(frames, path, tw=216, cols=10):
    frames = list(frames); th = int(tw * H / W); rows = (len(frames) + cols - 1) // cols
    sheet = np.full((rows * (th + 22), cols * tw, 3), 30, np.uint8)
    for i, t in enumerate(frames):
        im = cv2.imread(os.path.join(FR, f'f{t:03d}.png'))
        im = cv2.resize(im, (tw, th), interpolation=cv2.INTER_AREA)
        y = (i // cols) * (th + 22); x = (i % cols) * tw
        sheet[y + 22:y + 22 + th, x:x + tw] = im
        cv2.putText(sheet, f'{t} ({t / FPS:.2f}s)', (x + 4, y + 16), cv2.FONT_HERSHEY_SIMPLEX, 0.45, (255, 255, 255), 1)
    cv2.imwrite(path, sheet)

if __name__ == '__main__':
    main()
