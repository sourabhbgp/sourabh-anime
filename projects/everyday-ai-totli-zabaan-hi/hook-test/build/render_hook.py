"""Reel eight hook, Scene 1 (S1-01 to S1-09): 396 frames, 13.2 s, 1080x1920 at 30 fps.

Run (one process): lab/draw-test/.venv/bin/python hook-test/build/render_hook.py [audio.wav]
  1. build/hd_parts.py must have run (hd layer composites in build/hook-hd/).
  2. Frames are rendered one at a time and piped to ffmpeg -> render/hook-v1-silent.mp4 (no frames kept on disk).
  3. One mux step adds the audio -> render/hook-v1.mp4. To swap the audio later, only step 3 is needed:
     ffmpeg -i render/hook-v1-silent.mp4 -i NEW.wav -map 0:v -map 1:a -c:v copy -c:a aac -b:a 256k -ar 48000
            -t 13.2 -movflags +faststart render/hook-v1.mp4
     (or: render_hook.py --mux-only NEW.wav [OUT.mp4], OUT default render/hook-v1.mp4)

S1-01..S1-03 reuse build/render_dive.py (imported, its camera and layers unchanged) so the dive is frame-exact; the
only change is the room plane's axis (PR.x 720 -> 650 hd px) so Mummy's head is inside the frame at the stop (the
approved S1-03 crop is x 30-894 of 1024 = hd centre 650). In S1-03 the room plate fed to the dive is S1-03a-hd with
the catch layers pasted on it, so the drawings ride the dive's per-frame room transform.
Every other cut: fixed camera (scale 0.8889 about hd x 720, the 9:16 centre crop), except S1-04b: a slow eased push
1.00 -> 1.04 toward her hand. Every layer is pasted over a fixed hd plate (its own alpha only). Notes: render/HOOK-V1-NOTES.md
"""
import json, os, subprocess, sys
import numpy as np, cv2

HERE = os.path.dirname(os.path.abspath(__file__))
HT = os.path.dirname(HERE)
sys.path.insert(0, HERE)
import render_dive as rd

FINAL = os.path.join(HT, 'art/final')
HDP = os.path.join(HERE, 'hook-hd')
OUT = os.path.join(HT, 'render')
W, H, FPS = 1080, 1920, 30
N = 396
NAME = 'hook-v1'

# ---------------------------------------------------------------- dive: room axis shifted so her head is in frame
rd.PR = np.array([650.0, 1080.0])
rd.ZR = None
for z in np.arange(1.2, 40, 0.01):
    if all(rd.room_covers(t, z) for t in range(rd.BL0, rd.N)):
        rd.ZR = float(z); break
assert rd.ZR is not None
rd.K_ROOM = rd.S_END * (rd.ZR - rd.D_END)

# ---------------------------------------------------------------- cut map (konte.json, 30 fps)
CUTS = [('S1-01', 0, 45), ('S1-02', 45, 39), ('S1-03', 84, 36), ('S1-04', 120, 30), ('S1-04b', 150, 33),
        ('S1-05', 183, 15), ('S1-06', 198, 15), ('S1-07', 213, 90), ('S1-08', 303, 30), ('S1-09', 333, 63)]


def cut_of(t):
    for name, a, n in CUTS:
        if a <= t < a + n:
            return name, t - a
    raise ValueError(t)


def chart(seq):
    """[(drawing, frames), ...] -> list per frame"""
    out = []
    for d, n in seq:
        out += [d] * n
    return out

# drawings per frame inside each cut (None = the plate's own drawing shows)
CH = {
    # S1-03: timing.json as drawn. Catch closes on c4 (cut frame 13 = 3.23 s), glance by 3.5 s.
    'catch-hands': chart([('01', 6), ('02', 3), ('03', 2), ('04', 2), ('05', 2), ('06', 3), ('07', 3), ('08', 15)]),
    'catch-head': chart([(None, 15), ('01', 3), ('02', 3), ('03', 15)]),
    'thumb': chart([('01', 6), ('02', 2), ('03', 3), ('02', 2), ('01', 3), ('02', 2), ('03', 3), ('02', 2), ('01', 2),
                    ('04', 3), ('05', 2)]),
    'pull': chart([('01', 2), ('02', 2), ('03', 2), ('04', 3), ('05', 2), ('06', 3), ('07', 2), ('08', 3), ('09', 3),
                   ('10', 11)]),
    'palm': chart([('01', 2), ('02', 2), ('03', 2), ('04', 2), ('05', 2), ('06', 2), ('07', 3)]),
    # S1-06: the S1-05 key (press 01) already holds f195-197 at the end of S1-05 (same framing), so it is dropped here;
    # contact lands on f206 (6.87 s), two frames after the CLICK at 6.80 in the v3 mix.
    'press': chart([('02', 2), ('03', 2), ('04', 2), ('05', 2), ('06', 2), ('07', 5)]),
    'mummy-eyes': chart([('01', 8), ('02', 3), ('03', 3), ('04', 16)]),
    'mummy-fingers': chart([('01', 12), ('02', 3), ('03', 4), ('04', 11)]),
    # S1-09: smile 08 9, s1 3, s2 4, 09 24, half 2, closed 3, half 2, 09 16
    'mummy-smile': chart([('01', 9), ('02', 3), ('03', 4), ('04', 47)]),
    'mummy-blink': chart([(None, 40), ('01', 2), ('02', 3), ('01', 2), (None, 16)]),
}
# S1-07: lip flap from the voices stem (scripts/lipflap.py on 7.1-10.1 s), blink in the 8.31-8.58 pause,
# exit h1/h2 on the last syllable, then 07b.
LIP = json.load(open(os.path.join(HERE, 'lipflap-s107.json')))['states'][:90]
MOUTH_OF = {0: 'closed', 1: 'slight', 2: 'o', 3: 'aa'}
EXIT0 = 295 - 213                      # h1 f295-296, h2 f297-299, 07b f300-302
CH['beta-exit'] = chart([(None, EXIT0), ('01', 2), ('02', 3), ('03', 90 - EXIT0 - 5)])
BLINK0 = 251 - 213
CH['beta-blink'] = chart([(None, BLINK0), ('01', 2), ('02', 2), ('01', 2), (None, 90 - BLINK0 - 6)])
for k, v in CH.items():
    assert len(v) == {'catch-hands': 36, 'catch-head': 36, 'thumb': 30, 'pull': 33, 'palm': 15, 'press': 15,
                      'mummy-eyes': 30, 'mummy-fingers': 30, 'mummy-smile': 63, 'mummy-blink': 63,
                      'beta-exit': 90, 'beta-blink': 90}[k], (k, len(v))

# ---------------------------------------------------------------- hd images (cached)
_cache = {}


def img(name):
    if name not in _cache:
        if name.startswith('final:'):
            p = os.path.join(FINAL, name[6:] + '-hd.png')
        else:
            p = os.path.join(HDP, name + '.png')
        im = cv2.imread(p, cv2.IMREAD_UNCHANGED)
        assert im is not None, p
        _cache[name] = im.astype(np.float32) / 255.0
    return _cache[name]


def mask(name):
    key = name + '.a'
    if key not in _cache:
        a = cv2.imread(os.path.join(HDP, name + '.a.png'), cv2.IMREAD_GRAYSCALE).astype(np.float32) / 255.0
        a = cv2.dilate(a, np.ones((5, 5), np.uint8))          # 2 hd px: the composite equals the plate there anyway
        _cache[key] = np.clip(cv2.GaussianBlur(a, (0, 0), 1.0), 0, 1)[..., None]
    return _cache[key]


def paste(base, name):
    m = mask(name)
    return base * (1 - m) + img(name) * m


def compose(plate, layers):
    out = img(plate).copy()
    for nm in layers:
        if nm is not None:
            out = paste(out, nm)
    return out


def state(t):
    """plate + layers (hd names) for frame t, plus the camera"""
    cut, i = cut_of(t)
    fixed = (rd.S0, np.array([720.0, 1080.0]))          # 0.8889: the 9:16 centre crop x 80-944 of 1024
    if cut == 'S1-03':
        return 'dive', ['final:S1-03a', 'catch-hands__' + CH['catch-hands'][i],
                        ('catch-head__' + CH['catch-head'][i]) if CH['catch-head'][i] else None], None
    if cut == 'S1-04':
        return 'flat', ['plate__plateA', 'thumb__' + CH['thumb'][i]], fixed
    if cut == 'S1-04b':
        u = i / 32.0; e = u * u * (3 - 2 * u)
        z = 1.0 + 0.04 * e
        q = np.array([594.0, 1225.0])               # between the frame centre and her hand at K3 (hd)
        s = rd.S0 * z
        p = q + (np.array([720.0, 1080.0]) - q) / z
        return 'flat', ['plate__plateA', 'pull__' + CH['pull'][i]], (s, p)
    if cut == 'S1-05':
        d = CH['palm'][i]
        return 'flat', ['plate__plateA' if int(d) <= 5 else 'plate__plateB', 'palm__' + d], fixed
    if cut == 'S1-06':
        return 'flat', ['plate__plateD', 'press__' + CH['press'][i]], fixed
    if cut == 'S1-07':
        ex = CH['beta-exit'][i]
        if ex is not None:
            return 'flat', ['final:S1-07', 'beta-exit__' + ex], fixed
        bl = CH['beta-blink'][i]
        return 'flat', ['final:S1-07', ('beta-blink__' + bl) if bl else None, 'mouth__' + MOUTH_OF[LIP[i]]], fixed
    if cut == 'S1-08':
        return 'flat', ['final:S1-08a', 'mummy-eyes__' + CH['mummy-eyes'][i],
                        'mummy-fingers__' + CH['mummy-fingers'][i]], fixed
    if cut == 'S1-09':
        bl = CH['mummy-blink'][i]
        return 'flat', ['final:S1-08', 'mummy-smile__' + CH['mummy-smile'][i],
                        ('mummy-blink__' + bl) if bl else None], fixed
    return 'dive', None, None


def render(t):
    kind, names, cam = state(t)
    if kind == 'dive':
        if names:
            rd.RM = compose(names[0], names[1:])
        else:
            rd.RM = img('final:S1-03a')
        im, info = rd.render(t)
        return im, info.get('gap_px', 0), names
    src = compose(names[0], names[1:])
    s, p = cam
    c, a = rd.layer(src, None, s, p)
    gaps = int((a < 0.995).sum())
    return np.clip(c * 255 + 0.5, 0, 255).astype(np.uint8), gaps, names


def mux(silent, wav, out):
    subprocess.run(['ffmpeg', '-y', '-v', 'error', '-i', silent, '-i', wav, '-map', '0:v', '-map', '1:a',
                    '-c:v', 'copy', '-c:a', 'aac', '-b:a', '256k', '-ar', '48000', '-t', f'{N / FPS:.3f}',
                    '-movflags', '+faststart', out], check=True)


def main():
    args = sys.argv[1:]
    wav = os.path.join(OUT, 'hook-audio-v3.wav')
    silent = os.path.join(OUT, NAME + '-silent.mp4')
    mp4 = os.path.join(OUT, NAME + '.mp4')
    if args[:1] == ['--mux-only']:
        if len(args) > 2:   # optional output name, so a new mix never overwrites an earlier mp4
            mp4 = args[2] if os.path.isabs(args[2]) or os.sep in args[2] else os.path.join(OUT, args[2])
        mux(silent, args[1] if len(args) > 1 else wav, mp4); print('wrote', mp4); return
    if args:
        wav = args[0]
    enc = subprocess.Popen(['ffmpeg', '-y', '-v', 'error', '-f', 'rawvideo', '-pix_fmt', 'bgr24', '-s', f'{W}x{H}',
                            '-r', str(FPS), '-i', '-', '-c:v', 'libx264', '-crf', '14', '-preset', 'slow',
                            '-pix_fmt', 'yuv420p', '-r', str(FPS), '-movflags', '+faststart', silent],
                           stdin=subprocess.PIPE)
    log = []
    for t in range(N):
        im, gaps, names = render(t)
        assert im.shape == (H, W, 3)
        enc.stdin.write(im.tobytes())
        log.append({'f': t, 'cut': cut_of(t)[0], 'gap_px': gaps, 'layers': [n for n in (names or []) if n]})
        if t % 30 == 0:
            print(t, cut_of(t)[0], 'gap', gaps, flush=True)
    enc.stdin.close(); enc.wait()
    assert enc.returncode == 0
    json.dump(dict(ZR=rd.ZR, PR=rd.PR.tolist(), frames=log), open(os.path.join(HERE, NAME + '-frames.json'), 'w'),
              indent=0)
    bad = [x['f'] for x in log if x['gap_px'] > 0]
    print('ZR', rd.ZR, 'frames with gaps:', bad)
    mux(silent, wav, mp4)
    print('wrote', mp4)


if __name__ == '__main__':
    main()
