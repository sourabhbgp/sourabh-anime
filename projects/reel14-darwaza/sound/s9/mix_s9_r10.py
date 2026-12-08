"""Reel 14 Darwaza, scene 9 "For once, he calls" sound r10 (BUILD-R10-BRIEF.md, 2026-12-08), plan
director/PLAN-scene9.md, voice voice/s9/s9.json (the frame clock the drawings were timed to, 603 frames = 20.1 s).
Scene clock t = 0: the first frame of the S8 > S9 place dissolve (30 frames). Picture ends 20.1 s; then the 21-frame
S9 > S10 match dissolve: the office air fades under it (scene 10's dusk lane comes up there).
- His glass office by day abroad (shots 1, 3, 4, 5): quiet HVAC (fs-635732 low-passed 900 Hz, a new file position, up
  from nothing under the dissolve in), distant voices with no words (our own takes from voice/dialogue-full.wav,
  reversed, 200-900 Hz, far and wet, so nothing is understood), no keyboard (day, not the night of scene 5).
- Her hall (shot 2): the fan (fs-803447), the lane settling through the window (fs-562250).
- His phone: the Indian ringback in his ear (as scene 5), her keypad phone's pickup click, the call-ended tone (two low
  tones), a soft glass-door hush as the colleague holds the door. All synthesized.
- Voice: his lines direct; her "Beta! School ki chhutti ho gayi?" direct on her face; "Seedha ghar aana..." and "Rakhti
  hoon, Beta..." PHONE voice in his shots (as scene 5: 320-3300 Hz, light saturation, -1.5 dB).
- No footsteps (the walk is seen, not heard). No music (the score is silent here: the reel mix).
Run from this folder: ../../../../.venv-voice/bin/python mix_s9_r10.py   Writes scene9-r10.wav, stems/r10/, scene9-r10.json.
"""
import json, sys
sys.path.insert(0, "../r10")
from lib10 import *

HS, S4S, VD = "../hook/src/", "../s4/src/", "../../voice/s9/"
J = json.load(open(VD + "s9.json")); F = J["layout"]["frames_30fps"]; SPLIT = J["layout"]["split_after_chhutti_s"]
T = {k: v / FPS for k, v in F.items()}
PIC = F["end"] / FPS                                   # 20.1
END = PIC + 21 / FPS
S = Scene(END); N, tt = S.N, S.tt
IR_HALL = make_ir(0.45, 0.8, 6500, 91)
IR_OFF = make_ir(0.6, 1.0, 6000, 92)                   # a long glass corridor

# ---------------- voice ----------------
vm, vb = S.bus(), S.bus()
def clip(key):
    c = J[key]; return speech_norm(load(VD + c["file"])), c["handle_pre"], c["speech"]
y, pre, sp = clip("09-beta-two-minute"); vb.put(y + wet(y, IR_OFF, -24), T["b1"] - pre)
y, pre, sp = clip("09-mummy-chhutti"); k_ = int((pre + SPLIT) * SR)
a = fade(y[:k_], 0.002, 0.05); vm.put(a + wet(a, IR_HALL, -20), T["m1a"] - pre)            # direct, her face
raw = load(VD + J["09-mummy-chhutti"]["file"]); b_ = phone_voice(raw)[k_:]
vm.put(fade(b_, 0.03, 0.06), T["m1a"] + 0.15 + SPLIT, 0.08)                               # PHONE, his left ear
y, pre, sp = clip("09-beta-mummy"); vb.put(y + wet(y, IR_OFF, -24), T["b2"] - pre)
raw = load(VD + J["09-mummy-rakhti-hoon"]["file"]); pre = J["09-mummy-rakhti-hoon"]["handle_pre"]
vm.put(fade(phone_voice(raw), 0.02, 0.06), T["m2"] - pre, 0.08)
LINES = [("s9 beta", "Mummy, two minute hain bas.", T["b1"], T["b1_end"]),
         ("s9 mummy", "Beta! School ki chhutti ho gayi?", T["m1a"], T["m1a_end"]),
         ("s9 phone1", "Seedha ghar aana... aur ghanti aaram se bajana!", T["m1b"], T["m1b_end"]),
         ("s9 beta2", "...Mummy?", T["b2"], T["b2_end"]),
         ("s9 phone2", "Rakhti hoon, Beta. Tumhare aane se pehle bahut kaam hai.", T["m2"], T["m2_end"])]

# ---------------- beds ----------------
beds = S.bus()
OFF = S.win(0.0, T["cut2"], 0.9, 0.004) + S.win(T["cut3"], END, 0.004, 0.7)
HALL = S.win(T["cut2"], T["cut3"], 0.004, 0.006)
hl = S.padn(load(HS + "fs-635732_612689.mp3", 150.0, END + 0.5)); hr = S.padn(load(HS + "fs-635732_612689.mp3", 170.0, END + 0.5))
hl, hr = lp(hp(hl, 60), 900), lp(hp(hr, 60), 900)
_so = slice(int(T["cut3"] * SR), int(PIC * SR))
beds.put_st(hl / rms(hl[_so]) * db(SPEECH - 29) * drift(N, 1.2, 2.2, 93) * OFF,
            hr / rms(hr[_so]) * db(SPEECH - 29) * drift(N, 1.2, 2.4, 94) * OFF)
# distant voices, no words: our own takes reversed, banded, far down the floor
dv = load("../../voice/dialogue-full.wav", 20.0, 40.0)[::-1]
mur = np.zeros(N); rng = np.random.default_rng(95)
for j in range(3):
    s0 = int(rng.uniform(0, len(dv) - N - 1)); mur += dv[s0:s0 + N] * db(rng.uniform(-4, 0))
mur = bp(mur, 200, 900, 2); mur = mur + wet(mur, IR_OFF, 0); mur = lp(mur, 1200)
mur = mur / rms(mur[_so]) * db(SPEECH - 40) * OFF * drift(N, 3, 1.1, 96)
ride = db(np.interp(tt, [0, T["b2"] - 0.3, T["b2"], T["m2_end"], T["m2_end"] + 0.8, 99], [0, 0, -4, -4, 0, 0]))
beds.put(mur * ride, 0.0, -0.4)
fl = S.padn(load(S4S + "fs-803447_15375955.mp3", 40.0, END + 0.5)); fl = lp(hp(fl, 90), 5000)
_sh = slice(int(T["cut2"] * SR), int(T["cut3"] * SR))
ln = S.padn(load(HS + "fs-562250_2674794.mp3", 260.0, END + 0.5)); ln = lp(hp(ln, 250), 5000)
beds.put((fl / rms(fl[_sh]) * db(SPEECH - 31) + ln / rms(ln[_sh]) * db(SPEECH - 33)) * HALL, 0.0, -0.2)

# ---------------- phone sounds ----------------
fx = S.bus()
am = 0.6 + 0.4 * np.sin(2 * np.pi * 25 * np.arange(int(0.4 * SR)) / SR)
rb = np.concatenate([tone([400, 450], 0.4) * am, np.zeros(int(0.2 * SR)), tone([400, 450], 0.4) * am])
rb = phone(rb); rb = rb / rms(rb) * db(SPEECH - 26)
fx.put(rb, T["ring"], 0.1)                                                     # in his ear: he is calling her
ck = np.random.default_rng(3).normal(0, 1, int(0.03 * SR)) * np.exp(-np.arange(int(0.03 * SR)) / SR / 0.006)
ck = lp(hp(ck, 600), 3000); fx.put(ck / rms(ck) * db(SPEECH - 27), T["pickup"], 0.1)
e1 = lp(tone([480], 0.12), 3000); e2 = lp(tone([360], 0.16), 3000)
fx.put(e1 / rms(e1) * db(SPEECH - 27), T["dead"], 0.1); fx.put(e2 / rms(e2) * db(SPEECH - 28), T["dead"] + 0.18, 0.1)
hu = np.random.default_rng(9).normal(0, 1, int(0.6 * SR)) * np.sin(np.linspace(0, np.pi, int(0.6 * SR))) ** 2
hu = lp(hp(hu, 250), 2500); fx.put(hu / rms(hu) * db(SPEECH - 31), T["cut5"] - 0.10, 0.35)

stems = {"voice-mummy": vm.arr(), "voice-beta": vb.arr(), "beds": beds.arr(), "fx": fx.arr()}
finish(stems, END, "scene9-r10", dict(version="scene 9 r10 (BUILD-R10-BRIEF.md)", picture_end_s=round(PIC, 4),
       times={k: round(v, 4) for k, v in T.items()},
       lines=[dict(key=k, text=s_, at=round(a, 3), end=round(b, 3)) for k, s_, a, b in LINES],
       sources={"hvac": "fs-635732 (LP 900 Hz)", "distant voices": "voice/dialogue-full.wav reversed (no words)",
                "fan": "fs-803447", "lane": "fs-562250", "ringback, click, end tone, door hush": "synthesized"}))
