# QA: out/s5-v1.mp4 (hook + S2 + S3/S4 v2 + S5), 2026-10-29

Independent QA per `.claude/skills/reel-qa`. Scope: the S3/S4 v2 fixes from `qa-s4-v1.md`, the S4 to S5 join at 46.00
and all of S5 (46.00 to 59.62). The hook and S2 passed before and were not reviewed again. The S5 audio is approved
(`media/voice/s5/NOTES.md`), so only its sync to the picture is judged here. Every frame from 1101 to 1787 was extracted
(scratchpad `qas5/f/`, x0000 = f1101). Frame diffs, region shift search, mouth strips at 2x and 3x, and phone-band
(300 Hz to 8 kHz) 50 ms envelopes all come from the muxed MP4.

## 1. Verdict: FAIL

**1 critical, 4 major, 7 minor.** No MISMATCH. One break (critical #1, a render bug). Every fix from qa-s4-v1 that was
taken has landed. In S5 the one camera holds: the room does not drift across any of the four cuts. Both lip flaps work.
The false scare still does not fully land, for two reasons. The door never moves: the handle clicks over a still handle
and the creak plays over a door that is already open. And Beta never reacts: the same flat face from the footsteps to
"Haan, Mummy".

## 2. Issues

| # | Timecode | Severity | Category | What is wrong | Exact fix |
|---|---|---|---|---|---|
| 1 | 58.82 to 59.62 (f1765 to 1788, the last 0.8 s) | **critical** | broken frame (render bug) | When the switch goes off, black blotches land on Beta: his four fingers on the phone go nearly black, and a dark smudge covers his right eye and cheek. Cause: in `render_s5.py` the `N5a_off` mask (`warm > 25 & L > 45 & 1500 < y < 1800`) catches his warm skin as well as the strip of light under the door, then darkens it. Frames: `qas5/switch.png` (f1764 left, f1768 right), diff map `qas5/dm_1766.png`. | Limit the mask to the strip's own box: under the door only (x about 500 to 1000 in N5a drawing px, y in a thin band at the door's foot), plus the warm wedge on the floor if there is one. Or take the strip-off plate from a hand-painted N5a with no strip. Check the diff map: only the floor under the door may change. |
| 2 | 49.95 and 50.30 (handle clicks) | **major** | SFX on picture | The handle's two clicks play over a still N5b. The handle never turns down (`qas5/door.png`, panel 1). SCENES says "the door handle turns down, slowly", and the camera push even frames the handle. The sound has a visible cause that does not move. | Make a local edit of N5b with the handle down, handle region only, registered. Swap to it on the first click (49.95), or use two states: half down on click 1, full down on click 2. This swaps a whole drawn pose, so it is not a part warp. |
| 3 | 50.50 (f1515, the creak, 0.85 s) | **major** | motion / SFX on picture | The door pops from shut (N5b) to open a hand's width (N5c) on one frame. The dream's creak, the callback this scene exists for, then plays over a door that is already open and still. Diff map `qas5/dm_1515.png`: the gap appears whole in one frame. | Over the creak (50.50 to 51.35), open the gap gradually: reveal N5c's gap and its warm spill through a mask that widens from the hinge side, eased. Or use 3 or 4 in-between drawings of the door leaf (on twos). The light spilling across the room should grow with the gap and not jump. |
| 4 | 52.167 (f1565, N5c to N5d) | **major** | continuity / one camera | When the shape becomes Mummy, the door leaf jumps. Its edge moves about 55 px to the right (the gap widens) and the top of the leaf changes angle, all on one frame, with no motion. The room itself holds within 1 px (desk and floor shift search 0 to 1 px), so the camera is fine, but the door pops. Frames: `qas5/door.png` panels 3 and 4. | Either redraw N5d's door leaf to N5c's angle (a door-only composite of N5c's leaf over N5d, aligned to the hinge, with Mummy's hand moved onto its edge), or let the door ease open those few cm over 6 to 8 frames as she leans in (her hand on the edge sells it). |
| 5 | 46.00 to 56.07 | **major** | acting / story (the false scare) | Beta has one expression from the first step to the end of Mummy's line: flat, eyes on the phone (`qas5/betas.png`). He never hears the steps, never lowers the phone (SCENES: "He lowers the phone"), never looks at the door. In N5e his "breath out" is the same half-lidded face. So the tension belongs only to the camera, and there is no fear for the relief to release. For a viewer, "it is only Mummy" lands as a non-event rather than a laugh of relief. | Two swaps on the N5a and N5b plates, whole-pose drawings registered to the same camera: (a) on the 3rd step, when the feet break the strip, his eyes go to the door, phone half lowered; (b) on the creak, he is frozen, phone light on a scared face. For N5e, a drawing of a caught or relieved face (eyes up toward the door, brows released) on his breath out, then the "Haan, Mummy" flap on it. |
| 6 | 52.17 to 56.07 | minor | lip flap readability / framing | Mummy's flap is correct and clean (states 0 to 2, closed in the pause at f1634 to 1643, opens within 2 to 3 frames of each word; strip `qas5/mu_strip.png`). But her face is only about 70 px wide in a 1080 frame, so the mouth is about 15 px. On a phone the flap is barely visible. The push only goes 1.14 to 1.16. | Push N5d to about 1.30 to 1.35 on the door over her line (she stays well under half the frame). Or cut in once to a closer framing of the same drawing on "Kal Diwali hai". |
| 7 | 47.97 (f1440) | minor | motion | The feet arrive in the strip fully formed on one frame and then freeze. SCENES says "a shadow moves into it and stops". | Slide the two foot shadows in from one side over about 8 frames, timed to the 3rd and 4th steps, then hold. |
| 8 | 46.00 to 49.91 | minor | everything moves | About 3.9 s on N5a/N5b with only a 1.00 to 1.02 drift. The steps carry it, and the feet appear at 47.97, but the picture is near still. Fix #5(a) would cure this. | Covered by #5 (his eyes and phone move), or start the slow push at 47.97 rather than 49.91. |
| 9 | 58.23 / 58.37 | minor | sync | The cut to the shut door (f1747, 58.23) comes 0.14 s before the door's thud (58.35 to 58.45). We see the door shut before we hear it shut, and we never see it close. | Move CLOSE_CUT onto the thud frame (58.35), or better, show the gap closing over 4 to 6 frames ending on the thud. |
| 10 | 56.07 to 58.23 | minor | light continuity | In N5e the door is open behind the camera, and N5c/N5d show a warm wedge of corridor light reaching across the floor toward the bed. N5e has Beta in phone-blue only. | Add a faint warm rim or spill on his far shoulder and pillow edge (low, graded), or accept. |
| 11 | 47.97, 50.50, 52.17 | minor | one camera / redraw | At each cut his hand and fingers are slightly redrawn (finger outlines change; beta-region diff 8 to 15 against about 3.3 for grain). This is visible only frame to frame at 2x (`qas5/betas.png`). | When the door composites are redone, paste N5a's Beta (his whole figure, masked) onto N5b, N5c and N5d so he stays pixel-identical except where #5 swaps him. |
| 12 | carried | minor | qa-s4-v1 #5, #11 | S3 is still one drawing (a 1.5 px sway was added). The jhalar still barely reads. | As before, or accept. |

Not issues (so they are not "fixed"):
- Mummy's scale against the door. Her head top sits about 30% down the door leaf and the handle is at her waist or
  chest. That makes her about 1.45 to 1.5 m, standing a step behind the door plane. It is plausible for her, not
  childlike.
- The room brightening at the creak (50.50): with the gap open, the warm spill on the wall and floor is logical. Keep it,
  but grow it with the gap (#3).
- The near-silence hold 51.45 to 52.25 (phone band -52 to -54): designed, and the bed is there (silencedetect clean).

## 3. qa-s4-v1 fixes

| qa-s4-v1 # | Fix | Landed? |
|---|---|---|
| 1 wick inaudible | onset on the flame frame, +8 dB, crickets ducked | Yes. Phone band: crickets ducked to -37 to -39 before it, wick -32 at 41.65 to 41.70, with the first flame frame f1251 (41.70). About +6 dB over the bed |
| 2 phone lit too short, buzz inaudible | lit 1.8 s, 3 pulses | Yes. Screen lit f1128 to 1182 (37.60 to 39.40). Pulses at about 37.5, 38.25, 39.15 at -31 to -32 against -35 to -40 between them. Just audible; OK |
| 3 flame floating, C2 ghost | clean layer on C1's wick | Yes. The base sits on the wick tip, no rim or wick ghost, glow kept (`qas5/flame.png`) |
| 4 C3 too short, bag not legible | bag shot 0.6 s, 1.0 s dissolve, C3 1.5 s | Yes. Bag 42.90 to 43.50, dissolve to 44.50, C3 to 46.00 with a gentle push. The empty dust now reads |
| 5 S3 static | | Partly (1.5 px sway only), #12 |
| 6, 7, 8 leak, cracker, dog | +4, +6, +8 dB | Taken per mix_s34v2; not re-measured stem by stem |
| 9 flame pops full size | grows over 6 frames | Yes, f1251 to 1257, eased |
| 10, 11, 12, 13 | | Not done, accepted or carried as minors |

## 4. Say-see (S5)

| Time | Words / event | On screen | Verdict |
|---|---|---|---|
| 46.00 | the flat at night, fan | N5a: door shut, warm strip, Beta lit blue | MATCH |
| 46.25 | far cracker | N5a | MATCH (off screen) |
| 46.53, 47.26 | steps 1, 2 | N5a, strip clean | MATCH (still far) |
| 47.97, 48.71 | steps 3, 4 | N5b: two foot shadows break the strip | MATCH (feet pop in, #7) |
| 49.95, 50.30 | handle clicks | N5b, handle still | the handle does not move (#2) |
| 50.50 to 51.35 | the dream's creak | N5c, gap already open | the door does not move (#3) |
| 51.35 to 52.25 | hold | N5c, dark shape in the gap, hand on the edge | MATCH (good) |
| 52.27 to 53.60 | MUMMY "Phone rakho, so jao." | N5d from 52.167, flap opens f1571 | MATCH |
| 53.95 to 55.00 | "Kal Diwali hai." | N5d, flap, closed in the pause | MATCH (small, #6) |
| 56.10 to 56.65 | BETA breath out | N5e from 56.067, mouth closed | MATCH (no relief in the face, #5) |
| 57.03 to 58.02 | "Haan, Mummy." | N5e flap f1712 to 1740, true closed after | MATCH |
| 58.37 | door shut | N5a shut since 58.23 | 0.14 s EARLY picture (#9) |
| 58.82 | corridor switch off | strip goes dark on f1765 to 1766 | MATCH on time, but the plate is broken (#1) |

## 5. SFX (S5)

| Cue | Time (phone band peak) | Visual event | Offset |
|---|---|---|---|
| steps 1 to 4 | 46.50, 47.25, 47.95, 48.65 (-33, -29, -26, -22) | feet in the strip from 47.97 | step 3 on its frame |
| handle x2 | 49.95, 50.30 (-29, -22) | none (#2) | n/a |
| creak | 50.50 to 51.40 (-22) | gap open on 50.50, no motion (#3) | onset on the cut |
| door shut | 58.35 to 58.45 (-29) | cut to shut door 58.23 | picture -0.14 s |
| switch | 58.80 (-26) | strip off 58.82 | +0.02 s |

## 6. Join S4 to S5 (46.00)

C3 (cold blue dust, phone band about -42) cuts hard to N5a (dark room, the fan at about -58). There is one 50 ms window
at -71 on the cut. That is the 2-frame cut in the S5 mix, not a dropout, and it reads as a hard cut into night quiet.
The picture changes from the village's semi-real look to the anime room with no strip and no pop (f1379/1380 diff 42,
a clean cut). Both shots are blue and cold, so the colour carries across. It feels like the same reel: her empty place,
then his night. OK.

## 7. Scripted results

- ffprobe: 1080x1920, 30 fps, H.264, AAC 48 kHz stereo, 59.62 s, 1788 frames.
- blackdetect: none. freezedetect (n 0.003, d 1.5): none.
- flicker_scan: 0 flash frames. dropout_scan: 10 suspects (f108 to 111, 150 to 153, 298 to 299), all in the passed
  hook, the same as before.
- check_framing.py: ok. Note: render_s5's N5d camera goes to 1.16, above the gate's 1.1, so the gate does not see this
  render's camera. If the 1.1 cap is a hard rule, #6's push needs his sign-off.
- ebur128: whole render -14.5 LUFS integrated, true peak -1.5 dBTP, LRA 17.3. S5 alone -14.0 LUFS. Acceptable for a
  partial.
- silencedetect (-45 dB, 1 s): none.
- Per-frame cuts in S5: f1380 (join), 1440 (N5b, door region and feet only; Beta's outline changes slightly, #11),
  1515 (N5c), 1565 (N5d), 1682 (N5e), 1747 (N5a), 1765 to 1766 (switch). Nothing else jumps. The region shift search
  across each N5 cut: desk and floor 0 to 2 px, so the one camera holds.
- Not done: playing it in QuickTime end to end, or listening on a phone (this agent cannot).

## 8. What is good (keep)

- The one-camera staging: the door is the subject, he is in the foreground lit by his phone, and the room never drifts
  across the four door states.
- The N5c silhouette, a dark head and one hand on the door edge, held 0.9 s in silence before the reveal. This is the
  best frame of the scene. Keep the silence.
- Mummy herself: sleepy, dupatta, the corridor light on her face, ordinary. The reveal reads as "just Mummy" at once.
  Her flap is clean, with a true closed state in the pause.
- Beta's N5e flap: 4 clean shapes, closed during the breath, opening on "Haan".
- The strip under the door as the clock of the scene: lit, broken by feet, lit again after the door shuts, then off
  on the switch. Once #1 is fixed, that last beat is a quiet, good ending.
- The S4 v2 fixes: the flame growing on the wick, the bag dissolving to empty dust, the 1.8 s lit phone.
