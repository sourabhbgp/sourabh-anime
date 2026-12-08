"""Reel 14 Darwaza, scene 7 voice cut + scene-7 voice layout (S7-PLAN-REFS-BRIEF.md, 2026-12-05).

Run from this folder:  ../../../../.venv-voice/bin/python make_s7.py
Cuts scene 7's one line (Mummy 68 on the floor, "[exhales] Beta...? Abhi toh daanta bhi nahi... ungli kyun hata li?")
from the first full recording (voice/dialogue-full.wav, beat 07-mummy-ungli, take s07-b: the pick in picks.json and,
for Kahani, the only old-Mummy voice allowed), with handles and fades, then ages it with the APPROVED old-Mummy post
chain (voice/OLD-MUMMY-RECIPE.md: voice/scripts/age_voice.py with its defaults, the same settings as the hook line).
The take has no [old voice] cue (it predates the recipe) and the brief allows no ElevenLabs calls, so only the post
half of the recipe is applied; measured against the recipe's target below.
Lays the scene out on director/PLAN-scene7.md's times: the hall quiet, the same doorbell as the hook (fs-709948, the
1.24 s strike), HARD CUT to silence on the floor, her line DIRECT on her face (lip flap), the hold. No ElevenLabs calls.
Writes 07-mummy-ungli.wav (aged), 07-mummy-ungli-plain.wav (before the post chain, for comparison),
scene7-voice-r2.wav, s7-r2.json here (r2, Sourabh 2026-12-05: floor only; r1 scene7-voice.wav / s7.json kept).
"""
import json, subprocess
import numpy as np
from scipy.signal import butter, sosfilt

SR = 48000
ROOT = "../"
HK, S4 = "../../sound/hook/src/", "../../sound/s4/src/"
VENV_PY = "../../../../.venv-voice/bin/python"
FPS = 30
def load(f, s=0.0, d=None):
    cmd = ["ffmpeg", "-v", "error", "-ss", str(s)] + (["-t", str(d)] if d else []) + \
          ["-i", f, "-ac", "1", "-ar", str(SR), "-f", "f32le", "-"]
    return np.frombuffer(subprocess.run(cmd, capture_output=True).stdout, np.float32).astype(np.float64)
def save(f, x):
    import soundfile as sf; sf.write(f, x.astype(np.float32), SR, subtype="PCM_24")
def db(g): return 10 ** (g / 20)
def rms(x): return np.sqrt(np.mean(x ** 2)) + 1e-12
def lp(x, f, o=2): return sosfilt(butter(o, f, "low", fs=SR, output="sos"), x)
def hp(x, f, o=2): return sosfilt(butter(o, f, "high", fs=SR, output="sos"), x)
def fade(x, i=0.01, o=0.04):
    x = x.copy(); a, b = int(i * SR), int(o * SR)
    x[:a] *= np.sin(np.linspace(0, np.pi / 2, a)) ** 2; x[-b:] *= np.cos(np.linspace(0, np.pi / 2, b)) ** 2
    return x
def env20(x):
    h = int(0.01 * SR); n = len(x) // h
    return np.array([20 * np.log10(rms(x[i * h:(i + 1) * h])) for i in range(n)])
def bounds(x, thr=-45):
    e = env20(x); on = np.where(e > thr)[0]; return on[0] * 0.01, (on[-1] + 1) * 0.01
def phrases(x, thr=-40, min_gap=0.15):
    e = env20(x) > thr; runs = []; i = 0; n = len(e)
    while i < n:
        if e[i]:
            j = i
            while j < n and e[j]: j += 1
            if runs and i * 0.01 - runs[-1][1] < min_gap: runs[-1][1] = j * 0.01
            else: runs.append([i * 0.01, j * 0.01])
            i = j
        else: i += 1
    return [[round(a, 2), round(b, 2)] for a, b in runs if b - a > 0.05]
def f0(x):
    h, w = int(0.01 * SR), int(0.04 * SR); out = []
    for i in range(0, len(x) - w, h):
        fr = x[i:i + w] - x[i:i + w].mean()
        if rms(fr) < 0.01: out.append(np.nan); continue
        ac = np.correlate(fr, fr, "full")[w - 1:]; lo, hi = SR // 600, SR // 70
        k = lo + np.argmax(ac[lo:hi]); out.append(SR / k if ac[k] / ac[0] > 0.5 else np.nan)
    return np.array(out)
def measure(m):
    PH = phrases(m); F = f0(m); q4 = len(F) // 4
    return dict(phrases_s=PH, f0_p10_p50_p90=[int(v) for v in np.nanpercentile(F, [10, 50, 90])],
                voiced_share=round(float(np.mean(~np.isnan(F))), 2),
                f0_first_q=int(np.nanmedian(F[:q4])), f0_last_q=int(np.nanmedian(F[-q4:])))

BID = "07-mummy-ungli"
b = {x["id"]: x for x in json.load(open(ROOT + "dialogue-full.json"))["beats"]}[BID]
x = load(ROOT + "dialogue-full.wav", b["start"], b["duration"])
on, off = bounds(x); pre, post = 0.10, 0.25
a, z = max(0, on - pre), min(len(x) / SR, off + post)
plain = fade(x[int(a * SR):int(z * SR)], 0.01, 0.08)
save(BID + "-plain.wav", plain)
subprocess.run([VENV_PY, "../scripts/age_voice.py", BID + "-plain.wav", BID + ".wav"], check=True)
Y = load(BID + ".wav")
on2, off2 = bounds(Y); PRE = on2; sp = off2 - on2
m = Y[int(on2 * SR):int(off2 * SR)]
M = measure(m); PH = M["phrases_s"]
Mp = measure(plain[int((on - a) * SR):int((off - a) * SR)])
info = {BID: dict(file=BID + ".wav", text=b["text"], src="voice/dialogue-full.wav", take=b["take"],
                  src_from=round(b["start"] + a, 3), src_to=round(b["start"] + z, 3),
                  post="voice/scripts/age_voice.py defaults (OLD-MUMMY-RECIPE.md: -1.5 st formants kept, tempo 0.93, "
                       "tremor 5.2 Hz +-1.2 %, breath -30 dB, seed 7)",
                  handle_pre=round(PRE, 3), length=round(len(Y) / SR, 3), speech=round(sp, 3),
                  measure_aged=M, measure_plain=Mp)}

# ---- scene 7 layout r2 (director/PLAN-scene7.md, scene clock) ----
# Sourabh 2026-12-05: scene 7 cut SHORT (about 7 s): the hook already shows the chair, the ring, the head-up and the
# fall, so the wide (S7-01a/b), the bell and the door POV (S7-03) are dropped. The floor only, in silence.
# The take's phrases (aged): PH[0] the exhale, PH[1] "Beta...?", PH[2] "Abhi toh daanta bhi nahi...",
# PH[3] "ungli kyun hata li?". Split in the gap after "Beta...?": the gap grows from 0.72 to 0.85 s (the smile arrives).
T = {}
T["floor"] = 0.00                     # S7-02a: her head down on the tile, silence (dissolve in from scene 6)
T["lift"] = 0.60                      # S7-02a > 02ab > 02b: her head comes up (bump, eyes on the door)
T["L"] = T["lift"] + 0.30             # the exhale starts the line (voiced, hesitant)
T["beta_end"] = T["L"] + PH[1][1] - PH[0][0]
T["smile"] = T["beta_end"] + 0.15     # 02b > 02c: the fond puzzled smile arrives (features dissolve, 10 frames)
T["L2"] = T["beta_end"] + 0.85        # "Abhi toh daanta bhi nahi..."
T["line_end"] = T["L2"] + PH[3][1] - PH[2][0]
T["end"] = T["line_end"] + 1.50       # short HOLD 1.5 on S7-02d: nobody comes
P = [[T["L"] + p - PH[0][0], T["L"] + q - PH[0][0]] for p, q in PH[:2]] + \
    [[T["L2"] + p - PH[2][0], T["L2"] + q - PH[2][0]] for p, q in PH[2:]]
T = {k: round(v, 2) for k, v in T.items()}
P = [[round(p, 2), round(q, 2)] for p, q in P]
N = int((T["end"] + 0.4) * SR); out = np.zeros(N)
def put(x, at, g=0.0):
    i = int(at * SR)
    if i < 0: x = x[-i:]; i = 0
    x = x[: N - i] * db(g); out[i:i + len(x)] += x
ref = rms(m)
def lvl(x, rel): return x / rms(x) * ref * db(rel)
def gate(x, t0, t1, ramp=0.03, start=0.0):
    tt = np.arange(len(x)) / SR + start
    g = np.clip((tt - t0) / ramp + 1, 0, 1) * np.clip((t1 - tt) / ramp + 1, 0, 1)
    return x * g

# voice: DIRECT on her face, dry and close, split in the gap after "Beta...?"
SPLIT = (PH[1][1] + PH[2][0]) / 2
k = int((PRE + SPLIT) * SR)
A = fade(Y[:k], 0.002, 0.06); B = fade(Y[k:], 0.04, 0.08)
put(A, T["L"] - PRE)
put(B, T["L2"] - (PH[2][0] - SPLIT))

# the floor: near silence, only a very low room (never digital zero), the whole scene
low = lvl(hp(load(HK + "fs-635732_612689.mp3", 40.0, T["end"] + 0.6), 80), -44)
put(fade(low, 0.3, 0.5), 0.0)

out *= db(-1.0) / np.abs(out).max()
out = fade(out, 0.3, 0.4)
save("scene7-voice-r2.wav", out)
info["layout"] = dict(times=T, phrases_scene=P, frames_30fps={k: int(round(v * FPS)) for k, v in T.items()},
                      length=round(N / SR, 2),
                      voice="DIRECT on her face (lip flap), aged by the approved post chain; split in the gap after Beta...?",
                      sounds={"room tone": "fs-635732 (hook src), very low, the floor silence"},
                      note="r2 (Sourabh 2026-12-05): floor only, about 7 s; r1 (scene7-voice.wav, s7.json) kept. "
                           "Freesound CC0; voice + rough layout for listening, not the final mix; no music")
json.dump(info, open("s7-r2.json", "w"), indent=1, ensure_ascii=False)
print(json.dumps(info, indent=1, ensure_ascii=False))
