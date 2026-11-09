"""film-FINAL5 (2026-11-09): film-FINAL4 with four approved cuts (review/qa-FINAL4.md issue 1, review/taste-FINAL4.md items 2 and 3).
Every cut removes the same frames from picture and audio. All times are FINAL4 film times, frame aligned.
 C1a cry, the pause before the first cry     [75.45, 75.85]
 C1b cry, the second cry "be.." with its gaps [76.50, 77.2667]
 C2  cry, the quiet after the take            [85.20, 86.90]   (the wet blink into her stopped face and the breath stay)
 C3  the Scene 4 end wide and its second dip  [89.1333, 90.1333] (her stopped face dips to black once, the hallway rises)
 C4  Scene 5, the empty doorway hold          [94.7667, 96.1333] (two of his off-screen steps, so the step rhythm stays)
 C5  Scene 5, the floor shot after the trip   [96.7667, 97.3333] (picture: the impact cuts to black, the torch click lights N5-05)
Picture: FINAL4-v frames, except film 73.0 to 89.1333 (Scene 4's cry) which is re-rendered with build/s4redo/make_s4old.py on the cut
clock (poses keep their own clock, the camera push is re-keyed so no cut jumps; the end dip goes to black) and C5's N5-04 frames (black).
Audio: render/film-FINAL4.wav cut at the same spans; where music plays the seam may move up to the given slack (both ends together, so
the length stays) to the best chroma and waveform match, joined by an equal-power crossfade; then gain to -15.3 LUFS and a 4x
true-peak limiter at -1.2 dBTP. Out: render/film-FINAL5.mp4, render/film-FINAL5.wav, render/FINAL5-EDL.md, build/final5/report.json.
Run: /Users/sourabh/Desktop/sourabh-anime/.venv-parler/bin/python build/final5/make_final5.py [--audio-only]"""
import json, os, subprocess, sys, tempfile
import numpy as np, soundfile as sf, librosa, pyloudnorm as pyln
from scipy import signal
HERE = os.path.dirname(os.path.abspath(__file__)); P = os.path.dirname(os.path.dirname(HERE)); FPS = 30; SR = 48000
sys.path.insert(0, f'{P}/build/s4redo'); _a = sys.argv; sys.argv = [sys.argv[0]]
import make_s4old as M
sys.argv = _a
fr = lambda n: n / FPS
# (id, start frame, end frame, seam slack s, what)
CUTS = [('C1a', 2264, 2276, 0.03, 'cry: the pause before the first cry'),
        ('C1b', 2295, 2318, 0.04, 'cry: the second cry "be.." with its gaps'),
        ('C2', 2556, 2607, 0.10, 'cry: the quiet after the take, before her wet blink into the stopped face'),
        ('C3', 2674, 2704, 0.25, 'Scene 4 end wide and its second dip: one dip from her stopped face into the hallway'),
        ('C4', 2843, 2884, 0.0, 'Scene 5: the empty doorway hold (two off-screen steps out)'),
        ('C5', 2903, 2920, 0.0, 'Scene 5: him lying face down after the trip (the impact cuts to black, the torch click lights N5-05)')]
REMOVED = set(k for _, a, b, *_ in CUTS for k in range(a, b))
NF4 = 5153
KEEP = [n for n in range(NF4) if n not in REMOVED]            # new frame i shows FINAL4 frame KEEP[i] (or its re-render)
# ---------------------------------------------------------------- Scene 4 re-render (film 73.0 to 89.1333) on the cut clock
S4_0, S4_1 = 2190, 2674                                        # FINAL4 frames re-rendered (73.0 to 89.1333)
U_CUTS = [(fr(a) - 42.1, fr(b) - 42.1) for c, a, b, *_ in CUTS if b <= S4_1]
def v_of(u):
    s = 0.0
    for a, b in U_CUTS:
        if u >= b: s += b - a
        elif u > a: return a - s
    return u - s
PK = [(v_of(31.7), 215, 400, 420), (v_of(47.08), 205, 395, 320)]     # O2's peak push, re-keyed on the cut clock
M.SH[[i for i, s in enumerate(M.SH) if s[3] == 'S14 peak'][0]] = (31.7, 47.08, lambda u, te: M.render('N4-PEAK-dry', ([('k-' + m, 1.0)] if (m := M.peak_mouth(u, te)) else []) + M.layers(M.PEAK_EV, te), M.cam(PK, v_of(u)), scene=(468, 832)), 'S14 peak')
DIPS = [d for d in M.DIPS if d[0] < 46.0] + [(46.53, 0.50, 0, 1.0)]  # her stopped face goes to black once (was to 0.88, then the end wide)
def s4_frame(n4):
    u = fr(n4) - 42.1; te = M.te_of(u)
    for u0, u1, fn, nm in M.SH:
        if u0 - 1e-6 <= u < u1 - 1e-6: img = fn(u, te); break
    return img * (1 - M.E.dip_value(sorted(DIPS), u))

# ---------------------------------------------------------------- audio
def audio():
    X, sr = sf.read(f'{P}/render/film-FINAL4.wav', dtype='float64', always_2d=True); assert sr == SR
    m = X.mean(1); y22 = librosa.resample(m, orig_sr=SR, target_sr=22050); CH = librosa.feature.chroma_cqt(y=y22, sr=22050, hop_length=220)
    def match(a, b):
        i, j = int(a * 100), int(b * 100); c1 = CH[:, i - 50:i].mean(1); c2 = CH[:, j:j + 50].mean(1)
        chs = float(np.dot(c1, c2) / (np.linalg.norm(c1) * np.linalg.norm(c2) + 1e-9))
        x = m[int(a * SR) - 2400:int(a * SR) + 2400]; z = m[int(b * SR) - 2400:int(b * SR) + 2400]
        wc = float(np.dot(x, z) / (np.linalg.norm(x) * np.linalg.norm(z) + 1e-12))
        lv = abs(20 * np.log10(np.std(x) + 1e-9) - 20 * np.log10(np.std(z) + 1e-9))
        return chs + 0.3 * wc - 0.05 * lv, chs, wc, lv
    plan = []
    for cid, a, b, sl, what in CUTS:
        A, B = fr(a), fr(b); best = None
        for d in (np.arange(-sl, sl + 1e-9, 0.005) if sl else [0.0]):
            sc = match(A + d, B + d)
            if best is None or sc[0] > best[0][0]: best = (sc, d)
        (sc, chs, wc, lv), d = best
        xf = 0.12 if cid in ('C4', 'C5') else (0.25 if chs > 0.9 else (0.4 if chs > 0.8 else 0.6))
        if cid in ('C1a', 'C1b'): xf = min(xf, 0.10)               # tight gaps between her cries
        if lv > 4 and cid not in ('C1a', 'C1b', 'C4', 'C5'): xf = max(xf, 0.8)
        if cid in ('C2', 'C3'): xf = max(xf, 0.6)                  # inside the held music: a slower equal-power cross, no audible step
        plan.append(dict(id=cid, what=what, frames=[a, b], film4=[round(A, 4), round(B, 4)], seam=[round(A + d, 4), round(B + d, 4)], shift=round(float(d), 3),
                         chroma=round(chs, 3), wave_corr=round(wc, 3), level_step_db=round(lv, 1), xfade_s=xf))
    out = None; t0 = 0.0
    for c in plan + [None]:
        a, b = (c['seam'] if c else (len(X) / SR, None))
        piece = X[int(round(t0 * SR)):int(round(a * SR))]
        if out is None: out = piece
        else:
            pc = prev; xf = int(pc['xfade_s'] * SR); h = xf // 2
            tail = X[int(round(pc['seam'][0] * SR)):int(round(pc['seam'][0] * SR)) + h]; head = X[int(round(t0 * SR)) - h:int(round(t0 * SR))]
            tq = (np.arange(xf) + 0.5) / xf * np.pi / 2
            A_ = np.concatenate([out[-h:], tail]); B_ = np.concatenate([head, piece[:h]])
            out = np.concatenate([out[:-h], A_ * np.cos(tq)[:, None] + B_ * np.sin(tq)[:, None], piece[h:]])
        if c: prev = c; t0 = c['seam'][1]
    mt = pyln.Meter(SR); g = -15.3 - mt.integrated_loudness(out)
    with tempfile.TemporaryDirectory() as d:
        sf.write(f'{d}/i.wav', np.pad(out * 10 ** (g / 20), ((0, SR // 10), (0, 0))).astype(np.float32), SR, subtype='FLOAT')
        subprocess.run(['ffmpeg', '-y', '-v', 'error', '-i', f'{d}/i.wav', '-af', f'aresample={SR*4},alimiter=limit={10**(-1.2/20):.4f}:attack=1:release=150:asc=1:level=0,aresample={SR}',
                        '-c:a', 'pcm_f32le', f'{d}/o.wav'], check=True)
        o2 = sf.read(f'{d}/o.wav', dtype='float64', always_2d=True)[0]
    ref = np.pad(out * 10 ** (g / 20), ((0, SR // 10), (0, 0)))
    lag = int(np.argmax(signal.correlate(o2[:SR * 3, 0], ref[:SR * 3, 0], 'full', 'fft')) - (SR * 3 - 1))
    fin = o2[max(lag, 0):max(lag, 0) + len(out)]
    sf.write(f'{P}/render/film-FINAL5.wav', fin, SR, subtype='PCM_24')
    tp = float(20 * np.log10(np.abs(signal.resample_poly(fin, 4, 1, axis=0)).max()))
    rep = dict(length_s=round(len(fin) / SR, 4), gain_db=round(g, 2), I_lufs=round(mt.integrated_loudness(fin), 2), true_peak_dbtp=round(tp, 2), cuts=plan)
    json.dump(rep, open(f'{HERE}/report.json', 'w'), indent=1); print(json.dumps({k: rep[k] for k in ('length_s', 'I_lufs', 'true_peak_dbtp')})); return rep

# ---------------------------------------------------------------- picture
def picture():
    W, H = 1080, 1920; FS = W * H * 3
    dec = subprocess.Popen(['ffmpeg', '-v', 'error', '-i', f'{P}/render/film-FINAL4-v.mp4', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-'], stdout=subprocess.PIPE, bufsize=FS * 2)
    enc = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-',
                            '-c:v', 'libx264', '-preset', 'medium', '-crf', '14', '-pix_fmt', 'yuv420p', f'{HERE}/FINAL5-video.mp4'], stdin=subprocess.PIPE)
    blend = {2884: 1 / 3, 2885: 2 / 3}                             # C4: the same door drawing on both sides; 2 frames ease out of the last kept frame (2842)
    keep = set(KEEP); last = None; n_out = 0
    for n in range(NF4):
        b = dec.stdout.read(FS); assert len(b) == FS, n
        if n not in keep: continue
        if S4_0 <= n < S4_1: img = s4_frame(n)
        elif 2894 <= n < 2924: img = np.zeros((H, W, 3), np.float32)        # N5-04 (him on the floor) and its dip: black after the impact
        else: img = np.frombuffer(b, np.uint8).reshape(H, W, 3).astype(np.float32)
        if n == 2842: last = img.copy()
        if n in blend: img = last * (1 - blend[n]) + img * blend[n]
        enc.stdin.write(np.clip(img + .5, 0, 255).astype(np.uint8).tobytes()); n_out += 1
        if n_out % 300 == 0: print(n_out, flush=True)
    dec.stdout.close(); dec.wait(); enc.stdin.close(); enc.wait(); return n_out

def edl(rep, n_out):
    L = ['# film-FINAL5 edit list', '', f'Source: `render/film-FINAL4.mp4` (5153 frames, 171.767 s). FINAL5: {n_out} frames, {n_out / FPS:.3f} s picture, {rep["length_s"]:.3f} s audio '
         f'(I {rep["I_lufs"]} LUFS, true peak {rep["true_peak_dbtp"]} dBTP on the wav). Script `build/final5/make_final5.py`, numbers `build/final5/report.json`.', '',
         'Every cut removes the same frames from picture and audio. Audio seams may sit a little off the picture cut (same length, so sync after it is exact).', '',
         '| Cut | FINAL4 start | FINAL4 end | Length | What | Picture join | Audio seam (FINAL4) | Crossfade |', '|---|---|---|---|---|---|---|---|']
    pj = {'C1a': 'no picture cut: the push and poses re-timed', 'C1b': 'no picture cut: re-timed (her blink starts on the seam)', 'C2': 'no picture cut: re-timed',
          'C3': 'one dip: her stopped face goes to black, the hallway rises', 'C4': 'same drawing, 2 frame blend', 'C5': 'hard cut on the impact to black; the torch click lifts N5-05 (one dip)'}
    for c in rep['cuts']:
        L.append(f"| {c['id']} | {c['film4'][0]:.3f} | {c['film4'][1]:.3f} | {c['film4'][1] - c['film4'][0]:.3f} | {c['what']} | {pj[c['id']]} | {c['seam'][0]:.3f} to {c['seam'][1]:.3f} | {c['xfade_s']} s equal power (chroma {c['chroma']}) |")
    tot = sum(c['film4'][1] - c['film4'][0] for c in rep['cuts'])
    L += ['', f'Removed: {tot:.3f} s. New length: {n_out / FPS:.3f} s (was 171.767).', '',
          'Cry (her face, dip to dip): FINAL4 73.8 to 89.1 = 15.3 s; FINAL5 about ' + f'{15.3 - (0.4 + 0.7667 + 1.7):.1f} s. "Be..ta" and the blink into the stopped face are intact.']
    open(f'{P}/render/FINAL5-EDL.md', 'w').write('\n'.join(L) + '\n')

if __name__ == '__main__':
    rep = audio()
    if '--audio-only' in sys.argv: sys.exit()
    n = picture()
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', f'{HERE}/FINAL5-video.mp4', '-i', f'{P}/render/film-FINAL5.wav', '-map', '0:v', '-map', '1:a', '-c:v', 'copy',
                    '-c:a', 'aac', '-b:a', '256k', '-movflags', '+faststart', f'{P}/render/film-FINAL5.mp4'], check=True)
    edl(rep, n); print('frames', n)
