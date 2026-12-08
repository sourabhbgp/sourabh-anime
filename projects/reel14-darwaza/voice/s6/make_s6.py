"""Reel 14 Darwaza, scene 6 voice cut + scene-6 voice layout (S6-PLAN-REFS-BRIEF.md, 2026-12-05).

Run from this folder:  ../../../../.venv-voice/bin/python make_s6.py
Cuts the two lines of scene 6 from the first full recording (voice/dialogue-full.wav, take s06-b, the pick in both
picks.json and picks-B.json for the boy; version A for Mummy: Kahani, the SAME Mummy voice, never Dulari):
  SMALLBOY (Pintu) "Dadi, aapko pata hai na, hum hi bajate hain? Phir bhi aap daud ke kyun aati hain?"  DIRECT
      ("Dadi," lands on shot 2 where he is small on the step; the rest on his face, shot 3)
  MUMMY (Kahani + the approved old-Mummy post chain, voice/OLD-MUMMY-RECIPE.md section 2, voice/scripts/age_voice.py
      defaults) "Itni lambi ghanti sirf mera Beta bajata tha. [pause] Kisi din sach mein woh aa gaya toh?"  DIRECT,
      on her close-up (shot 4), the scene's peak
The Mummy take is the plain-Kahani take (no [old voice] cue: recorded before the recipe); the post chain makes her
the hook's woman. A cue re-take per the recipe is the upgrade if he wants it (no ElevenLabs calls here).
Rough beds on director/PLAN-scene6.md's times: the old bell (fs-440870, the hook's press) inside, her slower
slipper steps, the bolt, the dusk lane opening up with the door, the boys' laughter and chappals running off, a moth
at the porch lamp. Not the final mix. Writes 06-*.wav, scene6-voice.wav, s6.json here.
"""
import json, subprocess
import numpy as np
from scipy.signal import butter, sosfilt

SR = 48000
ROOT = "../"
HK, R2 = "../../sound/hook/src/", "../../sound/r2src/"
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

BEATS = {x["id"]: x for x in json.load(open(ROOT + "dialogue-full.json"))["beats"]}
info = {}
def cut(bid, words, syl, age=False):
    b = BEATS[bid]
    x = load(ROOT + "dialogue-full.wav", b["start"], b["duration"])   # only this beat's window
    if age:   # the approved post chain, default settings (pitch -1.5 st formants kept, tempo 0.93, tremor, breath)
        save("_raw.wav", x)
        subprocess.run(["../../../../.venv-voice/bin/python", "../scripts/age_voice.py", "_raw.wav", "_aged.wav"],
                       check=True, capture_output=True)
        import soundfile as sf; x = sf.read("_aged.wav")[0].astype(np.float64)
        if x.ndim > 1: x = x.mean(1)
        import os; os.remove("_raw.wav"); os.remove("_aged.wav")
    on, off = bounds(x); pre, post = 0.08, 0.20
    a, z = max(0, on - pre), min(len(x) / SR, off + post)
    Y = fade(x[int(a * SR):int(z * SR)], 0.01, 0.08); PRE = on - a
    save(bid + ".wav", Y)
    sp = off - on
    m = Y[int(PRE * SR):int((PRE + sp) * SR)]
    PH = phrases(m); F = f0(m); talk = sum(q - p for p, q in PH); q4 = len(F) // 4
    info[bid] = dict(file=bid + ".wav", text=b["text"], src="voice/dialogue-full.wav", take=b["take"],
                     post=("voice/scripts/age_voice.py defaults (OLD-MUMMY-RECIPE.md section 2)" if age else "none"),
                     src_from=round(b["start"] + (a if not age else 0), 3), handle_pre=round(PRE, 3),
                     length=round(len(Y) / SR, 3), speech=round(sp, 3),
                     measure=dict(phrases_s=PH, words=words, syl_per_s_talking=round(syl / talk, 2),
                                  f0_p10_p50_p90=[int(v) for v in np.nanpercentile(F, [10, 50, 90])],
                                  f0_first_q=int(np.nanmedian(F[:q4])), f0_last_q=int(np.nanmedian(F[-q4:]))))
    return Y, PRE, PH, m

BOY, BPRE, BPH, bm = cut("06-boy-kyun-aati", ["Dadi,", "aapko pata hai na,", "hum hi bajate hain?",
                                              "Phir bhi aap daud ke kyun aati hain?"], 25)
MUM, MPRE, MPH, mm = cut("06-mummy-lambi-ghanti", ["Itni lambi ghanti sirf mera Beta bajata tha.", "(pause)",
                                                   "Kisi din sach mein", "woh aa gaya toh?"], 26, age=True)

# ---- scene 6 layout (PLAN-scene6.md, scene clock) ----
# Pace (Sourabh): slow, Poora / Mummy ka Birthday; holds and music carry it. He cuts down later.
T = {}
T["ring"] = 0.00     # (Sourabh 2026-12-05: the chair/rise echo is DROPPED; the scene opens outside on the finger, mid-ring)
T["cut2"] = 0.00     # shot 2 REVEAL (cut from the hook, so never seen): the SMALL finger on the old yellowed switch, held
T["cut3"] = 0.90     # shot 3 inside: she hurries down the hall toward the door (toward camera), a smile ready; slower than the hook
T["cut4"] = 2.10     # shot 4 outside, low from the gate: big boys giggling below the step, the small one on tiptoe at the switch
T["boys_bolt"] = 2.30  # the big boys hear her slippers at the door and bolt down the path past camera
T["bell_dead"] = 2.60  # the small finger comes off late: the ring dies; he turns, too slow
T["bolt"] = 2.90     # the door bolt from inside: click, slide
T["cut5"] = 3.25     # shot 5: the door opens over her shoulder: the lane... nobody; the big boys gone, only him frozen at the gate
T["dadi"] = T["cut5"] + 1.30                       # he is small at the gate; "Dadi," before we see his face
T["cut6"] = round(T["dadi"] + (BPH[0][1] + BPH[1][0]) / 2, 2)   # cut in the gap after "Dadi,": his MCU
T["boy_end"] = T["dadi"] + BPH[-1][1]
T["cut7"] = T["boy_end"] + 0.25                    # hard cut to her close-up (face size changes)
T["mum"] = T["cut7"] + 0.90                        # HOLD on her: breath settling, the small smile, eyes go past him to the lane
T["mum_pause"] = T["mum"] + MPH[-3][1]
T["mum_end"] = T["mum"] + MPH[-1][1]
T["cut8"] = T["mum_end"] + 1.10                    # the close-up holds after "toh?" (peak), then the wide from the gate
T["boy_runs"] = T["cut8"] + 0.60                   # shot 8: he backs off, turns, runs out past camera
T["end"] = T["cut8"] + 3.20                        # she stays at the door alone, HOLD
T = {k: round(v, 2) for k, v in T.items()}
N = int((T["end"] + 0.4) * SR); out = np.zeros(N)
def put(x, at, g=0.0):
    i = int(at * SR)
    if i < 0: x = x[-i:]; i = 0
    x = x[: N - i] * db(g); out[i:i + len(x)] += x
ref = rms(bm)
def lvl(x, rel): return x / rms(x) * ref * db(rel)
def gate(x, t0, t1, ramp=0.03, start=0.0):
    tt = np.arange(len(x)) / SR + start
    g = np.clip((tt - t0) / ramp + 1, 0, 1) * np.clip((t1 - tt) / ramp + 1, 0, 1)
    return x * g

# voices, direct (dry); Mummy matched to the boy's speech level, 1 dB under (she is close and soft)
put(BOY, T["dadi"] - BPRE)
put(MUM / rms(mm) * rms(bm) * db(-1.0), T["mum"] - MPRE)

# the old bell (the hook's press): inside the hall on shots 1 and 3, through the shut door outside on shots 2 and 4,
# dying when the small finger comes off
braw = load(HK + "fs-440870_1751509.mp3", 2.75, T["bell_dead"] + 0.3)
bin_ = lvl(lp(braw, 9000), -9)
bout = lvl(lp(hp(braw, 220, 2), 3000, 2), -12)
inside = [(-1, T["cut2"]), (T["cut3"], T["cut4"])]; outside = [(T["cut2"], T["cut3"]), (T["cut4"], T["bell_dead"])]
for t0, t1 in inside: put(gate(bin_, t0, t1, ramp=0.01), 0.0)
for t0, t1 in outside: put(fade(gate(bout, t0, t1, ramp=0.01), 0.0, 0.10 if t1 == T["bell_dead"] else 0.0), 0.0)
# a dry click as the finger lifts (hook src)
put(fade(lvl(lp(load(HK + "fs-348225_482507.mp3", 0.0, 0.14), 6000), -24), 0.002, 0.03), T["bell_dead"])
# her hall room tone under the inside shots
room = lvl(hp(load(HK + "fs-635732_612689.mp3", 60.0, T["cut4"] + 0.3), 130), -31)
for t0, t1 in inside: put(gate(room, t0, t1, ramp=0.02), 0.0)
# her slower steps (65): clear inside on shot 3, one more muffled through the door on shot 4
for k, t in enumerate([T["cut3"] + 0.10, T["cut3"] + 0.62, T["cut3"] + 1.12]):
    st = load(HK + "fs-260120_1480854.mp3", [2.66, 3.99, 2.66][k], 0.35)
    put(fade(lvl(st, -20), 0.003, 0.08), t)
    sl = load(HK + "fs-452865_9101469.mp3", [2.18, 2.68, 2.18][k], 0.30)
    put(fade(lvl(sl, -24), 0.003, 0.08), t + 0.09)
put(fade(lp(lvl(load(HK + "fs-260120_1480854.mp3", 3.99, 0.35), -24), 1800), 0.003, 0.08), T["cut4"] + 0.15)
# the boys outside: stifled giggles while he presses (shots 2, 2b), then laughter running off
gig = load(HK + "fs-371342_5302340.mp3", 1.20, 0.45)
put(fade(lvl(gig, -22), 0.01, 0.1), T["cut2"] + 0.35); put(fade(lvl(gig, -20), 0.01, 0.1), T["cut4"] + 0.02)
# the bolt (scene 2's real metal bolt): click, slide, clunk, through the door
bolt = load(R2 + "fs-715659_97550.mp3", 3.56, 0.42)
put(fade(lvl(lp(bolt, 4000), -16), 0.002, 0.08), T["bolt"])
# her breath, out of breath at the door (shot 2), a soft settle before her line (shot 4)
gasp = load(HK + "fs-471875_9930452.mp3")
put(fade(lvl(lp(hp(gasp, 140), 5000), -26), 0.05, 0.3), T["cut5"] + 0.20)
# the dusk lane: outside on shots 2 and 4, then open from the door on (shot 5 on), quieter under the lines
lane = lvl(hp(load(HK + "fs-689356_1661766.mp3", 21.5, T["end"] + 0.6), 200, 4), -24)
lane = lane * db(np.interp(np.arange(len(lane)) / SR,
                           [0, T["dadi"] - 0.2, T["boy_end"], T["mum"], T["mum_end"], T["cut8"], T["end"]],
                           [0, -4, -4, -5, -5, -1, -1]))
for t0, t1 in [(T["cut2"], T["cut3"]), (T["cut4"], 99)]: put(gate(lane, t0, t1, ramp=0.02), 0.0)
# the boys' laughter running off, far (the two big ones already at the lane's end)
laugh = lvl(lp(hp(load(HK + "fs-480702_2524442.mp3", 1.3, 2.2), 300), 5000), -14)
put(fade(laugh * np.linspace(1, db(-14), len(laugh)), 0.03, 0.5), T["boys_bolt"])
run = load(HK + "fs-273100_4181170.mp3", 6.0, 1.6)
put(fade(lvl(run, -16) * np.linspace(1, db(-22), len(run)), 0.01, 0.4), T["boys_bolt"])
# shot 8: his chappals, slapping away past camera (nearer, then gone down the lane)
run2 = load(HK + "fs-273100_4181170.mp3", 11.0, 2.2)
put(fade(lvl(run2, -14) * np.linspace(1, db(-24), len(run2)), 0.01, 0.6), T["boy_runs"])
# a moth ticking the porch lamp in her close-up's pause (small)
moth = load(HK + "fs-131340_1513948.mp3", 1.85, 0.5)
put(fade(lvl(hp(moth, 900), -32), 0.01, 0.1), T["mum_pause"] - 0.5)

out *= db(-1.0) / np.abs(out).max()
out = fade(out, 0.02, 0.4)
save("scene6-voice.wav", out)
info["layout"] = dict(times=T, frames_30fps={k: int(round(v * FPS)) for k, v in T.items()}, length=round(N / SR, 2),
                      voice="both DIRECT (dry). Boy: 'Dadi,' on shot 2 (he is small on the step), the rest on his MCU. "
                            "Mummy: plain-Kahani take through the approved old-Mummy post chain, on her close-up.",
                      sounds={"old doorbell": "fs-440870 v23 (the hook bell, one held press from 2.75 s)",
                              "hall room tone": "fs-635732 kyles (hook src)",
                              "slipper steps": "fs-260120 SpliceSound + fs-452865 jrsevers3 (hook src)",
                              "finger off the switch": "fs-348225 tbrook (hook src)",
                              "boys giggling (stifled)": "fs-371342 Iamgiorgio (hook src)",
                              "door bolt": "fs-715659 TRP 'Lock, metal bolt unlock, door' (r2src)",
                              "her breath": "fs-471875 wintuh (hook src)",
                              "dusk lane": "fs-689356 felix.blume (hook src)",
                              "boys laughing off": "fs-480702 craigsmith (hook src)",
                              "chappals running": "fs-273100 sturmankin (hook src)",
                              "moth at the lamp": "fs-131340 nahmandub (hook src)"},
                      note="all Freesound CC0; voice + rough sound layout for listening, not the final mix")
json.dump(info, open("s6.json", "w"), indent=1, ensure_ascii=False)
print(json.dumps(info, indent=1, ensure_ascii=False))
