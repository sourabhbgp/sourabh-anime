#!/usr/bin/env python3
"""Scenes 4 and 5, cue file v6 (2026-11-05), film-E1. Film seconds; t = film - 49.90. Scene 4 per board/DIRECTOR-S4-v6.md (49.90 to 99.00), Scene 5 = 99.00 + t, unchanged from v4.
Sound sheet: board/SOUND-S4-S5.md, section E1. Writes cues-S4S5v6.json and amb-night-S4S5v6.wav (the v4 night stem is 3 s too short now).
PRESS1 and PRESS2 are the only picture-dependent hits: change them to the builder's frames and rerun. Levels: dB against A = -13.4; hits are momentary max.
Run with .venv-voice python: build_cues_s4s5_v6.py [press1_t press2_t]"""
import json, os, subprocess, sys
HERE = os.path.dirname(os.path.abspath(__file__)); PROJ = os.path.dirname(HERE)
V4, V3, S2, S4 = "media/voice/s4/picks/", "media/voice/s3/picks/", "media/sfx/s2-s3/", "media/sfx/s4-s5/"
Z = 49.90; S5 = Z + 49.10
PRESS1 = Z + (float(sys.argv[1]) if len(sys.argv) > 2 else 10.00); PRESS2 = Z + (float(sys.argv[2]) if len(sys.argv) > 2 else 12.30)
CALL = Z + 23.70; PEAK = Z + 34.00; CRY_END = PEAK + 3.14; WORD = PEAK + 3.84; STOP = PEAK + 8.20; BREAK = Z + 32.00; SMILE = Z + 44.10; WIDE = Z + 45.70
TRACK0 = 162.4   # the same bars sit under the cry as in D4 (cry2b at 80.80 = track 164.4); D4's 2:38 start would put the quiet 2:40 bars under it, 7 dB lower
def h(id, t, f, level, what, **k): return dict(id=id, t=round(t, 3), file=f, level=level, what=what, **k)
bed = dict(voice=True)   # Mummy non-words sit in the bedroom, close (Mummy's chain), on the voices stem
hits = [
 h("b0", Z + 3.10, V4 + "mummy-s4-smile-breath-3.wav", -27, "her breath, low, shot 2", **bed),
 h("b1", Z + 8.00, V3 + "mummy-breath-1b-one-K1.wav", -20, "one dry breath, shot 4", **bed),
 h("f1", PRESS1 - 0.40, S2 + "fx2-arm-slack.wav", -36, "fingers close, tiny cloth", pan=0.2, pitch=1.06),
 h("f2", PRESS1, S4 + "fx4-click-press-1.wav", -20, "press 1, dry plastic, no bell", pan=0.2, align="onset"),
 h("f3", PRESS1 + 0.40, S4 + "fx4-click-rel-1.wav", -27, "release 1", pan=0.2, align="onset"),
 h("f4", PRESS2, S4 + "fx4-click-press-2.wav", -16, "press 2, harder", pan=0.2, align="onset"),
 h("f5", PRESS2 + 0.75, S4 + "fx4-click-rel-2.wav", -25, "release 2", pan=0.2, align="onset"),
 h("b2", Z + 19.20, V3 + "mummy-breath-1-strain-K1.wav", -11, "strain through the nose, shot 9; pitched so it is not Scene 2's exact breath", pitch=0.9715, tail_out=[Z + 20.80, Z + 21.05], **bed),
 h("f6", Z + 21.90, S4 + "fx4-heel-sheet.wav", -24, "heel pushes on the sheet, shot 10", pan=0.15),
 h("f7", Z + 22.65, S4 + "fx4-cloth-settle.wav", -30, "cloth settles", pan=0.15, pitch=0.94),
 h("b3", Z + 22.40, V3 + "mummy-breath-4-lieback-K1.wav", -12, "one long breath out", **bed),
 h("b3b", CALL - 0.54, V4 + "mummy-s4-smile-breath-2.wav", -18, "breath in before the call", **bed),
 h("c4", Z + 27.60, S2 + "fx2-arm-slack.wav", -36, "far hand goes to the bowl, tiny cloth, shot 12", pan=0.2, pitch=0.94),
 h("b4a", Z + 29.90, V4 + "mummy-s4-swallow-4.wav", -15, "swallow", **bed), h("b4b", Z + 30.58, V4 + "mummy-s4-swallow-2.wav", -19, "throat click", **bed), h("b4c", Z + 30.82, V4 + "mummy-s4-swallow-3.wav", -16, "swallow", **bed),
 h("b5a", BREAK + 0.20, V4 + "mummy-s4-sob-2.wav", -12, "small sob", **bed), h("b5b", BREAK + 0.80, V4 + "mummy-s4-sob-4.wav", -14, "small sob", **bed),
 h("b6", PEAK - 0.68, V3 + "mummy-breath-2-inhale-K1.wav", -12, "gathers, breath in", tail_out=[PEAK, PEAK + 0.04], **bed),
 # the take's 0.7 s gap is digital silence and he approved it so: nothing placed in it. For a heard breath, uncomment:
 # h("b7", CRY_END + 0.04, V4 + "mummy-s4-sob-5.wav", -13, "the one breath, inside the take's empty 0.7 s gap; its room tail ends before the word", tail_out=[WORD - 0.07, WORD], **bed),
 h("b8", SMILE + 0.55, V4 + "mummy-s4-smile-breath-6.wav", -17, "smile breath", **bed),
]
hall = dict(room="house", room_under=10)
hits += [
 h("h1", S5 + 0.10, S4 + "fx5-key.wav", -36, "key, far", pan=-0.1, lp=2500, **hall),
 h("h2", S5 + 0.40, S4 + "fx5-latch.wav", -34, "soft latch", pan=-0.1, lp=2500, **hall),
 h("h3", S5 + 0.50, S4 + "fx5-door-swing.wav", -36, "door swing", pan=-0.1, **hall),
]
steps = "abcd"; pitch = [1.0, 0.944, 1.03, 0.97]; n = 0
def step(t, lev, pan):
    global n
    hits.append(h(f"s{n}", S5 + t, S4 + f"fx5-step-{steps[n % 4]}.wav", lev + (0, -1.5, 1, -0.5)[n % 4], "rubber on tile", pan=pan, pitch=pitch[n % 4], align="onset", **hall)); n += 1
for t, lev, p in [(0.92, -40, -0.05), (1.56, -40, 0.0), (2.20, -31, 0.15), (2.84, -31, 0.05), (3.48, -31, -0.3), (4.12, -33, -0.45), (4.76, -35, -0.55), (5.40, -37, -0.6), (6.04, -39, -0.65), (6.68, -41, -0.7), (12.60, -31, 0.05), (13.24, -31, -0.05)]:
    step(t, lev, p)
hits += [
 h("t1", S5 + 6.85, S4 + "fx5-tug.wav", -30, "tug of cloth, off left", pan=-0.5, **hall),
 h("t2", S5 + 7.10, S4 + "fx5-thud.wav", -16, "dull short body impact, frame 1 of N5-04", pan=-0.1, align="onset", room="house", room_under=12, phone_check=True, sat=0.6, eq="equalizer=f=1000:t=q:w=1.2:g=10"),
 h("t3", S5 + 7.13, S4 + "fx5-phone-clatter.wav", -20, "small phone clatter on tile", pan=-0.25, align="onset", room="house", room_under=12, phone_check=True),
 h("t4", S5 + 7.30, S4 + "fx5-zip-give.wav", -29, "old zip gives", pan=0.1, **hall),
 h("t5", S5 + 7.60, "media/sfx/hook-v3/vx-beta-exhale.wav", -24, "his breath comes back (Beta take E1)", pan=-0.1, **hall),
 h("t6", S5 + 8.10, S4 + "fx5-torch-click.wav", -26, "torch click, lowest point of the dip", pan=-0.1, align="onset", **hall),
 h("t8", S5 + 9.35, S2 + "fx3-clothes-out.wav", -34, "cloth", pan=0.0, **hall),
 h("t9a", S5 + 9.85, S4 + "fx5-plastic-hand.wav", -28, "plastic in the hand", pan=0.0, align="onset", **hall),
 h("t9b", S5 + 10.60, S4 + "fx5-plastic-hand.wav", -31, "plastic in the hand", pan=0.0, pitch=1.06, align="onset", **hall),
]
for x in hits:
    if x["t"] >= S5: x["level"] += 6      # Scene 5 at D2 levels, as v4
# the night stem, longer: same recording, same highpass, the far horn (about 60 to 63 s) skipped, one 1 s crossfade, no loop
NIGHT = "audio-s4-s5/amb-night-S4S5v6.wav"
src = os.path.join(PROJ, S2, "src/fs-482687.wav")
subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", src, "-filter_complex",
    "[0:a]atrim=0:59.8,asetpts=PTS-STARTPTS[a];[0:a]atrim=63:69.8,asetpts=PTS-STARTPTS[b];[a][b]acrossfade=d=1:c1=qsin:c2=qsin,highpass=f=120,afade=t=in:d=1.0,areverse,afade=t=in:d=0.5,areverse",
    "-ar", "48000", "-c:a", "pcm_s16le", os.path.join(PROJ, NIGHT)], check=True)
cues = dict(version="S4S5v6", A_lufs=-13.4, t0=Z, t1=S5 + 13.90, s5=S5, ir=dict(bedroom=0.4, house=0.6), hits=sorted(hits, key=lambda x: x["t"]), lag_t=PEAK + 0.6,
 lines=[dict(id="call", file=V4 + "mummy-s4-call.wav", start=CALL, level=-3.0, wet_under=14),
        dict(id="peak", file="media/voice/s4/word-v2/peak-test-A.wav", start=PEAK, level=-2.0, cal=[0.0, 3.14], wet_under=16)],   # one gain on the whole approved take, set on the cry so it sits where cry2b sat in D4
 voice_cap_dbfs=-3.5,
 bed=dict(file="media/music/candidates/in-this-moment.mp3", env=[[49.9, 0], [55.4, -9], [59.5, -60], [59.51, -100]], out=59.5),
 peak=dict(file="music/v3/tracks/sb-she-moved-mountains.mp3", start=TRACK0, t=BREAK, cry_target=-18.0, ret_target=-21.0, ret_ceil=-19.0, cal_cry=[BREAK, BREAK + 3.8], cal_ret=[SMILE + 1.0, SMILE + 2.5], split=87.5, ret_t=SMILE, ret_skip=174.8 - TRACK0 - (SMILE - BREAK), out=Z + 47.0,
           ceil=[[0, -19.0], [999, -19.0]], ride_from=BREAK + 0.9,
           env=[[BREAK - 0.01, -100], [BREAK, -60], [BREAK + 1.5, -5], [BREAK + 2.9, 0], [85.1, 0], [86.4, -6], [87.1, -24], [87.5, -60], [87.51, -100], [SMILE - 0.01, -100], [SMILE, -60], [SMILE + 1.4, 0], [SMILE + 1.7, 0], [Z + 46.8, -30], [Z + 47.0, -60], [Z + 47.01, -100]]),
 club=dict(file=S4 + "club-phone.wav", t=S5 + 0.50, level=-17, stop=S5 + 4.33, env=[[S5 + 0.5, -6], [S5 + 0.9, 0]], pan=[[S5 + 1.8, 0.1], [S5 + 3.4, -0.3], [S5 + 4.33, -0.45]]),
 room=dict(fan_target=-33, fan_glide_to=59.5, night=-41, night_t=50.0, night_file=NIGHT, night_fade=[50.3, 52.3], wash_out=Z + 2.4, late=dict(db=-2.0, glide=[WIDE, WIDE + 1.4]),
           hall=dict(fan=-36, night=-39, xf=[S5 - 0.5, S5 + 0.3], hold_fan=-32, hold=[S5 + 4.0, S5 + 4.8, S5 + 6.8, S5 + 7.1], after=-38, door_night=-36, door=[S5 + 0.5, S5 + 1.0, S5 + 1.6, S5 + 2.4])),
 bus=dict(limit_dbfs=-2.4, oversample=4, attack_ms=1, release_ms=150),
 qa=dict(peak_voice=[PEAK, STOP], smile=[SMILE, Z + 47.0], after_call=[CALL + 2.0, CALL + 3.5], stop=[STOP + 0.2, SMILE - 0.1], wide=[Z + 47.1, S5 - 0.6], music_return=[SMILE + 0.6, SMILE + 2.0], return_steps=[SMILE + 0.8, SMILE + 1.5, SMILE + 2.2], parts=[["cry", PEAK, CRY_END], ["word", WORD, STOP]],
         click_hard=[PRESS2 - 0.15, PRESS2 + 0.45], click_soft=[PRESS1 - 0.1, PRESS1 + 0.35], word=[WORD + 3.6, WORD + 4.3]),
 whisper=[["call", CALL - 0.2, CALL + 2.1], ["cry", PEAK - 0.2, CRY_END + 0.1], ["beta", Z + 40.10, STOP + 0.2]])
json.dump(cues, open(os.path.join(HERE, "cues-S4S5v6.json"), "w"), indent=1); print(len(hits), "hits", S5, cues["t1"], "ret_skip", cues["peak"]["ret_skip"])
