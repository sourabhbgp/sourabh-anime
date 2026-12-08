"""Reel 14 Darwaza: score v8 (BUILD-R11-BRIEF.md, 2026-12-08; build_score_v7.py untouched) = v7 RE-FITTED to the r11 cut
(r10 with tier A's safe cuts, video/r11/edl11.py), not shifted:
- v7 is built exactly as for r10 (the r10 clock from sound/r10/reel-r10.json), without seg 6 (scene 8) and without
  the "scene 4 splice: held Sa" bridge (that splice now sits inside a cut): layer X.
- Layer X is cut along MUS: every cut is taken out of the score INSIDE A REST of the bansuri (found by level) or where
  the score is silent, each as long as its picture cut, so after every cut the score is back on its picture beat:
  A1 before the music starts; A2+A3 (0.9 s) = the first 0.9 s of P1 (the score enters the bloom mid-note, faded in;
  P1 still ends just before the jump and its held Sa carries into P2 on the jump); A4 in P2's rest (held ga under the
  shoes); A5+A6 in P3's rest (held ma); A7 in the tease rest (held ma) so P6 answers the slam and the upper Sa lands
  on 05c + 1.52 again; A8 from seg 2's rest after the 05c swell straight into seg 3's rest before the closing Sa swell
  (the P9 plane phrase goes with the plane): the swell enters under his phone line B on her chair shot; A9+A10 in a
  seg 4 rest (scene 5), so the phrase still decays into its rest at the end of the S5-06 hold; A11-A19 where the
  score is silent.
- Layer Y = seg 6 (scene 8, her memory theme = the scene 2 opening) placed natively on the r11 clock: P1 enters 0.3 s
  after the S7 > S8 warm dip starts (on her face with the shoes), ONE rest-to-rest skip (P1's rest > P2's rest,
  3.567 s = the scene 8 cuts) drops P2, a held Sa bridges P1's rest to P3, and P3's attack lands 0.6 s before her
  gate hold, as in r10.
- Leveler, contour and loudness reference: v7's, on the r11 clock (every key mapped along the picture edit list).
Run (repo root): .venv-voice/bin/python projects/reel14-darwaza/sound/score/build_score_v8.py   (score_v8.wav/.json)
v7 docstring follows:
Reel 14 Darwaza: score v7 (BUILD-R10-BRIEF.md, 2026-12-08; build_score_v6.py untouched). v6 unchanged to scene 7's
hold, then:
- Scene 7 > 8 (the 0.7 s dissolve, later that evening): seg 5 fades from its rest (track 70.5) to nothing over 1.2 s
  while seg 6 comes in under it: seg 6 = the track from 0.0 again, the scene 2 opening (her memory of the school boy),
  reel = track + s8 + 0.3: P1 under the trunk and her face, P1's rest (bridged) under "Suno!", P2 under her question
  (ducked), P2's rest (bridged) under "Pagal Dadi!", P3's attack on her hold (13.3 s): the score carries her smile,
  then leaves with home over the S8 > S9 place dissolve (to nothing by 1.5 s into scene 9).
- Scene 9 (his office) and scene 10 up to his first sob: NO music (the dead line and "Ji... aap kaun?" in silence).
- Scene 10: seg 7 = reel = track + s10 + 16.5: enters LOW on his first sob (track 21.8, P4's ma, -40 > -12 over 3 s),
  P4's rest bridged with a held note under "Ghar jaiye", P5 (track 28.0-35.6: the alap's strongest phrase, never used
  before in the reel) enters at the end of her line and is the reel's peak under the lane look and the last picture
  (+2, a swell, never loud), landing in its own rest (35.7) as the picture fades; to -40 over the 1.0 s fade.
v6 docstring follows:
Reel 14 Darwaza: score v6 (BUILD-R9-BRIEF.md, 2026-12-05; build_score_v5.py untouched). v5 to the end of scene 4's
relief hold unchanged (same splices, bridges and contour up to scene 4's end), then CONTINUED instead of the end fade:
- S4 > S5 (the 30-frame time dissolve): the closing low-Sa swell (seg 3, track 89.35 on) resolves under the dissolve;
  at its rest (track 95.0) an equal-power splice into seg 4 = track 70.5 on (the P9 descent material, never used
  before in the reel): scene 5 runs on it, her waiting and his office low (-6), back to 0 on her answer, +2 on the
  screen and the next evening; the phrase decays into the track's rest at 89.0 at the end of the S5-06 hold and fades
  there (no hard stop): the 5 > 6 dissolve is room only, and the hook echo's bell lands in silence.
- Scene 6 (the hook echo and v7c's outside) and scene 7's floor: NO music (as the hook); the cut back is into silence.
- Scene 7: seg 5 = track 64.8-70.5 (unused) comes back softly under her smile (from -40 at the smile to -6 over 2.7 s
  qsin), ducked under her line in the reel mix; it lands in the track's rest at 70.5 at the end of her hold; then the
  fade over the 1.0 s to black.
Run: build_score_v6.py --s2 .. --s3 .. --s4 .. --s5 .. --s6 .. --s7 .. --end ..   (the reel mix passes them)
v5 docstring follows:
Reel 14 Darwaza: score v5 (BUILD-R8-BRIEF.md #11, 2026-12-05; build_score_v4.py untouched). Reads scene3-r7.json /
scene4-r8.json. Scene 4 is 1.933 s shorter after the plane (shot 1 2 s, 1b 1.3 s), so ONE extra splice inside seg 2:
rest to rest, track 58.80 > 60.65 (both at about -31 dB, 0.16 s equal power), under "Mummy! Pahunch gaya!" (ducked).
After it seg 2 runs 1.85 s earlier: her room shot opens on the same track point as r7 (about 62.2), and the v3 scene 4
splice (seg 2's rest at track 64.80 into the closing Sa swell, 89.35) moves with it, so it sits under the new phone
line "Aur haan, khaana bhi kha liya!" and the swell under her relief hold. The phone line keys are aur / phone_end.
v4 docstring follows:
Reel 14 Darwaza: score v4 (BUILD-R7-BRIEF.md, qa-r6-audio.md #2 #3, 2026-12-05; build_score_v3.py untouched). Reads
scene3-r7.json / scene4-r7.json. Changes from v3:
- #2: P3_IN from the measured attack (seg 1b track 13.0, about 17.90), swell -10 > 0 dB over 1.5 s from there, and the
  held-ga bridge stays up under the attack (out by P3_IN + 0.55), so rise 1 is no longer a 12-15 dB step.
- #3: rise 2 peaks at timejump - 0.2 and falls 0 > -6 in ONE 2.5 s qsin (to timejump + 2.3), no pull before "flight".
- The level reference (rise 2 window) is computed on the v3 contour, so the whole score sits where v3 sat;
  ref_correction_db in the json tells the reel mix how much quieter the window now is.
v3 docstring follows:
Reel 14 Darwaza: score v3 (FIX-R6-SOUND-BRIEF.md, 2026-12-05; build_score_v2.py untouched). The same bansuri
alap, retimed to the r6 cut and CONTINUED through scene 4, built from the scene offsets the builder passes (so it is
rebuilt with the final clock): python build_score_v3.py --s2 6.733 --s3 18.333 --s4 46.583 --end 63.317
Scene-local times come from ../s3/scene3-r6.json and ../s4/scene4-r6.json; the scene 2 beats are fixed (jump 6.0,
shoes 8.6 into scene 2). Changes from v2 (reviews/qa-r5b-audio.md):
- #3: the contour falls to -6 BEFORE "Mummy, flight chhoot jayegi!": (timejump + 0.87, 0) > (timejump + 2.07, -6),
  done under the b1 > b2 cut (the sneaker sound covers it).
- #5: across the shoes (shoes + 0.37, -6) > (shoes + 2.17, -3), and P3's first 0.8 s rises -5 > 0 dB (a swell, not a step).
- #7 accepted: the first note in the bloom stays under the bell; the score emerges as the bell dies (scene 2 + 5.0).
- Scene 4: seg 2 runs on (P8's descent over the dissolve, P9 enters on the plane at about 2.5 s, the upper Sa in the
  flight shot, the phrase lands on Sa as her shot opens); ONE splice under "daanto mat" (seg 2's rest at track 64.80
  into track 89.35, Sa to Sa) so the track's closing low-Sa swell (89.5-91) sits under her relief hold and the reel
  ends resolved on Sa, faded over the 1.0 s dissolve to black.
Rests are bridged as v1/v2 (held copy of the note before, 3 dB under). v2 docstring follows:
Reel 14 Darwaza: score v2 = v1 retimed to the r4 cut (BUILD-R4-BRIEF.md, 2026-12-04; build_score_v1.py untouched).
r4 clock (reel s): bloom 6.567, scene 2 7.433, bell dead 12.433, jump 13.433, shoes 16.033, time jump 19.033, S3-01a
23.633, empty step 30.333, slam 32.833, tease 34.933, cab 38.367, switch 41.433, 05c 44.433, out 47.933, end 49.333
(1.0 s black). Seg 1 is split in P1's rest (track 6.85-8.0) so P2 lands 0.2 s after the jump: seg 1a reel = track +
6.417, seg 1b reel = track + 5.583; seg 2 reel = track - 5.297 (upper Sa on 05c + 1.52, P6 0.57 s after the slam).
The contour ends in the black (score tail), no run-on. v1 docstring follows:
Reel 14 Darwaza: score v1 (music only, no ducking), SCORE-PREP-BRIEF.md, against EMOTION-PACING.md section 4/5.

Track: "Bansuri sample E bass" (raga Bhairav alap) by Prithoo, Wikimedia Commons, public domain
(https://commons.wikimedia.org/wiki/File:Bansuri_sample_E_bass.ogg), reel six's music, Sourabh's pick for Darwaza.
Sa = E4. One continuous bed on the plan's reel clock (48.23 s + 6 s run-on = 54.23 s):
  seg 1: track from 0.0, first note in the bloom (attack at reel 6.43); runs straight through scene 2, the time jump
         and scene 3 to the empty step (P1..P4).
  splice: inside two rests (track 26.35-28.15 and 37.1-38.7, both at the -37 dB floor), equal-power over 0.8 s, under
         a held ma: skips P5 (track 28.2-36.8, the loudest phrase) so that
  seg 2: P6 answers the slam, P7 climbs under the cab lines, P8's upper Sa (track 51.25) lands in 05c.
Rests are bridged with a held copy of the note before (averaged spectrum, 3 dB under, reel 13 build_half1.py method),
then a gentle leveler (partial, +/-6 dB) and the plan contour (qsin ramps 2.5-3 s). No speech ducking here.
Run from the repo root: .venv-voice/bin/python projects/reel14-darwaza/sound/score/build_score_v1.py
"""
import json, subprocess, argparse, sys
from pathlib import Path
import numpy as np
import soundfile as sf

D = Path("projects/reel14-darwaza/sound/score")
SRC = D / "src/bansuri-bhairav-alap-E.wav"
SR = 48000

# ---- the plan's reel clock (EMOTION-PACING.md section 4). Retime here when the picture changes. ----
ap = argparse.ArgumentParser()
ap.add_argument("--s2", type=float, default=202 / 30); ap.add_argument("--s3", type=float, default=(202 + 348) / 30)
ap.add_argument("--s4", type=float, default=None); ap.add_argument("--end", type=float, default=None)
ap.add_argument("--out", default="score_v8")
ap.add_argument("--s8", type=float, required=True); ap.add_argument("--s9", type=float, required=True); ap.add_argument("--s10", type=float, required=True)
ap.add_argument("--s5", type=float, required=True); ap.add_argument("--s6", type=float, required=True); ap.add_argument("--s7", type=float, required=True)
_o = json.load(open(D / "../r10/reel-r10.json"))["offsets"]                 # v8: v7 is built on the r10 clock
A = ap.parse_args(["--" + k + "=" + str(_o[k]) for k in ("s2", "s3", "s4", "s5", "s6", "s7", "s8", "s9", "s10", "end")] + sys.argv[1:])
sys.path.insert(0, str(D / "../../video/r11")); import edl11 as E  # noqa: E402
J3 = json.load(open(D / "../s3/scene3-r7.json"))["times"]; J4 = json.load(open(D / "../s4/scene4-r8.json"))
T4 = J4["times"]
S4 = A.s4 if A.s4 is not None else A.s3 + J3["out"]
CLOCK = dict(bloom=A.s2 - 0.867, s2=A.s2, bell_dead=A.s2 + 5.0, jump=A.s2 + 6.0, shoes=A.s2 + 8.6, timejump=A.s3,
             s3=A.s3 + J3["s01a"], arms_open=A.s3 + J3["s02f"], feet=A.s3 + J3["s02b"], empty_step=A.s3 + J3["s03a"],
             slam=A.s3 + J3["cab_door"], tease=A.s3 + J3["pull03"], L3=A.s3 + J3["L3"], cab=A.s3 + J3["s04"],
             switch=A.s3 + J3["ungli"], smile_fails_05c=A.s3 + J3["s05c"], s3_end=S4, s4=S4,
             flight=S4 + T4["flight"], airport=S4 + T4["cut2"], her=S4 + T4["cut3"], khaana=S4 + T4["aur"],
             mat_end=S4 + T4["phone_end"], s4_end=S4 + T4["end"])
J5 = json.load(open(D / "../s5/scene5-r9.json"))["times"]; J7 = json.load(open(D / "../s7/scene7-r9.json"))["times"]
CLOCK.update(s5=A.s5, his=A.s5 + J5["cut2"], her_answer=A.s5 + J5["cut4"], screen=A.s5 + J5["cut5"], next_evening=A.s5 + J5["dis6"],
             s5_hold=A.s5 + J5["s6"], dis56=A.s5 + J5["dis56"], s6=A.s6, s7=A.s7, smile=A.s7 + J7["smile"],
             s7_line=A.s7 + J7["L2"], s7_hold=A.s7 + J7["line_end"], s7_end=A.s7 + J7["end"])
J8 = json.load(open(D / "../s8/scene8-r10.json"))["times"]; J10 = json.load(open(D / "../s10/scene10-r10.json"))["times"]
CLOCK.update(s8=A.s8, s8_m1=A.s8 + J8["m1"], s8_m3_end=A.s8 + J8["m3_end"], s8_hold=A.s8 + J8["hold"], s8_end=A.s8 + J8["end"],
             s9=A.s9, s10=A.s10, sobs=A.s10 + J10["sobs"], pallu=A.s10 + J10["s15_pallu"], ghar_end=A.s10 + J10["s16_lane"] - 0.5,
             lane=A.s10 + J10["s16_lane"], last=A.s10 + J10["s17_last"], fade=A.s10 + J10["fade"])
CLOCK["end"] = A.end
CLOCK = {k: round(v, 3) for k, v in CLOCK.items()}
END = CLOCK["end"]; N = int(END * SR)

# ---- segments: (reel in, reel out, shift = reel - track) ----
S1 = CLOCK["bloom"] - 0.15          # 6.417: track 0.18 attack lands at 6.60 (seg 1a)
S1B = CLOCK["jump"] + 0.20 - 8.05   # 5.583: P2 (track 8.05) 0.2 s after the jump (seg 1b)
SPLICE0 = (S1 + 6.863, S1 + 7.143)  # reel; seg1a = track 6.86-7.14, seg1b = track 7.70-7.98: both in P1's rest
P3_IN = S1B + 13.0 + 0.02         # v4 (qa-r6-audio #2): P3's measured attack (track 13.0 + seg 1b shift), was shoes + 2.17
S2 = CLOCK["smile_fails_05c"] + 1.52 - 51.25   # -5.297: upper Sa at 05c + 1.52; P6 (38.70) at 33.40 = slam + 0.57
_a = max(26.35 + S1B, 37.10 + S2); _b = min(28.15 + S1B, 38.70 + S2)   # both rests, reel time
assert _b - _a >= 0.5, ("seg1b/seg2 rests no longer overlap", _a, _b)
_c = (_a + _b) / 2; _h = min(0.4, (_b - _a) / 2 - 0.02)
SPLICE = (round(_c - _h, 3), round(_c + _h, 3))
# v3: scene 4: seg 3 = the track's closing Sa swell; the splice sits in seg 2's rest at track 64.80 (under "daanto mat")
SKIP4 = (58.80, 60.65)                       # v5: track rests; seg 2 > seg 2b (1.85 s earlier) at reel 58.80 + S2
S2B = S2 - (SKIP4[1] - SKIP4[0])
SPLICE4 = (round(SKIP4[0] + S2 - 0.08, 3), round(SKIP4[0] + S2 + 0.08, 3))
SPLICE2_AT = 64.80 + S2B
S3M = SPLICE2_AT - 89.35
SPLICE2 = (SPLICE2_AT - 0.22, SPLICE2_AT + 0.22)
if not (CLOCK["khaana"] <= SPLICE2_AT <= CLOCK["mat_end"] + 0.1):
    print("WARNING: the scene 4 splice (%.2f) is not under the phone line (%.2f-%.2f)" % (SPLICE2_AT, CLOCK["khaana"], CLOCK["mat_end"]))

x, sr = sf.read(SRC); assert sr == SR and x.ndim == 1


def seg(shift):
    """the whole track placed on the reel clock with reel = track + shift"""
    out = np.zeros(N); i0 = int(round(shift * SR))
    a, b = max(0, -i0), min(len(x), N - i0)
    out[a + i0:b + i0] = x[a:b]
    return out


t = np.arange(N) / SR
g0 = np.clip((SPLICE0[1] - t) / (SPLICE0[1] - SPLICE0[0]), 0, 1)
g1 = np.clip((SPLICE[1] - t) / (SPLICE[1] - SPLICE[0]), 0, 1)
s1 = seg(S1) * np.sin(g0 * np.pi / 2) + seg(S1B) * np.cos(g0 * np.pi / 2)
raw = s1 * np.sin(g1 * np.pi / 2) + seg(S2) * np.cos(g1 * np.pi / 2)
g4 = np.clip((SPLICE4[1] - t) / (SPLICE4[1] - SPLICE4[0]), 0, 1)
raw = raw * np.sin(g4 * np.pi / 2) + seg(S2B) * np.cos(g4 * np.pi / 2)
g2 = np.clip((SPLICE2[1] - t) / (SPLICE2[1] - SPLICE2[0]), 0, 1)
raw = raw * np.sin(g2 * np.pi / 2) + seg(S3M) * np.cos(g2 * np.pi / 2)
# v6: seg 4 (scene 5) from seg 3's rest at track 95.0 into track 70.5; seg 5 (scene 7) track 64.8-70.5
SPLICE5_AT = 95.0 + S3M
S4M = SPLICE5_AT - 70.5
SPLICE5 = (SPLICE5_AT - 0.12, SPLICE5_AT + 0.12)
g5 = np.clip((SPLICE5[1] - t) / (SPLICE5[1] - SPLICE5[0]), 0, 1)
raw = raw * np.sin(g5 * np.pi / 2) + seg(S4M) * np.cos(g5 * np.pi / 2)
S5M = CLOCK["s7_end"] - 70.5
raw = np.where(t < CLOCK["s6"], raw, 0.0) + np.where(t >= CLOCK["s7"], seg(S5M), 0.0) * (t >= S5M + 64.8)
# v7: seg 5 out over the S7 > S8 dissolve (from its rest at 70.5), seg 6 (scene 8) and seg 7 (scene 10)
S6M = CLOCK["s8"] + 0.3; S7M = CLOCK["s10"] + 16.5
w5 = np.cos(np.clip((t - (CLOCK["s8"] - 0.2)) / 1.2, 0, 1) * np.pi / 2)
w6 = np.sin(np.clip((t - (CLOCK["s8"] + 0.2)) / 1.3, 0, 1) * np.pi / 2) * (t < CLOCK["s9"] + 2.0)
w7 = (t >= S7M + 21.5).astype(float)
raw = raw * w5 + seg(S7M) * w7                     # v8: seg 6 is layer Y (native, r11 clock)


def held_note(y, src, dur, seed, nfft=8192):
    """the note sounding in y[src] held for dur s: averaged magnitude spectrum, random phases, overlap-added"""
    a, b = int(src[0] * SR), int(src[1] * SR)
    hop = nfft // 4; win = np.hanning(nfft); rng = np.random.default_rng(seed)
    seg_ = y[a:b]
    mag = np.mean([np.abs(np.fft.rfft(seg_[i:i + nfft] * win)) for i in range(0, len(seg_) - nfft, hop // 2)], 0)
    n = int(dur * SR) + nfft; out = np.zeros(n)
    for i in range(0, n - nfft, hop):
        out[i:i + nfft] += np.fft.irfft(mag * np.exp(2j * np.pi * rng.random(len(mag))), nfft) * win
    out = out[nfft // 2:nfft // 2 + int(dur * SR)]
    return out * np.sqrt((seg_ ** 2).mean()) / np.sqrt((out ** 2).mean() + 1e-12)


# (name, source window reel, fade in start, full, fade out start, out end, dB vs source); all reel time
d1a, d1b, d2 = S1 - 6.417, S1B - 5.583, S2 + 5.297      # v3: each v2 bridge moves with its own segment
def mv(b, d, d_out=None):
    n, (s0, s1_), a0, a1, b0, b1, l = b; e = d if d_out is None else d_out
    return (n, (round(s0 + d, 3), round(s1_ + d, 3)), round(a0 + d, 3), round(a1 + d, 3), round(b0 + e, 3), round(b1 + e, 3), l)
BRIDGES = [
    mv(("bell dead: held Sa over P1's rest", (12.45, 13.20), 13.05, 13.30, 13.55, 13.85, -3.0), d1a),
    mv(("shoes: held ga", (16.40, 17.15), 16.95, 17.35, 18.45, 18.85, -3.0), d1b, P3_IN + 0.15 - 18.45),   # v4: holds under P3's attack, out by P3_IN + 0.55
    mv(("S3 opens: held ma", (20.58, 21.58), 22.18, 22.63, 24.83, 25.33, -3.0), d1b),
    mv(("slam: held ma (splice)", (30.08, 31.08), 31.48, 31.93, 33.40, 33.90, -3.0), d1b, d2),   # out at P6 (seg 2)
    mv(("tease: held ma", (34.00, 34.90), 35.10, 35.65, 38.50, 39.00, -3.0), d2),
    mv(("switch line end: held komal re'", (41.65, 42.25), 42.10, 42.35, 42.65, 42.95, -3.0), d2),
    mv(("05c start: held Pa", (42.75, 43.70), 43.95, 44.30, 45.05, 45.55, -3.0), d2),
    ("scene 4 splice: held Sa", (round(63.95 + S2B, 3), round(64.50 + S2B, 3)), round(64.40 + S2B, 3), round(64.60 + S2B, 3),
     round(SPLICE2_AT + 0.25, 3), round(SPLICE2_AT + 0.55, 3), -3.0),                 # v3: track 64.5 > seg 3's Sa
    ("v6 S4 > S5 splice: held Sa", (round(93.9 + S3M, 3), round(94.7 + S3M, 3)), round(SPLICE5_AT - 0.35, 3), round(SPLICE5_AT - 0.05, 3),
     round(SPLICE5_AT + 0.45, 3), round(SPLICE5_AT + 0.95, 3), -3.0),
    # v7: scene 8 (seg 6 = scene 2's opening): P1's rest and P2's rest, held as v1 did; scene 10: P4's rest before P5
    ("v7 S8 P1 rest: held Sa", (round(6.0 + S6M, 3), round(6.75 + S6M, 3)), round(6.65 + S6M, 3), round(6.95 + S6M, 3),
     round(7.75 + S6M, 3), round(8.10 + S6M, 3), -3.0),
    ("v7 S8 P2 rest: held note", (round(10.7 + S6M, 3), round(11.45 + S6M, 3)), round(11.35 + S6M, 3), round(11.65 + S6M, 3),
     round(12.75 + S6M, 3), round(13.10 + S6M, 3), -3.0),
    ("v7 S10 P4 rest: held ma", (round(25.0 + S7M, 3), round(25.85 + S7M, 3)), round(25.75 + S7M, 3), round(26.05 + S7M, 3),
     round(27.75 + S7M, 3), round(28.10 + S7M, 3), -3.0),
]
DROP = ("scene 4 splice: held Sa", "v7 S8 P1 rest: held Sa", "v7 S8 P2 rest: held note")   # v8
BRIDGES = [b for b in BRIDGES if b[0] not in DROP]
bridged = raw.copy(); blog = []
for k, (name, srcw, a0, a1, b0, b1, lvl) in enumerate(BRIDGES):
    h = held_note(raw, srcw, b1 - a0, 140 + k) * 10 ** (lvl / 20)
    tt = a0 + np.arange(len(h)) / SR
    g = np.sin(np.interp(tt, [a0, a1, b0, b1], [0, 1, 1, 0]) * np.pi / 2) ** 2
    i0 = int(a0 * SR); bridged[i0:i0 + len(h)] += h * g
    blog.append(dict(name=name, source=list(srcw), fade_in=[a0, a1], fade_out=[b0, b1], db_vs_source=lvl))


# ======================= v8: re-fit to the r11 cut (video/r11/edl11.py) =======================
C10 = dict(CLOCK); P3_IN10 = P3_IN
L_ = {n: (b - a) / E.FPS for n, a, b, _ in E.PIC}
_cs = np.concatenate([[0.0], np.cumsum(bridged ** 2)]); _h = int(0.025 * SR)
def lv50(tt):
    i = int(tt * SR); a, b = max(i - _h, 0), min(i + _h, len(bridged))
    return 10 * np.log10((_cs[b] - _cs[a]) / max(b - a, 1) + 1e-12)
def find(lo, hi, d):
    """the window of length d inside [lo, hi] whose two ends sit lowest in the bansuri (the max of +-50 ms levels)"""
    best = None
    for t0 in np.arange(lo, hi - d + 1e-9, 0.01):
        sc = max(max(lv50(t0 + e) for e in (-0.05, 0, 0.05)), max(lv50(t0 + d + e) for e in (-0.05, 0, 0.05)))
        if best is None or sc < best[0]:
            best = (sc, t0)
    return round(best[1], 3), round(best[1], 3) + d, round(float(best[0]), 1)
MUS = [("A1", 153 / 30, 174 / 30, None), ("A2+A3", C10["bloom"], C10["bloom"] + L_["A2"] + L_["A3"], None)]
for nm, lo, hi, d in (("A4", C10["shoes"] + 0.4, P3_IN10 - 0.08, L_["A4"]),
                      ("A5+A6", 16.87 + 4.883, 19.22 + 4.883, L_["A5"] + L_["A6"]),
                      ("A7", 42.3 - 6.647, 43.75 - 6.647, L_["A7"]),
                      ("A8", C10["smile_fails_05c"] + 2.5, 57.2, L_["A8"]),
                      ("A9+A10", C10["s5"] + 1.5, C10["dis56"] - 1.0, L_["A9"] + L_["A10"])):
    MUS.append((nm,) + find(lo, hi, d))
MUS += [("A11", 2429 / 30, 2444 / 30, None), ("A12", 2637 / 30, 2660 / 30, None),
        ("A13", 97.7, 97.7 + L_["A13"], None), ("A14", 3018 / 30, 3063 / 30, None), ("A15", 3132 / 30, 3140 / 30, None),
        ("A16", 3393 / 30, 3421 / 30, None), ("A17+A18a", 4002 / 30, 4070 / 30, None), ("A18b", 4100 / 30, 4110 / 30, None),
        ("A19", 4259 / 30, 4307 / 30, None)]
assert abs(sum(b - a for _, a, b, _ in MUS) - sum(L_.values())) < 1e-6, (sum(b - a for _, a, b, _ in MUS), sum(L_.values()))
for m_ in MUS:
    print("v8 cut", m_[0], "r10 %.3f-%.3f" % (m_[1], m_[2]), "ends at %s dB" % m_[3] if m_[3] is not None else "")
XF = {round(a, 3): (0.30 if nm == "A8" else 0.16) for nm, a, b, _ in MUS}
END = E.NF11 / E.FPS; N = int(END * SR); t = np.arange(N) / SR
X11 = E.edl_audio(bridged, [(a, b) for _, a, b, _ in MUS], SR, N, xf=0.16, xfs=XF)

# ---- the r11 clock: every v7 key mapped along the picture; the moved ones set ----
CLOCK = {k: round(E.t_pic(v), 3) for k, v in C10.items()}
HER11 = E.r10_to_r11_frame(E.HER) / E.FPS
CLOCK.update(bloom=round(C10["bloom"] - 0.7, 3), her=round(HER11, 3), flight=round(HER11, 3), airport=round(HER11, 3),
             khaana=round(HER11 + (E.A8_LINE_B_K - 214) / E.FPS, 3), end=round(END, 3))
CLOCK["mat_end"] = round(CLOCK["khaana"] + C10["mat_end"] - C10["khaana"], 3)
P3_IN = round(E.t_pic(P3_IN10), 3)

# ---- layer Y: seg 6 (scene 8) on the r11 clock, one rest-to-rest skip, P1's held Sa to P3 ----
SKD = L_["A13"] + L_["A14"] + L_["A15"]                        # 3.567: the scene 8 picture cuts
SKX = 7.93                                                     # track: in P1's rest (6.75-8.05) > 11.497 in P2's rest
Y0 = CLOCK["s8"] + 0.3
YSP = (Y0 + SKX - 0.08, Y0 + SKX + 0.08)
gy = np.clip((YSP[1] - t) / (YSP[1] - YSP[0]), 0, 1)
Y = seg(Y0) * np.sin(gy * np.pi / 2) + seg(Y0 - SKD) * np.cos(gy * np.pi / 2)
Y *= np.sin(np.clip((t - (CLOCK["s8"] + 0.2)) / 1.3, 0, 1) * np.pi / 2) * (t < CLOCK["s9"] + 2.0)
P3Y = Y0 - SKD + 13.0
assert abs(P3Y - (CLOCK["s8_hold"] - 0.6)) < 0.05, (P3Y, CLOCK["s8_hold"])
yb = ("v8 S8 P1 rest to P3: held Sa", (round(Y0 + 6.0, 3), round(Y0 + 6.75, 3)), round(Y0 + 6.65, 3), round(Y0 + 6.95, 3),
      round(P3Y - 0.25, 3), round(P3Y + 0.10, 3), -3.0)
h_ = held_note(Y, yb[1], yb[5] - yb[2], 160) * 10 ** (yb[6] / 20)
tt_ = yb[2] + np.arange(len(h_)) / SR
Y[int(yb[2] * SR):int(yb[2] * SR) + len(h_)] += h_ * np.sin(np.interp(tt_, [yb[2], yb[3], yb[4], yb[5]], [0, 1, 1, 0]) * np.pi / 2) ** 2
blog.append(dict(name=yb[0], source=list(yb[1]), fade_in=[yb[2], yb[3]], fade_out=[yb[4], yb[5]], db_vs_source=yb[6], clock="r11"))
bridged = X11 + Y
V8INFO = dict(clock="r11 (video/r11/edl11.py)", layer_x_cuts_r10=[dict(name=n_, r10=[a_, b_], end_level_db=l_) for n_, a_, b_, l_ in MUS],
              layer_y=dict(track0_at=round(Y0, 3), skip_track=[SKX, round(SKX + SKD, 3)], splice=[round(YSP[0], 3), round(YSP[1], 3)],
                           p3_attack=round(P3Y, 3)), dropped_bridges=list(DROP), clock_r10=C10)
print("v8 clock", CLOCK)


def rms_db(y, win, hop=None):
    hop = hop or win
    return np.array([10 * np.log10(np.mean(y[i:i + win] ** 2) + 1e-12) for i in range(0, len(y) - win + 1, hop)])


# ---- gentle leveler: pull 0.4 s level 60 % of the way to the phrase median, max +/-6 dB, smoothed over 1.2 s ----
w = int(0.4 * SR); hop = int(0.05 * SR)
lv = rms_db(bridged, w, hop); tc = (np.arange(len(lv)) * hop + w / 2) / SR
def music_on(c):
    return (((c > CLOCK["bloom"] + 0.3) & (c < CLOCK["dis56"] + 0.5)) | ((c > CLOCK["smile"] - 0.3) & (c < CLOCK["s9"] + 0.3))
            | (c > CLOCK["sobs"] + 0.5))
live = music_on(tc)
target = np.median(lv[live & (lv > -30)])
gdb = np.where(live, np.clip(0.6 * (target - lv), -6, 6), 0.0)
k = int(1.2 / 0.05); gdb = np.convolve(np.pad(gdb, k, mode="edge"), np.ones(k) / k, "same")[k:-k]
lev = bridged * 10 ** (np.interp(t, tc, gdb) / 20)

# ---- the plan contour (dB vs the running bed; qsin ramps) ----
C = CLOCK
CONTOUR = [(0.0, -60), (C["bloom"], -40), (C["bloom"] + 2.8, -6),          # from nothing in the bloom, warm and low
           (C["shoes"] + 0.37, -6), (C["shoes"] + 2.17, -3),               # v3 #5: rise 1 across the shoes
           (C["timejump"] - 0.2, 0),                                       # rise 2: the score alone into the morning
           (C["timejump"] + 2.3, -6),                                      # v4 (qa-r6 #3): one slow 2.5 s fall, no yank before "flight"
           (C["empty_step"] - 0.33, -6),                                   # low under scene 3's lines
           (C["slam"] - 0.03, 0), (C["tease"] - 0.03, 0),                  # empty step > slam: rise 3, P6 answers
           (C["L3"] + 2.07, -6), (C["switch"] - 0.23, -6),                 # low under the tease and his laugh
           (C["smile_fails_05c"] - 0.43, 2), (C["s4"], 2),                 # swell: switch, wet smile, 05c
           (C["s4"] + 1.2, 0),                                             # scene 4: P9 on the plane, the score leads
           (C["mat_end"] - 0.3, 0), (C["mat_end"] + 2.2, 2),               # the swell under her relief hold
           (C["s4_end"] - 0.2, 2),                                         # v6: on into scene 5 (no end fade)
           (C["s5"] + 1.5, 0),                                             # her waiting: the new phrase, level
           (C["his"] - 0.3, 0), (C["his"] + 2.5, -6),                      # his office at night: low
           (C["her_answer"] - 0.5, -6), (C["her_answer"] + 2.0, 0),        # back on her: up (ducked under her line)
           (C["screen"], 0), (C["next_evening"], 2),                       # the screen, the next evening: the score carries it
           (C["dis56"] - 0.75, 2), (C["dis56"] + 0.4, -40), (C["s6"], -60),   # the phrase decays into its rest; fades there
           (C["smile"] - 0.2, -60), (C["smile"], -40), (C["smile"] + 2.7, -6),   # scene 7: back softly under her smile
           (C["s7_hold"] - 0.3, -6), (C["s7_hold"] + 0.6, -3),
           (C["s7_end"] - 0.2, -3),                                        # v7: no end fade (seg 5 crossfades into seg 6)
           (C["s8"] + 1.5, -8), (C["s8"] + 3.0, -6),                       # scene 8: her memory theme, low
           (C["s8_m3_end"], -6), (C["s8_hold"] - 0.6, -6), (C["s8_hold"] + 1.0, -3),   # P3 on her hold: the score carries her smile
           (C["s8_end"] - 0.1, -3), (C["s9"] + 1.4, -40), (C["s9"] + 2.0, -60),        # leaves with home under the place dissolve
           (C["sobs"] - 0.05, -60), (C["sobs"], -40), (C["sobs"] + 3.0, -12),          # scene 10: in LOW on his first sob
           (C["pallu"] + 1.0, -9), (C["ghar_end"] - 0.6, -6),                          # under the pallu
           (C["ghar_end"] + 0.4, -1), (C["lane"] + 1.5, 0),                            # P5: the lane look
           (C["last"], 2), (C["fade"], 2), (END, -40)]                                 # the peak: the last picture; out with the fade


def contour(tt):
    out = np.empty_like(tt)
    for (ta, da), (tb, db_) in zip(CONTOUR[:-1], CONTOUR[1:]):
        m = (tt >= ta) & (tt <= tb)
        u = (tt[m] - ta) / max(tb - ta, 1e-9)
        out[m] = da + (db_ - da) * np.sin(u * np.pi / 2) ** 2   # qsin-shaped ramp in dB
    return out


cdb = contour(t)
cdb = cdb + np.interp(t, [0, P3_IN - 0.01, P3_IN, P3_IN + 1.5, 1e9], [0, 0, -10, 0, 0]) * (np.abs(t - P3_IN - 0.75) < 0.76)   # v4: -10 > 0 over 1.5 s from the real attack
CONTOUR_V3 = [c for c in CONTOUR]
_i = [k for k, (a, _) in enumerate(CONTOUR) if abs(a - (C["timejump"] - 0.2)) < 1e-9][0]
CONTOUR_V3[_i:_i + 2] = [(C["timejump"] + 0.57, 0), (C["timejump"] + 0.87, 0), (C["timejump"] + 2.07, -6)]
y = lev * 10 ** (cdb / 20)

# ---- loudness: the 0 dB sections at about -21 LUFS short-term (absolute level set in the final mix) ----
def lufs(sig):
    p = D / "_tmp.wav"; sf.write(p, np.stack([sig, sig], 1), SR, subtype="FLOAT")
    r = subprocess.run(["ffmpeg", "-hide_banner", "-nostats", "-i", str(p), "-af", "ebur128=peak=true", "-f", "null", "-"],
                       capture_output=True, text=True).stderr
    p.unlink()
    tail = r[r.rfind("Summary:"):]
    I = float(tail.split("I:")[1].split("LUFS")[0]); tp = float(tail.split("Peak:")[1].split("dBFS")[0])
    return I, tp


_saved = CONTOUR[:]; CONTOUR[:] = CONTOUR_V3; cdb3 = contour(t); CONTOUR[:] = _saved
RW = slice(int((C["timejump"] + 0.17) * SR), int((C["timejump"] + 2.0) * SR))
ref = (lev * 10 ** (cdb3 / 20))[RW]   # v4: the v3 level of the rise 2 section sets the score level (unchanged from v3)
Iref, _ = lufs(ref)
y *= 10 ** ((-21.0 - Iref) / 20)
REF_CORR = float(10 * np.log10(np.mean(y[RW] ** 2)) - 10 * np.log10(np.mean((lev * 10 ** (cdb3 / 20) * 10 ** ((-21.0 - Iref) / 20))[RW] ** 2)))
Iall, tp = lufs(y)
assert tp < -3, tp
st = np.stack([y, y], 1)
sf.write(D / (A.out + ".wav"), st, SR, subtype="PCM_24")

# ---- dip table: 1 s windows vs the centred 10 s running median, from 9.2 (after the fade in) to 52.7 ----
w1 = SR; l1 = rms_db(y, w1); c1 = np.arange(len(l1)) + 0.5
dips = []
for i, c in enumerate(c1):
    if c < 9.2 or c > END - 1.2 or not music_on(np.array([c - 0.5]))[0] or not music_on(np.array([c + 0.5]))[0] or CLOCK["s8"] - 1 < c < CLOCK["s8"] + 3.2 or c < CLOCK["smile"] + 2.7 and c > CLOCK["dis56"] - 0.5 or c > CLOCK["s9"] - 1.5 and c < CLOCK["sobs"] + 3.2:
        continue
    nb = l1[(c1 >= c - 5) & (c1 <= c + 5) & (c1 >= 9.2) & (c1 <= END - 1.2) & music_on(c1)]
    dips.append(dict(sec=f"{c - 0.5:.0f}-{c + 0.5:.0f}", rms_db=round(float(l1[i]), 1),
                     median10_db=round(float(np.median(nb)), 1), dip_db=round(float(np.median(nb) - l1[i]), 1),
                     contour_db=round(float(contour(np.array([c]))[0]), 1)))
worst = max(dips, key=lambda d: d["dip_db"])
# 0.25 s floor check: the quietest quarter second vs its 10 s median (catches short holes the 1 s table hides)
l4 = rms_db(y, SR // 4); c4 = (np.arange(len(l4)) + 0.5) / 4
holes = []
for i, c in enumerate(c4):
    if 9.2 <= c <= END - 1.2 and not (CLOCK["dis56"] - 0.5 < c < CLOCK["smile"] + 2.7) and not (CLOCK["s9"] - 1.5 < c < CLOCK["sobs"] + 3.2) and not (CLOCK["s8"] - 1 < c < CLOCK["s8"] + 3.2):
        nb = l1[(c1 >= c - 5) & (c1 <= c + 5) & (c1 >= 9.2) & (c1 <= END - 1.2) & music_on(c1)]
        holes.append((round(float(np.median(nb) - l4[i]), 1), round(float(c), 2)))
holes.sort(reverse=True)

json.dump(dict(track=dict(file=str(SRC), title="Bansuri sample E bass (raga Bhairav alap)", author="Prithoo",
                          source="https://commons.wikimedia.org/wiki/File:Bansuri_sample_E_bass.ogg",
                          licence="public domain", sa="E4"),
               clock=CLOCK, segments=[dict(reel=[0, SPLICE0[1]], shift=S1), dict(reel=[SPLICE0[0], SPLICE[1]], shift=round(S1B, 3)),
                                      dict(reel=[SPLICE[0], END], shift=S2, track=[round(SPLICE[0] - S2, 2),
                                                                                    round(END - S2, 2)])],
               splice=[SPLICE0, SPLICE, SPLICE4, SPLICE2, SPLICE5], seg6=dict(shift=round(S6M, 3), track_from=0.0), seg7=dict(shift=round(S7M, 3), track_from=21.5), seg4=dict(shift=round(S4M, 3), track_from=70.5), seg5=dict(shift=round(S5M, 3), track=[64.8, 70.5]), seg2b=dict(shift=round(S2B, 3), skip_track=list(SKIP4)), seg3=dict(shift=round(S3M, 3), track_from=89.35), bridges=blog, leveler=dict(target_db=round(float(target), 1), amount=0.6, max_db=6,
                                                          smooth_s=1.2),
               contour=CONTOUR, v8=V8INFO, ref_correction_db=round(REF_CORR, 3), p3_in=round(P3_IN, 3), loudness=dict(integrated_lufs=Iall, true_peak_dbfs=tp, ref_0db_section_lufs=-21.0),
               worst_dip_1s=worst, worst_holes_025s=holes[:6], dip_table=dips),
          open(D / (A.out + ".json"), "w"), indent=1)
print("I", Iall, "TP", tp, "worst 1 s dip", worst, "worst 0.25 s holes", holes[:6])
for d in dips:
    print(d["sec"], d["rms_db"], d["median10_db"], d["dip_db"], d["contour_db"])
