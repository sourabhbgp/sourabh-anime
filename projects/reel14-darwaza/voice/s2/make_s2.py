"""Reel 14 Darwaza, scene 2 voice cut + scene-2 voice layout (S2-VOICE-PLAN-BRIEF.md, 2026-12-04).

Run from this folder:  ../../../../.venv-voice/bin/python make_s2.py
Cuts from the first full recording (voice/dialogue-full.wav, beats 02-*) with handles and fades, finds the soft
Mummy chuckles in her existing takes (s05-c, s10-b: "[laughs softly]" lead-ins, Kahani), measures the line, and lays
the scene out on director/PLAN-scene2.md's times with the hook's bell (fs-709948, held, period 1.24 s) under it.
No ElevenLabs calls. Writes *.wav here, scene2-voice.wav, s2.json.
"""
import json, subprocess
import numpy as np
from scipy.signal import butter, sosfilt

SR = 48000
ROOT = "../"
SRC = "../../sound/hook/src/"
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

def cut(src, s, d, name, pre=0.08, post=0.18, exact=False):
    if exact:                                    # a fixed window (neighbouring words sit right outside it)
        y = fade(load(src, s, d), 0.008, 0.08); save(name + ".wav", y)
        on, off = bounds(y)
        return dict(file=name + ".wav", src=src.replace(ROOT, "voice/"), src_from=s, src_to=round(s + d, 3),
                    handle_pre=round(on, 3), length=round(len(y) / SR, 3), speech=round(off - on, 3)), y, on
    x = load(src, s - 0.3, d + 0.6)
    on, off = bounds(x)
    a, b = max(0, on - pre), min(len(x) / SR, off + post)
    y = fade(x[int(a * SR):int(b * SR)], 0.01, 0.06)
    save(name + ".wav", y)
    return dict(file=name + ".wav", src=src.replace(ROOT, "voice/"), src_from=round(s - 0.3 + a, 3),
                src_to=round(s - 0.3 + b, 3), handle_pre=round(on - a, 3), length=round(len(y) / SR, 3),
                speech=round(off - on, 3)), y, on - a

def f0(x):
    h, w = int(0.01 * SR), int(0.04 * SR); out = []
    for i in range(0, len(x) - w, h):
        fr = x[i:i + w] - x[i:i + w].mean()
        if rms(fr) < 0.01: out.append(np.nan); continue
        ac = np.correlate(fr, fr, "full")[w - 1:]; lo, hi = SR // 600, SR // 120
        k = lo + np.argmax(ac[lo:hi]); out.append(SR / k if ac[k] / ac[0] > 0.5 else np.nan)
    return np.array(out)

info = {}
# ---- the two lines (first full recording, beats from dialogue-full.json) ----
full = ROOT + "dialogue-full.wav"
info["mummy"], mum, mum_pre = cut(full, 10.667, 2.79, "02-mummy-ghanti-tod")
info["giggle"], gig, gig_pre = cut(full, 13.707, 1.76, "02-chhota-giggle")
# ---- her soft chuckle candidates (Kahani, the [laughs softly] lead-ins before "Haan haan" / "Mera Beta") ----
info["laugh_s05c"], la1, la1_pre = cut(ROOT + "takes/s05-c.mp3", 6.40, 0.74, "mummy-chuckle-s05c", exact=True)
info["laugh_s10b"], la2, la2_pre = cut(ROOT + "takes/s10-b.mp3", 11.40, 1.00, "mummy-chuckle-s10b", exact=True)
for k, y in (("laugh_s05c", la1), ("laugh_s10b", la2)):             # level-match the chuckles to the line
    info[k]["gain_db"] = round(20 * np.log10(rms(mum) / rms(y)) - 6, 1)

# ---- measure the line: teasing and fast, not angry ----
m = mum[int(mum_pre * SR):]; F = f0(m); sp = info["mummy"]["speech"]
first, kya, last = np.nanmedian(F[5:45]), np.nanmedian(F[100:140]), np.nanmedian(F[180:250])
e = env20(m)[:int(sp * 100)]; low = e < -40; best = (0, 0); run = 0
for j, v in enumerate(low):
    run = run + 1 if v else 0
    if run > best[1]: best = (j - run + 1, run)
gaps = [best[0], best[0] + best[1]]
info["measure"] = dict(speech_s=sp, syllables=10, syl_per_s=round(10 / sp, 2),
                       f0_p10_p50_p90=[int(v) for v in np.nanpercentile(F, [10, 50, 90])],
                       f0_ghanti=int(first), f0_kya=int(kya), f0_hatao=int(last),
                       kya_ungli_gap_s=[round(gaps[0] * 0.01, 2), round(gaps[1] * 0.01, 2)],
                       peak_to_rms_db=round(20 * np.log10(np.abs(m).max() / rms(m[:int(sp * SR)])), 1))

# ---- scene 2 layout (PLAN-scene2.md times, scene clock; reel clock = +3.80) ----
T = dict(line=2.00, stop=4.80, giggle=4.95, laugh=5.25, fade_from=5.60, end=7.40)
N = int((T["end"] + 0.6) * SR); out = np.zeros(N)
def put(x, t, g=0.0):
    i = int(t * SR); x = x[: N - i] * db(g); out[i:i + len(x)] += x

# bell: same chime, same 1.24 s period, first ding on frame 0, bright and close (inside, box above the door)
craw = load(SRC + "fs-709948_3199363.mp3")
ce = np.abs(craw); c_on = int(np.argmax(ce > ce.max() * db(-24)))
chime = fade(hp(craw[c_on - int(0.002 * SR): int(2.86 * SR)], 180), 0.001, 0.35)
bell = np.zeros(N); strikes = []; k = 0
r_ = np.random.default_rng(21)
while k * 1.24 < T["stop"]:
    i = int(round(k * 1.24 * SR)); c = chime[: N - i] * db(r_.uniform(-0.6, 0.6)); bell[i:i + len(c)] += c
    strikes.append(round(k * 1.24, 2)); k += 1
bell = lp(bell, 9000) / rms(bell[: int(4.8 * SR)]) * rms(mum[: int(sp * SR)]) * db(-7)
t = np.arange(N) / SR
duck = np.ones(N); ls, le = T["line"], T["line"] + sp
duck[(t > ls - 0.1) & (t < le + 0.2)] = db(-3)
dead = np.clip((T["stop"] + 0.025 - t) / 0.025, 0, 1)           # power-off: dead in 25 ms on the finger lift
out += bell * duck * dead
click = load(SRC + "fs-348225_482507.mp3")
co = np.argmax(np.abs(click) > np.abs(click).max() * 0.3)
click = fade(click[max(0, co - 200): co + int(0.12 * SR)], 0.002, 0.05)
put(click / np.abs(click).max() * np.abs(mum).max() * db(-14), T["stop"] - 200 / SR)

put(mum, T["line"] - mum_pre)
# giggle and her chuckle are heard, not shown: they move inside (fade, darker) through shot 4
tail = np.ones(N); tail = np.interp(t, [0, T["fade_from"], 7.2, 9], [0, 0, -12, -16]); tail = db(tail)
g = np.zeros(N); i = int((T["giggle"] - gig_pre) * SR); g[i:i + len(gig)] = gig[: N - i]
i = int((T["laugh"] - la1_pre) * SR); y = la1 * db(info["laugh_s05c"]["gain_db"]); g[i:i + len(y)] += y[: N - i]
dark = lp(g, 2500)
mixw = np.clip((t - T["fade_from"]) / 1.6, 0, 1)
out += (g * (1 - mixw) + dark * mixw) * tail
out *= db(-1.0) / np.abs(out).max()
out = fade(out, 0.001, 0.3)
save("scene2-voice.wav", out)
info["layout"] = dict(times=T, bell_dings=strikes, bell_dongs=[round(s + 0.5, 2) for s in strikes if s + 0.5 < T["stop"]],
                      line_words={"Ghanti": T["line"], "Ungli": round(T["line"] + gaps[1] * 0.01, 2), "end": round(le, 2)},
                      length=round(N / SR, 2), note="voices + bell + switch click only; no beds")
json.dump(info, open("s2.json", "w"), indent=1)
print(json.dumps(info, indent=1))
