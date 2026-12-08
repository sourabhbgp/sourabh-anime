"""Reel 14 Darwaza, scene 9 voice cut + scene-9 voice layout (S9-PLAN-REFS-BRIEF.md, 2026-12-08).

Run from this folder:  ../../../../.venv-voice/bin/python make_s9.py
Cuts scene 9's four lines from the first full recording (voice/dialogue-full.wav, take s09-a: the pick in picks.json;
Kahani is the only old-Mummy voice allowed, so B's Dulari takes are not used), with handles and fades. Mummy's two
lines are aged with the APPROVED old-Mummy post chain (voice/OLD-MUMMY-RECIPE.md: voice/scripts/age_voice.py
defaults, the same settings as the hook and scene 7). No ElevenLabs calls.
Layout on director/PLAN-scene9.md:
  his "Mummy, two minute hain bas."                 = DIRECT on him walking (S9-01, lip flap)
  her "Beta! School ki chhutti ho gayi?"            = DIRECT on HER face at her seat (S9-02, lip flap, the shoes behind)
  her "Seedha ghar aana... aur ghanti aaram se bajana!" = PHONE voice in HIS shot (S9-03): his steps slow, he stops
  his "...Mummy?"                                   = DIRECT on his close-up (S9-04)
  her "Rakhti hoon, Beta. Tumhare aane se pehle bahut kaam hai." = PHONE voice on his close-up (S9-04)
  the line goes dead (his phone's call-ended tone), the colleague holds the door, HOLD (S9-05)
Writes 09-*.wav (aged Mummy lines + *-plain.wav before the chain), scene9-voice.wav, s9.json here.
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
    if a: x[:a] *= np.sin(np.linspace(0, np.pi / 2, a)) ** 2
    if b: x[-b:] *= np.cos(np.linspace(0, np.pi / 2, b)) ** 2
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
def measure(m, syl):
    PH = phrases(m); F = f0(m); q4 = len(F) // 4; talk = sum(q - p for p, q in PH)
    return dict(phrases_s=PH, syl_per_s_talking=round(syl / talk, 2),
                f0_p10_p50_p90=[int(v) for v in np.nanpercentile(F, [10, 50, 90])],
                f0_first_q=int(np.nanmedian(F[:q4])), f0_last_q=int(np.nanmedian(F[-q4:])))

BEATS = {"09-beta-two-minute": (8, False), "09-mummy-chhutti": (24, True),
         "09-beta-mummy": (2, False), "09-mummy-rakhti-hoon": (17, True)}
src = {x["id"]: x for x in json.load(open(ROOT + "dialogue-full.json"))["beats"]}
info, clip = {}, {}
for bid, (syl, old) in BEATS.items():
    b = src[bid]
    x = load(ROOT + "dialogue-full.wav", b["start"], b["duration"])   # only this beat's window
    on, off = bounds(x); pre, post = 0.08, 0.20
    a, z = max(0, on - pre), min(len(x) / SR, off + post)
    Y = fade(x[int(a * SR):int(z * SR)], 0.01, 0.06)
    extra = {}
    if old:
        save(bid + "-plain.wav", Y)
        Mp = measure(Y[int((on - a) * SR):int((off - a) * SR)], syl)
        subprocess.run([VENV_PY, "../scripts/age_voice.py", bid + "-plain.wav", bid + ".wav"], check=True,
                       capture_output=True)
        Y = load(bid + ".wav")
        extra = dict(post="voice/scripts/age_voice.py defaults (OLD-MUMMY-RECIPE.md)", measure_plain=Mp)
    else:
        save(bid + ".wav", Y)
    on2, off2 = bounds(Y); PRE, sp = on2, off2 - on2
    m = Y[int(on2 * SR):int(off2 * SR)]
    M = measure(m, syl); clip[bid] = (Y, PRE, sp, M["phrases_s"])
    info[bid] = dict(file=bid + ".wav", text=b["text"], src="voice/dialogue-full.wav", take=b["take"],
                     src_from=round(b["start"] + a, 3), src_to=round(b["start"] + z, 3), handle_pre=round(PRE, 3),
                     length=round(len(Y) / SR, 3), speech=round(sp, 3), measure=M, **extra)

B1, M1, B2, M2 = "09-beta-two-minute", "09-mummy-chhutti", "09-beta-mummy", "09-mummy-rakhti-hoon"
# her first line splits after "...chhutti ho gayi?" (the first gap after the first ~2 s): part A on her face, B on his
PHm = clip[M1][3]
gaps = [(PHm[i][1], PHm[i + 1][0]) for i in range(len(PHm) - 1)]
SPLIT_GAP = min((g for g in gaps if g[0] > 1.6), key=lambda g: g[0])       # the first pause after "Beta! School..."
SPLIT = (SPLIT_GAP[0] + SPLIT_GAP[1]) / 2

# ---- scene 9 layout (PLAN-scene9.md, scene clock) ----
T = {}
T["in"] = 0.00                       # 30-frame place dissolve from scene 8's last frame (her smile, warm lane) to S9-01
T["dial"] = 0.50                     # S9-01: he walks the glass corridor, thumb on the phone, raises it to his ear
T["ring"] = 0.75                     # ringback in his ear (Indian double ring: he is calling her), one cycle
T["pickup"] = T["ring"] + 1.00       # her keypad phone picks up: a small click in his ear
T["b1"] = T["pickup"] + 0.30         # "Mummy, two minute hain bas." direct, walking
T["b1_end"] = T["b1"] + clip[B1][2]
T["cut2"] = T["b1_end"] + 0.25       # S9-02: HER, at her seat, the bump, the tiny shoes by the door behind her
T["m1a"] = T["cut2"] + 0.20          # "Beta! School ki chhutti ho gayi?" direct, her brightest face
T["m1a_end"] = T["m1a"] + SPLIT_GAP[0]
T["cut3"] = T["m1a_end"] + 0.10      # S9-03: back on him walking; her voice now in his phone
T["m1b"] = T["m1a"] + SPLIT_GAP[1] + 0.15   # "Seedha ghar aana... aur ghanti aaram se bajana!" PHONE; he slows
T["m1b_end"] = T["m1a"] + clip[M1][2] + 0.15
T["stop"] = T["m1b_end"] - 0.40      # his last step lands: he has stopped
T["cut4"] = T["m1b_end"] + 0.45      # S9-04: hard cut to his close-up (face size changes)
T["b2"] = T["cut4"] + 0.60           # "...Mummy?" direct, slow
T["b2_end"] = T["b2"] + clip[B2][2]
T["m2"] = T["b2_end"] + 0.55         # "Rakhti hoon, Beta. Tumhare aane se pehle bahut kaam hai." PHONE, on his face
T["m2_end"] = T["m2"] + clip[M2][2]
T["dead"] = T["m2_end"] + 0.35       # the line goes dead: his phone's soft call-ended tone, then nothing in his ear
T["cut5"] = T["dead"] + 0.80         # S9-05: the colleague holds the meeting room door open; he does not move
T["end"] = T["cut5"] + 1.50          # HOLD 1.5 (script): he does not move
T = {k: round(v, 2) for k, v in T.items()}
N = int((T["end"] + 0.4) * SR); out = np.zeros(N)
def put(x, at, g=0.0):
    i = int(at * SR)
    if i < 0: x = x[-i:]; i = 0
    x = x[: N - i] * db(g); out[i:i + len(x)] += x
ref = rms(clip[B1][0])
def lvl(x, rel): return x / rms(x) * ref * db(rel)
def gate(x, t0, t1, ramp=0.03, start=0.0):
    tt = np.arange(len(x)) / SR + start
    return x * np.clip((tt - t0) / ramp + 1, 0, 1) * np.clip((t1 - tt) / ramp + 1, 0, 1)
def phone_fx(x, g=-1.5):
    y = lp(hp(x, 320, 4), 3300, 4); pk = np.abs(x).max()
    return np.tanh(2.2 * y / pk) * pk * db(g)
def tone(freqs, dur, amp=1.0):
    tt = np.arange(int(dur * SR)) / SR
    return fade(sum(np.sin(2 * np.pi * f * tt) for f in freqs) * amp, 0.01, 0.02)

# voice
Y, PRE, sp, PH = clip[B1]; put(Y, T["b1"] - PRE)                                        # direct, walking
Y, PRE, sp, PH = clip[M1]; k = int((PRE + SPLIT) * SR)
put(fade(Y[:k], 0.002, 0.05), T["m1a"] - PRE)                                            # direct, her face
put(phone_fx(fade(Y[k:], 0.03, 0.06), -5.0), T["m1a"] + 0.15 + SPLIT)                    # PHONE in his shot
Y, PRE, sp, PH = clip[B2]; put(Y, T["b2"] - PRE)                                        # direct, his close-up
Y, PRE, sp, PH = clip[M2]; put(phone_fx(fade(Y, 0.02, 0.06), -5.0), T["m2"] - PRE)      # PHONE on his close-up

# his glass office by day: air handling, low, the whole of his shots (placeholder room tone, as scene 5)
def office(t0, t1):
    air = lvl(lp(hp(load(S4 + "fs-803447_15375955.mp3", 20.0, t1 - t0 + 0.4), 40), 900), -31)
    return gate(air, t0, t1, ramp=0.03, start=t0)
put(fade(office(0.0, T["cut2"]), 0.8, 0.0), 0.0)
put(office(T["cut3"], T["end"] + 0.4), T["cut3"])
# her hall at evening under S9-02 only: fan, the lane settling
def hall_bed(t0, t1, off):
    fan = lvl(hp(load(S4 + "fs-803447_15375955.mp3", 6.0 + off, t1 - t0 + 0.6), 60), -31)
    lane = lvl(hp(load(HK + "fs-562250_2674794.mp3", 30.0 + off, t1 - t0 + 0.6), 200), -34)
    return gate(fan + lane, t0, t1, ramp=0.03, start=t0)
put(hall_bed(T["cut2"], T["cut3"], 5.0), T["cut2"])
# ringback in his ear (Indian double ring: 400 Hz x 25 Hz), heard small through his phone
def ring():
    seg = tone([400], 0.4) * (0.6 + 0.4 * np.sin(2 * np.pi * 25 * np.arange(int(0.4 * SR)) / SR))
    return np.concatenate([seg, np.zeros(int(0.2 * SR)), seg])
put(lvl(phone_fx(ring()), -25), T["ring"])
click = np.random.default_rng(3).normal(0, 1, int(0.03 * SR)) * np.exp(-np.arange(int(0.03 * SR)) / SR / 0.006)
put(lvl(lp(hp(click, 600), 3000), -27), T["pickup"])                                    # her keypad phone answers
# the line goes dead: his smartphone's soft call-ended tone (two short low tones), then only the office
put(lvl(lp(tone([480], 0.12), 3000), -27), T["dead"]); put(lvl(lp(tone([360], 0.16), 3000), -28), T["dead"] + 0.18)
# S9-05: the meeting room door held open: a soft glass-door hush (filtered noise swell)
hush = np.random.default_rng(9).normal(0, 1, int(0.6 * SR)) * np.sin(np.linspace(0, np.pi, int(0.6 * SR))) ** 2
put(lvl(lp(hp(hush, 250), 2500), -30), T["cut5"] - 0.10)

out *= db(-1.0) / np.abs(out).max()
out = fade(out, 0.3, 0.4)
save("scene9-voice.wav", out)
info["layout"] = dict(times=T, split_after_chhutti_s=round(SPLIT, 2), frames_30fps={k: int(round(v * FPS)) for k, v in T.items()},
                      length=round(N / SR, 2),
                      voice="his lines DIRECT; her 'Beta! School ki chhutti ho gayi?' DIRECT on her face; "
                            "'Seedha ghar aana...' and 'Rakhti hoon...' PHONE voice in his shots (320-3300 Hz, light "
                            "saturation, -5 dB); Mummy aged by the approved post chain",
                      sounds={"office air": "fs-803447 low-passed (placeholder room tone, as scene 5)",
                              "hall fan + lane": "fs-803447, fs-562250 (as scene 5)",
                              "ringback, pickup click, call-ended tone, door hush": "synthesized here"},
                      note="Freesound CC0 or synthesized; voice + rough layout for listening, not the final mix; "
                           "no footsteps (the walk is seen, not heard)")
json.dump(info, open("s9.json", "w"), indent=1, ensure_ascii=False)
print(json.dumps(info, indent=1, ensure_ascii=False))
