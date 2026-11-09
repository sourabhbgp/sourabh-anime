"""T1 (2026-11-09): Scenes 1, 2, 4 after the taste review (review/taste-s1s2s4-old-J1.md). J2 and O2 untouched.
Edit list: build/s4redo/T1-EDL.md / T1-edl.json (J2 film times). Audio: audio-t1/T1-audio.wav (+ T1-timing.json).
Picture = cold open (2.5 s night press on the dead button and her face, 0.2 s black) + build/s1redo/T1-s12-video.mp4 (make_s1p_t1.py:
P7 with the plug insert) + Scene 4 here: make_s4old.py's shots, drawings and pose clock on the T1 clock v (the EDL cuts removed), every
camera re-keyed on v so no cut makes it jump, and the cry in the medium room (up4_t1.py: N4-PEAK-room, lamp-lit tears), push from face
about 35 % to about 50 % of the width.
Run: /Users/sourabh/Desktop/sourabh-anime/.venv-parler/bin/python build/s4redo/make_s4t1.py [--still n,...  (T1 film frames)]"""
import json, math, os, subprocess, sys
import numpy as np
from PIL import Image
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
_argv = sys.argv; sys.argv = [sys.argv[0]]
import make_s4old as M
sys.argv = _argv
E = M.E; P = M.P; FPS = 30; f = M.f
EDL = json.load(open(f'{HERE}/T1-edl.json'))
CUTS = [(c['j2'][0] - 42.1, c['j2'][1] - 42.1) for c in EDL['cuts'] if c['j2'][0] >= 42.1]     # Scene 4 cuts in u (J2 Scene 4 seconds)
CO, BLK = 2.5, 0.2; S12 = 42.1; S4_T1 = CO + BLK + S12                                         # T1 film = S4_T1 + v
def u_of(v):
    u = v
    for a, b in CUTS:
        if u >= a - 1e-9: u += b - a
    return u
def v_of(u):
    """u -> v; a u inside a cut lands on the cut"""
    s = 0.0
    for a, b in CUTS:
        if u >= b: s += b - a
        elif u > a: return a - s
    return u - s
def kv(keys): return [(v_of(k[0]), *k[1:]) for k in keys]
U = M.U

# ---------------------------------------------------------------- the T1 peak set (up4t1/)
UT1 = f'{HERE}/up4t1'; BT1 = json.load(open(f'{UT1}/boxes.json'))
_ps, _pp = M.plate_src, M.patch_src
M.plate_src = lambda p: (f'{UT1}/{p[3:]}.png', 6) if p.startswith('T1/') else _ps(p)
M.patch_src = lambda n, Uq: (f'{UT1}/{n[3:]}.png', BT1[n[3:]]) if n.startswith('T1/') else _pp(n, Uq)

# ---------------------------------------------------------------- Scene 4 shots on v
SH = []
def shot(v0, v1, fn, name):
    if v1 - v0 > 1e-6: SH.append((v0, v1, fn, name))
def scam(keys):                         # camera keys given in u, evaluated on v
    k = kv(keys); return lambda v: M.cam(k, v)
# pre-roll (K-05bF going to night and dark), cut a removes its dark tail and the S01 drift
shot(0.0, v_of(CUTS[0][0]), lambda v, u, te: M.f_pre(u, te), 'PRE')
A_END = v_of(3.0)
def s01(v, u, te):
    a, b = M.s01_cam(CUTS[0][1]), M.s01_cam(3.0); s = M.sstep((v - v_of(CUTS[0][1])) / (A_END - v_of(CUTS[0][1])))
    w = math.exp(math.log(a[2]) + (math.log(b[2]) - math.log(a[2])) * s); k = (a[2] - w) / (a[2] - b[2])
    x, y = a[0] + (b[0] - a[0]) * k, a[1] + (b[1] - a[1]) * k
    return M.render('W-wide', [], (x + w / 2, y + w * 8 / 9, w))
shot(v_of(CUTS[0][1]), A_END, s01, 'S01 (rises from black, closes on her)')
MEDC = [kv(seg) for seg in M.MED_CAM]; MEDX = [v_of(c) for c in M.MED_CUTS]
def med(v, u, te):
    i = sum(v >= c for c in MEDX); return M.render('M-medium', M.layers(M.MED_L, te), M.cam(MEDC[i], v))
shot(A_END, v_of(U(4.40)), med, 'MED')
g_cam = scam(M.push(U(5.68), U(7.40), 1.00, 1.06, (0.5, 0.52)))
shot(v_of(U(4.40)), v_of(U(7.40)), lambda v, u, te: M.render('I3b-glass', [], g_cam(v)), 'S03b glass (bowl cut)')
shot(v_of(U(7.40)), v_of(U(14.0)), med, 'MED')
SK0, SK1 = v_of(U(14.0)), v_of(U(16.8))
def socket(v, u, te):
    x, y, w = E.tilt(14.0 + (v - SK0) * (16.6 - 14.0) / (SK1 - SK0)); return M.render('I7-socket', [], (x + w / 2, y + w * 8 / 9, w))
shot(SK0, SK1, socket, 'S07 socket (1.5 s, tilt re-timed)')
shot(SK1, v_of(U(21.40)), med, 'MED')
f_cam = scam(M.push(U(21.40), U(23.20), 1.00, 1.03, (0.5, 0.45)))
def feet(v, u, te):
    a = M.render('I10-feet-a', [], f_cam(v)); w_ = E.ev_value([(M.FEET_B[0], M.FEET_B[1], 1), (M.FEET_B[2], M.FEET_B[3], 0)], te, first=0)
    return a if w_ <= 1e-4 else a * (1 - w_) + M.render('I10-feet-b', [], f_cam(v)) * w_
shot(v_of(U(21.40)), v_of(U(23.20)), feet, 'S10 feet')
c_cam = scam(M.S11_CAM)
shot(v_of(U(23.20)), v_of(27.1), lambda v, u, te: M.render('C-call-cord', M.layers(M.CALL_L, te), c_cam(v)), 'S11 call')
p_cam = scam(M.push(27.1, 28.8, 1.00, 1.05, (0.40, 0.50)))
shot(v_of(27.1), v_of(28.8), lambda v, u, te: M.render('I12-pick', M.layers(M.S12_L, te), p_cam(v)), 'S12 pick (still tail cut)')
l_cam = scam(M.S13_CAM)
shot(v_of(28.8), v_of(31.7), lambda v, u, te: M.render('S13a', M.layers(M.S13_L, te), l_cam(v)), 'S13 swallow')
# the cry: same events as O2 but on the room plate; the wet blink into the stopped face right after the take (cut e removed the old wait)
ev = M.ev
PK_EV = ([('T1/k-blink', ev((-1, 0, 1), (32.80, f(3), 0)))]
    + [('T1/k-' + n, ev((a, f(d), 1), (b, f(d), 0))) for n, a, b, d in (('blink-wet', 35.45, 35.60, 2), ('squeeze-wet', 36.58, 37.03, 3), ('blink-wet', 37.18, 37.31, 2))]
    + [('T1/k-blink-wet', ev((42.17, 0, 1), (42.315, 0, 0))), ('T1/cx-peak-stop', ev((42.315, 0, 1)))]
    + [(f'T1/k-tear{k + 1}', ev((32.85 + 1.10 * k / 8, f(4), 1))) for k in range(8)])                        # lit tears over everything
k_cam = scam([(31.7, 215, 400, 371), (47.08, 205, 395, 260)])                                                 # face 130 px: 35 % to 50 %
def peak(v, u, te):
    m = M.peak_mouth(u, te); L = ([('T1/k-' + m, 1.0)] if m else []) + M.layers(PK_EV, te)
    return M.render('T1/N4-PEAK-room', L, k_cam(v), scene=(468, 832))
shot(v_of(31.7), v_of(47.08), peak, 'S14 cry in the medium room')
e_cam = scam(M.push(47.08, 49.93, 1.00, 1.035, (0.25, 0.50)))
shot(v_of(47.08), 99, lambda v, u, te: M.render('W15-end', [], e_cam(v)), 'S15 end')
DIPS = [(0.333, v_of(CUTS[0][0]) - 0.333, 0, .93), (v_of(CUTS[0][1]), 0.30, .93, 0)] + [(v_of(t), d, a, b) for t, d, a, b in M.DIPS if t >= 2.5]

def frame_s4(v):
    u = u_of(v); te = M.te_of(u)
    for v0, v1, fn, nm in SH:
        if v0 - 1e-6 <= v < v1 - 1e-6: img = fn(v, u, te); break
    return img * (1 - E.dip_value(sorted(DIPS), v))
# ---------------------------------------------------------------- cold open: press 1 on the dead button (old MED frames), then her face; poses on te
CLICK = 0.80                                               # cold-open seconds of the click (T1-timing.json if it says otherwise)
CO_CAM = [(0.0, 390, 990, 760), (1.15, 386, 978, 740), (2.5, 262, 778, 480)]
def frame_co(c):
    if c >= CO: return np.zeros((1920, 1080, 3), np.float32)
    te = min(10.0 + (c - CLICK), 10.55)                    # 10.0 = the old click; after the release (10.40 to 10.50) the pose holds, the camera moves on to her face
    img = M.render('M-medium', M.layers(M.MED_L, te), M.cam(CO_CAM, c))
    return img * (1 - (1 - M.sstep(c / 0.3)) * .6)          # opens out of a little dark
def frame_t1(n):
    t = n / FPS
    if t < CO + BLK: return frame_co(t)
    return frame_s4(t - S4_T1)

def main():
    a = sys.argv
    if '--still' in a:
        os.makedirs(f'{HERE}/stills', exist_ok=True)
        for n in map(int, a[a.index('--still') + 1].split(',')):
            assert n < 81 or n >= 1344, 'Scenes 1+2 come from T1-s12-video.mp4'
            Image.fromarray(np.clip(frame_t1(n) + .5, 0, 255).astype(np.uint8)).save(f'{HERE}/stills/t1-{n:04d}.png')
        return
    wav = f'{P}/audio-t1/T1-audio.wav'
    import soundfile as sf
    NT = round(sf.info(wav).duration * FPS); N0 = round((CO + BLK) * FPS); N12 = round(S12 * FPS)
    enc = lambda out: subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', '1080x1920', '-r', str(FPS), '-i', '-',
                                        '-c:v', 'libx264', '-preset', 'medium', '-crf', '16', '-pix_fmt', 'yuv420p', out], stdin=subprocess.PIPE)
    co, s4 = f'{HERE}/T1-co-video.mp4', f'{HERE}/T1-s4-video.mp4'
    for out, rng in ((co, range(0, N0)), (s4, range(N0 + N12, NT))):
        ff = enc(out)
        for n in rng:
            ff.stdin.write(np.clip(frame_t1(n) + .5, 0, 255).astype(np.uint8).tobytes())
            if n % 150 == 0: print(n, flush=True)
        ff.stdin.close(); ff.wait()
    s12 = f'{P}/build/s1redo/T1-s12-video.mp4'; outp = f'{P}/render/s1s2s4-T1.mp4'
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', co, '-i', s12, '-i', s4, '-i', wav, '-filter_complex', '[0:v][1:v][2:v]concat=n=3:v=1:a=0[v]',
                    '-map', '[v]', '-map', '3:a', '-c:v', 'libx264', '-preset', 'medium', '-crf', '16', '-pix_fmt', 'yuv420p', '-c:a', 'aac', '-b:a', '256k',
                    '-movflags', '+faststart', outp], check=True)
    print(outp, NT, N0, N12, NT - N0 - N12)

if __name__ == '__main__':
    main()
