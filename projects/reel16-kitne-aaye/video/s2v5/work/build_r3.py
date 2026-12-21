"""ROUND 3 (FIXES-S2V5-V3, builder). Round 2 with: A2 37.40 to 39.07 back to r1 (S2-E2-thumb-r1 and S2-E2-blink-r1 as
drawn, registered with the evening thumb through the melt; the size step at 37.40 is accepted), A3 H-down3 back to r1's
still (rug over the wrist, no rugwrist patch), Papa's exit retimed from 40.80 on art's r3 drawings (switch on when
board/frames/S2-E3-turn34-r3.png exists; step0 / step2b / exit3 / step3-r3 each used when present).
ROUND 2 (FIXES-S2V5-V1 + addendum). Same build as build.py (round 1) with: cleaned sources from clean-r2/ (A1 A2 push
clean, A3 exit legs, B4 ghost tips, H-down3 rug over wrist), B7 thumb drop from the E2 ladder (E1-down1..3), B8 scene 1's
Papa faded out in the first 6 frames of the melt in, the 37.40 thumb held at the ladder's size (armmid2; blink eyes pasted).
Art items (B5 down2a/2b, B6 handmid, B10 breath, E Papa's exit) switch on when board/frames/<id>-r2.png exists.
Round 1 docstring follows.
Scene 2 v5 "Teen shaamein": 507 frames + 12 spare, 1080x1920, 30 fps, silent. Spec: ../TIMING.md (frames), director/PLAN-S2-V5.md.
Run from the reel folder: /Users/sourabh/Desktop/sourabh-anime/.venv-parler/bin/python video/s2v5/work/build.py OUT.mp4 [SPARE.mp4]
Every frame = one approved 2x still (or a same-plate melt of two), Papa's talking head pasted from the evening's papa-talk
still on his own box, then one camera window (supersampled 2x, area filter down). Nothing is drawn here."""
import os, sys, json, subprocess
import numpy as np, cv2

R = os.getcwd(); assert R.endswith('reel16-kitne-aaye'), 'run from the reel folder'
F = 'board/frames/'; CL = 'video/s2v5/work/clean/'; C2 = 'video/s2v5/work/clean-r2/'
ART = lambda i: os.path.exists(F + i + '-r2.png')
SRC = {'S2-H-push2': C2 + 'H-push2.png', 'S2-H-push3': C2 + 'H-push3.png', 'S2-E3-exit1-r1': C2 + 'E3-exit1.png',
       'S2-E3-exit2-r1': C2 + 'E3-exit2.png', 'S2-E1-bitemid': C2 + 'E1-bitemid.png', 'S2-E1-bite': C2 + 'E1-bite.png',
       'S2-E1-down1': C2 + 'E1-down1.png', 'S2-E1-down2': C2 + 'E1-down2.png', 'S2-E1-down3': C2 + 'E1-down3.png'}   # r3: no H-down3 / thumb overrides (A2, A3)
N, SPARE = 507, 12
OUT = sys.argv[1]; OUTS = sys.argv[2] if len(sys.argv) > 2 else None
for p in [OUT] + ([OUTS] if OUTS else []):
    assert not os.path.exists(p), 'never overwrite a render: ' + p
FL = 'flags=lanczos+accurate_rnd+full_chroma_int+full_chroma_inp'

_c = {}
def S(i):
    if i not in _c:
        if False and i == 'S2-E2-blink-r1':          # r3 (A2): off, r1's blink still as drawn (r2 pasted its eyes on armmid2)
            a = S('S2-E2-thumb-r1').astype(np.float32); b = cv2.imread(F + 'S2-E2-blink-r1.png').astype(np.float32)
            t = cv2.imread(F + 'S2-E2-thumb-r1.png').astype(np.float32)
            m = np.zeros(a.shape[:2], np.uint8); m[1340:1470, 900:1160] = (np.abs(b - t).max(2)[1340:1470, 900:1160] > 12)
            m = cv2.GaussianBlur(cv2.dilate(m, np.ones((9, 9), np.uint8)).astype(np.float32), (9, 9), 2)[..., None]
            _c[i] = np.clip(a * (1 - m) + b * m, 0, 255).round().astype(np.uint8); return _c[i]
        p = C2 + f'breath-{i[2:]}.png' if i.startswith('BR') else SRC.get(i, F + i + '.png')
        im = cv2.imread(p); assert im is not None and im.shape == (3342, 1882, 3), p
        _c[i] = im
    return _c[i]

# ---------- art-dependent pieces (round 2)
def X3(i):                  # art's r3 file for id i (new ids may come with or without -r3), else None
    for c in ((i,) if i.endswith(('-r2', '-r3')) else (i + '-r3', i)):
        if os.path.exists(F + c + '.png'): return c
if X3('S2-E3-turn34-r3'):  # r3 exit from 330 (40.80): turn34 3, step0 2, step1 4, step2 4, step2b 3, step3 4, exit3 3, then the empty door
    seq = [('S2-E3-turn34-r3', 3), ('S2-E3-step0', 2), ('S2-E3-step1-r2', 4), ('S2-E3-step2-r2', 4), ('S2-E3-step2b', 3),
           ('S2-E3-step3-r3' if X3('S2-E3-step3-r3') else 'S2-E3-step3-r2', 4), ('S2-E3-exit3', 3)]
    EXIT = []; k = 330
    for i, n in seq:
        if X3(i): EXIT.append((k, X3(i))); k += n
    HCUT = k; assert 376 - HCUT + 1 >= 23, 'thumb-up for the empty door under 0.75 s'
elif ART('S2-E3-turn34'):     # E: a real exit 11.00 to 11.80: turn34 3 frames, then strides of 5, picture changes only on drawings
    steps = [i for i in ('S2-E3-step1-r2', 'S2-E3-step2-r2', 'S2-E3-step3-r2') if os.path.exists(F + i + '.png')]
    EXIT = [(330, 'S2-E3-turn34-r2')] + [(333 + 5 * k, i) for k, i in enumerate(steps)]   # step3 gets one frame more (bigger stride)
    if len(steps) == 3: EXIT += [(349, 'S2-E3-exit2-r1')]                               # nearly out, legs patched (A3)
    HCUT = 354
else:
    EXIT = [(330, 'S2-E3-exit1-r1'), (341, 'S2-E3-exit2-r1')]; HCUT = 350
if ART('S2-H-down2a') and ART('S2-H-down2b'):   # B5: the down ladder on fours
    DOWN = [(381, 'S2-H-down2-r1'), (385, 'S2-H-down2a-r2'), (389, 'S2-H-down2b-r2'), (393, 'S2-H-down3-r1'), (397, 'S2-H-down4-r1')]
else:
    DOWN = [(384, 'S2-H-down2-r1'), (393, 'S2-H-down3-r1'), (401, 'S2-H-down4-r1')]
BREATH = ART('S2-H-breath')

# ---------- the boy (and the whole still) per frame
def boy(f):
    T = [(0, 'S2-E1-pick'), (27, 'S2-E1-bitemid'), (33, 'S2-E1-bite')] + \
        ([(39, 'S2-E1-handmid-r2'), (42, 'S2-E1-chew')] if ART('S2-E1-handmid') else [(39, 'S2-E1-master'), (41, 'S2-E1-chew')]) + [(47, 'S2-E1-master'),
         (55, 'S2-E1-chew'), (61, 'S2-E1-master'), (92, 'S2-E1-turnhalf-r1'), (98, 'TURN'), (146, 'S2-E1-turnhalf-r1'),
         (148, 'S2-E1-down1'), (150, 'S2-E1-down2'), (152, 'S2-E1-down3'), (154, 'S2-E1-master'),
         (164, 'S2-E2-base'), (222, 'S2-E2-armlow-r1'), (224, 'S2-E2-armmid1-r1'), (226, 'S2-E2-armmid2-r1'), (228, 'S2-E2-thumb-r1'),
         (246, 'S2-E2-blink-r1'), (249, 'S2-E2-thumb-r1'),
         (257, 'S2-E3-base-r1'), (293, 'S2-E3-papa-chin-r1'), (315, 'S2-E3-papa-smile-r1')] + EXIT + [
         (HCUT, 'S2-H-thumb-up-r1'), (377, 'S2-H-down1-r1')] + DOWN + [
         (411, 'S2-H-blink-r1'), (414, 'S2-H-eyes-plate-r1'), (419, 'S2-H-push1-r1'), (425, 'S2-H-push2'), (434, 'S2-H-push3')]
    i = [t for t in T if t[0] <= f][-1][1]
    if i == 'TURN':
        i = 'S2-E1-badhiya-r1' if BETA_OPEN(f) else 'S2-E1-turn-r1'
    return i

def runs(*rr):
    s = set()
    for a, b in rr: s |= set(range(a, b + 1))
    return s
BETA = runs((103, 105), (107, 115), (120, 122), (125, 127))
PAPA1 = runs((36, 44), (63, 67), (69, 73), (75, 77), (79, 80), (83, 85), (87, 89), (91, 93), (95, 97))
PAPA2 = runs((194, 195), (197, 204), (211, 212), (214, 219))
BETA_OPEN = lambda f: f in BETA

# Papa's talking mouth: only the mouth of the papa-talk still (an ellipse under the moustache), pasted on the evening's head.
# papa-talk redraws his eyes and head too: pasting more would swap his eyes on every syllable.
def talkmask(talk, base):
    m = np.zeros((3342, 1882), np.float32); cv2.ellipse(m, (568, 733), (40, 22), 0, 0, 360, 1, -1)
    return cv2.GaussianBlur(m, (9, 9), 3)[..., None]
MT = {1: talkmask('S2-E1-papa-talk', 'S2-E1-master'), 2: talkmask('S2-E2-papa-talk', 'S2-E2-base')}

def compose(f):
    im = S(boy(f)).astype(np.float32)
    ev = 1 if f < 164 else 2 if f < 257 else 3
    if (ev == 1 and f in PAPA1) or (ev == 2 and f in PAPA2):
        t = S('S2-E1-papa-talk' if ev == 1 else 'S2-E2-papa-talk').astype(np.float32)
        im = im * (1 - MT[ev]) + t * MT[ev]
    return im

def sm(x):
    x = min(max(x, 0.0), 1.0); return x * x * (3 - 2 * x)

BL = [0.2, 0.4, 0.6, 0.8]       # in-betweens of the art's own lift (breathsteps.py), 1.0 = S2-H-breath-r2
def breath_img(w):
    lv = [0.0] + BL + [1.0]; k = min(int(w * 5), 4); t = w * 5 - k
    im = lambda v: S('S2-H-push3') if v == 0 else S('S2-H-breath-r2') if v == 1 else S(f'BR{v:.3f}')
    return im(lv[k]).astype(np.float32) * (1 - t) + im(lv[k + 1]).astype(np.float32) * t
def breath_w(f):            # B10: in 474 to 486, held to 490, out to 504 (eased)
    if not BREATH: return 0.0
    if f < 474 or f > 504: return 0.0
    return sm((f - 474) / 12) if f < 486 else 1.0 if f <= 490 else 1 - sm((f - 490) / 14)

def picture(f):
    """2x composed still for frame f, melts included (same plate both sides)."""
    if BREATH and breath_w(f) > 0:
        return breath_img(breath_w(f))
    if 164 <= f <= 187:
        a = sm((f - 163) / 25); return compose(163) * (1 - a) + compose(f) * a if a < 1 else compose(f)
    if 257 <= f <= 283:
        a = sm((f - 256) / 28); return compose(256) * (1 - a) + compose(f) * a
    return compose(f)

# ---------- camera: monotone cubic (PCHIP) through the keys
def pchip(xs, ys):
    xs, ys = np.array(xs, float), np.array(ys, float); h = np.diff(xs); d = np.diff(ys) / h; m = np.zeros_like(ys)
    for k in range(1, len(xs) - 1):
        if d[k - 1] * d[k] > 0:
            w1, w2 = 2 * h[k] + h[k - 1], h[k] + 2 * h[k - 1]; m[k] = (w1 + w2) / (w1 / d[k - 1] + w2 / d[k])
    m[0], m[-1] = d[0], d[-1]
    def g(x):
        k = min(max(np.searchsorted(xs, x) - 1, 0), len(xs) - 2); t = (x - xs[k]) / h[k]
        return (2*t**3 - 3*t**2 + 1) * ys[k] + (t**3 - 2*t**2 + t) * h[k] * m[k] + (-2*t**3 + 3*t**2) * ys[k+1] + (t**3 - t**2) * h[k] * m[k+1]
    return g
KT = [0.0, 12.55, 14.20, 17.30]
SC = pchip(KT, [1.00, 1.20, 1.26, 1.305]); Y0 = pchip(KT, [0.0, 200.0, 470.0, 530.0])
def cam(f):
    t = f / 30; s = SC(t); h = 3342 / s; w = h * 1080 / 1920; return s, 0.0, Y0(t), w, h

def shoot(img2x, f):
    s, x0, y0, w, h = cam(f)
    k = 2160 / w
    M = np.float32([[k, 0, -x0 * k], [0, k, -y0 * k]])
    big = cv2.warpAffine(img2x, M, (2160, 3840), flags=cv2.INTER_CUBIC, borderMode=cv2.BORDER_REFLECT)
    return np.clip(cv2.resize(big, (1080, 1920), interpolation=cv2.INTER_AREA), 0, 255)

# ---------- scene 1's last shot for the melt in (its 12 spare frames, then the last held)
def s1_frames():
    p = subprocess.Popen(['ffmpeg', '-v', 'error', '-i', 'video/s1r7/S1-07-r7b.mp4', '-vf', f'scale=in_color_matrix=bt709:in_range=tv:out_range=pc:{FL},format=bgr24',
                          '-f', 'rawvideo', '-'], stdout=subprocess.PIPE)
    fr = []; n = 1080 * 1920 * 3
    while True:
        b = p.stdout.read(n)
        if len(b) < n: break
        fr.append(np.frombuffer(b, np.uint8).reshape(1920, 1080, 3))
    p.wait(); assert len(fr) == 143, len(fr)
    return fr[131:143]
S1 = s1_frames()
# B8: scene 1's Papa (check shirt, 1080 px coordinates of its last shot; the edge stops at the boy's hair) leaves within 6 frames
PM = np.zeros((1920, 1080), np.uint8)
cv2.fillPoly(PM, [np.array([(360, 310), (610, 310), (620, 520), (660, 600), (662, 720), (628, 790), (588, 885), (566, 985), (560, 1100),
                            (575, 1300), (560, 1590), (290, 1590), (290, 1460), (330, 1200), (270, 1140), (270, 880), (300, 640), (360, 560)], np.int32)], 1)
PMb = cv2.dilate(PM, np.ones((15, 15), np.uint8))
PM = cv2.GaussianBlur(PM.astype(np.float32), (0, 0), 8)[..., None]
# what stands behind him in scene 1 (almirah, wall, floor), inpainted per spare frame; he fades into it, the melt stays even
S1BG = [cv2.inpaint(fr, PMb, 25, cv2.INPAINT_TELEA).astype(np.float32) for fr in S1]

def enc(path):
    return subprocess.Popen(['ffmpeg', '-v', 'error', '-f', 'rawvideo', '-pix_fmt', 'bgr24', '-s', '1080x1920', '-r', '30', '-i', '-',
                             '-vf', f'scale=out_color_matrix=bt709:in_range=pc:out_range=tv:{FL}', '-c:v', 'libx264', '-preset', 'slow', '-crf', '14',
                             '-pix_fmt', 'yuv420p', '-colorspace', 'bt709', '-color_primaries', 'bt709', '-color_trc', 'bt709', path], stdin=subprocess.PIPE)

if __name__ == '__main__':
    log = {'frame': [], 'still': [], 'scale': [], 'y0': [], 'mean': []}
    A = enc(OUT); B = enc(OUTS) if OUTS else None
    FR = os.environ.get('FRAMES', 'video/s2v5/work/frames-r3'); os.makedirs(FR, exist_ok=True)
    for f in range(N + SPARE):
        out = shoot(picture(f), f)
        if f <= 20:
            a = sm((f + 1) / 22); k = PM * sm((f + 1) / 6)
            s1 = S1[min(f, 11)].astype(np.float32) * (1 - k) + S1BG[min(f, 11)] * k
            out = s1 * (1 - a) + out * a
        o8 = np.clip(out, 0, 255).round().astype(np.uint8)
        (A if f < N else B).stdin.write(o8.tobytes()) if (f < N or B) else None
        if f % 3 == 0 or f in (20, 21, 163, 164, 187, 188, 256, 257, 283, 284) or 0 <= f <= 8 or 144 <= f <= 156 or 326 <= f <= 400 or 470 <= f <= 506:
            cv2.imwrite(f'{FR}/{f:03d}.jpg', o8, [cv2.IMWRITE_JPEG_QUALITY, 92])
        s, x0, y0, w, h = cam(f)
        log['frame'].append(f); log['still'].append(boy(f)); log['scale'].append(round(s, 4)); log['y0'].append(round(y0, 1)); log['mean'].append(round(float(o8.mean()), 3))
        if f % 50 == 0: print(f, boy(f), round(s, 3), round(y0, 1), flush=True)
    A.stdin.close(); assert A.wait() == 0
    if B: B.stdin.close(); assert B.wait() == 0
    json.dump(log, open(os.environ.get('LOG', 'video/s2v5/work/build-log-r3.json'), 'w'))
    print('done')
