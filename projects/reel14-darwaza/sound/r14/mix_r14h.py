"""Reel 14 Darwaza r14h sound (BUILD-R14H-FINAL-BRIEF.md 1c): scene 8's new shoe beat (director/R14-S8-PLAN.md,
LIFT / POLISH / SET, 7.8 s instead of 3.3 s) opens a 4.5 s (216000 samples, 135 frames) gap in sound/r14/reel-r14g.wav.

Picture (r14g frames): the old beat [2578, 2677) (99 f) becomes the new beat [2578, 2812) (234 f); gate f2677 -> f2812.
Sound, per stem, on the r14f stems (sound/r13/stems-flight scene/music, sound/r14/stems-r14f-voice.wav; that clock = r14g
before 124.0 s, the window here is 83-100 s):
  voice: silent from 84.3 to 89.4 (her line ends, "Suno!" starts): 4.5 s of silence inserted at 87.0 s.
  scene: the old scene sound is kept to 85.48 s (scene 7's room; the old cloth cue starts 85.65) and from 88.70 s on
         (the old lane J-cut, which starts 88.77) shifted +4.5 s; in between [85.48, 93.20) (new clock) the new beat:
         the hall room at dusk = the SAME source as the old scene-8 inside bed (fs-635732, the hook's hall room tone),
         new file positions (never looped), EQ-matched (1/6 octave) and level-matched to the old bed [86.25, 88.65];
         from shot 2 (door open) the birds settling outside (fs-562250, as the old gate bed) very low through the door;
         foley at the old scene-8 mix's levels (SPEECH-relative, scaled by the measured bed gain): a soft tin knock when
         the shoes clear the trunk rim (fs-787456 + a short low metallic ring), three cloth rubs (fs-154630 / fs-334219,
         three different file positions), two soft taps of the soles on the tile (fs-369889, two positions), a small
         scrape on the nudge (fs-371032); hall IR on all foley (old IR_HALL). Equal-power crossfades at both edges.
  music: the beat sits on one held Sa (~330 Hz, 86.1-89.3 s). Extended by two Sa-to-Sa repeats of different lengths
         (x1 + x2 = 4.5 s: no loop period) inserted at T_m, each join an equal-power 120 ms crossfade, picked by the
         best spectral + level match inside the held note; everything after T_m shifted +4.5 s with the picture.
The mix: r13's glue + limiter chain (mix_r14f.py) on [83, 100] new-clock (pre-roll), copied into the result only in
[W0, W1 + 4.5] with 20 ms blends; outside: r14g samples (before) and r14g shifted by 216000 samples (after): PCM proof.
Run (from projects/reel14-darwaza): ../../.venv-voice/bin/python sound/r14/mix_r14h.py
"""
import json, subprocess, sys
from pathlib import Path
import numpy as np, soundfile as sf
from scipy.signal import welch, firwin2, fftconvolve

sys.path.insert(0, "sound/r10")
from lib10 import load, lp, hp, db, rms, fade, make_ir, wet, drift, SPEECH  # noqa: E402

SR, FPS = 48000, 30
R13 = Path("sound/r13"); D = Path("sound/r14"); HS = "sound/hook/src/"
def rd(p): return sf.read(p, always_2d=True)[0]
def i_(t): return int(round(t * SR))

GAP = 4.5; NG = i_(GAP)                                        # 216000 = 135 frames
B0 = 2578 / FPS                                                 # new beat start (85.9333)
def bt(f): return B0 + f / FPS                                  # beat frame -> new-clock seconds
EV = dict(knock=25, rub1=60, rub2=72, rub3=84, tap1=156, tap2=159, scrape=169)

S_OUT, S_IN = 85.48, 88.70                                      # scene: old kept to S_OUT, from S_IN (+4.5) on
XF = 0.14                                                       # edge crossfades (equal power)
V_INS = 87.0                                                    # voice: silence inserted here
W0, W1 = 85.0, 89.35                                            # window, OLD clock (new clock: W0 .. W1 + 4.5)
A0, A1 = W0 - 6.0, W1 + GAP + 4.0                               # processing span (new clock)

scene, music = (rd(R13 / f"stems-flight/{k}.wav") for k in ("scene", "music"))
voice = rd(D / "stems-r14f-voice.wav")
ref = rd(D / "reel-r14g.wav")


def eqpow(n):
    u = np.linspace(0, 1, n); return np.cos(u * np.pi / 2), np.sin(u * np.pi / 2)


# ---------------- voice: silence inserted ----------------
k = i_(V_INS)
assert np.abs(voice[k - i_(0.5):k + i_(0.5)]).max() < 1e-6, "voice not silent at the insert"
voice_n = np.concatenate([voice[:k], np.zeros((NG, 2)), voice[k:]])

# ---------------- music: two Sa-to-Sa repeats ----------------
mm = music.mean(1)
def spec(c, w=i_(0.12)):
    x = mm[c - w // 2:c + w // 2] * np.hanning(w); return np.log(np.abs(np.fft.rfft(x))[:2400] + 1e-6)
def lvl(c, w=i_(0.08)): return 20 * np.log10(np.sqrt(np.mean(mm[c - w // 2:c + w // 2] ** 2)) + 1e-9)
best = None
for Tm in np.arange(88.45, 89.20, 0.01):
    for x1 in np.arange(1.70, 2.81, 0.01):
        x2 = GAP - x1
        if not (1.7 <= x2 <= 2.8) or abs(x1 - x2) < 0.6 or Tm - max(x1, x2) < 86.2:
            continue
        c = i_(Tm); s1 = spec(c)
        cost = 0
        for x in (x1, x2):
            cc = i_(Tm - x)
            cost += np.mean((s1 - spec(cc)) ** 2) + 0.15 * abs(lvl(c) - lvl(cc))
        if best is None or cost < best[0]:
            best = (cost, round(Tm, 3), round(x1, 3), round(x2, 3))
_, TM, X1, X2 = best
c = i_(TM); n1, n2 = i_(X1), NG - i_(X1)
fo, fi = eqpow(i_(0.12))
# build with explicit overlap-add (the sources run past the seam, so each crossfade has real material on both sides)
music_n = np.zeros((len(music) + NG, 2))
h = len(fo) // 2
music_n[:c + h] += music[:c + h] * np.r_[np.ones(c - h), fo][:, None]               # original up to T_m, fade out
o = c                                                                                 # copy 1: [T_m - x1, T_m)
seg1 = music[c - n1 - h:c + h]
w1 = np.r_[fi, np.ones(len(seg1) - 2 * len(fo)), fo][:, None]
music_n[o - h:o + n1 + h] += seg1 * w1
o2 = c + n1                                                                           # copy 2: [T_m - x2, T_m)
seg2 = music[c - n2 - h:c + h]
w2 = np.r_[fi, np.ones(len(seg2) - 2 * len(fo)), fo][:, None]
music_n[o2 - h:o2 + n2 + h] += seg2 * w2
o3 = c + NG                                                                           # the rest, from T_m, shifted
rest = music[c - h:]
music_n[o3 - h:o3 - h + len(rest)] += rest * np.r_[fi, np.ones(len(rest) - len(fi))][:, None]

# ---------------- scene: the new beat ----------------
NS = len(scene) + NG
tN = np.arange(NS) / SR
scene_n = np.zeros((NS, 2))
a_out = i_(S_OUT); nx = i_(XF); fo_s, fi_s = eqpow(nx)
scene_n[:a_out] = scene[:a_out]
scene_n[a_out:a_out + nx] += scene[a_out:a_out + nx] * fo_s[:, None]
b_in = i_(S_IN); b_new = b_in + NG                                                    # old S_IN lands at new S_IN + 4.5
scene_n[b_new - nx:b_new] += scene[b_in - nx:b_in] * fi_s[:, None]
scene_n[b_new:] = scene[b_in:]
N0, N1 = a_out, b_new                                                                 # the new content, new clock
LEN = N1 - N0

# hall bed: fs-635732 at new positions, EQ + level matched to the old inside bed
tgt = scene[i_(86.25):i_(88.65)]
def eqmatch(src, target):
    out = np.zeros_like(src)
    for ch in range(2):
        f, Ps = welch(src[:, ch], SR, nperseg=8192); _, Pt = welch(target[:, ch], SR, nperseg=8192)
        g = np.sqrt((Pt + 1e-20) / (Ps + 1e-20))
        lf = np.log2(np.maximum(f, 20)); gs = np.empty_like(g)
        for j in range(len(f)):                                                       # 1/6 octave smoothing
            m_ = np.abs(lf - lf[j]) <= 1 / 12; gs[j] = np.exp(np.mean(np.log(g[m_])))
        gs[f < 30] = gs[np.argmax(f >= 30)]; gs[f > 16000] = gs[np.argmax(f >= 16000)]
        fir = firwin2(4097, f / (SR / 2), gs)
        out[:, ch] = fftconvolve(src[:, ch], fir, mode="same")
    return out
L_ = LEN
rl = load(HS + "fs-635732_612689.mp3", 24.4, L_ / SR + 0.1)[:L_]
rr = load(HS + "fs-635732_612689.mp3", 46.1, L_ / SR + 0.1)[:L_]
bed = np.stack([rl * drift(L_, 1.2, 1.9, 91), rr * drift(L_, 1.2, 2.1, 92)], 1)
bed = eqmatch(bed, tgt)
G_BED = 20 * np.log10(rms(tgt) / rms(bed))
bed *= db(G_BED)
G = 20 * np.log10(rms(tgt)) - (SPEECH - 36)                    # old scene-8 bed was SPEECH-36: the gain to this stem
env = np.ones(L_); env[:nx] = fi_s; env[-nx:] = fo_s
scene_n[N0:N1] += bed * env[:, None]                           # fades in under the old fade out, out under the J-cut

# birds outside through the open door, from shot 2 (beat f54), very low, up into the J-cut
bl = hp(lp(load(HS + "fs-562250_2674794.mp3", 120.0, LEN / SR + 0.2), 8000), 1500)[:LEN]
br = hp(lp(load(HS + "fs-562250_2674794.mp3", 139.5, LEN / SR + 0.2), 8000), 1500)[:LEN]
tl = tN[N0:N1]
benv = np.interp(tl, [bt(54), bt(72), bt(200), bt(232)], [0, 1, 1, 1.4]) * db(G + SPEECH - 33 - 8)
scene_n[N0:N1, 0] += bl / rms(bl) * benv; scene_n[N0:N1, 1] += br / rms(br) * benv

# foley
IR_HALL = make_ir(0.45, 0.8, 6500, 81)
fx = np.zeros((NS, 2))
def put(x, t, pan=0.0):
    a = (pan + 1) * np.pi / 4; i0 = i_(t); n = min(len(x), NS - i0)
    fx[i0:i0 + n, 0] += x[:n] * np.cos(a); fx[i0:i0 + n, 1] += x[:n] * np.sin(a)
kn = load(HS + "fs-787456_15709975.mp3", 0.0, 0.5)
kn = fade(hp(kn, 250), 0.002, 0.15)
tt = np.arange(i_(0.35)) / SR
ring = sum(a * np.sin(2 * np.pi * f * tt) for f, a in ((612, 1.0), (1489, 0.55), (2711, 0.3))) * np.exp(-tt / 0.07)
kn = kn / np.abs(kn).max(); ring = ring / np.abs(ring).max() * db(-12)
kk = np.zeros(max(len(kn), len(ring))); kk[:len(kn)] += kn; kk[:len(ring)] += ring
kk = kk / np.abs(kk).max() * db(G + SPEECH - 10)
put(kk + wet(kk, IR_HALL, -14), bt(EV["knock"]) - 0.01, 0.1)
for j, (src, pos, f0) in enumerate(((HS + "fs-154630_2592500.mp3", 2.10, 0), ("sound/s2/src/fs-334219_4290188.mp3", 0.40, 0),
                                    (HS + "fs-154630_2592500.mp3", 3.05, 0))):
    cl = fade(hp(load(src, pos, 0.36), 900), 0.04, 0.14)
    cl = cl / rms(cl) * db(G + SPEECH - 26 - 2 * (j == 1))
    put(cl + wet(cl, IR_HALL, -18), bt(EV[f"rub{j + 1}"]) - 0.02, -0.05)
for t_, pos, g in ((EV["tap1"], 6.70, 0.0), (EV["tap2"], 5.92, -2.0)):
    tp = fade(hp(load(HS + "fs-369889_1480854.mp3", pos, 0.25), 400), 0.003, 0.1)
    tp = tp / np.abs(tp).max() * db(G + SPEECH - 4 + g)
    put(tp + wet(tp, IR_HALL, -14), bt(t_) - 0.005, -0.15)
sc = fade(hp(lp(load(HS + "fs-371032_4541240.mp3", 0.6, 0.28), 6000), 300), 0.02, 0.1)
sc = sc / rms(sc) * db(G + SPEECH - 30)
put(sc + wet(sc, IR_HALL, -18), bt(EV["scrape"]), -0.15)
scene_n += fx

# ---------------- the chain (mix_r14f.py) on the window ----------------
def chain(S, a0, a1, tag):
    tmp = D / f"_h{tag}"; tmp.mkdir(exist_ok=True)
    x = S[a0:a1]
    sf.write(tmp / "pre.wav", x, SR, subtype="FLOAT")
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(tmp / "pre.wav"), "-af",
                    "acompressor=threshold=%f:ratio=2:attack=10:release=100:knee=2:makeup=1:detection=peak" % db(-9.0),
                    "-c:a", "pcm_f32le", str(tmp / "glue.wav")], check=True)
    gl = rd(tmp / "glue.wav"); gl = np.pad(gl, ((0, max(0, len(x) - len(gl))), (0, 0)))[:len(x)]
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(tmp / "glue.wav"), "-af",
                    "aresample=192000,alimiter=limit=0.8035:attack=1:release=150:asc=1:level=0:latency=1,aresample=48000",
                    "-c:a", "pcm_s24le", str(tmp / "lim.wav")], check=True)
    y = rd(tmp / "lim.wav")[:len(x)]
    for f in tmp.iterdir(): f.unlink()
    tmp.rmdir()
    return y


n = min(len(voice), len(scene), len(music))
a0, a1 = i_(A0), i_(A1)
y_old = chain(scene[:n] + music[:n] + voice[:n], a0, i_(A1 - GAP), "o")             # chain check on the old clock
y_new = chain(scene_n[:n + NG] + music_n[:n + NG] + voice_n[:n + NG], a0, a1, "n")
def rdb(x): return 20 * np.log10(np.sqrt(np.mean(x ** 2)) + 1e-12)
cs = slice(i_(W0) - a0, i_(S_OUT) - a0)
chain_check = rdb(y_old[cs] - ref[a0:i_(A1 - GAP)][cs]) - rdb(ref[a0:i_(A1 - GAP)][cs])

w0, w1 = i_(W0), i_(W1) + NG                                   # new clock
out = np.concatenate([ref[:i_(W1)], np.zeros((NG, 2)), ref[i_(W1):]])                # r14g, the gap opened at W1
fx_ = i_(0.02)
bl_ = np.ones(w1 - w0); bl_[:fx_] = np.linspace(0, 1, fx_); bl_[-fx_:] = np.linspace(1, 0, fx_)
base = out[w0:w1].copy()
out[w0:w1] = base * (1 - bl_[:, None]) + y_new[w0 - a0:w1 - a0] * bl_[:, None]
sf.write(D / "reel-r14h.wav", out, SR, subtype="PCM_24")
sf.write(D / "stems-r14h-scene.wav", scene_n.astype(np.float32), SR, subtype="FLOAT")
sf.write(D / "stems-r14h-music.wav", music_n.astype(np.float32), SR, subtype="FLOAT")
sf.write(D / "stems-r14h-voice.wav", voice_n.astype(np.float32), SR, subtype="FLOAT")

# proofs (24-bit ints)
A = sf.read(D / "reel-r14g.wav", dtype="int32")[0].astype(np.int64); B = sf.read(D / "reel-r14h.wav", dtype="int32")[0]
before = int(np.abs(A[:w0] - B[:w0]).max())
after = int(np.abs(A[i_(W1):] - B[w1:]).max())
# the voice relative to picture: every voiced sample after the gap is the old one shifted by NG
vk = np.abs(voice).max(1) > 1e-4
v_after_ok = bool(np.array_equal(voice_n[i_(W1) + NG:][:len(voice) - i_(W1)], voice[i_(W1):]))


def lufs(path):
    r = subprocess.run(["ffmpeg", "-nostats", "-i", str(path), "-af", "ebur128=peak=true", "-f", "null", "-"],
                       capture_output=True, text=True).stderr
    tl = r[r.rfind("Summary:"):]
    return float(tl.split("I:")[1].split("LUFS")[0]), float(tl.split("Peak:")[1].split("dBFS")[0])


I, TP = lufs(D / "reel-r14h.wav")
log = dict(gap_s=GAP, gap_samples=NG, beat_new=[round(B0, 4), round(bt(234), 4)], window_old=[W0, W1],
           window_new=[W0, W1 + GAP], scene=dict(old_kept_to=S_OUT, old_from=S_IN, new_from=S_IN + GAP,
           bed_gain_db=round(G_BED, 2), stem_gain_vs_scene8=round(float(G), 2),
           events_s={k_: round(bt(v), 3) for k_, v in EV.items()}),
           music=dict(T_m=TM, x1=X1, x2=X2, cost=round(float(best[0]), 3), xfade_ms=120), voice_insert=V_INS,
           chain_old_vs_r14g_db=round(float(chain_check), 1),
           pcm_proof=dict(max_abs_diff_before_int24=before, max_abs_diff_after_shifted_int24=after,
                          voice_after_gap_identical_shifted=v_after_ok),
           lufs=I, true_peak_dbtp=TP, length_s=round(len(out) / SR, 4))
json.dump(log, open(D / "reel-r14h.json", "w"), indent=1)
print(json.dumps(log, indent=1))
