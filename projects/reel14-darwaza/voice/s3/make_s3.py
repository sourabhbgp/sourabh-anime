"""Reel 14 Darwaza, scene 3 voice cut + scene-3 voice layout (S3-VOICE-PLAN-BRIEF.md, 2026-12-04).

Run from this folder:  ../../../../.venv-voice/bin/python make_s3.py
Cuts the four lines from the first full recording (voice/dialogue-full.wav, beats 03-*, take s03-a) with handles and
fades (each cut kept inside its own beat window: the beats sit 50 ms apart), measures each line's mood (pitch,
pace, the laugh), and lays the scene out on director/PLAN-scene3.md's times with the morning lane, the trolley thump,
the cab's honk, the cab door and the cab leaving. No ElevenLabs calls. Writes *.wav here, scene3-voice.wav, s3.json.
Sounds: Freesound CC0, in ../../sound/s3/src/ (ids in s3.json).
"""
import json, subprocess
import numpy as np
from scipy.signal import butter, sosfilt

SR = 48000
ROOT = "../"
SRC = "../../sound/s3/src/"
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
def phrases(x, thr=-40, min_gap=0.12):
    """speech runs (s) split at silences longer than min_gap"""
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

beats = {b["id"]: b for b in json.load(open(ROOT + "dialogue-full.json"))["beats"]}
full = ROOT + "dialogue-full.wav"
def cut(bid, pre=0.08, post=0.18):
    b = beats[bid]; s, d = b["start"], b["duration"]
    x = load(full, s, d)                                       # only this beat's window: no neighbour bleeds in
    on, off = bounds(x)
    a, z = max(0, on - pre), min(len(x) / SR, off + post)
    y = fade(x[int(a * SR):int(z * SR)], 0.01, 0.06)
    save(bid + ".wav", y)
    return dict(file=bid + ".wav", text=b["text"], src="voice/dialogue-full.wav", take=b["take"],
                src_from=round(s + a, 3), src_to=round(s + z, 3), handle_pre=round(on - a, 3),
                length=round(len(y) / SR, 3), speech=round(off - on, 3)), y, on - a

info = {}; Y = {}; PRE = {}
SYL = {"03-mummy-gale": 8, "03-beta-flight": 16, "03-mummy-aaram-se": 12, "03-beta-bilkul-nahi": 18}
for bid in SYL:
    info[bid], Y[bid], PRE[bid] = cut(bid)
    m = Y[bid][int(PRE[bid] * SR):]; sp = info[bid]["speech"]; F = f0(m[:int(sp * SR)])
    ph = phrases(m[:int(sp * SR) + 1])
    talk = sum(b - a for a, b in ph)
    q = len(F) // 4
    info[bid]["measure"] = dict(
        phrases_s=ph, syl_per_s_talking=round(SYL[bid] / talk, 2),
        f0_p10_p50_p90=[int(v) for v in np.nanpercentile(F, [10, 50, 90])],
        f0_first_q=int(np.nanmedian(F[:q])), f0_last_q=int(np.nanmedian(F[-q:])),
        tail_db_last_300ms=round(20 * np.log10(rms(m[int((sp - 0.3) * SR):int(sp * SR)]) / rms(m[:int(sp * SR)])), 1))

# ---- scene 3 layout (PLAN-scene3.md, scene clock) ----
sp = {k: info[k]["speech"] for k in info}
ph = {k: info[k]["measure"]["phrases_s"] for k in info}
g_end = ph["03-mummy-gale"][-1][1]                 # her "toh..." trails off: he cuts in on the trail
T = {}
T["thump1"], T["thump2"], T["honk1"], T["honk2"] = 0.12, 0.34, 0.45, 0.68
T["L1"] = 0.80
T["L1_fade"] = T["L1"] + sp["03-mummy-gale"] - 0.10        # her trail ducks under his cut-in
T["L2"] = T["L1"] + sp["03-mummy-gale"] - 0.12
T["pahunch"] = T["L2"] + ph["03-beta-flight"][-1][0]
T["L2_end"] = T["L2"] + sp["03-beta-flight"]
T["wheels_away"] = T["L2_end"] - 0.25
T["cab_door"] = T["L2_end"] + 0.55
T["L3"] = T["L2_end"] + 0.95
T["L3_end"] = T["L3"] + sp["03-mummy-aaram-se"]
T["L4"] = T["L3_end"] + 0.10
P4 = ph["03-beta-bilkul-nahi"]
T["ungli"] = T["L4"] + P4[-1][0]
T["cab_roll"] = T["L4"] + P4[-2][0] + 0.30
T["L4_end"] = T["L4"] + sp["03-beta-bilkul-nahi"]
T["smile"] = T["L4_end"] - 0.15
T["end"] = T["smile"] + 1.20
T = {k: round(v, 2) for k, v in T.items()}
N = int((T["end"] + 0.5) * SR); out = np.zeros(N); t = np.arange(N) / SR
def put(x, at, g=0.0, buf=None):
    b = out if buf is None else buf
    i = int(at * SR)
    if i < 0: x = x[-i:]; i = 0
    x = x[: N - i] * db(g); b[i:i + len(x)] += x
ref = rms(Y["03-mummy-gale"][int(PRE["03-mummy-gale"] * SR):int((PRE["03-mummy-gale"] + sp["03-mummy-gale"]) * SR)])
def lvl(x, rel): return x / rms(x) * ref * db(rel)

# voices
y1 = Y["03-mummy-gale"].copy()
i0 = int((T["L1_fade"] - T["L1"] + PRE["03-mummy-gale"]) * SR)
y1[i0:] *= np.interp(np.arange(len(y1) - i0), [0, int(0.12 * SR)], [1, db(-8)])
put(y1, T["L1"] - PRE["03-mummy-gale"])
put(Y["03-beta-flight"], T["L2"] - PRE["03-beta-flight"])
put(Y["03-mummy-aaram-se"], T["L3"] - PRE["03-mummy-aaram-se"])
# him at the cab window (about 6 m off, outside), going further as the cab rolls
y4 = lp(Y["03-beta-bilkul-nahi"], 6000) * db(-2.5)
tt = np.arange(len(y4)) / SR + T["L4"] - PRE["03-beta-bilkul-nahi"]
y4 = y4 * db(np.interp(tt, [T["cab_roll"], T["L4_end"]], [0, -5]))
dark = lp(y4, 2800); w = np.clip((tt - T["cab_roll"]) / 1.2, 0, 1); y4 = y4 * (1 - w) + dark * w
put(y4, T["L4"] - PRE["03-beta-bilkul-nahi"])

# morning lane bed (sparrows, a quiet street), outside through the open door; the cab idling at the gate
bed = load(SRC + "fs-223659_525245.mp3", 4.0, T["end"] + 0.6)
bed = lvl(hp(bed, 150), -27)
bed = bed * db(np.interp(np.arange(len(bed)) / SR, [0, T["L3"], T["L4"], T["end"]], [0, 0, 1.5, -1]))
put(fade(bed, 0.25, 0.5), 0.0)
idle = load(SRC + "fs-429405_4437257.mp3", 20.3 - T["cab_roll"], T["end"] + 0.5)  # its pull-away at 20.3 s
idle = lvl(lp(hp(idle, 60), 4000), -30)
tt = np.arange(len(idle)) / SR
idle = idle * db(np.interp(tt, [0, T["L3"], T["cab_roll"], T["cab_roll"] + 0.8, T["end"]], [0, 0, 1, 3, -12]))
put(fade(idle, 0.3, 0.6), 0.0)

# trolley over the step (two wheel thumps), the wheels away down the path
sc = load(SRC + "fs-423707_8455865.mp3")
th = [fade(sc[int(5.82 * SR):int(6.12 * SR)], 0.002, 0.08), fade(sc[int(5.24 * SR):int(5.50 * SR)], 0.002, 0.08)]
put(lvl(th[0], -6), T["thump1"]); put(lvl(th[1], -9), T["thump2"])
roll = fade(lp(sc[int(7.5 * SR):int(9.3 * SR)], 3000), 0.1, 0.8)
roll = lvl(roll, -18) * np.linspace(1, db(-10), len(roll))
put(roll, T["wheels_away"])
# the cab: two short honks outside (pee-peep), the door shut after he gets in
hn = load(SRC + "fs-719428_15107322.mp3")
h1 = fade(lp(hn[int(0.98 * SR):int(1.30 * SR)], 5000), 0.003, 0.06)
h2 = fade(lp(hn[int(1.98 * SR):int(2.42 * SR)], 5000), 0.003, 0.08)
put(lvl(h1, -9), T["honk1"]); put(lvl(h2, -10), T["honk2"])
dr = fade(lp(load(SRC + "fs-778421_8927049.mp3"), 4500), 0.002, 0.1)
put(lvl(dr, -12), T["cab_door"])

out *= db(-1.0) / np.abs(out).max()
out = fade(out, 0.001, 0.4)
save("scene3-voice.wav", out)
fr = {k: int(round(v * FPS)) for k, v in T.items()}
info["layout"] = dict(times=T, frames_30fps=fr, length=round(N / SR, 2),
                      sounds={"lane bed": "fs-223659 Trautwein 'sparrows spring street'",
                              "cab idle + pull away": "fs-429405 leonelmail 'Car Arriving Idling And Pulling Away'",
                              "trolley thumps + wheels": "fs-423707 Aurelon 'Rolling suitcase 1'",
                              "honks": "fs-719428 BaggoNotes 'CarHorn_Takes'",
                              "cab door": "fs-778421 BlondPanda 'Car_Door_Closing_Dull_04'"},
                      note="all Freesound CC0; voices + rough sound layout for listening, not the final mix")
json.dump(info, open("s3.json", "w"), indent=1, ensure_ascii=False)
print(json.dumps(info, indent=1, ensure_ascii=False))
