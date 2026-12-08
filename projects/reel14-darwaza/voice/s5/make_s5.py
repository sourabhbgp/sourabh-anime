"""Reel 14 Darwaza, scene 5 voice cut + scene-5 voice layout (S5-PLAN-REFS-BRIEF.md, 2026-12-05).

Run from this folder:  ../../../../.venv-voice/bin/python make_s5.py
Cuts the three lines of scene 5 from the first full recording (voice/dialogue-full.wav, take s05-c, the pick in both
picks.json and picks-B.json) with handles and fades, measures them, and lays the scene out on director/PLAN-scene5.md:
  her "Beta, is saal toh aaoge na?"  = PHONE voice in HIS shot (we watch him half listen, eyes on the screen)
  his "Dekhta hoon, Mummy... kal karta hoon." = DIRECT on his face (lip flap), then he ends the call
  her "[laughs softly] Haan haan, tum kaam karo..." = DIRECT on her face, to a line that is already dead
Phone sounds are synthesized here (ringback in her ear, his phone buzzing on the desk, his thumb, the end tone on her
keypad mobile). Beds: her hall at evening (fan, the lane settling) and his office at night (air handling, a far
printer-less hum, nothing readable). No ElevenLabs calls. Writes 05-*.wav, scene5-voice.wav, s5.json here.
"""
import json, subprocess
import numpy as np
from scipy.signal import butter, sosfilt

SR = 48000
ROOT = "../"
HK, S4 = "../../sound/hook/src/", "../../sound/s4/src/"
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
def phrases(x, thr=-40, min_gap=0.12):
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

BEATS = {"05-mummy-is-saal": (8, "Beta, is saal toh aaoge na?"),
         "05-beta-dekhta-hoon": (19, "Dekhta hoon, Mummy... meeting shuru ho rahi hai, kal karta hoon."),
         "05-mummy-kaam-karo": (19, "[laughs softly] Haan haan, tum kaam karo. Main kahan bhaagi ja rahi hoon.")}
src = {x["id"]: x for x in json.load(open(ROOT + "dialogue-full.json"))["beats"]}
info, clip, M = {}, {}, {}
for bid, (syl, text) in BEATS.items():
    b = src[bid]
    x = load(ROOT + "dialogue-full.wav", b["start"], b["duration"])   # only this beat's window
    on, off = bounds(x); pre, post = 0.08, 0.18
    a, z = max(0, on - pre), min(len(x) / SR, off + post)
    Y = fade(x[int(a * SR):int(z * SR)], 0.01, 0.06); PRE = on - a
    save(bid + ".wav", Y)
    sp = off - on; m = Y[int(PRE * SR):int((PRE + sp) * SR)]
    PH = phrases(m); F = f0(m); talk = sum(q - p for p, q in PH); q4 = len(F) // 4
    clip[bid] = (Y, PRE, sp, PH); M[bid] = m
    info[bid] = dict(file=bid + ".wav", text=text, src="voice/dialogue-full.wav", take=b["take"],
                     src_from=round(b["start"] + a, 3), src_to=round(b["start"] + z, 3), handle_pre=round(PRE, 3),
                     length=round(len(Y) / SR, 3), speech=round(sp, 3),
                     measure=dict(phrases_s=PH, syl_per_s_talking=round(syl / talk, 2),
                                  f0_p10_p50_p90=[int(v) for v in np.nanpercentile(F, [10, 50, 90])],
                                  f0_first_q=int(np.nanmedian(F[:q4])), f0_last_q=int(np.nanmedian(F[-q4:]))))

M1, B1, M2 = "05-mummy-is-saal", "05-beta-dekhta-hoon", "05-mummy-kaam-karo"
# ---- scene 5 layout (PLAN-scene5.md, scene clock) ----
T = {}
T["in"] = 0.00                                   # 30-frame time dissolve from S4-03b (48, morning) to S5-01 (55, evening)
T["ring1"] = 0.55                                # ringback in her ear (Indian double ring), one cycle
T["cut2"] = 2.20                                 # his office at night: his phone buzzing on the desk
T["pickup"] = T["cut2"] + 0.45                   # he picks it up without looking away from the screens
T["m1"] = T["cut2"] + 0.90                       # her voice in his phone
T["m1_end"] = T["m1"] + clip[M1][2]
T["knock"] = T["m1_end"] - 0.25                  # the colleague at the glass door: two knuckle taps, then taps his watch
T["cut3"] = T["m1_end"] + 0.45                   # closer on him; colleague soft behind the glass
T["b1"] = T["cut3"] + 0.30
T["b1_end"] = T["b1"] + clip[B1][2]
T["hangup"] = T["b1_end"] + 0.12                 # thumb on the screen: the call is ended on his side
T["cut4"] = T["b1_end"] + 0.55                   # back to her, same framing as shot 1
T["m2"] = T["cut4"] + 0.25                       # she answers a line that is already dead, warm, a little laugh
T["m2_end"] = T["m2"] + clip[M2][2]
T["cut5"] = T["m2_end"] + 0.50                   # her smile held a beat, she lowers the phone: insert on the screen
T["endtone"] = T["cut5"] + 0.15                  # the keypad mobile's end tone (she sees "call ended": a red icon)
T["dis6"] = T["cut5"] + 1.40                     # 24-frame time dissolve: the next evening
T["s6"] = T["dis6"] + 0.80                       # the silent phone in her lap, her eyes on the door
T["end"] = T["s6"] + 2.20                        # HOLD (the scene's pain beat): only the room
T = {k: round(v, 2) for k, v in T.items()}
N = int((T["end"] + 0.4) * SR); out = np.zeros(N); t = np.arange(N) / SR
def put(x, at, g=0.0):
    i = int(at * SR)
    if i < 0: x = x[-i:]; i = 0
    x = x[: N - i] * db(g); out[i:i + len(x)] += x
ref = rms(M[M2])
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
Y, PRE, sp, PH = clip[M1]; put(phone_fx(fade(Y, 0.02, 0.06), -5.0), T["m1"] - PRE)        # PHONE in his shot
Y, PRE, sp, PH = clip[B1]; put(Y, T["b1"] - PRE)                                       # direct, his face
Y, PRE, sp, PH = clip[M2]; put(Y, T["m2"] - PRE)                                       # direct, her face

# shot 1 + 4 + 6: her hall at evening: fan, the lane settling outside (birds), quiet
def hall_bed(t0, t1, seed_off):
    fan = lvl(hp(load(S4 + "fs-803447_15375955.mp3", 6.0 + seed_off, t1 - t0 + 0.6), 60), -31)
    lane = lvl(hp(load(HK + "fs-562250_2674794.mp3", 30.0 + seed_off, t1 - t0 + 0.6), 200), -34)
    return gate(fan + lane, t0, t1, ramp=0.03, start=t0)
put(fade(hall_bed(0.0, T["cut2"], 0.0), 0.4, 0.0), 0.0)
put(hall_bed(T["cut4"], T["dis6"] + 0.8, 3.0), T["cut4"])
put(fade(hall_bed(T["dis6"], T["end"] + 0.4, 12.0), 0.8, 0.4), T["dis6"])           # next evening: crossfades through the dissolve
# ringback in her ear (Indian: 400 Hz x 25 Hz, 0.4 on, 0.2 off, 0.4 on), heard small through her phone
rb = np.concatenate([tone([400], 0.4) * (0.6 + 0.4 * np.sin(2 * np.pi * 25 * np.arange(int(0.4 * SR)) / SR)),
                     np.zeros(int(0.2 * SR)),
                     tone([400], 0.4) * (0.6 + 0.4 * np.sin(2 * np.pi * 25 * np.arange(int(0.4 * SR)) / SR))])
put(lvl(phone_fx(rb), -24), T["ring1"])
put(lvl(phone_fx(tone([400], 0.18)), -27), T["cut2"] - 0.22)                            # second ring starts, cut off by the cut

# shots 2 + 3: his office at night: air handling, low; a phone buzzing on the desk; the glass knock; his thumb
def office(t0, t1):
    air = lvl(lp(hp(load(S4 + "fs-803447_15375955.mp3", 20.0, t1 - t0 + 0.4), 40), 900), -30)
    return gate(air, t0, t1, ramp=0.03, start=t0)
put(office(T["cut2"], T["cut4"]), T["cut2"])
bz = np.zeros(int(0.45 * SR)); bt = np.arange(len(bz)) / SR
bz = np.sign(np.sin(2 * np.pi * 165 * bt)) * (0.5 + 0.5 * np.sign(np.sin(2 * np.pi * 9 * bt)))
put(lvl(lp(fade(bz, 0.005, 0.03), 1200), -22), T["cut2"])                                # buzzing on the desk
lift = np.random.default_rng(5).normal(0, 1, int(0.12 * SR)) * np.exp(-np.arange(int(0.12 * SR)) / SR / 0.03)
put(lvl(lp(hp(lift, 300), 3000), -26), T["pickup"])                                     # the phone leaves the desk
def knock():
    n = int(0.09 * SR); k = np.random.default_rng(2).normal(0, 1, n) * np.exp(-np.arange(n) / SR / 0.012)
    return lp(hp(k, 900), 5000) + 0.4 * tone([1850], 0.09) * np.exp(-np.arange(n) / SR / 0.02)
put(lvl(knock(), -20), T["knock"]); put(lvl(knock(), -21), T["knock"] + 0.17)          # two taps on the glass door
put(lvl(lp(hp(lift, 1500), 6000)[:int(0.04 * SR)], -30), T["hangup"])                    # thumb on the glass screen

# shot 5: her keypad mobile's end tone (three short beeps, small), then only the room
for i in range(3):
    put(lvl(lp(tone([1400], 0.09), 4000), -28), T["endtone"] + i * 0.16)

out *= db(-1.0) / np.abs(out).max()
out = fade(out, 0.3, 0.4)
save("scene5-voice.wav", out)
info["layout"] = dict(times=T, frames_30fps={k: int(round(v * FPS)) for k, v in T.items()}, length=round(N / SR, 2),
                      voice="her first line = PHONE voice in his shot (320-3300 Hz, light saturation, -5 dB: level with the direct lines); his line and her answer DIRECT",
                      sounds={"hall fan": "fs-803447 Valerie-Vivegnis 'Ceiling fan in silent room' (s4 src)",
                              "lane at evening": "fs-562250 (hook src)",
                              "office air": "fs-803447 low-passed (placeholder for an office room tone)",
                              "ringback, buzz, knock, thumb, end tone": "synthesized here"},
                      note="all Freesound CC0 or synthesized; voice + rough sound layout for listening, not the final mix")
json.dump(info, open("s5.json", "w"), indent=1, ensure_ascii=False)
print(json.dumps(info, indent=1, ensure_ascii=False))
