"""Reel 14 Darwaza r14k sound (CUT-R14K-BRIEF.md): scene 6's hook echo back in (r14i frames 1664-1748, 85 frames).

Picture: r14k [0, 1635) = r14j; [1635, 1720) = r14i [1664, 1749); [1720, end) = r14j [1635, end) (shift +85 frames).
Stems (base: the r14j master stems; the echo from the r14i stems, which are right before r14i 112.59 s):
  every stem is r14j's before the join J, r14i's own (old = new + 29 frames) from J, and r14j's shifted 85 frames from
  K on, where the two are bit-identical (r14j copied r14i there; checked). J = 12 ms before the echo's ring onset (r14i
  sample 2659264, 55.401 s: the ring pre-laps the picture cut by 2 frames in r14i, so it does here), 20 ms equal-power
  crossfade, on room tone at about -40 dB; voice is silent there, the score is at -88 dB going out (its fade ends in
  the S5 wide, r14i's own fade tail; the score is silent through the echo). r14j's substitute thud (in its scene stem,
  0.1 s into the boys' shot) is left out with the rest of r14j's samples between J and K: the fall is r14i's.
Mix: r14j's own samples before the window, r14i's own (shifted 29 frames) after it, r14j's (shifted 85) from K2 on
(bit-identical to r14i's there; checked). The window (J +- 1 s) is the r14j chain (mix_r14j.py: r13 glue with its scene
6 bypass + limiter) on the new stems, from the same start as r14j's chain, 20 ms blends at its edges.
Run (from projects/reel14-darwaza): ../../.venv-voice/bin/python sound/r14/mix_r14k.py
"""
import json, subprocess
from pathlib import Path
import numpy as np, soundfile as sf

SR, FPS = 48000, 30
D = Path("sound/r14")
F = SR // FPS
def rd(p): return sf.read(p, always_2d=True)[0]
def i_(t): return int(round(t * SR))
P = lambda f: int(round(f * F))                                # noqa: E731

AT, ADDED, SH_I = 1635, 85, 29                                 # r14j frame; frames added; r14k = r14i - 29 frames there
ONSET_I = 2659264                                              # r14i scene stem: the ring's first 1 ms block over -20 dB
J = ONSET_I - P(SH_I) - i_(0.012)
XF = i_(0.02)
K = P(AT + ADDED) + i_(1.5)                                    # r14j 56.0 s: past its C2 crossfade and its thud
K2 = P(AT + ADDED) + i_(3.5)                                   # r14j 58.0 s: inside r14j's copied span 56.50-60.00
TOT = P(ADDED)

J_st = {k: rd(D / f"stems-r14j-{k}.wav") for k in ("scene", "music", "voice")}
I_st = {k: rd(D / f"stems-r14i-{k}.wav") for k in ("scene", "music", "voice")}
refJ, refI = rd(D / "reel-r14j.wav"), rd(D / "reel-r14i.wav")
N_OUT = len(refJ) + TOT
def pk_db(x): return round(float(20 * np.log10(np.abs(x).max() + 1e-12)), 1)
def rdb(x): return 20 * np.log10(np.sqrt(np.mean(x ** 2)) + 1e-12)

checks = {}
stems = {}
u = (np.arange(XF) + 0.5) / XF
fo, fi = np.cos(u * np.pi / 2)[:, None], np.sin(u * np.pi / 2)[:, None]
for k in ("scene", "music", "voice"):
    j, i = J_st[k], I_st[k]
    # before J, r14j's stem is r14i's shifted 17 frames (its C1); the K switch must be seamless
    checks[f"{k}_r14j_is_r14i_before_J"] = bool(np.array_equal(j[J - i_(0.5):J + XF], i[J - i_(0.5) + P(17):J + XF + P(17)]))
    checks[f"{k}_switch_K_bit_identical"] = bool(np.array_equal(i[K - i_(0.5) + P(SH_I):K + i_(0.5) + P(SH_I)],
                                                               j[K - i_(0.5) - TOT:K + i_(0.5) - TOT]))
    y = np.zeros((N_OUT, j.shape[1]))
    a = J - XF // 2
    y[:a] = j[:a]
    y[a:a + XF] = j[a:a + XF] * fo + i[a + P(SH_I):a + XF + P(SH_I)] * fi
    y[a + XF:K] = i[a + XF + P(SH_I):K + P(SH_I)]
    y[K:] = j[K - TOT:]
    stems[k] = y
    checks[f"{k}_at_J_pre_post_dbfs"] = [pk_db(j[a:a + XF]), pk_db(i[a + P(SH_I):a + XF + P(SH_I)])]
for k in ("scene", "music", "voice"):
    assert checks[f"{k}_switch_K_bit_identical"] and checks[f"{k}_r14j_is_r14i_before_J"], checks
assert checks["voice_at_J_pre_post_dbfs"][0] < -100 and checks["voice_at_J_pre_post_dbfs"][1] < -100, checks

# ---------------- the chain (mix_r14j.py) ----------------
T6_OLD, T7_OLD = 71.36733333333333 - 479 / 30, 77.80033333333333 - 479 / 30      # r14i clock (mix_r14j.py)
T6_NEW, T7_NEW = T6_OLD - SH_I / FPS, T7_OLD - SH_I / FPS
def gw(a0, a1, t6, t7):
    t = np.arange(a0, a1) / SR
    w = np.clip((t - 5.45) / 0.5, 0, 1)
    return (w * (1 - np.clip((t - (t6 - 0.08)) / 0.06, 0, 1) * np.clip((t7 + 0.012 - t) / 0.006, 0, 1)))[:, None]

def chain(S, a0, a1, tag, t6, t7):
    tmp = D / f"_k{tag}"; tmp.mkdir(exist_ok=True)
    x = S[a0:a1]
    sf.write(tmp / "pre.wav", x, SR, subtype="FLOAT")
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(tmp / "pre.wav"), "-af",
                    "acompressor=threshold=%f:ratio=2:attack=10:release=100:knee=2:makeup=1:detection=peak" % 10 ** (-9.0 / 20),
                    "-c:a", "pcm_f32le", str(tmp / "glue.wav")], check=True)
    gl = rd(tmp / "glue.wav"); gl = np.pad(gl, ((0, max(0, len(x) - len(gl))), (0, 0)))[:len(x)]
    w = gw(a0, a1, t6, t7)
    sf.write(tmp / "glue2.wav", (1 - w) * x + w * gl, SR, subtype="FLOAT")
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(tmp / "glue2.wav"), "-af",
                    "aresample=192000,alimiter=limit=0.8035:attack=1:release=150:asc=1:level=0:latency=1,aresample=48000",
                    "-c:a", "pcm_s24le", str(tmp / "lim.wav")], check=True)
    y = rd(tmp / "lim.wav")[:len(x)]
    for f in tmp.iterdir(): f.unlink()
    tmp.rmdir()
    return y

CH0 = i_(51.0) - i_(6.0)                                       # r14j's chain start
CH1 = K2 + i_(1.0)
mixk = stems["scene"] + stems["music"] + stems["voice"]
y_new = chain(mixk, CH0, CH1, "n", T6_NEW, T7_NEW)
# the same chain on r14i's own stems over the echo reproduces r14i (how close a fresh run gets)
mixi = I_st["scene"] + I_st["music"] + I_st["voice"]
y_old = chain(mixi, CH0 + P(SH_I) - i_(3.0), CH1 + P(SH_I), "o", T6_OLD, T7_OLD)
c0 = J + i_(0.5); c1 = K
chain_check = rdb(y_old[c0 + i_(3.0) - CH0:c1 + i_(3.0) - CH0] - refI[c0 + P(SH_I):c1 + P(SH_I)]) - rdb(refI[c0 + P(SH_I):c1 + P(SH_I)])

WA, WB = J - i_(1.0), J + i_(1.0)
out = np.zeros((N_OUT, refJ.shape[1]))
out[:WA] = refJ[:WA]
out[WB:K2] = refI[WB + P(SH_I):K2 + P(SH_I)]
out[K2:] = refJ[K2 - TOT:]
fx_ = i_(0.02)
y = y_new[WA - CH0:WB - CH0]
bl = np.ones(WB - WA); bl[:fx_] = np.linspace(0, 1, fx_); bl[-fx_:] = np.linspace(1, 0, fx_)
base = np.zeros_like(y)
base[:fx_] = refJ[WA:WA + fx_]; base[-fx_:] = refI[WB - fx_ + P(SH_I):WB + P(SH_I)]
out[WA:WB] = base * (1 - bl[:, None]) + y * bl[:, None]
e0 = rdb(y_new[WA - CH0:WA - CH0 + i_(0.2)] - refJ[WA:WA + i_(0.2)])
e1 = rdb(y_new[WB - CH0 - i_(0.2):WB - CH0] - refI[WB + P(SH_I) - i_(0.2):WB + P(SH_I)])

sf.write(D / "reel-r14k.wav", out, SR, subtype="PCM_24")
for k_, x in stems.items():
    sf.write(D / f"stems-r14k-{k_}.wav", x.astype(np.float32), SR, subtype="FLOAT")

A = sf.read(D / "reel-r14j.wav", dtype="int32")[0].astype(np.int64)
B = sf.read(D / "reel-r14k.wav", dtype="int32")[0].astype(np.int64)
Ii = sf.read(D / "reel-r14i.wav", dtype="int32")[0].astype(np.int64)
JSW = P(AT + ADDED) + i_(56.50 - AT / FPS)                     # r14j's own window ends at 56.50: r14j = r14i shifted from there
proof = dict(before_window_vs_r14j_int24=int(np.abs(A[:WA] - B[:WA]).max()),
             after_vs_r14j_shifted_int24=int(np.abs(A[JSW - TOT:] - B[JSW:]).max()),
             restored_vs_r14i_shifted_int24=int(np.abs(Ii[WB + P(SH_I):JSW + P(SH_I)] - B[WB:JSW]).max()),
             switch_K2_seamless=bool(np.array_equal(B[K2 - i_(0.5):K2 + i_(0.5)], Ii[K2 - i_(0.5) + P(SH_I):K2 + i_(0.5) + P(SH_I)])))

def lufs(path):
    r = subprocess.run(["ffmpeg", "-nostats", "-i", str(path), "-af", "ebur128=peak=true", "-f", "null", "-"],
                       capture_output=True, text=True).stderr
    tl = r[r.rfind("Summary:"):]
    return float(tl.split("I:")[1].split("LUFS")[0]), float(tl.split("Peak:")[1].split("dBFS")[0])

Lv, TP = lufs(D / "reel-r14k.wav")
log = dict(added_frames=ADDED, length_s=round(len(out) / SR, 4), join_new_s=round(J / SR, 4),
           ring_onset_new_s=round((ONSET_I - P(SH_I)) / SR, 4), picture_cut_new_s=round(AT / FPS, 4),
           echo_to_boys_cut_new_s=round((AT + ADDED) / FPS, 4), checks=checks,
           window_new_s=[round(WA / SR, 3), round(WB / SR, 3)],
           window_edges_new_vs_copied_db=[round(float(e0), 1), round(float(e1), 1)],
           chain_on_r14i_stems_vs_r14i_db=round(float(chain_check), 1),
           copied=dict(r14j_before_s=round(WA / SR, 3), r14i_shift29_s=[round(WB / SR, 3), round(K2 / SR, 3)],
                       r14j_shift85_from_s=round(K2 / SR, 3), r14j_vs_r14k_identical_after_s=round(JSW / SR, 3)),
           pcm_proof=proof, lufs_wav=Lv, true_peak_wav=TP)
json.dump(log, open(D / "reel-r14k.json", "w"), indent=1)
print(json.dumps(log, indent=1))
