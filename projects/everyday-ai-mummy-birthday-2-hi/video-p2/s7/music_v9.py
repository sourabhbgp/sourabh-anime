# S7 v9 music = music_v8.py with the piano back from section 12.30 (FINAL PLAN).
# S7 v8 music (card section rebuild) = music_v7.py's design up to the talk's end, then the section's own tail (below).
# S7 v7 music: v6's design (silent opening, the piano back very low at 2.90 under her POV of the full plate, then v5's
# curves) with every v5 point mapped through make_s7v7.py's time map (Ms: the inserted holds), ending on the palm at
# v5 48.65 (PALM levels, S8 continues). Positions from s6s8/bed.py (S8 and S9 continue sample-exact).
#   python music_v7.py <dur>   (JOIN=1: music-join-v7.wav with 5 ms pre-roll)
import os, sys
sys.path.insert(0, "video-p2/s6s8"); sys.path.insert(0, "video-p2/s7")
import bed
from contextlib import redirect_stdout; import io
with redirect_stdout(io.StringIO()): import make_s7v9 as S
DUR = float(sys.argv[1]) if len(sys.argv) > 1 else S.DUR
OFF = bed.OFF
TALK_P, TALK_S = float(os.environ.get("TALK_P", "-11.0")), float(os.environ.get("TALK_S", "-13.0"))
IN_P, READ_P, PALM_P, PALM_S = (float(os.environ.get(k, v)) for k, v in (("IN_P", "-5.0"), ("READ_P", "3.0"), ("PALM_P", "7.0"), ("PALM_S", "1.0")))
HOLD_S = float(os.environ.get("HOLD_S", "-17.0")); LOW_P = float(os.environ.get("LOW_P", "-17.0"))
V5 = {"sad-trio.mp3":   [(9.30, OFF), (11.80, TALK_P), (24.54, TALK_P), (25.04, TALK_P + 1.5), (25.64, TALK_P + 1.5), (26.14, TALK_P),
                         (30.60, TALK_P), (31.60, OFF), (41.55, OFF), (43.05, IN_P), (44.95, READ_P), (46.95, PALM_P)],   # review v3: return over 1.5 s (was 0.6)
      "unraveling.mp3": [(9.30, OFF), (11.80, TALK_S), (30.60, TALK_S), (31.60, OFF), (44.95, OFF), (46.95, PALM_S)]}
# review v3 (a): v5's "held note" (strings at HOLD_S under the card front, cut dead on the recognition cut) read as a 1.1 s
# fragment cutting in and out of the recognition silence: removed; true silence until the piano's soft return
mp = lambda pts: [(S.Ms(t), d) for t, d in pts]
# v8 (card section): v5's curves up to the talk's end (v5 31.60, OFF) mapped through make_s7v8's Ms; silent under the give,
# the take, the thanks and her POV of the card; the piano returns over 1.5 s on the hug (section 12.50 = S.T(12.50)) and
# the strings join it; S8 v2 carries both up to the warm level.
cut = lambda pts: [p for p in pts if p[0] <= 31.60]
import numpy as _np
def arise(t0, t1, lev, n=12):   # an AMPLITUDE sine rise from silence (a dB ramp jumps in at the bottom)
    return [(t0 + (t1 - t0) * k / n, max(OFF, lev + 20 * _np.log10(max(_np.sin(_np.pi / 2 * k / n), 1e-6)))) for k in range(n + 1)]
# (creator, 2026-10-08: no music entry or exit under 1.5 s): the piano's re-entry 2.90 -> 4.40 (was 0.6 s); the talk's end
# out over 1.75 s, equal-power, ending where v5's did (v7 28.65); the hug strings rise over 1.80 s in amplitude
sys.path.insert(0, "video-p2/s6s8"); import bed as _bed
OUT_END = S.Ms(31.60)
_tp = lambda pts: [p for p in mp(cut(pts)) if p[0] < OUT_END - 1.75 - 1e-6]
RE = round(2.90 - S.TRIM - S.EXTRA, 2)
if S.V3: RE = max(RE, 0.0)   # V3: the opening is 1.50 shorter; the piano still rises from silence over 1.50 s, from 0.00   # trim (2026-10-08): the piano re-entry moves with every later time (v9 2.90 -> 1.20, under her worry face)
EASE = {"sad-trio.mp3":   [(0.0, OFF)] + _bed.eqp(RE, 1.50, LOW_P, RE, RE + 1.50, out=False) + [(S.Ms(9.30), LOW_P)] + _tp(V5["sad-trio.mp3"])[1:]
                          + _bed.eqp(OUT_END - 1.75, 1.75, TALK_P, OUT_END - 1.75, OUT_END) + [(OUT_END + 0.01, OFF)]
                          + arise(S.T(S.HG0 + 0.20), S.T(S.HG0 + 1.70), IN_P) + [(S.T(S.SEND), READ_P)],   # (v9: 12.30, 13.80, 15.60)
        "unraveling.mp3": [(0.0, OFF)] + _tp(V5["unraveling.mp3"])
                          + _bed.eqp(OUT_END - 1.75, 1.75, TALK_S, OUT_END - 1.75, OUT_END) + [(OUT_END + 0.01, OFF)]
                          + [(S.T(S.SEND - 1.80), OFF)] + _bed.eqp(S.T(S.SEND - 1.80), 1.80, -4.0, S.T(S.SEND - 1.80), S.T(S.SEND), out=False)}   # the strings' 1.80 s rise ends with S7 (v9: 13.80 to 15.60)
EASE = {k: v + [(DUR, v[-1][1])] for k, v in EASE.items()}
J = os.environ.get("JOIN") == "1"
bed.render("s7v6", DUR, EASE, "video-p2/s7/music-join-v9.wav" if J else "video-p2/s7/music-v9.wav", join=J)
