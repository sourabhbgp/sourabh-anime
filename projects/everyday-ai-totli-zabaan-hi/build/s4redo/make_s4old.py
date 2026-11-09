"""Old Scene 4 (film-FINAL3 45.67 to 93.33), polished: render/s4-old-polish-O2.mp4 and render/s1s2s4-old-J2.mp4 (2026-11-09; O1/J1 before the QA fixes).
Same shots, drawings, faces, order and holds as FINAL3 (e6port.py = make_hf_e6.py's Scene 4, every pose event in e6 time te).
Changed only: the time-pass opening (K-05bF day to night), the end face (no smile: a blink into the Codex 'stop' face), the new
peak take's mouths and the 1.1333 s hold (audio-s4-old/timing.json), cuts and dips instead of dissolves, eased in-bounds cameras
with the emotional faces at about 40 % of the frame width, Real-ESRGAN x2 plates for the tight crops (up4/), and Codex in-betweens
for the two presses, the fist, the pick and the hand leaving the lips (cx/, cx_patch.py).
Time: u = new Scene 4 seconds (film = 42.1 + u). Cameras and cuts run in u; poses run in te(u).
Prep (once, sandbox off): up4.py, then cx_prep.py + Codex jobs cx/jobs.json, then cx_patch.py.
Run: /Users/sourabh/Desktop/sourabh-anime/.venv-parler/bin/python build/s4redo/make_s4old.py [--frames a:b] [--still n,n,...]"""
import json, math, os, subprocess, sys
import numpy as np
from PIL import Image
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import e6port as E
P = E.PRJ; UP4 = f'{HERE}/up4'; FPS = 30; W, H = 1080, 1920
TIMING = json.load(open(f'{P}/audio-s4-old/timing.json'))
END = TIMING['scene4_end']['u']; NFR = math.ceil(END * FPS - 1e-6)
INS_U = TIMING['insertion']['u']; INS_L = TIMING['insertion']['length_s']
f = lambda n: n / FPS

# ---------------------------------------------------------------- time: u (new) -> te (e6 pose clock), from timing.json and edl.py's trims
U_S01 = 0.7333 + 0.8                     # S01 trim (e6 frames 24..39) lands here; unused (the opening replaces S01)
U_S11 = 0.7333 + 25.6333                 # S11 silence tail (e6 784..800, 0.5333 s) removed here
def te_of(u):
    if u < U_S01: return u - 0.7333
    if u < U_S11: return u - 0.2333
    if u < INS_U: return u + 0.3
    if u < INS_U + INS_L: return INS_U + 0.3             # the hold: poses stay, the camera keeps moving
    return u + 0.3 - INS_L
def u_of(te):
    """te -> u, before the hold (inserts, MED, S10 to S13)"""
    return te + 0.2333 if te < 26.1333 else te - 0.3

# ---------------------------------------------------------------- images
_A = {}
def arr(path, mode='RGB'):
    if path not in _A:
        if len(_A) > 24: _A.pop(next(iter(_A)))
        _A[path] = np.asarray(Image.open(path).convert(mode))
    return _A[path]
BOX4 = json.load(open(f'{UP4}/boxes.json'))
UPS = {'M-medium': 4, 'S13a': 4, 'N4-PEAK-dry': 6, 'K-05bF': 2, 'K-05bF-night': 2}      # plate px per scene px; others 2 (up-e1)
def plate_src(p):
    if p.endswith('@native'): return f'{P}/board/chatgpt/s2-polish/{p[:-7]}.png', 1
    if p in UPS: return f'{UP4}/{p}.png', UPS[p]
    return f'{E.UPE}/{p}.png', 2
def patch_src(n, U):
    if os.path.exists(f'{UP4}/{n}.png') and n in BOX4 and U in (4, 6) or n.startswith('cx-'): return f'{UP4}/{n}.png', BOX4[n]
    sp_u = 3 if n.startswith('k-') else 2; bx, by = E.BOXES[n]
    return f'{E.ST}/{n}.png', (int(round(bx * sp_u)), int(round(by * sp_u)))
def render(plate, layers, cam, scene=(941, 1672)):
    """plate + [(patch, opacity)] cropped at cam = (cx, cy, w) scene px, Lanczos to 1080 x 1920"""
    path, U = plate_src(plate); base = arr(path)
    cx, cy, w = cam; h = w * 16 / 9; x0, y0 = cx - w / 2, cy - h / 2
    assert x0 > -0.6 and y0 > -0.6 and x0 + w < scene[0] + 0.6 and y0 + h < scene[1] + 0.6, (plate, cam)
    X0, Y0 = max(int(math.floor(x0 * U)) - 2, 0), max(int(math.floor(y0 * U)) - 2, 0)
    X1, Y1 = min(int(math.ceil((x0 + w) * U)) + 2, base.shape[1]), min(int(math.ceil((y0 + h) * U)) + 2, base.shape[0])
    reg = base[Y0:Y1, X0:X1].astype(np.float32)
    for n, v in layers:
        if v <= 1e-4: continue
        pp, (bx, by) = patch_src(n, U); pa = arr(pp, 'RGBA'); ph, pw = pa.shape[:2]
        ax0, ay0, ax1, ay1 = max(bx, X0), max(by, Y0), min(bx + pw, X1), min(by + ph, Y1)
        if ax0 >= ax1 or ay0 >= ay1: continue
        sub = pa[ay0 - by:ay1 - by, ax0 - bx:ax1 - bx].astype(np.float32); al = sub[..., 3:] / 255 * v
        r = reg[ay0 - Y0:ay1 - Y0, ax0 - X0:ax1 - X0]; reg[ay0 - Y0:ay1 - Y0, ax0 - X0:ax1 - X0] = r * (1 - al) + sub[..., :3] * al
    im = Image.fromarray(np.clip(reg + .5, 0, 255).astype(np.uint8))
    box = (max(x0 * U - X0, 0), max(y0 * U - Y0, 0), min((x0 + w) * U - X0, im.width), min((y0 + h) * U - Y0, im.height))
    return np.asarray(im.resize((W, H), Image.LANCZOS, box=box), np.float32)

# ---------------------------------------------------------------- cameras: keys (u, cx, cy, w), eased per segment (smoothstep), zoom in log space
def sstep(x): x = min(max(x, 0), 1); return x * x * (3 - 2 * x)
def cam(keys, u):
    if u <= keys[0][0]: return keys[0][1:]
    for (t0, *a), (t1, *b) in zip(keys, keys[1:]):
        if u <= t1:
            s = sstep((u - t0) / (t1 - t0)); w = math.exp(math.log(a[2]) + (math.log(b[2]) - math.log(a[2])) * s)
            k = (a[2] - w) / (a[2] - b[2]) if abs(a[2] - b[2]) > 1e-6 else s       # centre follows the zoom (no drift at a held width)
            return (a[0] + (b[0] - a[0]) * k, a[1] + (b[1] - a[1]) * k, w)
    return keys[-1][1:]
def anc(z, ax, ay, Wsc=941, Hsc=1672):
    w = min(Wsc / z, Hsc * 9 / 16); return (ax * (Wsc - w) + w / 2, ay * (Hsc - w * 16 / 9) + w * 8 / 9, w)
def push(u0, u1, z0, z1, a, sc=(941, 1672)): return [(u0, *anc(z0, *a, *sc)), (u1, *anc(z1, *a, *sc))]
U = u_of
# MED: one plate; cuts at te 9.30 (head4 -> head5 under the cut) and 18.833 (turn89 starts); the moves to the face run under the inserts
MED_CAM = [  # (u, cx, cy, w)
    [(U(2.767), 470.25, 836.0, 940.5), (U(4.40), 455, 830, 860), (U(7.40), 255, 770, 460), (U(9.30), 254, 768, 440)],
    [(U(9.30), 390, 990, 760), (U(13.30), 382, 965, 705), (U(14.0), 380, 960, 690), (U(16.8), 255, 770, 460), (U(18.833), 254, 768, 440)],
    [(U(18.833), 330, 960, 620), (U(21.40), 320, 912, 520)]]
MED_CUTS = [U(9.30), U(18.833)]
def med_cam(u):
    i = sum(u >= c for c in MED_CUTS); return cam(MED_CAM[i], u)

# ---------------------------------------------------------------- layers per shot: (patch, opacity) at (te, u)
def ev(*e): return list(e)
def on_frames(name, a, b):                    # stepped on e6 frames [a, b]
    return (name, ev((f(a), 0, 1), (f(b + 1), 0, 0)))
def stepped(frames):
    o = []
    for i, (fr, p) in enumerate(frames):
        off = frames[i + 1][0] if i + 1 < len(frames) else None
        o.append((p, ev((f(fr), 0, 1), *([(f(off), 0, 0)] if off else []))))
    return o
MED_L = [('head4', ev((6.50, 0, 1), (f(279), 0, 0))), ('head5', ev((f(279), 0, 1), (f(341), 0, 0)))]      # head4 -> head5 on the camera cut, no crossfade
MED_L += stepped([(341 + 2 * k, f'turn56-{k + 1}') for k in range(7)] + [(355, 'head6'), (450, 'head8'), (565, 'turn89-1'), (567, 'turn89-2'), (569, 'turn89-3'), (571, 'turn89-4'), (573, 'turn89-5'), (575, 'head9')])
MED_L += [('cx-press5-mid', ev((f(295), 0, 1), (f(298), 0, 0), (f(312), 0, 1), (f(315), 0, 0))), on_frames('hand5', 298, 311),       # click 300, release 312
          ('cx-press6-mid', ev((f(364), 0, 1), (f(367), 0, 0), (f(392), 0, 1), (f(395), 0, 0))), on_frames('hand6', 367, 391),       # click 369, release 391.5
          on_frames('cx-fist-mid', 565, 568), ('fist', ev((f(569), 0, 1)))]
S13_L = [('s13b', ev((29.83, f(4), 1), (30.40, f(4), 0), (30.54, f(4), 1), (31.30, f(8), 0))), ('lips-full', ev((-1, 0, 1), (f(893), 0, 0))),
         on_frames('cx-lips-1', 893, 894), on_frames('cx-lips-2', 895, 896)]
S12_L = [('cx-pick-a2', ev((-1, 0, 1), (27.60, 0, 0)))]                 # the hand comes in (foley 27.60), then the pick
CALL_L = [(l['pt'], l['ev']) for l in E.flap(E.CALL_M, ('slight', 'open'), 696, 822, 'cm-')]
FEET_B = (E.f(652), E.f(2), 22.60, E.f(2))                            # I10-feet-b over feet-a: same composition, the foot moves (kept)
# the peak: old PEAK_M before the take (sobs); the take (v3-fix2 peak-slower, starts u 33.685) by its own frames k
PK_U0 = TIMING['events'][[e.get('what', '').endswith('cry 1') for e in TIMING['events']].index(True)]['u'] - 0.15
def span(*parts): return {k: st for a, b, st in parts for k in range(a, b + 1)}
TAKE_M = {**{f - 1019: s for f, s in E.PEAK_M.items() if 1019 <= f <= 1112},                        # the four cries: identical in the new take
          **span((116, 116, 'press'), (117, 119, 'half'), (133, 133, 'press'), (134, 135, 'half'), (150, 150, 'press'), (151, 154, 'half'),     # b.. b.. b..
                 (171, 171, 'press'), (172, 180, 'ee'), (181, 184, 'half'),                                                              # Be
                 (200, 200, 'press'), (201, 209, 'ee'), (210, 211, 'half'), (212, 239, 'ee'), (240, 242, 'half'),                        # the held cry
                 (261, 268, 'ta'), (269, 272, 'half'))}                                                                                   # ..ta
def peak_mouth(u, te):
    n = round(u * FPS); k = round(n - PK_U0 * FPS)
    if k >= 0: return TAKE_M.get(k)
    return E.PEAK_M.get(round(te * FPS))
PEAK_EV = ([(f'k-tear{k + 1}', ev((32.85 + 1.10 * k / 8, f(4), 1))) for k in range(8)] + [('k-blink', ev((-1, 0, 1), (32.80, f(3), 0)))]
    + [('k-' + n, ev((a, f(d), 1), (b, f(d), 0))) for n, a, b, d in (('blink-wet', 35.45, 35.60, 2), ('squeeze-wet', 36.58, 37.03, 3), ('blink-wet', 37.18, 37.31, 2), ('blink-wet', 42.60, 42.75, 2))]
    + [on_frames('k-blink-wet', 1323, 1326), ('cx-peak-stop', ev((f(1327), 0, 1)))])       # te 44.10: a blink, and she opens into the stopped face (was the smile)
def layers(lst, te):
    return [(n, E.ev_value(e, te)) for n, e in lst]

# ---------------------------------------------------------------- shots (u spans: cuts), each -> frame(u)
UI = INS_U + INS_L
SH = []
def shot(u0, u1, fn, name): SH.append((u0, u1, fn, name))
PRE = 0.7333                                                      # timing.json: the pre-roll, then the old S01 night wide to MED at u 3.0
def k_cam(u):
    """starts on P6's last frame (make_s1p: z 1.04, centre .45 .50, which clamps to x0 0), a slight push on: corners eased, nothing clamps"""
    s = sstep(u / PRE); w0, w1 = 941 / 1.04, 941 / 1.06
    w = math.exp(math.log(w0) + (math.log(w1) - math.log(w0)) * s)
    x0 = 0.0 + 4.0 * s; y0 = (.50 * 1672 - w0 * 8 / 9) + ((.49 * 1672 - w1 * 8 / 9) - (.50 * 1672 - w0 * 8 / 9)) * s
    return (x0 + w / 2, y0 + w * 8 / 9, w)
def f_pre(u, te):
    """Scene 2's last wide begins to go to night (same drawing, up to 35 %), then goes dark (DIPS) into the old S01"""
    c = k_cam(u); s = sstep(u / PRE)
    a = render('K-05bF@native', [], c) * (1 - s) + render('K-05bF', [], c) * s          # P6 is drawn from the native plate: hand over to x2 unseen
    n = .35 * sstep((u - 0.05) / (PRE - 0.05))
    return a * (1 - n) + render('K-05bF-night', [], c) * n
shot(0.0, PRE, f_pre, 'PRE K-05bF to night, to dark')
S01_RATE = 2.767 / (3.0 - PRE)                                    # FINAL3 cut 0.5 s of S01 (e6 24..39) with a jump; here one even 1.22x clock, no pop
def s01_te(u): return (u - PRE) * S01_RATE
S01_PUSH = (1.2, 3.0)                                             # O2 (QA 2): the close on her runs u 1.2 to 3.0 (film 43.3 to 45.1), was about 0.9 s
def s01_cam(u):
    if u < S01_PUSH[0]: return E.wide_in((u - PRE) / (S01_PUSH[0] - PRE) * 1.30)       # the old slow drift of the wide (1.00 to 1.02)
    a, b = E.wide_in(1.30), E.wide_in(2.767); x = min(max((u - S01_PUSH[0]) / (S01_PUSH[1] - S01_PUSH[0]), 0), 1)
    s = x * x * x * (x * (6 * x - 15) + 10); w = math.exp(math.log(a[2]) + (math.log(b[2]) - math.log(a[2])) * s); k = (a[2] - w) / (a[2] - b[2])
    return (a[0] + (b[0] - a[0]) * k, a[1] + (b[1] - a[1]) * k, w)
def f_s01(u, te):
    x, y, w = s01_cam(u); return render('W-wide', [], (x + w / 2, y + w * 8 / 9, w))
shot(PRE, 3.0, f_s01, 'S01 night wide (old), closes on her to MED')
def f_med(u, te): return render('M-medium', layers(MED_L, te), med_cam(u))
def f_ins(plate, keys, extra=None):
    def g(u, te): return render(plate, (extra(te) if extra else []), cam(keys, u))
    return g
shot(3.0, U(4.40), f_med, 'MED')
# O2 (QA 1): the 14 frame MED glimpse between bowl and glass is gone (three cuts in 1.5 s and a fast push read as a jolt): bowl to glass direct at te 5.68
shot(U(4.40), U(5.68), f_ins('I3a-bowl', push(U(4.40), U(5.68), 1.02, 1.07, (0.47, 0.58))), 'S03a bowl')
shot(U(5.68), U(7.40), f_ins('I3b-glass', push(U(5.68), U(7.40), 1.00, 1.06, (0.5, 0.52))), 'S03b glass')
shot(U(7.40), U(14.00), f_med, 'MED')
def tilt_cam(u):
    x, y, w = E.tilt(u - 0.2333); return (x + w / 2, y + w * 8 / 9, w)
shot(U(14.00), U(16.80), lambda u, te: render('I7-socket', [], tilt_cam(u)), 'S07 socket')
shot(U(16.80), U(21.40), f_med, 'MED')
def feet(u, te):
    a = render('I10-feet-a', [], cam(push(U(21.40), U(23.20), 1.00, 1.03, (0.5, 0.45)), u))
    v = E.ev_value([(FEET_B[0], FEET_B[1], 1), (FEET_B[2], FEET_B[3], 0)], te, first=0)
    if v <= 1e-4: return a
    return a * (1 - v) + render('I10-feet-b', [], cam(push(U(21.40), U(23.20), 1.00, 1.03, (0.5, 0.45)), u)) * v
shot(U(21.40), U(23.20), feet, 'S10 feet')
S11_CAM = [(U(23.20), 400, 131 + 711, 800), (27.1, 382.5, 184 + 644.5, 725)]
shot(U(23.20), 27.1, lambda u, te: render('C-call-cord', layers(CALL_L, te), cam(S11_CAM, u)), 'S11 call')
shot(27.1, 28.8, lambda u, te: render('I12-pick', layers(S12_L, te), cam(push(27.1, 28.8, 1.00, 1.05, (0.40, 0.50)), u)), 'S12 pick')
S13_CAM = [(28.8, 310, 950, 620), (31.6, 265, 800, 470)]
shot(28.8, 31.7, lambda u, te: render('S13a', layers(S13_L, te), cam(S13_CAM, u)), 'S13 swallow')
PK_CAM = [(31.7, 215, 400, 360), (47.08, 205, 395, 320)]          # O2 (QA 5): opens at face about 36 %, not 30 %
def f_peak(u, te):
    m = peak_mouth(u, te); L = ([('k-' + m, 1.0)] if m else []) + layers(PEAK_EV, te)
    return render('N4-PEAK-dry', L, cam(PK_CAM, u), scene=(468, 832))
shot(31.7, 47.08, f_peak, 'S14 peak')
shot(47.08, END + 1, lambda u, te: render('W15-end', [], cam(push(47.08, 49.93, 1.00, 1.035, (0.25, 0.50)), u)), 'S15 end')
# dips on black (u, seconds, from, to), sine in-out: never two pictures at once
DIPS = [(0.333, 0.40, 0, .95), (PRE, 1.0 / S01_RATE, .95, 0),   # dark into S01, which rises as in FINAL3 (0.95 to 0 over its first te second)
        (2.833, 0.167, 0, .75), (3.0, 0.2, .75, 0), (31.5, 0.2, 0, .9), (31.7, 0.2, .9, 0), (46.53, 0.55, 0, .88), (47.08, 0.45, .88, 0), (48.65 + 0.8334, 0.45, 0, 1)]                 # into Scene 5, as FINAL3 (te 48.65)

def frame(n):
    u = n / FPS; te = te_of(u)
    for u0, u1, fn, nm in SH:
        if u0 - 1e-6 <= u < u1 - 1e-6: img = fn(u, te); break
    d = E.dip_value(sorted(DIPS), u)
    return img * (1 - d)

def main():
    a = sys.argv
    if '--still' in a:
        for n in map(int, a[a.index('--still') + 1].split(',')):
            Image.fromarray(np.clip(frame(n) + .5, 0, 255).astype(np.uint8)).save(f'{HERE}/stills/{n:04d}.png')
        return
    r0, r1 = (map(int, a[a.index('--frames') + 1].split(':')) if '--frames' in a else (0, NFR))
    out = f'{P}/render/s4-old-polish-O2.mp4'; vid = f'{HERE}/O2-video.mp4'
    ff = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-',
                           '-c:v', 'libx264', '-preset', 'medium', '-crf', '16', '-pix_fmt', 'yuv420p', vid], stdin=subprocess.PIPE)
    for n in range(r0, r1):
        ff.stdin.write(np.clip(frame(n) + .5, 0, 255).astype(np.uint8).tobytes())
        if n % 150 == 0: print(n, flush=True)
    ff.stdin.close(); ff.wait()
    if '--frames' in a: return
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', vid, '-i', f'{P}/audio-s4-old/scene4-mix.wav', '-map', '0:v', '-map', '1:a', '-c:v', 'copy', '-c:a', 'aac', '-b:a', '256k',
                    '-movflags', '+faststart', out], check=True)
    j = f'{P}/render/s1s2s4-old-J2.mp4'
    import time
    for _ in range(240):                                           # Scenes 1+2 P7 may still be rendering: wait up to 20 min for a complete file
        q = f'{P}/render/s1s2-polish-P7.mp4'
        if os.path.exists(q) and subprocess.run(['ffprobe', '-v', 'error', q], capture_output=True).returncode == 0: break
        time.sleep(5)
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', f'{P}/render/s1s2-polish-P7.mp4', '-i', vid, '-i', f'{P}/audio-s4-old/joined-S1S2S4.wav',
                    '-filter_complex', '[0:v][1:v]concat=n=2:v=1:a=0[v]', '-map', '[v]', '-map', '2:a', '-c:v', 'libx264', '-preset', 'medium', '-crf', '16', '-pix_fmt', 'yuv420p',
                    '-c:a', 'aac', '-b:a', '256k', '-movflags', '+faststart', j], check=True)
    print(out, j, NFR)

if __name__ == '__main__':
    os.makedirs(f'{HERE}/stills', exist_ok=True); main()
