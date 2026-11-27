# Step 2 brief: drawn motion for ep 01 (2026-11-27)

Do not call the advisor. Step 1 v4 (`step1/out/step1-v4.mp4`, 45.95 s) is approved by Sourabh: its cuts, timing and
camera stay exactly as they are (`step1/build.py`, `audio/timing-A3.json`). Step 2 adds the drawn motion INSIDE each
shot: lip sync, blinks, and small in-between drawings. You draw; the orchestrator assembles.

## Read first
`MOTION-PLAN.html` (what moves per shot), `reviews/qa-tech-step1-v2.md` section 7 and `reviews/qa-visual-step1-v2.md`
(step-2 notes per shot), `audio/timing-A3.json` (beats with measured word times, SFX times: the motion lands on them),
`board/frames/` (the approved plates), `board/plates/S1-09-plate.png`. Skills (load): `hand-action` (09, 19),
`reel-expression`, `continuity-check`, `reel-art`. Memory rules that bind: head locked, change only eyes/brows/mouth for
face states; one mouth style per shot from one mouth set; change a face inside a blink; no part warps (never rotate or
skew part of a still); no cloth or hair flutter (no wind indoors); no video models on faces; body actions with weight
or contact (the slide off the chair, the foot step, the hand grip) by the GIF method (a 4x4 guide sheet, then in-place
edits of our sharp plate per drawing); hands checked at full size (five fingers, thumb side).

## Method per drawing
Every drawing is the approved board plate (941x1672) edited IN PLACE: only the moving region changes; outside it the
picture stays pixel-identical (feathered paste), so the room never shimmers. Use `scripts/codex_image.py` (no board
flag, outputs into the shot folder).

## Lip sync
Per talking shot: one mouth set drawn on that shot's plate (closed, slight open, wide "aa", round "o", and "ee" if the
line needs it), same face otherwise. Then a timeline: each word's mouth shapes from `timing-A3.json` word times (use
`scripts/lipflap.py` / the voice stem `audio/stems/A/voice.wav` shifted to the A3 timeline for open/closed by
loudness). The mouth is closed in every silence; it never moves on someone else's line.

## Output contract (exactly this, the build reads it)
`step2/shots/<shot id>/`: the PNGs, plus `seq.json`: `[{"img": "name.png", "from": 12.34}, ...]` sorted by time; at
time t the build shows the last entry with `from <= t` (a hard swap, played on twos is fine: hold each drawing at least
2 frames). Times are on the A3 timeline (the shot's own start/end from `timing-A3.json`). The first entry starts at the
shot's start. Add `NOTES.md` per shot: what moves, drawings used, what is weak.

## Your shots
- **Day agent:** 01 (one small pat on "dhyan rakhna" + a blink), 02 (feet swing once), 03 (lip sync, chin lift on
  "boss", feet kick twice on the cushion; the sunglasses glint the orchestrator adds as an overlay), 04 (eyebrow rises
  on the cut, eyes drop to the phone), 05 (slide from 05a down to the floor, landing on the chair-slide SFX, then the
  hands-on-hips 05 pose: GIF method), 06 (her eyes go from him to the phone, thumb scrolls; his head tilts), 08 (lip
  sync; finger rises on "Mummy", wags on "zyada" and "nahi"; her smile widens at the end), 09 (hand lays the phone
  down touching on the phone SFX, lifts, reaches to the plate on the tick: hand-action method on the empty plate),
  11 (lip sync; palm snaps out on "khana"; her fingers retract on "biscuit"), 12 (held-in laugh grows: 3 face states,
  one held-in snort).
- **Night agent:** 13 (his shadow leans toward the corridor once, then back), 14 (foot lifts over the threshold on the
  first rustle, hovers, pulls back on the second: GIF method), 15 (small lean forward and fingers tighten on
  "Mummy..."; small mouth), 16 (Mummy arrives from the right in 2 to 3 poses, no walk cycle; her lip sync "Kya hua
  boss?"; he peeks out further), 16b (his lip sync on the bathroom line, brows up, one blink), 17 (her lip sync, a
  head tilt on "aap ho na?"; his eyes dart down on "boss"), 18 (during the 2 s pause he looks away: eyes slide, hand
  goes to his head; then his lip sync; her smile grows after the line, one blink), 19 (her hand hangs alone, his tiny
  hand enters from the bottom, reaches and curls around two of her fingers, her fingers close a little: hand-action
  method, about 6 drawings; NO walk).

Check every drawing at full size before writing it into seq.json. Time box about 2 hours. When done reply with one
line: the shots finished and the shots weak.
