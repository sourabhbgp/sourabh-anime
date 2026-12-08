"""Reel 14 Darwaza, scene 10 voice cut + scene-10 voice layout (S10-PLAN-REFS-BRIEF.md, 2026-12-08).

Run from this folder:  ../../../../.venv-voice/bin/python make_s10.py
Cuts scene 10's eight beats from the first full recording (voice/dialogue-full.wav, version A: take s10-b, and s10-a
for "itna sa", the picks in picks.json; Kahani is the only old-Mummy voice allowed), with handles and fades.
Mummy 68's five lines are aged with the APPROVED old-Mummy post chain (voice/OLD-MUMMY-RECIPE.md: age_voice.py with
its defaults, the same settings as the hook and scene 7). Beta 45 (Chinku) stays as taken (no age recipe exists for
him; his 45 is in the slow, low delivery of the take). No ElevenLabs calls.
Lays the scene out on director/PLAN-scene10.md's times: the dusk lane, his finger on the switch, the long held chime
(the hook's own fs-709948 strike every 1.24 s), inside her line, the door, his "Daantogi nahi?" WITH the bell still
ringing (the old game), the bell cut dead after it, then the lines, his sobs, the last hold.
Writes 10-*.wav (aged where Mummy), 10-*-plain.wav (Mummy before aging), scene10-voice.wav, s10.json.
"""
import json, subprocess
import numpy as np
from scipy.signal import butter, sosfilt

SR = 48000
ROOT = "../"
HK = "../../sound/hook/src/"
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
def measure(m):
    F = f0(m)
    return dict(phrases_s=phrases(m), f0_p10_p50_p90=[int(v) for v in np.nanpercentile(F, [10, 50, 90])],
                voiced_share=round(float(np.mean(~np.isnan(F))), 2))

BEATS = {x["id"]: x for x in json.load(open(ROOT + "dialogue-full.json"))["beats"]}
IDS = ["10-mummy-aa-gaya", "10-beta-daantogi", "10-mummy-aap-kaun", "10-beta-pehchaana", "10-mummy-itna-sa",
       "10-mummy-ghanti-mat", "10-beta-crying", "10-mummy-ghar-jaiye"]
info, CLIP = {}, {}
for bid in IDS:
    b = BEATS[bid]
    x = load(ROOT + "dialogue-full.wav", b["start"], b["duration"])
    on, off = bounds(x); pre, post = 0.10, 0.25
    a, z = max(0, on - pre), min(len(x) / SR, off + post)
    clip = fade(x[int(a * SR):int(z * SR)], 0.01, 0.08)
    if b["speaker"] == "MUMMY":
        save(bid + "-plain.wav", clip)
        subprocess.run([VENV_PY, "../scripts/age_voice.py", bid + "-plain.wav", bid + ".wav"], check=True)
        Y = load(bid + ".wav"); post_s = "voice/scripts/age_voice.py defaults (OLD-MUMMY-RECIPE.md)"
    else:
        Y = clip; save(bid + ".wav", Y); post_s = "none (Beta 45 as taken)"
    on2, off2 = bounds(Y)
    m = Y[int(on2 * SR):int(off2 * SR)]
    CLIP[bid] = dict(y=Y, pre=on2, sp=off2 - on2)
    info[bid] = dict(file=bid + ".wav", text=b["text"], speaker=b["speaker"], src="voice/dialogue-full.wav",
                     take=b["take"], match=b["match"], src_from=round(b["start"] + a, 3), src_to=round(b["start"] + z, 3),
                     post=post_s, handle_pre=round(on2, 3), length=round(len(Y) / SR, 3), speech=round(off2 - on2, 3),
                     measure=measure(m))

# ---- scene 10 layout (director/PLAN-scene10.md, scene clock, seconds) ----
sp = {k: v["sp"] for k, v in CLIP.items()}
T = {}
T["s01_wide"] = 0.00                    # S10-01 (dissolve in 0.7 s from scene 9's frozen corridor)
T["s02_switch"] = 3.00                  # S10-02 his hand comes to the old switch
T["press"] = 3.60                       # the finger lands: the long ring starts (held)
T["s03_face"] = 4.80                    # S10-03 his face under the porch lamp, waiting, finger up
T["s04_seat"] = 6.80                    # S10-04 inside: her head up, the face lights up (S6-01 camera)
T["aa_gaya"] = T["s04_seat"] + 0.40
T["s05_hurry"] = T["aa_gaya"] + sp["10-mummy-aa-gaya"] + 0.25   # S10-05 she hurries down the hall (S6-03b)
T["s06_door"] = T["s05_hurry"] + 1.60   # S10-06 the door opens, over her shoulder, arms out, looking DOWN: nobody
T["s07_up"] = T["s06_door"] + 1.90      # S10-07 she looks UP: the tall man (her eye line, low angle)
T["s08_him"] = T["s07_up"] + 1.50       # S10-08 close-up him
T["daantogi"] = T["s08_him"] + 0.25
T["bell_stop"] = T["daantogi"] + sp["10-beta-daantogi"] + 0.10   # he eases the press: the chime dies
T["s09_her"] = T["bell_stop"] + 0.05    # S10-09 close-up her: joy > polite (in-between in the 0.6 hold)
T["aap_kaun"] = T["daantogi"] + sp["10-beta-daantogi"] + 0.60    # script HOLD 0.6
T["s10_him"] = T["aap_kaun"] + sp["10-mummy-aap-kaun"] + 1.00     # script HOLD 1.0 on her polite face
T["pehchaana"] = T["s10_him"] + 0.30
T["s11_two"] = T["pehchaana"] + sp["10-beta-pehchaana"] + 0.40   # S10-11 two-shot, her hand at his waist
T["itna_sa"] = T["s11_two"] + 0.25
T["s12_her"] = T["itna_sa"] + sp["10-mummy-itna-sa"] + 0.35      # S10-12 her, the gentle scold
T["ghanti_mat"] = T["s12_her"] + 0.20
T["s13_hand"] = T["ghanti_mat"] + sp["10-mummy-ghanti-mat"] + 0.30   # S10-13 his hand falls from the switch
T["s14_bow"] = T["s13_hand"] + 0.60 + 1.00                          # the fall 0.6 s + script HOLD 1.0
T["sobs"] = T["s14_bow"] + 0.70
T["s15_pallu"] = T["s14_bow"] + 3.40    # S10-15 she bends, wipes his face with her pallu
T["ghar_jaiye"] = T["s15_pallu"] + 0.60
T["s16_lane"] = T["ghar_jaiye"] + sp["10-mummy-ghar-jaiye"] + 0.50   # S10-16 her eyes go past him to the lane
T["s17_last"] = T["s16_lane"] + 2.40    # S10-17 LAST PICTURE
T["fade"] = T["s17_last"] + 4.00        # script HOLD 4.0, then 1.0 s fade to black
T["end"] = T["fade"] + 1.00
T = {k: round(v, 2) for k, v in T.items()}

N = int((T["end"] + 0.3) * SR); out = np.zeros(N)
def put(x, at, g=0.0):
    i = int(at * SR)
    if i < 0: x = x[-i:]; i = 0
    x = x[: N - i] * db(g); out[i:i + len(x)] += x
def gate(t0, t1, ramp=0.03):
    tt = np.arange(N) / SR
    return np.clip((tt - t0) / ramp + 1, 0, 1) * np.clip((t1 - tt) / ramp + 1, 0, 1)
ref = rms(CLIP["10-mummy-aap-kaun"]["y"])
def lvl(x, rel): return x / rms(x) * ref * db(rel)

# voices: all DIRECT (on the speaker's face, lip flap) except the sobs (on the bow, face down)
LINE_AT = {"10-mummy-aa-gaya": "aa_gaya", "10-beta-daantogi": "daantogi", "10-mummy-aap-kaun": "aap_kaun",
           "10-beta-pehchaana": "pehchaana", "10-mummy-itna-sa": "itna_sa", "10-mummy-ghanti-mat": "ghanti_mat",
           "10-beta-crying": "sobs", "10-mummy-ghar-jaiye": "ghar_jaiye"}
for bid, k in LINE_AT.items():
    put(CLIP[bid]["y"], T[k] - CLIP[bid]["pre"])
# his sobs go on, low, under the last picture (the second half of the same take, -9 dB), never under her line
cy = CLIP["10-beta-crying"]["y"]; half = cy[len(cy) // 2:]
put(fade(half, 0.15, 0.6), T["s17_last"] + 0.3, -9)

# the bell: the hook's held chime, cut dead at bell_stop. Outside (S10-02/03, 07/08) through the door; inside
# (S10-04/05) clear in the hall; ducked under his "Daantogi nahi?" (the old game: he rings till she scolds)
craw = load(HK + "fs-709948_3199363.mp3")
ce = np.abs(craw); c_on = int(np.argmax(ce > ce.max() * db(-24)))
chime = fade(hp(craw[c_on - int(0.002 * SR): int(2.86 * SR)], 180), 0.001, 0.35)
bell = np.zeros(N); t = T["press"]
while t < T["bell_stop"]:
    i = int(t * SR); c = chime[: N - i]; bell[i:i + len(c)] += c; t += 1.24
cut = int(T["bell_stop"] * SR); bell[cut:cut + int(0.025 * SR)] *= np.linspace(1, 0, int(0.025 * SR)); bell[cut + int(0.025 * SR):] = 0
bell = bell / rms(chime) * ref
through_door = lp(hp(bell, 240), 3200)
duck = 1 - (1 - db(-10)) * gate(T["daantogi"] - 0.1, T["daantogi"] + sp["10-beta-daantogi"], 0.08)
outside = gate(0, T["s04_seat"], 0.02) + gate(T["s06_door"], 99, 0.02)
inside = gate(T["s04_seat"], T["s06_door"], 0.02)
put((through_door * outside * db(-9) + lp(bell, 9000) * inside * db(-8)) * duck, 0.0)

# beds: the dusk lane outside (fs-689356), the hall room inside (fs-635732); low, never under a line louder than -24
lane = lp(hp(load(HK + "fs-689356_1661766.mp3", 21.5, T["end"] + 0.5), 150), 8000)[:N]
lane = np.pad(lane, (0, max(0, N - len(lane))))
room = hp(load(HK + "fs-635732_612689.mp3", 86.5, T["end"] + 0.5), 130)[:N]
room = np.pad(room, (0, max(0, N - len(room))))
put(lvl(lane, -26) * (outside + 0.0) + lvl(room, -32) * inside, 0.0)

out *= db(-1.0) / np.abs(out).max()
out = fade(out, 0.7, 1.0)
save("scene10-voice.wav", out)
P = {bid: [round(T[k], 2), round(T[k] + sp[bid], 2)] for bid, k in LINE_AT.items()}
info["layout"] = dict(times=T, lines_scene=P, frames_30fps={k: int(round(v * FPS)) for k, v in T.items()},
                      length=round(T["end"], 2),
                      voice="all lines DIRECT on the speaker's face (lip flap); the sobs on the bow (face down); "
                            "Mummy aged by the approved post chain; Beta 45 as taken",
                      sounds={"doorbell": "fs-709948 (hook src, CC0), held, 1.24 s strikes, cut dead after Daantogi nahi?",
                              "lane": "fs-689356 (hook src), dusk lane outside", "room": "fs-635732 (hook src), the hall"},
                      note="voice + rough sound layout for listening, not the final mix; no music here "
                           "(the score enters low from his first sob: the mix's)")
json.dump(info, open("s10.json", "w"), indent=1, ensure_ascii=False)
print(json.dumps({k: (v if k == "layout" else {kk: v[kk] for kk in ("take", "speech", "measure")}) for k, v in info.items()}, indent=1))
