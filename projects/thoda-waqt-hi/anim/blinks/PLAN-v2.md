# Blinks plan v2 (Thoda Waqt Scene 2, v11), 2026-11-17

Sourabh on v10: "Too many eye blinks. Blink when a change of frame needs it." 10 blinks become 3 places.
Rule: a blink only where the lids can hide a same-face picture change (close on the old picture, change while shut,
open on the new one), plus at most one expressive slow blink. No idle blinks; stillness is fine in grief.

## Every same-face picture change in the v10 cut

| Time | Change | Eyes on screen? | Blink? |
|---|---|---|---|
| 5.00 | 11a > 11b door half-open | he is seen from behind; Mom tiny in the gap | no: no face changes |
| 7.79 | 11b > 11c head lift | back of his head | no: no eyes to close |
| 14.125 to 14.333 | 13a > a1 > a2 > 13b door full-open | Mom, but ONE face (13b's) on all four | no: the face does not change |
| **16.70** | **12b (his big face) > 14a two-shot, 8-frame soft cut** | his eyes on both sides | **YES: his eyes shut through the dissolve** |
| 19.25, 19.375 | 14a > r40 > 14b hand rise | both, same faces (eyes 0 px apart) | no: only the hand changes |
| **20.17** | **14b > 16a, the same two faces 1.34x closer, 8-frame soft cut** | both | **YES: both shut through the dissolve** |
| 24.46 to 24.96 | 16a > 16b > l50 > l85 > 16c lean | Mom's head tilts with his lean; his face goes | no: her face moves WITH the action (in-betweens on twos); a blink would need 3 new lid sets and 0.5 s shut |

## The new set (`blinks/S2/s2_blinks.py` EVENTS)

| Time | Who | What | Why |
|---|---|---|---|
| 11.25 (f270 to 277) | him | the ONE slow blink, kept | his eyes filling at full screen, 0.9 s after the held breath: he takes her in. It is the only blink that carries a feeling |
| 16.50 to 16.92 (f396 to 405) | him | closes on 12b, shut under the whole dissolve, opens on 14a | v10's dissolve showed his big eyes over the two-shot. Now his eyes close on her last step and open on her sitting beside him (bed creak 16.87): the time jump happens while they are shut |
| 20.00 to 20.46 (f479 to 490) | Mom and him | both shut under the dissolve; she opens first, he 1 frame later | v10 showed two Moms and two of him for 4 frames (doubled eyes). Her hand lands on his shoulder while their eyes are shut. 14b uses 14a's lids (same eyes, 0 px shift): nothing new drawn |

## Removed (from PLAN.md's 10), one line each

- 13.54 Mom at the door: idle; her face is held still as she meets his eyes, stronger without it.
- 15.83 him on her step: idle; his face holds and the 16.70 eye-close now does "he hears her coming".
- 17.50 Mom in the silence: idle; the silence is meant to be still.
- 18.42 him SLOW: a second expressive blink; only one is allowed.
- 21.00 Mom, hand on his shoulder: idle; she has just opened her eyes at 20.42.
- 22.92 him SLOW after the swallow: a second expressive blink; the swallow and the lean carry "he gives way".
- 24.00 Mom before the lean: idle.
- 26.92 Mom SLOW after her breath: a third expressive blink; she holds him, still.
- 30.00 Mom near the end: idle.
