# reel-expression: review-mode test (2026-11-03)

Ran Mode B on reel eight's known-bad set, at full size and at 1/8 (`scripts/face_check.py phone`), heads measured with
gridded crops (`face_check.py pair`). Board: `projects/everyday-ai-totli-zabaan-hi/board/`.

Which folder holds which failure (the names are confusing):
- `frames-r11/` = the aged Mummy faces replaced in round 11 (pre re-face).
- `frames-pencil/ekonte/` = the round-11 re-faced panels (head patches from the approved master; the oversized heads),
  plus S1-11b (cheerful) and the Beta panels.
- `frames-r6/S1-05c.png` = "hopeful" that read tired; `frames-r6/S1-11b.png` = older 11b.
- `refs/COLOUR-mummy-sheet.png` (v1, painted) vs `refs/COLOUR-mummy-sheet-v2.png` (approved, cel).

## Grades (intent -> what it reads as at phone size)

| Panel | Intent | Reads as | Grade | Rule that caught it |
|---|---|---|---|---|
| frames-r11 S1-05a/05b/08a/06Ra | pleading, effort, ashamed, hurt | right feelings, but a woman of 60 to 65: gaunt, deep forehead and cheek lines, wild grey hair | FAIL (age) | Age block: ill is not old; lines = 60+ |
| frames-r11 S1-13b | apologetic half smile | a pleased, slightly smug smile; brows not visibly up; old | FAIL | Apology row: all three cues; contempt guard |
| frames-r11, all | stroke droop | invisible at 1/8 | WEAK | Stroke block: exaggerate the mouth, check at 1/8 |
| frames-r6 S1-05c | waiting with hope | tired, worried: heavy lids, mouth open, no corner lift | FAIL | Hope row: lids high, closed mouth, one corner lifting |
| frames-pencil S1-05c (re-faced) | weak hope | hope: brows up, eyes up, soft closed lift | PASS | (control) |
| frames-pencil S1-08a (re-faced) | ashamed | ashamed: chin down, eyes down, lips pressed, hand to chest | PASS | (control; r5 called it the strongest face) |
| frames-pencil S1-03a (re-faced) | hope, same woman, same size | right feeling, head clearly bigger than the body | FAIL (proportion) | Step 5 measured: brow-to-chin 106 -> 134 px, ear-to-face width 100 -> 125 px, +25% linear (about +57% area), body unchanged |
| frames-pencil S1-05c, S1-09M (re-faced) | same size | look bigger by eye; brow-to-chin only +3% (05c), crown-to-chin about +10% (09M), but face width +27% (05c) and much wider in 09M because the patch turned her frontal and added hair volume | WEAK | Step 5: turn and hair volume rule |
| frames-pencil S1-08a (re-faced) | same size | crown-to-eye 245 -> 245 px, hair width 350 -> 340 | PASS | (control) |
| frames-pencil S1-11b, frames-r6 S1-11b | careless flat line over his shoulder | cheerful: eyes shut, open lifted mouth, chin up | FAIL | Careless row: iris visible, flat mouth |
| frames-pencil S1-09a (Beta) | tired exhale at the mess, careless | pained or sorry: inner brows up and knitted | WEAK | Careless/irritated rows: brows level, not lifted inside. r5 had passed it |
| frames-pencil S1-06a/06b/09b (Beta) | careless, bored, offhand | careless | PASS | (control) |
| frames-r3 S1-08a | stunned hurt look up | hurt, but her right eye (picture-left) is half shut and that brow sits low and flat | FAIL (stroke) | Stroke block: both eyes and brows even, lower face only |
| frames-r3 S1-08a, S1-09 | dry eyes | faint wet shine and drop marks under the picture-left eye, on the cheek | FAIL (tears) | Step 2 zoom + no-tears guard (only visible at full size: at 1/8 it is gone, so both steps are needed) |
| frames-r3 S1-09 | apologetic half smile | one corner up, one eye on the viewer, the other half shut: a wry, knowing smile | FAIL (contempt risk) | Apology row: eyes must be lowered, both lids even |
| refs/COLOUR-mummy-sheet.png (v1) | Mummy in the previous reel's cel style | soft airbrushed painting with no ink outline, beside Beta's lined cel | FAIL (style) | Step 5 style check against the other sheet |
| v1 cell 6 | half body, stroke | right arm hidden under the blanket: the stroke body cue is gone | FAIL (body) | Step 7: stroke arm always |
| v1 cell 4 | quiet cry (Scene 4) | one tear | PASS (allowed) | Tears only on the named exception |
| refs/COLOUR-mummy-sheet-v2.png | approved | 45, cel, arm curled | PASS | (control) |

All failures the task listed were caught: aged Mummy, oversized heads, S1-05c tired instead of hopeful, S1-11b cheerful,
the painted sheet. The controls passed, so the review tells good from bad rather than failing everything.

## What the first pass missed, and the fixes made to the skill

1. **Phone test of a sheet.** Downscaling the whole colour sheet to 209 px made each face about 70 px tall, far smaller
   than in a real frame, so nothing could be judged. Fix: step 3 now says a sheet is tested per cell, at the size the
   face will have in its frame.
2. **Head size by eye was wrong both ways.** On the contact sheet 05c and 09M looked as oversized as 03a; measured, only
   03a grew in height (+25%), the other two grew in width from a frontal turn and fuller hair. A plain "within 10%"
   height rule would have passed them. Fix: step 5 measures with gridded crops (`face_check.py pair`), never by eye,
   and flags turn and hair volume as WEAK.
3. **Style rule too strict.** Run literally, "same style as the other characters" fails even the approved v2 pair
   (Mummy is drawn more realistic than Beta, on purpose, as Takahata did with adults). Fix: the approved sheets set the
   allowed gap; judge against them.
4. **Tears exception not in the review steps.** The tear in master cells 7 and 8 and v1 cell 4 would have been failed.
   Fix: step 3 names the allowed exception (reel eight Scene 4 only).
5. **Wrong script path** in step 3 (`scripts/face_check.py` at repo root does not exist). Fixed to the skill folder path.

6. **Tears are a full-size check only.** The round-3 wet marks vanish at 1/8, so a phone-only pass would miss them.
   Kept both passes in the procedure (step 2 zoom for tears and the stroke side, step 3 for the read).

All files exist on disk; nothing in the requested set was left untested. Wording of the shut-eye stroke is also in
`cuts.json` history (r1 to r3); the stroke block replaces it.

## Arc check (step 6) on the re-faced Scene 1, in cut order

Round 11 pasted master cell 5 onto S1-03a, 03b, 05c and 13b, and cell 3 onto 06Ra, 08b and 09M.
- 05c (hope) vs 13b (apology): same cell, but at phone size they read differently because the gaze changed (eyes up
  vs eyes lowered, head turned). PASS: the gaze carries the change.
- 06Ra (hurt while he mocks) vs 08b (embarrassed look up) vs 09M (hurt): one face three times, the same pressed lips
  and upward look. 08b reads as hurt, not embarrassment. WEAK for 08b. The first wording of step 6 ("same face") would
  have caught it only by eye; fix 7: step 6 now lists the master cell per cut, so a reused cell is flagged before looking.

## Packed fix sheet (step 8 output), one ChatGPT image, 3x2 cells of the same head-and-shoulders crop

Chat: the approved face chat. Attach `refs/MUMMY-ILL-MASTER-faces.png` (identity) and, for Beta, `refs/COLOUR-beta-sheet-v2.png`;
for framing, head-masked crops of each panel (`refs/masked/`), never the wrong face.
Guards on every Mummy cell: "about 45 to 48, round soft face, smooth forehead, only fine lines, realistic eye size; eyes
dry, no tears, no wet streaks or shine on the cheeks" + the stroke line from SKILL.md.

1. **S1-05c, weak hope** (attach master cell 5): "inner ends of both eyebrows softly raised; eyes open and lifted up
   toward him, upper lids high so the top of each iris shows; lips closed, the LEFT corner of her mouth (picture-right)
   lifting slightly; head lifted a little off the pillow; left hand starting to move toward him. Not tired, not sleepy."
2. **S1-13b, apologetic half smile** (attach master cell 5): "inner ends of both eyebrows raised; eyes lowered, looking
   down, not at him, both upper lids even; lips pressed closed, no teeth; only the LEFT corner (picture-right) lifts a
   little, the right corner slack and low; head tilted slightly down toward her left. Not a smirk, not pleased."
3. **S1-08b, embarrassed look up** (attach master cell 4, not 3): "chin still slightly down, eyes lifting up to him from
   under the brows, inner brows a little raised; lips pressed together and pulled slightly in; left hand sinking back
   onto the mattress edge, palm up. Shy and sorry, not hurt."
4. **S1-11b, Beta careless line over his LEFT shoulder** (attach the Beta sheet): "seen from behind, head turned over his
   LEFT shoulder toward the left of the frame, face in profile; eyebrows level and relaxed; eyes open and half lowered,
   the iris visible, looking past her; mouth slightly open on a word, flat, corners neither up nor down; chin level.
   Not smiling, not frowning, eyes not closed."
5. **S1-09a, Beta tired exhale at the mess** (attach the Beta sheet): "eyebrows level, NOT lifted or knitted in the
   middle; eyelids low; cheeks slightly puffed on an exhale, lips pushed out; eyes down to the floor at picture-right;
   phone low in his LEFT hand. Bored, not sorry, not angry."
6. Spare: a repeat of cell 2 with the corner lift a little stronger (the droop and the half smile were faint in r3).

Then: crop each cell, scale to the head size of the same character in the neighbour cut (step 5), and redraw any
emotional beat as a full panel edit of its approved plate (`reel-art`); patches only if Sourabh allows them.
