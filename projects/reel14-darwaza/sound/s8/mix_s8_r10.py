"""Reel 14 Darwaza, scene 8 "Her mind goes home" sound r10 (BUILD-R10-BRIEF.md, 2026-12-08), plan
director/PLAN-scene8.md, voice voice/s8/s8.json (the clock: 15.5 s, Tinku's "Pagal Dadi!" v3).
Scene clock t = 0: the first frame of the S7 > S8 dissolve (21 frames, later that evening). Picture ends 15.5 s (465 f);
then the 30-frame S8 > S9 place dissolve (1.0 s): the lane fades out under it (scene 9's office air comes up there).
- Inside (shots 1-3): a very low hall room (fs-635732, its own file position), the cloth lifted in the trunk (fs-154630),
  two soft taps of the shoes on the tile (fs-369889).
- Outside (shots 4-7): the dusk lane (fs-689356, J-cut in under the shoes at 6.3 s), birds settling (fs-562250, low),
  one far scooter (fs-828204) in her end hold.
- Voice: her "Suno!" and "Tumhare saath hi padhta hai." direct on her face, "Mera Beta nahi dikha?" off screen over
  the boys (a touch dull, -1 dB), the ringleader's "Pagal Dadi!" direct, 2 dB under her (a few steps off).
- No footsteps (Sourabh's rule): the boys' chappals running off are left out; no music here (the score is the reel mix's).
Run from this folder: ../../../../.venv-voice/bin/python mix_s8_r10.py   Writes scene8-r10.wav, stems/r10/, scene8-r10.json.
"""
import json, sys
sys.path.insert(0, "../r10")
from lib10 import *

HS, VD = "../hook/src/", "../../voice/s8/"
J = json.load(open(VD + "s8.json")); C = J["lines"]; F = J["layout"]["frames_30fps"]
T = {k: v / FPS for k, v in F.items()}
PIC = F["end"] / FPS                                   # 15.5
END = PIC + 30 / FPS                                   # + the S8 > S9 dissolve
S = Scene(END); N, tt = S.N, S.tt
IR_HALL = make_ir(0.45, 0.8, 6500, 81)
IR_OUT = make_ir(0.25, 0.5, 6000, 82)

# ---------------- voice ----------------
vm, vb = S.bus(), S.bus()
M, B = C["08-mummy-suno"], C["08-boy-pagal-dadi"]
Ym, Yb = speech_norm(load(VD + M["file"])), speech_norm(load(VD + B["file"]))
PHm, PHb, Pm, Pb = M["measure"]["phrases_s"], B["measure"]["phrases_s"], M["handle_pre"], B["handle_pre"]
def seg(Y, pre, a, b, h0=0.12, h1=0.18):
    i, j = int((pre + a - h0) * SR), int((pre + b + h1) * SR)
    return fade(Y[max(0, i):j], 0.02, 0.06), h0
LINES = []
TXT = {"m1": "Suno!", "m2": "Mera Beta nahi dikha?", "m3": "Tumhare saath hi padhta hai."}
for k, key in enumerate(("m1", "m2", "m3")):
    s, h = seg(Ym, Pm, PHm[k][0], PHm[k][1])
    if key == "m2":
        s = lp(s, 7000) * db(-1.0)                      # off screen, a few steps from the boys
    vm.put(s + wet(s, IR_OUT, -22), T[key] - h, 0.0)
    LINES.append(("s8 " + key, TXT[key], T[key], T[key] + PHm[k][1] - PHm[k][0]))
s, h = seg(Yb, Pb, PHb[0][0], PHb[-1][1])
vb.put((s + wet(s, IR_OUT, -20)) * db(-2.0), T["b"] - h, 0.1)
LINES.append(("s8 boy", "(laugh) Pagal Dadi!", T["b"], T["b_end"]))

# ---------------- beds ----------------
beds = S.bus()
INSIDE = S.win(0.0, T["gate"], 0.4, 0.004)
OUT = S.win(T["lane_in"], END, 0.5, 1.0)                 # J-cut under the shoes; out under the S8 > S9 dissolve
rl = S.padn(load(HS + "fs-635732_612689.mp3", 112.0, END + 0.5)); rr = S.padn(load(HS + "fs-635732_612689.mp3", 131.0, END + 0.5))
rl, rr = lp(hp(rl, 90), 6000), lp(hp(rr, 90), 6000)
_si = slice(0, int(T["gate"] * SR))
beds.put_st(rl / rms(rl[_si]) * db(SPEECH - 36) * drift(N, 1.5, 1.7, 83) * INSIDE,
            rr / rms(rr[_si]) * db(SPEECH - 36) * drift(N, 1.5, 1.9, 84) * INSIDE)
ll = S.padn(load(HS + "fs-689356_1661766.mp3", 21.5, END + 0.5)); lr = S.padn(load(HS + "fs-689356_1661766.mp3", 44.0, END + 0.5))
ll, lr = lp(hp(ll, 150), 8000), lp(hp(lr, 150), 8000)
_so = slice(int(T["gate"] * SR), int(PIC * SR))
ride = db(np.interp(tt, [0, T["m1"] - 0.3, T["m1"], T["m3_end"], T["m3_end"] + 0.6, 99], [0, 0, -3, -3, 0, 0]))
beds.put_st(ll / rms(ll[_so]) * db(SPEECH - 27) * drift(N, 2, 1.3, 85) * OUT * ride,
            lr / rms(lr[_so]) * db(SPEECH - 27) * drift(N, 2, 1.4, 86) * OUT * ride)
bl = S.padn(load(HS + "fs-562250_2674794.mp3", 150.0, END + 0.5)); br = S.padn(load(HS + "fs-562250_2674794.mp3", 171.0, END + 0.5))
bl, br = lp(hp(bl, 1500), 9000), lp(hp(br, 1500), 9000)     # birds settling in the trees across the lane
beds.put_st(bl / rms(bl[_so]) * db(SPEECH - 33) * OUT * ride, br / rms(br[_so]) * db(SPEECH - 33) * OUT * ride)
sc = load(HS + "fs-828204_9616576.mp3", 1.0, 3.2)          # one far scooter on the main road, in her end hold
sc = fade(lp(hp(sc, 150), 2800), 0.8, 1.2); sc = sc / rms(sc) * db(SPEECH - 34)
pan = np.linspace(0.5, -0.3, len(sc)); a_ = (pan + 1) * np.pi / 4; i0 = int((T["hold"] + 0.1) * SR); n_ = min(len(sc), N - i0)
beds.L[i0:i0 + n_] += (sc * np.cos(a_))[:n_]; beds.R[i0:i0 + n_] += (sc * np.sin(a_))[:n_]

# ---------------- foley ----------------
fx = S.bus()
cloth = load(HS + "fs-154630_2592500.mp3", 2.10, 0.45)
cloth = fade(hp(cloth, 900), 0.05, 0.2); cloth = cloth / rms(cloth) * db(SPEECH - 26)
fx.put(cloth + wet(cloth, IR_HALL, -18), 17 / FPS, -0.1)                 # f17: the cloth folded back
for t_ in (T["tap1"], T["tap2"]):
    tp = load(HS + "fs-369889_1480854.mp3", 6.70, 0.25); tp = fade(hp(tp, 400), 0.003, 0.1)
    tp = tp / np.abs(tp).max() * db(SPEECH - 4)
    fx.put(tp + wet(tp, IR_HALL, -14), t_, -0.05)

stems = {"voice-mummy": vm.arr(), "voice-boy": vb.arr(), "beds": beds.arr(), "fx": fx.arr()}
finish(stems, END, "scene8-r10", dict(version="scene 8 r10 (BUILD-R10-BRIEF.md)", picture_end_s=round(PIC, 4),
       times={k: round(v, 4) for k, v in T.items()},
       lines=[dict(key=k, text=s_, at=round(a, 3), end=round(b, 3)) for k, s_, a, b in LINES],
       sources={"room": "fs-635732", "lane": "fs-689356", "birds": "fs-562250", "scooter": "fs-828204",
                "cloth": "fs-154630", "shoe taps": "fs-369889"}))
