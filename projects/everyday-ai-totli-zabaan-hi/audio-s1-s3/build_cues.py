"""Build cues-A.json and cues-B.json for the Scenes 1 to 3 mix from the LOCKED Scene 1 cue file (hook-test/audio-v3/cues-v3f.json).

Scene 1 entries are copied unchanged. Only these Scene 1 keys change, and none of them alters a Scene 1 sample (null_test.py):
  dur 23.84 -> 56.0 + D and end_fade moved to the tail: the room keeps running into Scene 2 instead of fading out;
  street and fan files -> longer cuts of the SAME recordings from the SAME start (media/sfx/s2-s3/make_stems.sh).
Scenes 2 and 3 follow board/konte.json (S2-01 23.84 ... S3-10 50.24), then Sourabh's 2026-11-03 notes: her longer call and his
cut-off line push the switch and everything after it by D (about 2.0 s; TIMES below, for the board). The last 1.76 s are the
head of Scene 4 (dark room, the bike pulling away), kept so the bike is not cut; Scene 4's own audio replaces it.
A and B differ only in the music envelope. Run: python3 build_cues.py
"""
import copy, json, os
HERE = os.path.dirname(os.path.abspath(__file__)); PROJ = os.path.dirname(HERE)
base = json.load(open(os.path.join(PROJ, "hook-test/audio-v3/cues-v3f.json")))
c = copy.deepcopy(base)

for L in c["outside"]["layers"]:
    if L["id"] == "street": L["file"] = "media/sfx/s2-s3/amb-street-base-58.wav"
for L in c["inside"]:
    if L["id"] == "fan": L["file"] = "media/sfx/s2-s3/fan-air-s1s3.wav"
# the time cut (S3-07 45.34 to 47.34): evening traffic falls away, 6 dB down on the window wash
c["outside"]["wash"]["ride"] = [[45.3, 0.0], [47.4, -6.0]]
C = "media/voice/hook-v3/picks/"; P = "media/voice/s3/picks/"
import soundfile as sf, numpy as np
def speech_onset(path, rel=-30):   # as mix_v3.speech_onset
    x, sr = sf.read(os.path.join(PROJ, path)); x = x if x.ndim == 1 else x[:, 0]; w = sr // 100; nb = len(x) // w
    e = 20 * np.log10(np.sqrt((x[:nb * w].reshape(nb, w) ** 2).mean(1)) + 1e-12); return int(np.nonzero(e > e.max() + rel)[0][0]) * 0.01
M2_ON = 50.45; BAI2 = 2.890; CUT = 3.130   # from build_mummy_s3.py
bai2_t = round(M2_ON - speech_onset(P + "mummy-s3-call-J1J2.wav") + BAI2, 3); her_stop = round(bai2_t + CUT - BAI2, 3)
B7_ON = round(bai2_t + 0.09, 3)            # he starts 0.09 s into her second bai; she fades out over the next 0.15 s
b7_len = 0.88                               # speech length of the L3 cut
D = round(B7_ON + b7_len + 0.30 - 52.60, 3)  # everything after his old line moves by D (switch 0.30 s after he finishes)
TIMES = dict(m2=M2_ON, bai2=bai2_t, her_stop=her_stop, b7=B7_ON, b7_end=round(B7_ON + b7_len, 2), switch=round(52.60 + D, 2), shift=D)
COMP = "acompressor=threshold=-20dB:ratio=2:attack=10:release=120:makeup=1"
c["voices"] += [
    # Sourabh 2026-11-03: "Ohho, Mummy!" removed (not in the locked script). Her call is now the broken "Be.. ba.. bai.. bai.."
    # and Beta cuts her off in the middle of the second bai with "Haan haan, bye!" (0.15 s overlap, her try fading under him; her file stops there).
    # Sourabh 2026-11-03 (second note): he says something as he rushes in and sees the spill (ties to "roz ka yahi hai")
    {"id": "b5", "file": P + "beta-5-ohho-phir-N1.wav", "onset": 39.50, "what": "BETA (rushing in, sees the spill): Ohho, Mummy! Phir gira diya?",
     "emotion": "mildly irritated, careless, quick (not a scold)", "level": -1.5, "pan": 0.22, "hp": 80, "lp": None, "room": "bedroom",
     "wet_under": 16, "comp": COMP, "fix": "take N1 (req media/voice/s3/req/beta-N1.txt), cut phir-N1"},
    {"id": "m2", "file": P + "mummy-s3-call-J1J2.wav", "onset": M2_ON, "what": "MUMMY (pats the bed: sit): Be.. ba.. bai.. bai..",
     "emotion": "broken, pleading, every try pulling upward (never a farewell fall); the second bai cut off", "level": -3.0, "pan": -0.1,
     "hp": 100, "lp": None, "room": "bedroom", "wet_under": 16, "eq": "treble=g=2:f=1200:t=s:w=0.7",
     "fix": "built by media/voice/s3/build_mummy_s3.py from takes J1 and J2 (v7/P2 recipe, req mummy-J1/J2.txt); same chain as S1's m1"},
    {"id": "b7", "file": P + "beta-7-haan-haan-bye-L3.wav", "onset": B7_ON, "what": "BETA (cutting her off, already moving out the door): Haan haan, bye!",
     "emotion": "dismissive, impatient, normal rude, not shouting", "level": -3.0, "pan": 0.30, "hp": 80, "lp": None, "room": "bedroom",
     "wet_under": 13, "comp": COMP, "fix": "take L3 (req media/voice/s3/req/beta-L3.txt), cut haanbye-L3"},
]
H3 = "media/sfx/hook-v3/"; S = "media/sfx/s2-s3/"
def hit(id, file, t, level, what, **kw): return dict(id=id, file=file, t=t, level=level, what=what, **kw)
S3END = round(54.24 + D, 2)
c["dur"] = round(56.0 + D, 2); c["end_fade"] = [round(55.4 + D, 2), round(56.0 + D, 2)]
c["scene_times"] = {"S1": [0.0, 23.84], "S2": [23.84, 37.04], "S3": [37.04, S3END], "S4 head (to be replaced)": [S3END, c["dur"]]}
c["new_times"] = TIMES
c["foley"]["hits"] += [
    # ---- Scene 2: alone. Her breath (Kahani, take K1) is the story here; fabric and the rail under it
    hit("s2-hand", S + "fx2-hand-over-edge.wav", 25.05, -27, "S2-01b her good hand comes over the mattress edge (sheet, sleeve)", pan=-0.08),
    hit("s2-lean", S + "fx2-lean-rustle.wav", 26.35, -28, "S2-02 she leans as far as the rail lets her (sheet under her)", pan=-0.08, measure="int"),
    hit("s2-br1", P + "mummy-breath-1-strain-K1.wav", 26.50, -9, "S2-02 her strained breath through the nose (four short breaths, unvoiced)", pan=-0.1, measure="int", room_under=16),
    hit("s2-rail", S + "fx2-rail-creak.wav", 27.80, -21, "S2-02b the bed rail creaks once against her shoulder (metal bed frame)", pan=-0.12, align="onset"),
    hit("s2-br1b", P + "mummy-breath-1b-one-K1.wav", 29.60, -13, "S2-03 one breath, smaller, at her limit", pan=-0.1, measure="int", room_under=16),
    hit("s2-tick", S + "fx2-tablet-tick.wav", 30.15, -23, "S2-03 her nail brushes the tile: one tablet ticks a few mm", pan=-0.15, align="onset"),
    hit("s2-br2", P + "mummy-breath-2-inhale-K1.wav", 30.90, -11, "S2-04 once more: she draws a breath and holds it (silence after)", pan=-0.1, measure="int", room_under=16),
    hit("s2-br3", P + "mummy-breath-3-giveup-K1.wav", 32.35, -10, "S2-04b the effort gives out: a small exhale", pan=-0.1, measure="int", room_under=16),
    hit("s2-slack", S + "fx2-arm-slack.wav", 32.40, -29, "S2-04b arm slack over the edge (sleeve on the sheet)", pan=-0.08),
    hit("s2-chest", S + "fx2-hand-to-chest.wav", 33.45, -27, "S2-05a the hand comes back up over the edge onto her chest", pan=-0.08),
    hit("s2-lie", S + "fx2-lie-back.wav", 34.15, -26, "S2-05b she lies back (pillow, sheet)", pan=-0.05),
    # (Codex review: no breath on the settled S2-05 hold; the board says room tone and fan only. br4 cut, piece kept in picks/)
    # ---- Scene 3: the glass, the spill, his rush
    hit("s3-lift", S + "fx3-glass-lift.wav", 37.30, -20, "S3-01 the steel glass lifts off the tray (a small scrape)", pan=-0.06),
    # Sourabh 2026-11-03: "the audio is missing when the glass falls": the spill is now 6 to 8 dB stronger and has four parts
    hit("s3-tip", S + "fx3-glass-rim.wav", 38.30, -17, "S3-02a the steel glass tips in her shaking hand (a knock against her fingers and the rim)", pan=-0.06, align="onset", phone_check=True),
    hit("s3-splash", H3 + "fx-water-splash.wav", 38.42, -14, "S3-02a water splashes onto the tray", pan=-0.06, phone_check=True),
    hit("s3-spill", S + "fx3-spill-cloth.wav", 38.50, -13, "S3-02 the water pours onto the blanket", pan=-0.06, phone_check=True),
    hit("s3-rim", H3 + "fx-glass-clang.wav", 38.78, -13, "S3-02b the empty steel glass lands on its side on the tray rim and rocks (clink)", pan=-0.06, align="onset", phone_check=True),
    hit("s3-door", S + "fx3-door-bump.wav", 39.30, -21, "S3-03a he pushes the open door; it bumps the wall", pan=0.35, room_under=9, align="onset"),
    hit("s3-in", S + "fx3-clothes-in.wav", 39.38, -31, "S3-03a his clothes as he comes in", pan=0.25),
    hit("s3-dab1", S + "fx3-dab-1.wav", 40.70, -26, "S3-03 the towel: dab 1 on the wet blanket (in the pause after 'Mummy!')", pan=0.05),
    hit("s3-dab2", S + "fx3-dab-2.wav", 41.80, -27, "S3-03 dab 2, after his line", pan=0.05),
    # (towel drop removed 2026-11-03: no room between his line and the glass; it was A-31)
    hit("s3-glass", S + "fx3-glass-down.wav", 41.95, -20, "S3-03b the empty glass set down on the tray (hollow steel tap)", pan=0.02, align="onset", phone_check=True),
    hit("s3-chirp1", S + "fx3-lowbatt-chirp.wav", 42.15, -22, "S3-03 his phone: low-battery chirp (our own tone)", pan=0.18, align="onset", room_under=18),
    hit("s3-chirp2", S + "fx3-lowbatt-chirp.wav", 42.62, -21, "S3-04 the low-battery chirp again (phone insert, 2%)", pan=0.15, align="onset", room_under=18, phone_check=True),
    hit("s3-plug", S + "fx3-plug-out.wav", 43.30, -21, "S3-05a he pulls the bell's plug out of the socket (dry click)", pan=-0.2, align="onset", phone_check=True),
    hit("s3-plugfl", S + "fx3-plug-floor.wav", 43.56, -23, "S3-05 the bell's plug drops on the tile", pan=-0.22, align="onset"),
    hit("s3-charger", S + "fx3-charger-in.wav", 43.88, -22, "S3-05b his charger in (click)", pan=-0.2, align="onset"),
    hit("s3-charging", S + "fx3-charging-chirp.wav", 44.10, -24, "S3-05b the phone's charging chirp (no sound from the bell)", pan=-0.18, align="onset", room_under=18),
    hit("s3-out", S + "fx3-clothes-out.wav", 44.60, -29, "S3-06 he rushes out (clothes; no footsteps)", pan=0.3),
    # the time cut (S3-07): night comes in outside the window; one far dog
    hit("s3-night", S + "amb-night.wav", 44.8, -41, "S3-07 the time cut: night insects outside the closed window", pan=0.0, bus="outside", lp=2500, hp=200,
        room="bedroom", room_under=12, measure="int", measure_win=[47.5, 53.0], fade=[[45.4, -60], [47.3, 0]]),
    hit("s3-dog", S + "sp-dog-far.wav", 46.55, -31, "S3-07 one far dog, outside", pan=-0.3, bus="outside", lp=1500, room="house", room_under=6),
    hit("s3-deo", S + "fx3-deo.wav", 47.05, -24, "S3-08 one short deodorant hiss in the hall, before he enters", pan=0.4, lp=3500, room="house", room_under=6),
    hit("s3-in2", S + "fx3-clothes-in.wav", 47.55, -31, "S3-08a he is back in the doorway (clothes)", pan=0.25),
    hit("s3-cable", S + "fx3-cable-off.wav", 48.75, -23, "S3-08b he lifts the phone off the cable (plastic click)", pan=-0.15, align="onset"),
    hit("s3-tap", S + "fx3-cable-tap.wav", 49.70, -25, "S3-09 the cable taps the wall as it drops", pan=-0.2, align="onset"),
    hit("s3-pat", H3 + "fx-pat-3.wav", 50.30, -27, "S3-10 one soft pat on the bed: sit", pan=-0.05, align="onset"),
    hit("s3-switch", S + "fx3-switch.wav", round(52.60 + D, 2), -17, "S3-11b light switch off at the door", pan=0.35, align="onset", room_under=10, phone_check=True),
    hit("s3-front", S + "fx3-front-door.wav", round(53.30 + D, 2), -27, "S3-11c far off, the front door shuts (two walls away)", pan=0.3, room="house", room_under=5),
    hit("s3-bike", S + "sp-bike-start.wav", round(53.85 + D, 2), -30, "S3-11c / S4 head: his bike starts outside and pulls away", pan=-0.25, bus="outside", room="house", room_under=8,
        measure="int", measure_win=[round(53.85 + D, 2), round(56.0 + D, 2)]),
]
c["whisper_segments"] += [["beta 5 ohho phir", 39.35, 41.9], ["mummy s3 call", 50.35, TIMES["bai2"] + 0.09], ["beta 7 haan haan bye", TIMES["b7"] - 0.1, TIMES["b7_end"] + 0.25]]
c["qa_windows"] = [["S1", 0.0, 23.84], ["S2", 23.84, 37.04], ["S3", 37.04, S3END], ["S2 breath 26.3-35.3", 26.3, 35.3],
                   ["time cut 45.3-47.4", 45.3, 47.4], ["dark room after the switch", round(52.7 + D, 2), S3END], ["S1 to S3", 0.0, S3END]]
c.pop("beta_exhale_cue_unused", None)

MUSIC = dict(file="media/music/candidates/in-this-moment.mp3", file_offset=0.0, t=3.10, lp=None,
             what="'In This Moment' by Scott Buckley (CC BY 4.0), solo piano; file 0.0 s at mix 3.10 in both mixes, so Scenes 2 and 3 are identical",
             cal_win=[27.6, 33.3], cal_level=-9.0, width=0.7,
             duck={"b": -8.0, "m": -14.0}, duck_in=0.25, duck_out=0.9)
S23 = [[24.59, -100], [24.6, -60], [27.6, -2.5], [33.2, -2.5], [35.3, 1], [37.0, 1], [38.6, -2], [45.0, -2], [46.3, 1], [47.3, 1], [48.3, -2], [round(52.7 + D, 2), -2], [round(54.4 + D, 2), -60], [round(54.41 + D, 2), -100]]
A = copy.deepcopy(c); A["version"] = "A"
A["music"] = dict(MUSIC, env=[[0, -100]] + S23, marks=[[24.6, "Mix A: music fades in over 3 s as her hand comes over the edge"],
                  [45.0, "music lifts 3 dB through the time cut"], [round(52.7 + D, 2), "music fades out over 1.7 s after the switch"]])
B = copy.deepcopy(c); B["version"] = "B"
B["music"] = dict(MUSIC, env=[[3.09, -100], [3.10, -60], [4.6, -15], [11.85, -15], [12.10, -60], [12.11, -100], [14.29, -100], [14.30, -60], [15.8, -15], [24.6, -15]] + S23[2:],
                  marks=[[3.10, "Mix B: music in under Scene 1 at about A-24, after the hook's first 3 s"],
                         [11.85, "out for the pill box hit and the stunned hold (designed near-silence)"],
                         [14.30, "back softly under his friend line"], [24.6, "rises to the Scene 2 level over 3 s"]])
B["music"]["duck"] = {"b": -8.0, "m": -14.0, "b1": -4.0, "b2": -4.0, "b3": -4.0, "b4": -4.0, "m1": -5.0}
for k, v in (("A", A), ("B", B)):
    v["_review"] = f"Scenes 1 to 3, mix {k} (2026-11-03). Scene 1 = v3f unchanged; Scenes 2 and 3 new; built by build_cues.py."
    json.dump(v, open(os.path.join(HERE, f"cues-{k}.json"), "w"), indent=1, ensure_ascii=False)
print("wrote cues-A.json, cues-B.json", TIMES)

# music alternates for Sourabh's ear (Mix A only, same envelope and ducking, another unused CC BY track)
for k, f, title in (("A-alt-adrift", "adrift-among-infinite-stars.mp3", "'Adrift Among Infinite Stars' by Scott Buckley (CC BY 4.0)"),
                    ("A-alt-memorylane", "memory-lane.mp3", "'Memory Lane' by Kevin MacLeod (incompetech.com, CC BY 4.0)")):
    v = copy.deepcopy(A); v["version"] = k; v["music"]["file"] = "media/music/candidates/" + f
    v["music"]["what"] = title + ", file 0.0 s at mix 3.10 (heard from 24.6 in Mix A)"
    json.dump(v, open(os.path.join(HERE, f"cues-{k}.json"), "w"), indent=1, ensure_ascii=False)
print("wrote the two Mix A music alternates")
