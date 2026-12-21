"""Scene 2 v5 "Teen shaamein": 507 frames + 12 spare, 1080x1920, 30 fps, silent. Spec: ../TIMING.md (frames), director/PLAN-S2-V5.md.
Run from the reel folder: /Users/sourabh/Desktop/sourabh-anime/.venv-parler/bin/python video/s2v5/work/build.py OUT.mp4 [SPARE.mp4]
Every frame = one approved 2x still (or a same-plate melt of two), Papa's talking head pasted from the evening's papa-talk
still on his own box, then one camera window (supersampled 2x, area filter down). Nothing is drawn here."""
import os, sys, json, subprocess
import numpy as np, cv2

R = os.getcwd(); assert R.endswith('reel16-kitne-aaye'), 'run from the reel folder'
F = 'board/frames/'; CL = 'video/s2v5/work/clean/'
N, SPARE = 507, 12
OUT = sys.argv[1]; OUTS = sys.argv[2] if len(sys.argv) > 2 else None
for p in [OUT] + ([OUTS] if OUTS else []):
    assert not os.path.exists(p), 'never overwrite a render: ' + p
FL = 'flags=lanczos+accurate_rnd+full_chroma_int+full_chroma_inp'

_c = {}
def S(i):
    if i not in _c:
        p = CL + i[3:] + '.png' if i in ('S2-H-push2', 'S2-H-push3') else F + i + '.png'
        im = cv2.imread(p); assert im is not None and im.shape == (3342, 1882, 3), p
        _c[i] = im
    return _c[i]

# ---------- the boy (and the whole still) per frame
def boy(f):
    T = [(0, 'S2-E1-pick'), (27, 'S2-E1-bitemid'), (33, 'S2-E1-bite'), (39, 'S2-E1-master'), (41, 'S2-E1-chew'), (47, 'S2-E1-master'),
         (55, 'S2-E1-chew'), (61, 'S2-E1-master'), (92, 'S2-E1-turnhalf-r1'), (98, 'TURN'), (146, 'S2-E1-turnhalf-r1'), (152, 'S2-E1-master'),
         (164, 'S2-E2-base'), (222, 'S2-E2-armlow-r1'), (224, 'S2-E2-armmid1-r1'), (226, 'S2-E2-armmid2-r1'), (228, 'S2-E2-thumb-r1'),
         (246, 'S2-E2-blink-r1'), (249, 'S2-E2-thumb-r1'),
         (257, 'S2-E3-base-r1'), (293, 'S2-E3-papa-chin-r1'), (315, 'S2-E3-papa-smile-r1'), (330, 'S2-E3-exit1-r1'), (341, 'S2-E3-exit2-r1'),
         (350, 'S2-H-thumb-up-r1'), (377, 'S2-H-down1-r1'), (384, 'S2-H-down2-r1'), (393, 'S2-H-down3-r1'), (401, 'S2-H-down4-r1'),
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

def picture(f):
    """2x composed still for frame f, melts included (same plate both sides)."""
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

def enc(path):
    return subprocess.Popen(['ffmpeg', '-v', 'error', '-f', 'rawvideo', '-pix_fmt', 'bgr24', '-s', '1080x1920', '-r', '30', '-i', '-',
                             '-vf', f'scale=out_color_matrix=bt709:in_range=pc:out_range=tv:{FL}', '-c:v', 'libx264', '-preset', 'slow', '-crf', '14',
                             '-pix_fmt', 'yuv420p', '-colorspace', 'bt709', '-color_primaries', 'bt709', '-color_trc', 'bt709', path], stdin=subprocess.PIPE)

if __name__ == '__main__':
    log = {'frame': [], 'still': [], 'scale': [], 'y0': [], 'mean': []}
    A = enc(OUT); B = enc(OUTS) if OUTS else None
    os.makedirs('video/s2v5/work/frames', exist_ok=True)
    for f in range(N + SPARE):
        out = shoot(picture(f), f)
        if f <= 20:
            a = sm((f + 1) / 22); out = S1[min(f, 11)].astype(np.float32) * (1 - a) + out * a
        o8 = np.clip(out, 0, 255).round().astype(np.uint8)
        (A if f < N else B).stdin.write(o8.tobytes()) if (f < N or B) else None
        if f % 3 == 0 or f in (20, 21, 163, 164, 187, 188, 256, 257, 283, 284):
            cv2.imwrite(f'video/s2v5/work/frames/{f:03d}.jpg', o8, [cv2.IMWRITE_JPEG_QUALITY, 92])
        s, x0, y0, w, h = cam(f)
        log['frame'].append(f); log['still'].append(boy(f)); log['scale'].append(round(s, 4)); log['y0'].append(round(y0, 1)); log['mean'].append(round(float(o8.mean()), 3))
        if f % 50 == 0: print(f, boy(f), round(s, 3), round(y0, 1), flush=True)
    A.stdin.close(); assert A.wait() == 0
    if B: B.stdin.close(); assert B.wait() == 0
    json.dump(log, open('video/s2v5/work/build-log.json', 'w'))
    print('done')
