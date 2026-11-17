# Scene 2 trim proposal (worker "trim2", 2026-11-17): from v11 to v12

Sourabh's note, watching the S1-S4 join at about 0:55 (Scene 2 at about 18.5 s): after Mom sits beside him and puts
her hand on his shoulder, the pause before he puts his head on her shoulder is too long. "Can we reduce a few
seconds here?"

## 1. Diagnosis: v11 from her sitting down to his head on her shoulder (Scene 2 clock)

| Time | Picture | Heard |
|---|---|---|
| 16.70 to 16.87 | Soft cut to the front two-shot S2-14a. His eyes are shut through the dissolve and open at 16.92 | Bed creak 16.71 and her sari settling 16.86, tail gone by 17.6 |
| **16.92 to 19.25 (2.33 s)** | **S2-14a held. Nothing moves except a slow push (1.9% a second)** | **Room tone only (about -66 dB in the stem, nothing else)** |
| 19.25 to 19.38 | Her hand rises: r40, then 14b | One bangle 19.26 |
| 19.38 to 20.17 | 14b held, her hand up | Room |
| 20.00 to 20.34 | Soft cut to the closer camera S2-16a. Her hand lands on his shoulder across the cut (20.26). Both pairs of eyes are shut under the dissolve and open at 20.42 and 20.46 | Silent on purpose |
| **20.46 to 24.46 (4.0 s)** | **S2-16a held. Nothing moves except a very slow push (0.9% a second)** | His small held breath **21.61** (quiet, about 12 dB under the swallow), his swallow **22.71**, room |
| 24.46 | The lean: a clean cut to 16b, then l50, l85, 16c, the crying shoulders (from 24.75) | Cloth 24.31, catches 25.11 and 25.91 |

From her sitting down (16.87) to his head on her shoulder (24.46) is **7.6 s**. In that time there is one 2.3 s still,
then one 4.0 s still. Sourabh felt "5 to 7 s"; it is more.

**The dead time** is in two places:
- **A:** 1.0 s of the 2.3 s silent hold on 14a. The bed creak has died and her hand has not started yet. 1.2 s is
  enough for her sitting to land.
- **B:** 4.0 s on one still drawing with only three small sounds in it. The gaps between those sounds are what read as
  waiting: 1.35 s from her hand landing to his breath, 1.1 s from the breath to the swallow, 1.75 s from the swallow to
  the lean.

## 2. Proposal: cut 2.67 s in four room-tone-only cuts, every sound kept

| Cut | Source span removed | Length | What is in it | Why it is safe |
|---|---|---|---|---|
| C1 | 17.833 to 19.000 | 7/6 s (1.167) | 14a still, room tone | Her sitting still lands: the creak, the settle, then 1.2 s of silence before her hand lifts (was 2.4 s) |
| C2 | 20.833 to 21.333 | 3/6 s (0.500) | 16a still, room tone, after both pairs of eyes are open | The hand landing still has 0.85 s to itself before his breath |
| C3 | 22.300 to 22.633 | 2/6 s (0.333) | 16a still, room tone between his breath tail and the swallow | Breath, then the swallow 0.77 s later: one building, held-in feeling |
| C4 | 23.400 to 24.067 | 4/6 s (0.667) | 16a still, room tone after the swallow | The swallow is his decision: 1.08 s later he gives way and leans |

The result is v12, 28.096 s long (was 30.763). In output time: she sits 16.87, her hand lifts 18.10 (+1.23 s), her
hand lands 19.10, his breath 19.95 (+0.85), his swallow 20.71 (+0.77), his lean 21.79 (+1.08). **From sitting down to
the lean is 4.9 s (was 7.6 s).** The beats are the same and in the same order; the waiting between them is shorter.

**What is untouched:** every drawing, swap, blink, sound and line. The lip flap, the door, the hand rise in-betweens,
the lean frames, the sobs shoulders (from 24.75 source, after all cuts), the window layer and the catches all keep
their positions relative to what you see. All four cuts sit on held, still drawings and
on room tone only: no voice, sob or foley is cut into. The two blinks at the 16.70 and 20.17 joins are before the cuts.

**Keeping the approved feel:**
- **Picture:** v12 renders v11's own frames at the remapped time. Every cut length is a multiple of 1/6 s, so every
  swap stays on a whole frame at both 24 and 30 fps.
- **Camera:** the push keeps its approved speed through each cut (shots 6 and 7 are evaluated at their v11 rate on the
  new clock), with no jump and no speed change. The cost: shot 6 ends a little wider (zoom about 1.115 instead of
  1.14, so the cut to 16a is about 1.37 times closer, was 1.34), and the last shot ends at about 1.285 instead of 1.30.
- **Sound:** the same stems (voice stems-A, room stems-norain, fx stems-v10, the ring-out) are cut at the same four
  points, with 60 ms equal-power crossfades inside the room bed (it is steady there, -65 to -68 dB in the stem). Then
  the same master chain is applied, giving S2-FINAL-v12.wav and stems-v12/.
- **Joins:** the S1 > S2 join is unchanged (the cuts are after 17 s). For the S2 > S3 dissolve, `join_s1_s4.py` moves
  to v12 (S2_END 28.096, its live S2 frames from the v12 builder, the S2 stems from stems-v12), so Scene 3 starts
  2.667 s earlier in the reel. The reel goes from 2:00.29 to about 1:57.6.

**If he wants it tighter:** C1 can grow to 8/6 s (her hand then lifts 1.06 s after she sits), and C4 to 5/6 s (the lean
comes 0.9 s after the swallow). That cuts 3.0 s in total; I would not go further. Dropping the small breath at 21.61
would also save about 0.8 s, but it is his only reaction to her touch before the swallow, so I would keep it.
