# Block B (S3, S4, S5) cut notes: rebuild v2 for rough-v2

**State 19:10 (BRIEF-rebuild-v2.md):** all 27 block B cuts of v5 rendered (ffprobe: every one 1920x1080 at its exact v5
frame count) from the newest FINAL files in `frames/B-s3-s5/FRAMES.md` (QA-rough1 fixes, then `-w` wear and `-n`
night) and block A's FINAL night hook drawings. S5-07 to S5-09 are block A's NIGHT clips (rendered 18:49), re-copied.
Handles written for the three join cuts (S4-05, S5-01, S5-16) and their sheets checked (`video/lib/test/handles/`).

**How:** `video/cuts/_B/cuts_b.py` (one function per cut, every frame a pure function of f, also for handle frames)
on `render_b.py` + the shared `video/lib/motion.py`: `M.cam_keys` (eased, residual drift; LINEAR entry and exit on
hard cuts, eased on the dissolve / LUMA / XD joins), `M.view`, `M.scrl`, `M.pool`, `M.lamp_breath`, `M.wedge`,
`M.bloom`, `M.grade`, `M.ev` (light lands on the sound events). Lights and layers go on the plate BEFORE the camera.
Phone screens: `phone_b.py`, our lock screen corner-pinned inside the drawn phone (plain wallpaper, no logo).
Lip flap: `scripts/lipflap.py` on voice.wav at 24 fps; the cache `_B/voice-states-24.json` now rebuilds itself whenever voice.wav is newer (it was stale against the 17:29 v5 voice: S3-02, S3-02c, S3-03, S5-04 re-rendered and checked frame by frame: each mouth opens on its line and closes after it).
State changes: HARD swaps on the key pose, timed on their sound (continuity Q9: two drawings never dissolve; the
ANIMATION-PASS "crossfade 8 to 12 f" made ghost hands and a double dome in rough-v1, so it is not used for drawn states).
Blinks: none possible (no closed-eye drawing exists for any face in this block).
Fixed in shared code: `video/lib/handles.py` reused `d` (the cut folder) for the frame difference, so it crashed on
every write; renamed to `diff` (one line). Nothing else outside block B was touched.

## Per cut

cut | frames | built from | method (camera, motion, animation) | status
---|---|---|---|---
S3-01 | 53 | S3-01-norang + S3-01-b door region | CAM push to the door (linear in/out); door region HARD-swapped on the latch (f2); WEDGE: daylight sweeps in 14 f (fast ease-out) over the bare floor band between the threshold and the coffee table, stops short of his feet (first version lit the table, plant and mug: clipped, checked by amplified difference; the full plan wedge needs a floor matte); doorway bloom 0.35 settling to 0.15 as she steps in (f19); BLOOM 0.10 | OK. CHECK-1 14: he holds the phone LEFT-handed (DETAILS: right); 15: warm gold morning light instead of neutral noon; 18 (known): window position
S3-02 | 60 | S3-02-v2-norang + S3-02-v2-mouths | CAM push to her; lip flap ('Lo beta, mandir ka prasad'); BLOOM 0.10. No PLX: his shoulder is not in this drawing | OK. CHECK-1 16: plain brown sandals by the rack (S2: gold straps); 15 light
S3-02b | 36 | S3-01-b, close on him | CAM drift continuing S3-02's direction; DUST in the window shaft beside him; BLOOM 0.10 | PLACEHOLDER (no drawing for this beat; the 1.95x crop is a little soft). CHECK-1 14 left-hand phone
S3-02c | 48 | S3-02-v2-norang + the S3-02 mouths | CAM slow push closer; lip flap ('...bhi laayi hoon'); BLOOM 0.10 | OK
S3-03 | 55 | S3-03 + S3-03-mouths | CAM push; lip flap (L06); GRADE ramp starts on 'Rakh do wahin' (t=1.55) on the FILM clock: sat 1.00 to 0.94, warmth -3 %, bloom 0.10 to 0.05 over 2.8 s, running on through S3-04 into S3-05. PLX on her shoulder needs a matte: not built | OK
S3-04 | 36 | S3-04 then S3-04-b | CAM settle 1.03 to 1.00 landing exactly on the tap (event f18, ease-out), then DEAD STILL (measured: 0.03 levels frame to frame); box HARD-swaps down on the tap. Contact shadow skipped (a code pool would darken the box: needs a box matte) | OK
S3-05 | 72 | S3-05-nb | CAM pull 1.45 to 1.00 (open by his far laugh), eased exit; DUST in the far window shaft near him; grade held at 0.94. FAN tried and DROPPED: the drawn blades are not in one plane (no sweep ellipse fits) | OK, fan static. CHECK-1 14 left-hand phone, 17 his flip-flops missing, 15 light
S4-01 | 72 | S4-03-wishes + our lock screen | first half of the merged wishes shot: cards arrive one by one over 10 f each (soft in-out) inside her phone; CAM slow push; BLOOM 0.05. Shallow focus (room at blur 3) needs a hands/phone matte: not built | OK. CHECK-1 14 (his phone hand), 15 light
S4-02 | 60 | S4-02-fix3-w + S4-02-b-w face features | CAM push; the smile grows by a HARD cut at f42; SCRL breathe: the phone's light on her face; BLOOM 0.05. FAN tried and DROPPED (the fitted sweep is twice the fan and reads as a grey blotch) | OK, fan static. CHECK-1 15 light
S4-03 | 72 | S4-03-wishes + our lock screen | cards up; the side-button click (event f53) kills the screen over 6 f, its cool spill on her hair edge dies with it (SCRL die); CAM lifts from her phone to him at the window. RACK needs the painted front matte: not built | OK. CHECK-1 14 left-hand phone
S4-04 | 60 | S4-04-nb-norang | peak: nothing added; near-locked, eased exit into S4-05's dissolve | OK. CHECK-1 15 light
S4-05 | 96 | S4-04 last frame, S4-05, S4-05-b | 24 f time dissolve in (baked), the two light states crossfaded (time, as planned), drift never stops; DUST only in the orange shaft after the turn at 0.6 speed; BLOOM 0. SWEEP (window-bar shadows) needs a table matte: not built | OK. CHECK-1 19 (known): gajra LEFT of the box; 15: the "turn to orange" starts from an already warm frame
S5-01 | 48 | S5-01-n-w | LUMA in (assembly); CAM push with eased entry through our code-drawn dark ARCH (scales 1.10 to 1.35, out of frame by t=1.0); steam | OK. CHECK-1 27 (known): pallu not tucked
S5-02 | 67 | A/H1 (night) | CAM push as H1; steam | MISSING-MOUTHS: H1-mouths cannot cover H1's wide open smile (tried sticker and align_patch; ghost teeth). Fix: a mouth sheet drawn at H1's own framing and scale. CHECK-1 1: corridor through the arch
S5-03 | 54 | S5-03-n + our game | CAM drift; SCRL flicker on his face edge and the desk, flashes on each gunfire (f12, f17, f47) | OK. CHECK-1 20: one headphone cup on the back of his head; 21: phone missing
S5-04 | 24 | S5-04-fix-n + S5-04-fix-mouths | CAM push, linear entry (already shouting); lip flap (whole cut); SCRL flicker on his face, flash on the gunfire (f9) | OK. CHECK-1 22: both eyes gold (left must be brown), 23 window behind him, 24 (known) stair banister through the door
S5-05 | 101 | night H1 + H2 face, then S5-05-b face (eyes, brows, mouth only, refitted: err 6.1 / 7.5) | near-locked; HARD cut to the settled face at f54; steam. Pasting only the features keeps H1's milk pot (CHECK-1 2, 3 do not reach the film) | OK. CHECK-1 4: the pink cheek blush of H2 / S5-05-b comes through the face patch; 1: corridor through the arch
S5-06 | 24 | A/H3a (night) | near-locked, steam | OK
S5-07 | 23 | block A's H3b clip (night, 18:49) | as the hook | OK
S5-08 | 30 | block A's H3c clip (night, 18:49) | as the hook | OK. CHECK-1 5: her feet mid-floor, not at the stove
S5-09 | 25 | block A's H4 clip (night, 18:49) | as the hook | OK. CHECK-1 5
S5-10 | 84 | S5-10-n-w | peak: nothing added; near-locked, faint steam | OK
S5-11 | 36 | S5-11-n then S5-11-b-n | CAM push; HARD swap with the click (f24); SCRL flicker keeps cycling, pulse on the beep (f14) | OK
S5-12 | 60 | S5-12-fix-n-w | CAM drift right; steam; flat plate | OK. CHECK-1 25: brown wooden spoon (row: the steel ladle)
S5-13 | 36 | S5-13-b-n then S5-13-fix-n | CAM push ending on the MATCH; HARD swap on the cover sound (f14) | OK
S5-14 | 60 | S5-14-v2 then S5-14-b-v2 | CUT in as a MATCH on the dome (checked on the renders: same width, centre within about 10 px). The match needs bigger zooms than the director's rows (S5-13 1.12 to 1.25, S5-14 1.51 to 1.55, against 1.00 to 1.05 / 1.04): S5-14 checked at 100 %, still clean; drop the match and go back to the rows if you prefer; plate set (f24), hands gone by a HARD swap (f38); SCRL flicker on the dome and his forearm | OK. CHECK-1 26: his phone missing
S5-16 | 120 | S5-16-v2-nb | CAM push on her, eased exit (XD into S6-01); warm POOL behind her in the doorway with lamp breath, SCRL flicker only on his side. Static shallow focus on him needs a matte: not built | MISSING-MOUTHS: S5-16-v2-mouths is framed far tighter than its own face crop and does not fit at 12 px mouth size (align_patch, sticker, skin-fill all failed). Fix: a sheet at `ref/S5-16-v2-nb-face.png`'s framing and scale

## For the orchestrator

- **Not built (they need a painted matte or new art, outside this loop):** S4-03 RACK (TOP 2), S4-05 SWEEP (TOP 1),
  S4-01 and S5-16 static shallow focus, PLX on S3-03, the S3-04 contact shadow, FAN in S3-05 / S4-02 (needs a clean
  ceiling or a drawn blurred-blade state). The drawn KEY in-betweens (door 5 states, cover 4, hands 4, stirring loops)
  were not drawn (brief: no new in-betweens): each state change is one hard swap on its sound.
- **CHECK-1 item 15 (light S3 to S4-05):** the checker offers "one builder grade" as an alternative to relighting.
  Not applied (it changes the film's look): if you want it, it is one line in `s3_colour` / `s4_bloom` (cooler, less
  orange), then re-render S3-01 to S4-05.
- Colour: block B clips are bt709 tagged; the S5-07 to S5-09 copies are block A's pixels re-tagged without conversion
  (assemble.py decodes each clip with its own tags).
- If voice.wav changes: re-render S3-02 S3-02c S3-03 S5-04 (the flap cache rebuilds itself). If any join cut is
  re-rendered: `handles.py S4-05 S5-01 S5-16`.
- MOTION-DESIGN 4.10 and the 'Checks on every motion cut' list were applied: light and camera events sit on their
  sound events; no warps, no shake, no face dissolves, no text added; joins S4-04 > S4-05 (baked 24 f), S4-05 > S5-01
  (LUMA, eased ends), S5-13 > S5-14 (MATCH), S5-16 > S6-01 (XD, eased exit) as the table says.
