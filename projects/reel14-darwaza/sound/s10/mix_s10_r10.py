"""Reel 14 Darwaza, scene 10 "He comes home" sound r10 (BUILD-R10-BRIEF.md, 2026-12-08), plan
director/PLAN-scene10.md, voice voice/s10/s10.json (the frame clock: 1602 frames = 53.4 s with the 1.0 s fade).
Scene clock t = 0: the first frame of the S9 > S10 match dissolve (21 frames). The picture holds S10-17 4.0 s and
fades to black over the last 1.0 s; everything fades with it.
- The bell: the hook's own held chime (fs-709948, a strike every 1.24 s) from his press (f108) under "Daantogi nahi?"
  (ducked 10 dB under the line, never stopped) and CUT DEAD on the cut to her face (f530): "Ji... aap kaun?" in silence.
  Outside through the door (dull), inside clear in the hall, open air once the door is open.
- Outside: the dusk lane (fs-689356, birds settling fs-562250), a cab pulling away in shot 1 (fs-429405's pull-away,
  far), the lane thins to almost nothing for "aap kaun" and comes back under the bow. Inside (shots 4, 5): the hall room.
- The door: the old bolt (fs-715659, as scene 2) and the door opening as shot 6 starts.
- Voice: every line direct on the speaker's face; his sobs on the bow (low), the second half of the take very low under
  the last picture (as the voice layout). No slippers or footsteps (Sourabh's rule). The score is the reel mix's.
Run from this folder: ../../../../.venv-voice/bin/python mix_s10_r10.py   Writes scene10-r10.wav, stems/r10/, scene10-r10.json.
"""
import json, sys
sys.path.insert(0, "../r10")
from lib10 import *

HS, S3S, VD = "../hook/src/", "../s3/src/", "../../voice/s10/"
J = json.load(open(VD + "s10.json")); F = J["layout"]["frames_30fps"]
T = {k: v / FPS for k, v in F.items()}
T["bell_stop"] = 530 / FPS                             # dead ON the cut to her face (S10-09a, f530)
PIC = F["fade"] / FPS; END = F["end"] / FPS            # 52.4 picture, 53.4 end of the fade
S = Scene(END); N, tt = S.N, S.tt
IR_HALL = make_ir(0.5, 0.8, 6500, 101); IR_OUT = make_ir(0.25, 0.5, 6000, 102)
ENDF = np.cos(np.clip((tt - PIC) / (END - PIC), 0, 1) * np.pi / 2)

# ---------------- voice ----------------
vm, vb = S.bus(), S.bus()
AT = {"10-mummy-aa-gaya": ("aa_gaya", "m"), "10-beta-daantogi": ("daantogi", "b"), "10-mummy-aap-kaun": ("aap_kaun", "m"),
      "10-beta-pehchaana": ("pehchaana", "b"), "10-mummy-itna-sa": ("itna_sa", "m"), "10-mummy-ghanti-mat": ("ghanti_mat", "m"),
      "10-beta-crying": ("sobs", "b"), "10-mummy-ghar-jaiye": ("ghar_jaiye", "m")}
LINES = []
for key, (tk, who) in AT.items():
    c = J[key]; y = speech_norm(load(VD + c["file"]))
    inside = key == "10-mummy-aa-gaya"
    w = wet(y, IR_HALL, -18) if inside else wet(y, IR_OUT, -22)
    if key == "10-beta-crying":
        y = y * db(-5); w = w * db(-5)                                   # face down on her feet: held low
    (vm if who == "m" else vb).put(y + w, T[tk] - c["handle_pre"])
    LINES.append(("s10 " + key[3:], c["text"], T[tk], T[tk] + c["speech"]))
c = J["10-beta-crying"]; y = speech_norm(load(VD + c["file"])); half = y[len(y) // 2:]
vb.put(fade(half, 0.15, 0.6) * db(-14), T["s17_last"] + 0.3)               # on under the last picture, very low

# ---------------- the bell ----------------
fx = S.bus()
craw = load(HS + "fs-709948_3199363.mp3"); ce = np.abs(craw); c_on = int(np.argmax(ce > ce.max() * db(-24)))
chime = fade(hp(craw[c_on - int(0.002 * SR): int(2.86 * SR)], 180), 0.001, 0.35)
bell = np.zeros(N); t_ = T["press"]
while t_ < T["bell_stop"]:
    i = int(t_ * SR); cc = chime[: N - i]; bell[i:i + len(cc)] += cc; t_ += 1.24
cut = int(T["bell_stop"] * SR); g = int(0.012 * SR)
bell[cut:cut + g] *= np.linspace(1, 0, g); bell[cut + g:] = 0                 # dead on the cut
bell = bell / rms(chime) * db(SPEECH - 7)
doorshut = S.win(0, T["s04_seat"], 0.004, 0.004)                              # outside, the door shut
hall = S.win(T["s04_seat"], T["s06_door"], 0.004, 0.004)                      # inside, the box above the door
openair = S.win(T["s06_door"], 99, 0.004, 0.004)                              # the door open: outside, the switch close
dk = (1 - (1 - db(-10)) * S.win(T["daantogi"] - 0.1, T["daantogi"] + J["10-beta-daantogi"]["speech"] + 0.05, 0.08, 0.08)) \
     * (1 - (1 - db(-9)) * S.win(T["aa_gaya"] - 0.1, T["aa_gaya"] + J["10-mummy-aa-gaya"]["speech"] + 0.05, 0.08, 0.3))   # under her line in the hall
b_out = lp(hp(bell, 240), 3200) * db(-6); b_in = lp(bell, 9000); b_in = b_in + wet(b_in, IR_HALL, -10)
fx.put((b_out * doorshut + b_in * hall * db(-2) + (lp(bell, 7000) + wet(bell, IR_OUT, -14)) * openair * db(-3)) * dk, 0.0, 0.1)
# the door: the old bolt as she reaches it, the door swinging open on shot 6
bolt = load("../r2src/fs-715659_97550.mp3", 3.56, 0.42); bolt = fade(lp(hp(bolt, 120), 6500), 0.01, 0.08)
fx.put(bolt / np.abs(bolt).max() * db(SPEECH + 3), T["s06_door"] - 0.22, 0.0)
sw = np.random.default_rng(11).normal(0, 1, int(0.5 * SR)) * np.sin(np.linspace(0, np.pi, int(0.5 * SR))) ** 2
sw = lp(hp(sw, 200), 1800); fx.put(sw / rms(sw) * db(SPEECH - 30), T["s06_door"] + 0.02, -0.2)

# ---------------- beds ----------------
beds = S.bus()
OUT = S.win(0, T["s04_seat"], 0.8, 0.004) + S.win(T["s06_door"], END, 0.004, 0.2)
IN = S.win(T["s04_seat"], T["s06_door"], 0.004, 0.004)
thin = db(np.interp(tt, [0, T["s09_her"] - 0.01, T["s09_her"], T["s11_two"], T["s11_two"] + 1.5, T["s14_bow"], T["s14_bow"] + 2.5, 999],
                        [0, 0, -9, -9, -5, -5, -3, -3]))                         # silence for "aap kaun"; back by the bow
ll = S.padn(load(HS + "fs-689356_1661766.mp3", 60.0, END + 0.5)); lr = S.padn(load(HS + "fs-689356_1661766.mp3", 85.0, END + 0.5))
ll, lr = lp(hp(ll, 150), 8000), lp(hp(lr, 150), 8000)
beds.put_st(ll / rms(ll) * db(SPEECH - 27) * drift(N, 2, 1.3, 103) * OUT * thin,
            lr / rms(lr) * db(SPEECH - 27) * drift(N, 2, 1.5, 104) * OUT * thin)
bl = S.padn(load(HS + "fs-562250_2674794.mp3", 300.0, END + 0.5)); bl = lp(hp(bl, 1500), 9000)
beds.put(bl / rms(bl) * db(SPEECH - 34) * OUT * thin, 0.0, 0.3)
rm = S.padn(load(HS + "fs-635732_612689.mp3", 200.0, END + 0.5)); rm = lp(hp(rm, 90), 6000)
beds.put(rm / rms(rm) * db(SPEECH - 33) * IN, 0.0, 0.0)
cab = load(S3S + "fs-429405_4437257.mp3", 19.6, 4.0)                         # its pull-away: far, behind him
cab = fade(lp(hp(cab, 80), 2500), 0.3, 1.8); cab = cab / rms(cab) * db(SPEECH - 26)
beds.put(cab * np.linspace(1, 0.4, len(cab)), 0.0, -0.4)

stems = {"voice-mummy": vm.arr() * ENDF[:, None], "voice-beta": vb.arr() * ENDF[:, None],
         "beds": beds.arr() * ENDF[:, None], "fx": fx.arr()}
finish(stems, END, "scene10-r10", dict(version="scene 10 r10 (BUILD-R10-BRIEF.md)", picture_end_s=round(PIC, 4),
       times={k: round(v, 4) for k, v in T.items()},
       lines=[dict(key=k, text=s_, at=round(a, 3), end=round(b, 3)) for k, s_, a, b in LINES],
       sources={"bell": "fs-709948", "lane": "fs-689356", "birds": "fs-562250", "room": "fs-635732",
                "cab": "fs-429405", "bolt": "fs-715659", "door swing": "synthesized"}))
