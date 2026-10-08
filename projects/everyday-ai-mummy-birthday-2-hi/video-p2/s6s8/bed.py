# The reel-wide bed for S6, S7 v6 and S8 (STORY v7): the same two files S1..S5 play (strings "Unraveling", Scott Buckley,
# CC BY 4.0; piano "Sad Trio", Kevin MacLeod, CC BY 4.0), continued from a FILE POSITION, S1's own gains, per-layer
# sine-shaped level curves (dB, OFF = truly silent). Run from the P2 project root (the scene music.py files import it).
# Positions (every scene ends where the next one continues):
#   P5END  = where S5 v2 leaves the bed (the S1..S5 chain unchanged: S1_DUR 29.70 is the S1 v12 offset constant, S2 11.90
#            is v6's length: S2 v7 is the same bed shifted so it still ends there)
#   S6     starts at P5END (continues S5; its music STOPS dead at 5.50)
#   S8     starts at P9 - S8_DUR, so S9 v3 (whose music.py continues at P5END + S7 v5's 1544/30) is untouched
#   S7 v6  starts at S8's start - S7 v6's render length (silent from S6 5.50 to S7 2.90, so the jump is never heard)
import os, re, subprocess, sys, wave, math, numpy as np
SR = 48000; M = "../everyday-ai-mummy-birthday-hi/media/music/candidates"; OFF = -60.0
S1_DUR, TAIL_DB = 29.70, 5.0
S1_LAYERS = [("unraveling.mp3", 35.62, 15.37, -29.3, 1.5, 1.5), ("sad-trio.mp3", 36.99, 18.69, -28.8, 1.2, 1.5)]
S2_DUR = float(re.search(r'DUR = "s2", ([0-9.]+)', open("video-p2/s2/make_s2.py").read()).group(1))   # v6 11.90 (see above)
S3_DUR = float(subprocess.run(["python3", "video-p2/s3/make_s3.py", "--dur"], capture_output=True, text=True, check=True).stdout)
S4_DUR, S5_DUR, S7V5_DUR = 23.30, 617 / 30, 1544 / 30
S8_DUR = float(os.environ.get("S8_DUR") or (subprocess.run(["python3", "video-p2/s8/make_s8v2.py", "--dur"], capture_output=True, text=True, check=True).stdout if os.path.exists("video-p2/s8/make_s8v2.py") else "4.00"))   # live (2026-10-08, version four)   # S8 v2 (card section, 2026-10-08): 6.00
def frames(d): return math.ceil(d * 30 - 1e-6) / 30          # hyperframes renders ceil(DUR * 30) frames (51.45 -> 1544)
S7_MAKE = os.environ.get("S7_MAKE", next(f for f in ("video-p2/s7/make_s7v9.py", "video-p2/s7/make_s7v8.py", "video-p2/s7/make_s7v7.py", "video-p2/s7/make_s7v6.py") if os.path.exists(f)))   # the S7 version in the reel
S7V6_DUR = frames(float(subprocess.run(["python3", S7_MAKE, "--dur"], capture_output=True, text=True).stdout or 47.95))   # (name kept: the CURRENT S7's length)
PRE = 0.05

def dec(f, off, dur):
    pre = min(PRE, off)
    r = subprocess.run(["ffmpeg", "-v", "error", "-ss", f"{off - pre:.4f}", "-t", f"{dur + pre:.3f}", "-i", f, "-ac", "2", "-ar", str(SR), "-f", "f32le", "-"], capture_output=True, check=True)
    return np.frombuffer(r.stdout, "<f4").reshape(-1, 2).astype(np.float64)[int(round(pre * SR)):]

def lufs(x):
    r = subprocess.run(["ffmpeg", "-hide_banner", "-f", "f32le", "-ar", str(SR), "-ac", "2", "-i", "-", "-af", "ebur128", "-f", "null", "-"], input=x.astype("<f4").tobytes(), capture_output=True)
    return float([l for l in r.stderr.decode().split("\n") if l.strip().startswith("I:")][-1].split()[1])

def curve(pts, t):
    out = np.full_like(t, pts[-1][1])
    for (a, da), (b, db) in zip(pts[:-1], pts[1:]):
        m = (t >= a) & (t <= b); u = (t[m] - a) / max(b - a, 1e-9); out[m] = da + (db - da) * (1 - np.cos(np.pi * u)) / 2
    return out

def eqp(t0, total, lev, t_from, t_to, out=True, n=24):
    """equal-power (cosine amplitude) fade as dB points: the whole fade runs t0 .. t0 + total; this returns the piece between
    t_from and t_to (a fade can span a scene join: each scene takes its own piece, the join is seamless)"""
    import math
    pts = []
    for k in range(n + 1):
        t = t_from + (t_to - t_from) * k / n; u = min(max((t - t0) / total, 0.0), 1.0)
        a = math.cos(math.pi / 2 * u) if out else math.sin(math.pi / 2 * u)
        pts.append((round(t, 4), max(OFF, lev + 20 * math.log10(max(a, 1e-6)))))
    return pts

def since_s1(f):
    """file position (s) S1's segment ends at, per layer"""
    for n, off, t0, *_ in S1_LAYERS:
        if n == f: return off + (S1_DUR - t0)

sys.path.insert(0, "video-p2"); import bedpos
def p5end(f): return bedpos.p5end(f)   # PINNED (bedpos.py, 2026-10-07): S4 start fixed + S4 + S5 v3 (live)
def start_pos(scene, f):
    if scene == "s6": return p5end(f)
    s8 = p5end(f) + S7V5_DUR - S8_DUR
    return s8 if scene == "s8" else s8 - S7V6_DUR

def render(scene, dur, ease, out_wav, join=False, cut=None, rider=None):
    """rider (2026-10-07, optional): (target_db_points [(t, dBFS)], window s, max dB) pulls the eased bed's moving RMS toward
    the targets (S5 v3's method, s5/music_v3.py), so the source's own bars cannot sink or surge the level; None = off"""
    """ease: {file: [(t, dB), ...]}; cut: hard stop time (10 ms declick, silence after). join: 5 ms pre-roll, no end guard."""
    xf = 0.005 if join else 0.0; nx = int(round(xf * SR)); n = int(round(dur * SR)) + nx
    t = np.arange(n) / SR - xf; out = np.zeros((n, 2))
    for f, off, t0, target, fin, fout in S1_LAYERS:
        seg = dec(f"{M}/{f}", off, S1_DUR - t0)
        fi = int(fin * SR); seg[:fi] *= (np.sin(np.linspace(0, np.pi / 2, fi)) ** 2)[:, None]
        fo = int(fout * SR); seg[-fo:] *= (np.cos(np.linspace(0, np.pi / 2, fo)) ** 2)[:, None]
        g = 10 ** ((target - lufs(seg)) / 20) * 10 ** (TAIL_DB / 20)
        pos = start_pos(scene, f); cont = np.zeros((n, 2)); c = dec(f"{M}/{f}", pos - xf, dur + xf)[:n]; cont[:len(c)] = c
        db = curve(ease[f], np.maximum(t, 0)); gain = 10 ** (db / 20); gain[db <= OFF + 0.01] = 0.0
        out += cont * g * gain[:, None]
        print(f"{scene} {f}: from file {pos:.3f} s")
    if rider is not None:
        pts, win, mx = rider
        p_ = (out ** 2).mean(1); hop = SR // 100; kk = len(p_) // hop; pm = p_[:kk * hop].reshape(kk, hop).mean(1)
        w_ = max(1, int(win * 100)); Lm = 10 * np.log10(np.convolve(pm, np.ones(w_) / w_, "same") + 1e-12)
        Lr = np.interp(np.arange(n) / SR, (np.arange(kk) + 0.5) / 100, Lm)
        Tr = curve(pts, np.maximum(t, 0)); cr = np.clip(Tr - Lr, -mx, mx)
        cr = np.convolve(cr, np.ones(int(0.5 * SR)) / int(0.5 * SR), "same"); cr -= cr[nx] * np.clip(1 - np.maximum(t, 0) / 1.0, 0, 1)
        out *= (10 ** (cr / 20))[:, None]; print(f"{scene} rider: {cr.min():+.1f} to {cr.max():+.1f} dB")
    if cut is not None:
        k = int(round((cut + xf) * SR)); d = int(0.01 * SR); out[k:k + d] *= np.linspace(1, 0, d)[:, None]; out[k + d:] = 0
    if not join: k = int(0.01 * SR); out[-k:] *= np.linspace(1, 0, k)[:, None]
    with wave.open(out_wav, "wb") as o:
        o.setnchannels(2); o.setsampwidth(2); o.setframerate(SR); o.writeframes((np.clip(out, -1, 1) * 32767).astype("<i2").tobytes())
    print(out_wav, f"{dur:.3f} s")
