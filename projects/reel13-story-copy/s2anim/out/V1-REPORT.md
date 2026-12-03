# Scene 2 step 2, v1: lead builder's phase-2 report (2026-12-02)

## Renders
- `s2anim/out/s2-step2-v1.mp4`: Scene 2, 26.5 s, 795 frames, 1080x1920, 30 fps, S2-mix.wav. All six shots drawn
  (01, 03, 05, 06 by Agent A; 02, 04 by Agent B).
- `s2anim/out/s1s2-v1.mp4`: Scene 1 v4 (28.0 s) + day-two transition (1.0 s) + Scene 2 v1 (26.5 s) = 55.5 s,
  1665 frames, audio `media/preview/S1S2-join.wav` (sample-exact joined mix). Built by `s2anim/join.py s2-step2-v1
  s1s2-v1`; the transition is re-rendered into `s2anim/out/transition-s2-step2-v1.mp4` so it dissolves into v1's
  real first frame (the approved `s1anim/out/day2-transition.mp4` is untouched).

## How I checked
Every frame dumped; per-frame sheets per shot on the moving region (bully face 02, KID2 03, class 04, boy and tin
05, eye 06, joins 27.6 to 29.4 of the joined video); key drawings at full size (bully mouth set at 2x and at phone
size, the boy's torn piece 02, roar drawings 04, every body drawing 05, hands 01 and 03); a change map between
consecutive 04 drawings. Audio: joined 0 to 28 s matches Scene 1 v4 (correlation 1.0), 29.0 to 55.5 s matches Scene 2
v1 (0.999); durations exact.

## Fixed in the build
Nothing. No fault found is fixable by timing, mattes or holds without making it worse (details per item below).
`build.py` is unchanged from phase 1; `join.py` is new.

## Needs a redraw

| # | Shot | Time | Issue | Who | Fix |
|---|---|---|---|---|---|
| 1 | 05 | 18.067-19.53 | **The closed tin jumps.** `05-press.png` (18.20 on, and `05-e1`, `05-e2`, `05-ec` built on it) has Codex's closed tin about 35 px left (about 70 px at 1080) and a little larger than the plate tin the shot held until 18.067; its front differs too. Lands on the press sound, but reads as the box sliding. | Agent A | Redraw seat and press with the closed tin registered to S2-05a's tin position and size (same front, same rim); rebuild e1, e2, ec on the new press. |
| 2 | 05 | 17.867-18.20 | **Torso size pops.** over (17.867) broad, seat (18.067) narrower shoulders and a different shirt, press (18.20) broad again. Breaks "constant body size". | Agent A | Lock the torso and shirt to one body drawing (S2-05a's or press's) for seat and press; only arms and hands change. Do together with item 1. |

## Open, minor (my call: keep for v1, fix only if Sourabh or a reviewer flags it)

| # | Shot | Time | Issue | Who if fixed | Note |
|---|---|---|---|---|---|
| 3 | 04 | 9.0-11.5 | **Roar boil.** Each laughing kid (K1, K2, K6, K9, K10, the bully) alternates two Codex drawings every 4 or 5 frames; hair strands and shirt folds redraw each time, and with the kids on separate phases something in the class changes every 2 frames. At full size it reads as laughing; no box edges, the room stays still. | Agent B | If flagged: slow the alternation to every 6 to 8 frames and pair kids on shared phases (fewer change frames). A build thinning would change several kids at once; I left the agent's timing. |
| 4 | 04 | 12.0-13.83 | The settle drawings change each kid's face a little more than the mouth (one change per kid, not a flicker). | Agent B | Agent's own note; acceptable at phone size. |
| 5 | 02 | 3.233-3.433 | The torn piece steps about 10 px down-right on `tear1` (d07, d08), then changes shape on `tear2` (d09). Reads as a tug at phone size. | Agent B | If flagged: redraw tear1 with the piece at the plate's place. Dropping tear1 makes a bigger shape pop. |
| 6 | 02 | 4.0-4.3 | The planned lean on "koyla" is dropped (ten Codex tries moved the head about 75 px and resized the forearms). Head locked; the camera push carries it. | none | Correct per the "drop hard moves" rule. |
| 7 | 03 | 5.03-5.47 | KID2's rise and point are fast: 03a, then rise (5.167), arm A (5.267), arm B (5.367), point (5.467); the head moves about 40 px across 3 drawings. One direction (up and left), no back-step; like the reference's quick stand. | Agent A | If flagged: one more in-between between 03a and rise. |
| 8 | 03 | 6.10-6.30 | KID2's "o" on "kho" is small. | Agent A | Readable at phone size; optional. |
| 9 | 06 | 21.767-22.133 | The half-blink frames reuse the eyes-down-half drawing (pupil a little low for 3 frames). | Agent A | Optional: a half-lid drawing with the pupil at the rain line. |
| 10 | 06 | 23.3-26.2 | No inner-brow lift (brow kept the plate's to keep the head locked); the welling is subtle at phone size. Memory rule "heartbreak faces must read" wants brows up and visibly glistening eyes. | Agent A | Worth a reviewer's eye: an eye-zone-only brow lift in two stages. |
| 11 | 01 | 0.20-0.60 | The thumbs do not visibly flick the clips; the clips flip under the clicks (as in Scene 1 v4). The half-open clip drawing is a little odd for 2 frames. | Agent A | Same as the approved Scene 1; optional. |
| 12 | 05 | 17.45-17.867 | Tiny grey specks at the tin's right rim in reach, carry and over (agent's note; sub-pixel at phone size). Shirt folds change a little under the moving arms 16.9 to 17.867. | Agent A | Clean with item 1 and 2. |

## Passed
- Cuts and dissolves: 01 to 02 dissolve at 2.20, hard cut 02 to 03 at 4.93, dissolves at 7.20, 15.27, 19.53; white
  bloom 25.95 to 26.2 and white held to 26.5.
- Join: Scene 1's fade to black, the empty classroom rising, the dissolve into the lid at 28.87 to 29.0 with no step;
  Scene 2 starts on its own frame 0.
- Mouths: bully 2.20 to 4.93 on his words, closed in the 2.63 to 3.0 gap with the blink inside it, one mouth line in
  every shape, no ghost; "slight" is a thin open strip that reads at phone size next to "aa" and "ee". KID2 03 on
  "Oye / sab dekho / Iska kha-", closed grin in both gaps, blink 6.43 to 6.67. KID2 small in 04 on "khaana phir jal
  gaya" and the laugh.
- Head locked on every talking shot; the boy's face in 02 and 04 is the plate; his eyes down in the wides.
- Hands: 01 bare child forearms, five fingers; KID2's point and the boy's hand in 03; 05 hands at full size.
- The boy's RIGHT eye gold on the picture left (05) and the visible gold right eye in 06's profile.
- Continuity: day-two food black; lid out top-left in 01, flat left of the tin in 02, 03, 05 (lifted from there in
  05); 04's round dish fixed to his rectangular dabba with the lid to its left.
- No paste box, no room shimmer outside the moving regions; rain only on glass (02, 03, 04, 05, 06).

## Next
Agent A: items 1 and 2 (05 seat and press), then render v2 (`.venv-parler/bin/python
projects/reel13-story-copy/s2anim/build.py s2-step2-v2`, then `join.py s2-step2-v2 s1s2-v2`). Show Sourabh v1 now
(he wants every version) and run the two fresh reviewers (technical `reel-qa`, visual) in parallel.
