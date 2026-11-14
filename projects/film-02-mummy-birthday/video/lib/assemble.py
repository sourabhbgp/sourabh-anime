#!/usr/bin/env python3
"""One assembly for the whole film (MOTION-DESIGN 3.11, 3.14, job 5): the 77 cuts of audio/timeline.json v5 joined on
the 24 fps grid, the joins in TRANSITIONS (XD, LUMA, BLEACH; everything else a hard CUT), FIN over every frame
(grain + vignette), the film mix muxed once. Replaces the plain concat of render/concat.txt. Writes a NEW file and
a report; never touches a cut's out.mp4, rough-v1.mp4 or concat.txt.

Usage (.venv-parler/bin/python):
  assemble.py                                  whole film -> render/motion-assembly.mp4 (+ .md report)
  assemble.py --range S4-04:S5-01 --out X.mp4  only those cuts (audio cut to match), for tests
  --no-fin  --no-audio  --report-only

Conform: a cut whose out.mp4 frame count differs from v5 is trimmed or held on its last frame (reported; fix by
re-rendering the cut on v5). A missing cut is black (reported). Cut starts are asserted against v5 start_frame.
Colour: every clip is decoded to RGB by ffmpeg using its own tags (block B is tagged bt709 tv; A and C are untagged
yuv420p from rgb24, i.e. bt601, which ffmpeg also assumes on decode), and the film is encoded once, tagged bt709."""
import json, math, os, subprocess, sys
import numpy as np

LIB = os.path.dirname(os.path.abspath(__file__))
FILM = os.path.abspath(os.path.join(LIB, '..', '..'))
CUTS = os.path.join(FILM, 'video', 'cuts')
sys.path.insert(0, LIB)
import motion as M

W, H, FPS = M.W, M.H, M.FPS
HANDLE = 12

# (outgoing cut, incoming cut, kind, frames). Centred on the cut. From MOTION-DESIGN 4.10. S4-04 into S4-05 is NOT
# here: its 24 f time dissolve is baked into S4-05 (cuts_b.s4_05). H6 into H7 is the rewind (baked).
TRANSITIONS = [
    ('S1-08', 'S2-01', 'XD', 8),
    ('S2-05', 'S2-10', 'BLEACH', 12),   # out 5 f up to pale light, in 7 f down from it; the pictures never overlap
    ('S4-05', 'S5-01', 'LUMA', 20),
    ('S5-16', 'S6-01', 'XD', 14),
    ('S7-05', 'S7-06', 'BLEACH', 10),   # out 4 f, in 6 f
    ('S7-13', 'S8-01', 'XD', 12),
]
# FIN vignette per look. Memory cuts already carry build_C.grey()'s own 0.35 vignette, so FIN adds only 0.06 there
# (about 0.40 in total, the plan's memory value); move to 0.40 when those cuts use motion.memory() without one.
LOOK = {'day': 0.14, 'night': 0.24, 'memory': 0.06}
MEMORY = {'S7-06', 'S7-07', 'S7-08', 'S7-09'}
def look(cid):
    if cid in MEMORY: return 'memory'
    if cid.startswith(('S1', 'S2', 'S3', 'S4')) or cid == 'H7': return 'day'  # H7 is the morning calendar: one move with S1-01
    return 'night'  # hook (the night kitchen), S5 to S8
GRAIN_SIGMA = 2.2
PALE = np.array([252, 248, 240], np.float32)


# ------------------------------------------------------------------ reading clips
def nframes(path):
    r = subprocess.run(['ffprobe', '-v', 'error', '-count_frames', '-select_streams', 'v:0', '-show_entries', 'stream=nb_read_frames',
                        '-of', 'csv=p=0', path], capture_output=True, text=True).stdout.strip()
    return int(r) if r.isdigit() else None


class Clip:
    """Sequential RGB reader of one mp4 (decoded with its own colour tags). get(j) for j increasing; keeps the last
    frames so a short look back works; past the end it holds the last frame."""
    def __init__(self, path):
        self.path = path; self.n = nframes(path) if path and os.path.exists(path) else 0
        self.p = None; self.pos = 0; self.buf = {}; self.last = None
    def _open(self):
        self.p = subprocess.Popen(['ffmpeg', '-v', 'error', '-i', self.path, '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', '%dx%d' % (W, H), '-'],
                                  stdout=subprocess.PIPE, stderr=subprocess.DEVNULL)
    def get(self, j):
        if self.n == 0: return None
        j = min(max(j, 0), self.n - 1)
        if j in self.buf: return self.buf[j]
        if self.p is None: self._open()
        while self.pos <= j:
            raw = self.p.stdout.read(W * H * 3)
            if len(raw) < W * H * 3: self.n = self.pos; return self.last
            fr = np.frombuffer(raw, np.uint8).reshape(H, W, 3)
            self.buf[self.pos] = fr; self.last = fr; self.pos += 1
            for k in [k for k in self.buf if k < self.pos - 40]: del self.buf[k]
        return self.buf.get(j, self.last)
    def close(self):
        if self.p: self.p.kill(); self.p.stdout.close(); self.p.wait()


class CutSource:
    """Frames of one cut on the film grid: j in [-HANDLE, n + HANDLE). Inside [0, n): out.mp4 conformed to v5 (trim, or
    hold the last frame). Outside: the handle files if they exist and match the clip, else the held first/last frame."""
    def __init__(self, cid, n, report):
        d = os.path.join(CUTS, cid); self.cid, self.n = cid, n
        self.main = Clip(os.path.join(d, 'out.mp4'))
        self.hin = Clip(os.path.join(d, 'handle_in.mp4')) if os.path.exists(os.path.join(d, 'handle_in.mp4')) else None
        self.hout = Clip(os.path.join(d, 'handle_out.mp4')) if os.path.exists(os.path.join(d, 'handle_out.mp4')) else None
        man = os.path.join(CUTS, 'handles.json')
        rec = json.load(open(man)).get(cid, {}) if os.path.exists(man) else {}
        ok = rec.get('out_frames') == self.main.n == n and abs(rec.get('out_mtime', -1) - os.path.getmtime(os.path.join(d, 'out.mp4'))) < 1e-3 \
            if self.main.n else False
        self.stale_handles = bool(rec) and not ok and self.hin is not None
        if not ok: self.hin = self.hout = None
        st = 'OK' if self.main.n == n else ('MISSING (black)' if self.main.n == 0 else
             ('TRIMMED %d -> %d' % (self.main.n, n) if self.main.n > n else 'HELD last frame %d -> %d' % (self.main.n, n)))
        report.append((cid, n, self.main.n, st, 'handles' if self.hin else ('STALE handles ignored (re-run handles.py)' if self.stale_handles else '')))
    def get(self, j):
        if j < 0:
            if self.hin and self.hin.n: return self.hin.get(HANDLE + j)
            j = 0
        elif j >= self.n:
            if self.hout and self.hout.n: return self.hout.get(j - self.n)
            j = self.n - 1
        fr = self.main.get(j)
        return np.zeros((H, W, 3), np.uint8) if fr is None else fr
    def close(self):
        for c in (self.main, self.hin, self.hout):
            if c: c.close()


# ------------------------------------------------------------------ joins
def luma_reveal(a, b, p, soft=0.35):
    """LUMA: the incoming picture's darkest parts arrive first. p 0..1."""
    Lb = (b.astype(np.float32) @ np.array([0.299, 0.587, 0.114], np.float32)) / 255.0
    Lb = M.blur(Lb, 2.0)
    al = np.clip((p * (1 + soft) - Lb) / soft, 0, 1)[..., None]
    return a.astype(np.float32) * (1 - al) + b.astype(np.float32) * al


def bleach(fr, u):
    """Exposure up toward pale warm light; u 0..1 (1 = fully pale)."""
    e = M.ease(u)
    x = fr.astype(np.float32) * (1 + 0.8 * e)
    return np.clip(x, 0, 255) * (1 - 0.92 * e) + PALE * 0.92 * e


# ------------------------------------------------------------------ finish
class Fin:
    def __init__(self):
        rng = np.random.default_rng(2026)
        self.tiles = [rng.normal(0, GRAIN_SIGMA, (H, W, 1)).astype(np.float32) for _ in range(8)]
        yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
        self.R = ((((xx / W - 0.5) ** 2 + (yy / H - 0.5) ** 2) / 0.5) ** 1.25)[..., None]  # same shape as motion.vignette_map
    def __call__(self, fr, g, vig):
        x = fr.astype(np.float32) * (1 - vig * self.R)
        x = x + self.tiles[int(M._hash(g // 2, 11.0) * 8) % 8]  # a new tile every 2 frames, luminance only
        return x


# ------------------------------------------------------------------ main
def main():
    a = sys.argv[1:]
    def opt(k, d=None): return a[a.index(k) + 1] if k in a else d
    T = M.tl(); cuts = T['cuts']
    rng = opt('--range')
    if rng:
        c0, c1 = rng.split(':'); ids = [c['id'] for c in cuts]; cuts = cuts[ids.index(c0):ids.index(c1) + 1]
    out = opt('--out', os.path.join(FILM, 'render', 'motion-assembly.mp4'))
    fin = None if '--no-fin' in a else Fin()
    # the grid
    acc = cuts[0]['start_frame']
    for c in cuts:
        assert c['start_frame'] == acc, 'v5 start_frame of %s is %d, sum of frames gives %d' % (c['id'], c['start_frame'], acc)
        acc += c['frames']
    g0, g1 = cuts[0]['start_frame'], acc
    full = not rng
    tail = int(round(T['tail_after_picture'] * FPS)) if full else 0
    if full: assert acc == round(T['picture_end'] * FPS), (acc, T['picture_end'])
    report = []
    trans = {}
    ids = [c['id'] for c in cuts]
    for (o, i, kind, k) in TRANSITIONS:
        if o in ids and i in ids and ids.index(i) == ids.index(o) + 1: trans[o] = (i, kind, k)
    # encoder
    cmd = ['ffmpeg', '-y', '-v', 'error', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', '%dx%d' % (W, H), '-r', str(FPS), '-i', '-']
    if '--no-audio' not in a:
        cmd += ['-ss', '%.4f' % (g0 / FPS), '-t', '%.4f' % ((g1 - g0 + tail) / FPS), '-i', os.path.join(FILM, 'audio', T['audio'])]
    cmd += ['-map', '0:v'] + ([] if '--no-audio' in a else ['-map', '1:a', '-c:a', 'aac', '-b:a', '256k', '-ar', '48000', '-af', 'apad'])
    cmd += ['-t', '%.6f' % ((g1 - g0 + tail) / FPS)]  # exact picture length (not -shortest: AAC frames would cut a video frame)
    cmd += ['-vf', 'scale=out_color_matrix=bt709:out_range=tv,format=yuv420p', '-c:v', 'libx264', '-crf', '14', '-preset', 'medium',
            '-color_primaries', 'bt709', '-color_trc', 'bt709', '-colorspace', 'bt709', '-movflags', '+faststart', out]
    enc = None if '--report-only' in a else subprocess.Popen(cmd, stdin=subprocess.PIPE)
    srcs = {}
    def src(idx):
        c = cuts[idx]
        if c['id'] not in srcs: srcs[c['id']] = CutSource(c['id'], c['frames'], report)
        return srcs[c['id']]
    tlog = []
    written = 0
    for idx, c in enumerate(cuts):
        s = src(idx); n = c['frames']; cid = c['id']
        prev = trans.get(cuts[idx - 1]['id']) if idx > 0 else None
        nxt = trans.get(cid)
        if nxt: tlog.append('%s -> %s %s %d f%s' % (cid, nxt[0], nxt[1], nxt[2], '' if nxt[1] == 'BLEACH' or (s.hout and src(idx + 1).hin) else
                                                   ' (no matching handles: over held frames)'))
        if enc is None:
            if nxt: src(idx + 1)
            continue
        for j in range(n):
            g = c['start_frame'] + j
            fr = s.get(j).astype(np.float32); vig = LOOK[look(cid)]
            # joins: outgoing part (end of this cut) and incoming part (start of this cut)
            if nxt and nxt[1] in ('XD', 'LUMA') and j >= n - nxt[2] // 2:
                inc = src(idx + 1); k = nxt[2]; jj = j - n          # frames before the cut (negative)
                u = (j - (n - k // 2) + 0.5) / k
                b = inc.get(jj).astype(np.float32)
                fr = fr * (1 - u) + b * u if nxt[1] == 'XD' else luma_reveal(fr, b, u)  # plain dissolve: linear, half-way on the cut
                vig = vig * (1 - u) + LOOK[look(nxt[0])] * u
            if prev and prev[1] in ('XD', 'LUMA') and j < prev[2] - prev[2] // 2:
                out_s = src(idx - 1); k = prev[2]; pn = cuts[idx - 1]['frames']
                u = (k // 2 + j + 0.5) / k
                o = out_s.get(pn + j).astype(np.float32)
                fr = o * (1 - u) + fr * u if prev[1] == 'XD' else luma_reveal(o, fr, u)
                vig = LOOK[look(cuts[idx - 1]['id'])] * (1 - u) + vig * u
            if nxt and nxt[1] == 'BLEACH':
                ko = 5 if nxt[2] >= 12 else 4
                if j >= n - ko: fr = bleach(fr, (j - (n - ko) + 1) / ko)
            if prev and prev[1] == 'BLEACH':
                ki = prev[2] - (5 if prev[2] >= 12 else 4)
                if j < ki: fr = bleach(fr, 1 - (j + 1) / (ki + 1))
            if fin: fr = fin(fr, g, vig)
            enc.stdin.write(np.clip(fr, 0, 255).astype(np.uint8).tobytes()); written += 1
        if idx > 0 and cuts[idx - 1]['id'] in srcs: srcs.pop(cuts[idx - 1]['id']).close()
    if enc is not None:
        black = np.zeros((H, W, 3), np.uint8).tobytes()
        for _ in range(tail): enc.stdin.write(black); written += 1
        enc.stdin.close(); enc.wait()
    for s in srcs.values(): s.close()
    # report
    rp = os.path.splitext(out)[0] + '.md'
    L = ['# Assembly report: %s' % os.path.basename(out), '',
         'timeline.json v5 (%s), cuts %s to %s, film frames %d to %d (+%d black tail), %d frames written. FIN: %s.' %
         (T['audio'], cuts[0]['id'], cuts[-1]['id'], g0, g1, tail, written, 'grain sigma %.1f, vignette %s' % (GRAIN_SIGMA, LOOK) if fin else 'off'), '',
         '## Joins', ''] + ['- ' + t for t in tlog] + ['', '## Cuts (v5 frames vs out.mp4)', '', 'cut | v5 | built | conform | handles', '---|---|---|---|---']
    L += ['%s | %d | %s | %s | %s' % r for r in report]
    open(rp, 'w').write('\n'.join(L) + '\n')
    print('wrote', out if enc else '(report only)', rp, written, 'frames')


if __name__ == '__main__':
    main()
