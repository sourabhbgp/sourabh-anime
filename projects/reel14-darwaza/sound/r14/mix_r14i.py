"""Reel 14 Darwaza r14i sound (CUT-R14I-BRIEF.md, plan video/r14/CUT-R14I-PLAN.md): the opening loses 479 frames.

Picture (r14h frames kept): [0,500) [528,553) [881,1235) [1276,1306) [1327,1496) [1557,end). Cuts on the new clock at
f500 (R1, 28 f), f525 (R2, 328 f), f879 (R3, 41 f), f909 (R4, 21 f), f1078 (R5, 61 f).

Every stem is rebuilt as old samples with a piecewise shift (old = new + shift), equal-power crossfades at each join:
  voice: shifts = the picture's, joins in silence; "Mummy, flight chhoot jayegi!" (old 16.30-18.32) zeroed first (it
         sits on the kept shoes; its exchange is cut). Every kept line keeps its exact offset to the picture.
  scene: picture shifts, crossfades in the beds (R1 0.25 s early, R3 a 0.3 s J-cut so the jet leads, R4 the gust on
         the cut: the airport bed runs 12 frames early and ends on a 20 ms fade at the chair cut).
  music: three removals (356 f, 62 f, 61 f) at musically matched points (search: spectral + level match, onset
         penalty), each an equal-power 0.6 s crossfade.
Mix: r13's glue + limiter chain (mix_r14f/h) on new [CH0, CH1], copied into the result only in [P0, P1] with 20 ms
blends; outside: r14h samples (before) and r14h shifted by 479 frames (after). PCM proof on the 24-bit ints.
Run (from projects/reel14-darwaza): ../../.venv-voice/bin/python sound/r14/mix_r14i.py
"""
import json, subprocess
from pathlib import Path
import numpy as np, soundfile as sf

SR, FPS = 48000, 30
D = Path("sound/r14")
F = SR // FPS                                                  # 1600 samples a frame
def rd(p): return sf.read(p, always_2d=True)[0]
def i_(t): return int(round(t * SR))

scene, music, voice = (rd(D / f"stems-r14h-{k}.wav") for k in ("scene", "music", "voice"))
ref = rd(D / "reel-r14h.wav")
TOT = 479 * F                                                  # total removed

# ---------------- generic piecewise-shift editor ----------------
def edit(x, joins, n_out):
    """joins: [(centre_new_sample, shift_after_samples, xfade_samples)], sorted; shift starts at 0."""
    out = np.zeros((n_out, x.shape[1]))
    edges = [(-10 ** 9, 0, 0)] + list(joins) + [(10 ** 12, None, 0)]
    for k in range(len(edges) - 1):
        c0, sh, x0 = edges[k]
        c1, _, x1 = edges[k + 1]
        a = max(0, c0 - x0 // 2); b = min(n_out, c1 + x1 // 2)
        if b <= a:
            continue
        n = np.arange(a, b)
        w = np.ones(b - a)
        if x0:                                                   # fade in over [c0 - x0/2, c0 + x0/2)
            u = np.clip((n - (c0 - x0 // 2) + 0.5) / x0, 0, 1); w *= np.sin(u * np.pi / 2)
        if x1:                                                   # fade out over [c1 - x1/2, c1 + x1/2)
            u = np.clip((n - (c1 - x1 // 2) + 0.5) / x1, 0, 1); w *= np.cos(u * np.pi / 2)
        src = n + sh
        ok = (src >= 0) & (src < len(x))
        out[n[ok]] += x[src[ok]] * w[ok, None]
    return out


N_OUT = len(ref) - TOT
P = lambda f: f * F                                            # noqa: E731
# picture shifts (frames) after each cut, and the cuts' new-clock frames
CUTS = [(500, 28), (525, 356), (879, 397), (909, 418), (1078, 479)]

# ---------------- voice ----------------
v0 = voice.copy()
z0, z1 = i_(15.90), i_(18.43)
assert np.abs(v0[i_(14.0):z0]).max() < 1e-6 and np.abs(v0[i_(16.20):i_(16.25)]).max() < 1e-3
v0[z0:z1] = 0.0                                                # "Mummy, flight chhoot jayegi!" out
VJ = [(P(500), P(28), i_(0.02)), (P(525) - i_(0.20), P(356), i_(0.02)), (P(879), P(397), i_(0.02)),
      (P(909), P(418), i_(0.02)), (P(1078), P(479), i_(0.02))]
voice_n = edit(v0, VJ, N_OUT)
def vpk(x): return round(float(20 * np.log10(np.abs(x).max() + 1e-12)), 1)
voice_at_joins = [dict(new_s=round(c / SR, 3), pre_dbfs=vpk(v0[c - i_(0.1) + (VJ[k - 1][1] if k else 0):c + i_(0.1) + (VJ[k - 1][1] if k else 0)]),
                       post_dbfs=vpk(v0[c - i_(0.1) + sh:c + i_(0.1) + sh])) for k, (c, sh, _) in enumerate(VJ)]

# ---------------- scene ----------------
SJ = [(P(500) - i_(0.25), P(28), i_(0.12)),
      (P(525) - i_(0.05), P(356), i_(0.15)),
      (P(879) - i_(0.30), P(397), i_(0.30)),                   # J-cut: the jet's rumble leads the cut
      (P(909) - F, i_(43.80) - (P(909) - F), i_(0.03)),        # gust on the cut (old 43.80 at the new cut - 1 f)
      (P(987), P(418), i_(0.02)),                              # airport bed out, her room in, on the chair cut
      (P(1078), P(479), i_(0.15))]
scene_n = edit(scene, SJ, N_OUT)

# ---------------- music: matched removals ----------------
mm = music.mean(1)
NW = 8192
fr_ = np.fft.rfftfreq(NW, 1 / SR); band = (fr_ > 150) & (fr_ < 5000)
def spec(c):
    x = mm[c - NW // 2:c + NW // 2] * np.hanning(NW)
    return np.log(np.abs(np.fft.rfft(x))[band] + 1e-6)
def lvl(c, w=i_(0.1)): return 20 * np.log10(np.sqrt(np.mean(mm[c - w // 2:c + w // 2] ** 2)) + 1e-9)
HOP = 1024
flux_t = np.arange(NW, len(mm) - NW, HOP)
_S = np.array([np.abs(np.fft.rfft(mm[c - 1024:c + 1024] * np.hanning(2048))) for c in flux_t])
_fl = np.r_[0, np.maximum(np.diff(np.log(_S + 1e-6), axis=0), 0).sum(1)]
def flux(a, b):
    k = (flux_t >= a) & (flux_t < b); return float(_fl[k].max()) if k.any() else 0.0
FL_MED = float(np.median(_fl))

def search(sb, removal, lo, hi):
    best = None
    for t in np.arange(lo, hi, 0.01):
        p = i_(t) + sb; q = p + removal
        c = np.mean([np.mean((spec(p + i_(d)) - spec(q + i_(d))) ** 2) for d in (-0.3, -0.15, 0, 0.15, 0.3)])
        lv = np.mean([abs(lvl(p + i_(d)) - lvl(q + i_(d))) for d in np.arange(-0.5, 0.51, 0.1)])
        on = max(flux(p - i_(0.35), p + i_(0.35)), flux(q - i_(0.35), q + i_(0.35))) / FL_MED
        cost = c + 0.15 * lv + 0.05 * on
        if best is None or cost < best[0]:
            best = (cost, round(float(t), 3), round(float(c), 3), round(float(lv), 2), round(float(on), 2))
    return best

MX = i_(0.6)
# chosen from a scan (spectral + level match, the same dominant pitch on both sides, away from attacks); the
# baseline for natural continuity (t vs t + 0.3 s in the same score) is a spectral distance of 1.25
def score_at(t, sb, removal):
    p = i_(t) + sb; q = p + removal
    c = np.mean([np.mean((spec(p + i_(d)) - spec(q + i_(d))) ** 2) for d in (-0.3, -0.15, 0, 0.15, 0.3)])
    lv = np.mean([lvl(q + i_(d)) - lvl(p + i_(d)) for d in np.arange(-0.3, 0.31, 0.1)])
    on = max(flux(p - i_(0.35), p + i_(0.35)), flux(q - i_(0.35), q + i_(0.35))) / FL_MED
    return round(float(c), 3), round(float(lv), 2), round(float(on), 2)
MUSIC = [(13.44, 0, 356, "G# held into G# held, on the hug > school shoes cut: scene 3's swell carries the shoes"),
         (29.40, 356, 377, "B into B, 0.1 s after the wet close-up > jet cut"),
         (30.64, 377, 418, "D# into D#, under the jet > airport cut, before the duck for his line"),
         (37.24, 418, 479, "Sa into Sa, 0.5 s into scene 5, after the age flare")]
MJ = [(i_(t), P(sa), MX) for t, sb, sa, _ in MUSIC]
music_n = edit(music, MJ, N_OUT)
# the score's dips after the edit: 1 s windows vs a 10 s running median, over the new opening
def dips(x, a, b):
    m = x.mean(1); r = []
    for t in np.arange(a, b, 0.5):
        w = 20 * np.log10(np.sqrt(np.mean(m[i_(t):i_(t + 1)] ** 2)) + 1e-9)
        med = np.median([20 * np.log10(np.sqrt(np.mean(m[i_(s):i_(s + 1)] ** 2)) + 1e-9)
                         for s in np.arange(max(0, t - 5), t + 5, 1.0)])
        r.append((round(float(t), 1), round(float(med - w), 1)))
    return sorted(r, key=lambda z: -z[1])[:5]

# ---------------- the chain (mix_r14f.py / mix_r14h.py) ----------------
def chain(S, a0, a1, tag):
    tmp = D / f"_i{tag}"; tmp.mkdir(exist_ok=True)
    x = S[a0:a1]
    sf.write(tmp / "pre.wav", x, SR, subtype="FLOAT")
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(tmp / "pre.wav"), "-af",
                    "acompressor=threshold=%f:ratio=2:attack=10:release=100:knee=2:makeup=1:detection=peak" % 10 ** (-9.0 / 20),
                    "-c:a", "pcm_f32le", str(tmp / "glue.wav")], check=True)
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(tmp / "glue.wav"), "-af",
                    "aresample=192000,alimiter=limit=0.8035:attack=1:release=150:asc=1:level=0:latency=1,aresample=48000",
                    "-c:a", "pcm_s24le", str(tmp / "lim.wav")], check=True)
    y = rd(tmp / "lim.wav")[:len(x)]
    for f in tmp.iterdir(): f.unlink()
    tmp.rmdir()
    return y

def rdb(x): return 20 * np.log10(np.sqrt(np.mean(x ** 2)) + 1e-12)
CH0, CH1 = i_(7.0), i_(41.0)                                   # chain span, new clock (pre-roll 6 s)
P0, P1 = i_(13.0), P(1102) + i_(1.8)                          # copied span: r14h before P0, r14h shifted after P1
n = min(len(scene), len(music), len(voice))
y_old = chain(scene[:n] + music[:n] + voice[:n], CH0, CH1, "o")
chk = slice(P0 - CH0, CH1 - CH0 - i_(0.5))
chain_check = rdb(y_old[chk] - ref[CH0:CH1][chk]) - rdb(ref[CH0:CH1][chk])
y_new = chain(scene_n + music_n + voice_n, CH0, CH1, "n")
seam0 = rdb(y_new[P0 - CH0 - i_(0.5):P0 - CH0] - ref[P0 - i_(0.5):P0])
seam1 = rdb(y_new[P1 - CH0:P1 - CH0 + i_(0.5)] - ref[P1 + TOT:P1 + TOT + i_(0.5)])

out = np.concatenate([ref[:P1], ref[P1 + TOT:]])               # r14h before, r14h shifted after
bl = np.ones(P1 - P0); fx = i_(0.02)
bl[:fx] = np.linspace(0, 1, fx); bl[-fx:] = np.linspace(1, 0, fx)
base = ref[P0:P1].copy()                                      # blend-in side: r14h as it was
base[-fx:] = ref[P1 + TOT - fx:P1 + TOT]                       # blend-out side: r14h shifted
out[P0:P1] = base * (1 - bl[:, None]) + y_new[P0 - CH0:P1 - CH0] * bl[:, None]
sf.write(D / "reel-r14i.wav", out, SR, subtype="PCM_24")
for k, x in (("scene", scene_n), ("music", music_n), ("voice", voice_n)):
    sf.write(D / f"stems-r14i-{k}.wav", x.astype(np.float32), SR, subtype="FLOAT")

A = sf.read(D / "reel-r14h.wav", dtype="int32")[0].astype(np.int64)
B = sf.read(D / "reel-r14i.wav", dtype="int32")[0].astype(np.int64)
before = int(np.abs(A[:P0] - B[:P0]).max())
after = int(np.abs(A[P1 + TOT:] - B[P1:]).max())
voice_after = bool(np.array_equal(voice_n[P1:], voice[P1 + TOT:P1 + TOT + len(voice_n) - P1]))

def lufs(path):
    r = subprocess.run(["ffmpeg", "-nostats", "-i", str(path), "-af", "ebur128=peak=true", "-f", "null", "-"],
                       capture_output=True, text=True).stderr
    tl = r[r.rfind("Summary:"):]
    return float(tl.split("I:")[1].split("LUFS")[0]), float(tl.split("Peak:")[1].split("dBFS")[0])

I, TP = lufs(D / "reel-r14i.wav")
log = dict(removed_frames=479, removed_samples=TOT, length_s=round(len(out) / SR, 4),
           voice_joins=voice_at_joins, voice_zeroed_old_s=[15.90, 18.43],
           scene_joins=[dict(new_s=round(c / SR, 3), shift_f=round(s / F, 2), xf_ms=round(x / SR * 1000)) for c, s, x in SJ],
           music_joins=[dict(new_s=t, pre_old_s=round(t + sb / FPS, 3), post_old_s=round(t + sa / FPS, 3),
                             removed_f=sa - sb, **dict(zip(("spec", "level_db", "onset_x_median"), score_at(t, P(sb), P(sa - sb)))),
                             xf_ms=600, why=w) for t, sb, sa, w in MUSIC],
           music_worst_dips_db=dips(music_n, 12.0, 38.0),
           chain_old_vs_r14h_db=round(float(chain_check), 1), seam_db=dict(at_P0=round(float(seam0), 1), at_P1=round(float(seam1), 1)),
           copied_new_s=[round(P0 / SR, 3), round(P1 / SR, 3)],
           pcm_proof=dict(max_abs_diff_before_int24=before, max_abs_diff_after_shifted_int24=after,
                          voice_after_identical_shifted=voice_after),
           lufs_wav=I, true_peak_wav=TP)
json.dump(log, open(D / "reel-r14i.json", "w"), indent=1)
print(json.dumps(log, indent=1))
