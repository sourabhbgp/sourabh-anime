#!/usr/bin/env python3
"""Scenes 4 and 5, cue file v4 (2026-11-05). Times are film seconds. Scene 4 per DIRECTOR-S4 v5 (49.90 to 96.30). Scene 5 = 96.30 + t per DIRECTOR-S5 rev 3:
every join in these plans is inside the outgoing shot (S4: "durations are cut to cut, joins included"; N5-08 "dip inside the shot"), so the dip adds nothing.
Sound sheet: board/SOUND-S4-S5.md. Writes cues-S4S5v4.json (v4 after D3: new first half, cry1b, cry2b, beta, Scene 5 at D2 levels, thud 4 dB lower). Levels: dB against A = -13.4; hits are momentary max."""
import json, os
HERE = os.path.dirname(os.path.abspath(__file__))
V4, V3, S2, S4 = "media/voice/s4/picks/", "media/voice/s3/picks/", "media/sfx/s2-s3/", "media/sfx/s4-s5/"
S5 = 96.30
def h(id, t, f, level, what, **k): return dict(id=id, t=round(t, 3), file=f, level=level, what=what, **k)
# Mummy non-words sit in the bedroom, close (Mummy's chain); `voice` True = on the voices stem
bed = dict(voice=True)
hits = [
 h("d1", 52.80, S2 + "fx3-plug-out.wav", -25, "dusk insert: the plug pulled", pan=0.3, align="onset"),
 h("d2", 52.98, S2 + "fx3-plug-floor.wav", -28, "the plug on the tile", pan=0.3, align="onset"),
 h("d3", 53.50, S2 + "fx3-charger-in.wav", -23, "the charger clicked in; no chirp, quiet after", pan=0.3, align="onset"),
 h("c1", 55.62, S2 + "fx2-arm-slack.wav", -37, "head rolls on the pillow to the tray", pan=-0.3),
 h("b0", 56.75, V4 + "mummy-s4-smile-breath-3.wav", -27, "her breath, low", **bed),
 h("b1", 57.85, V3 + "mummy-breath-1b-one-K1.wav", -20, "one dry breath", **bed),
 h("f1", 59.10, S2 + "fx2-arm-slack.wav", -36, "fingers close, tiny cloth", pan=0.2, pitch=1.06),
 h("f2", 59.50, S4 + "fx4-click-press-1.wav", -20, "press 1, dry plastic, no bell", pan=0.2, align="onset"),
 h("f3", 59.90, S4 + "fx4-click-rel-1.wav", -27, "release 1", pan=0.2, align="onset"),
 h("f4", 60.25, S4 + "fx4-click-press-2.wav", -16, "press 2, harder", pan=0.2, align="onset"),
 h("f5", 61.00, S4 + "fx4-click-rel-2.wav", -25, "release 2", pan=0.2, align="onset"),
 h("c2", 61.62, S4 + "fx4-cloth-settle.wav", -34, "head turns to the rail, cloth", pan=-0.3),
 h("f6", 65.10, S4 + "fx4-heel-sheet.wav", -24, "heel pushes on the sheet", pan=0.15),
 h("b2", 65.00, V3 + "mummy-breath-1-strain-K1.wav", -11, "strain through the nose; pitched so it is not Scene 2's exact breath", pitch=0.9715, tail_out=[66.6, 66.85], **bed),
 h("f7", 65.85, S4 + "fx4-cloth-settle.wav", -30, "cloth settles", pan=0.15, pitch=0.94),
 h("b3", 66.92, V3 + "mummy-breath-4-lieback-K1.wav", -12, "one long breath out", **bed),
 h("c3", 67.92, S2 + "fx2-arm-slack.wav", -35, "head turns to the door, cloth", pan=-0.2, pitch=0.94),
 h("b3b", 67.86, V4 + "mummy-s4-smile-breath-2.wav", -18, "breath in before the call", **bed),
 h("b4a", 72.80, V4 + "mummy-s4-swallow-4.wav", -15, "swallow", **bed), h("b4b", 73.48, V4 + "mummy-s4-swallow-2.wav", -19, "throat click", **bed), h("b4c", 73.72, V4 + "mummy-s4-swallow-3.wav", -16, "swallow", **bed),
 h("b5a", 74.55, V4 + "mummy-s4-sob-2.wav", -12, "small sob", **bed), h("b5b", 75.15, V4 + "mummy-s4-sob-4.wav", -14, "small sob", **bed),
 h("b6", 80.12, V3 + "mummy-breath-2-inhale-K1.wav", -12, "gathers, breath in", tail_out=[80.8, 80.92], **bed),
 h("b7", 84.45, V4 + "mummy-s4-sob-5.wav", -13, "one breath", **bed),
 h("b8", 89.55, V4 + "mummy-s4-smile-breath-6.wav", -17, "smile breath", **bed),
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
    if x["t"] >= S5: x["level"] += 6      # Scene 5 was too quiet on a phone
cues = dict(version="S4S5v4", A_lufs=-13.4, t0=49.90, t1=S5 + 13.90, s5=S5, ir=dict(bedroom=0.4, house=0.6), hits=sorted(hits, key=lambda x: x["t"]),
 lines=[dict(id="call1", file=V4 + "mummy-s4-call.wav", slice=[0.0, 0.94], start=68.40, level=-3.0, wet_under=14),
        dict(id="call2", file=V4 + "mummy-s4-call.wav", slice=[1.24, 1.86], start=69.64, level=-8.0, wet_under=7, lp=3500, pan=-0.35),   # from behind us on the door shot, smaller
        dict(id="cry1b", file=V4 + "mummy-s4-cry1b.wav", start=75.60, level=-5.0, wet_under=16), dict(id="cry2b", file=V4 + "mummy-s4-cry2b.wav", start=80.80, level=-2.0, wet_under=16),
        dict(id="beta", file=V4 + "mummy-s4-beta.wav", start=85.30, level=-4.0, wet_under=16)],
 voice_cap_dbfs=-3.5,
 bed=dict(file="media/music/candidates/in-this-moment.mp3", env=[[49.9, 0], [55.4, -9], [59.5, -60], [59.51, -100]], out=59.5),
 peak=dict(file="music/v3/tracks/sb-she-moved-mountains.mp3", start=158.0, t=74.40, cry_target=-19.0, ret_target=-21.0, ret_ceil=-19.0, cal_cry=[77.3, 82.6], cal_ret=[90.0, 91.5], split=85.0, ret_t=89.0, ret_skip=2.2, out=92.2,
           ceil=[[80.5, -21.0], [999, -19.0]], ride_from=75.3,
           env=[[74.39, -100], [74.40, -60], [75.90, -5], [77.3, 0], [82.6, 0], [83.9, -6], [84.6, -24], [85.0, -60], [85.01, -100], [88.99, -100], [89.0, -60], [90.6, 0], [90.9, 0], [92.0, -30], [92.2, -60], [92.21, -100]]),
 club=dict(file=S4 + "club-phone.wav", t=S5 + 0.50, level=-17, stop=S5 + 4.33, env=[[S5 + 0.5, -6], [S5 + 0.9, 0]], pan=[[S5 + 1.8, 0.1], [S5 + 3.4, -0.3], [S5 + 4.33, -0.45]]),
 room=dict(fan_target=-33, fan_glide_to=59.5, night=-41, night_t=53.0, night_fade=[54.2, 56.0], wash_out=55.0, birds=dict(level=-37, lp=2500, cal=[51.2, 52.2], out=53.2, fade=[[50.2, -60], [51.2, 0], [52.2, 0], [53.2, -60]]),
           bike=dict(t=54.60, level=-31, out=[58.7, 59.4], pan=[[54.6, -0.25], [59.4, -0.4]]), hall=dict(fan=-36, night=-39, xf=[95.8, 96.6], hold_fan=-32, hold=[S5 + 4.0, S5 + 4.8, S5 + 6.8, S5 + 7.1], after=-38, door_night=-36, door=[S5 + 0.5, S5 + 1.0, S5 + 1.6, S5 + 2.4])),
 bus=dict(limit_dbfs=-2.4, oversample=4, attack_ms=1, release_ms=150),
 whisper=[["call", 68.2, 70.5], ["cry1b", 75.4, 80.4], ["cry2b", 80.6, 84.1], ["beta", 85.1, 87.5]])
json.dump(cues, open(os.path.join(HERE, "cues-S4S5v4.json"), "w"), indent=1); print(len(hits), "hits")
