# Scene 2: frames per section (for the sequence images)

Goes with `konte.json` (cuts `S2-01`, `S2-01w`, `S2-02` to `S2-05`: use each panel's note nearly word for word), `S2-PLAN.md` (plain shot
list) and `DETAILS.md` "Scene 2" (floor plan, cameras, light, clothes, the match numbers). Same method as Scene 1:
ONE sequence image per section, its frames side by side in order, each section in its own chat; Sourabh approves the
sequences, then every frame is drawn full size from its cell and the approved refs, matched pairs as edits.

**Gate:** no sequence and no frame before `S0-mother`, `S0-lead-morning`, `S0-bedroom` and `S0-bedroom-view` are
approved in Studio (`codex_image.py --board` refuses Scene 2 jobs until then).

## Fixed rules for every panel

- Style: reel 8 (rich illustrated anime, ink outline, natural colours), the same for people and room. No text.
- Him: `S0-lead-morning` + `S0-lead` + the phase 2 face set. DAMP, not soaked: darker wet patches on shoulders and
  sleeves, no drips, no beads, skin dry, bare feet. Hair half dried, fringe over BOTH eyes whenever he bows: his
  eyes are not seen in this scene. Adult. Never mirror a drawing.
- Mother: `S0-mother` (approved: film 02 Mummy aged to about 40 to 45, Sourabh). About 40 to 45, realistic eye size, dusty rose saree, two thin bangles on EACH wrist.
- Room: `S0-bedroom` (the MAP) and `S0-bedroom-view`. He sits on the foot edge of the bed, window side; she sits to
  his left. The door is hinged on its RIGHT jamb, opens INTO the room, and stands open at the same angle in every
  frame. The bed stays unslept.
- Sides: he is screen LEFT, she is screen RIGHT, in every panel. She looks frame LEFT at him. He never looks at her.
- Light: cool grey-blue rainy 6 am daylight from picture LEFT (the window), no lamp on. The only warm light is the
  faint kitchen light in the corridor behind the door.
- No rain drawn on people or in the room. Still drops on the window glass are fine; moving rain shadows are added later.
- Tears: only where the panel note says so (S2-04b, S2-05e; full lower lids in S2-05d). Every other panel:
  "skin dry, no tears, no wet streaks or shine on the cheeks".

## Sections

| Section | Script block | Frames, in order | Image |
|---|---|---|---|
| Q1 | First 5 s + next 4 s: alone on the bed; Mother at the door, "Raat bhar soya nahi?", no answer | S2-01a (the match close, drawn a little wider than the match frame), S2-01b (further back: him, the unslept bed, the empty door; a build plate), S2-01c (the same picture, Mother in the doorway), S2-02a (Mother in the door frame, the line), S2-02b (she understands) | 5 tall panels side by side, 16:9 |
| Q2 | Next 5 s: she sits beside him, the silence, her hand goes up; first sign: his fingers let go | S2-03a (his locked hands, empty place beside him), S2-03b (her lap and hands beside his), S2-03c (her hand has gone up), S2-03d (his fingers let go) | 4 tall panels side by side, 16:9 |
| Q3 | Final 10 s, first part: her hand on his shoulder; he fights it, it slips | S2-04a (the match close with her hand, lips pressed), S2-04b (lips apart, one tear) | 2 tall panels side by side, 1:1 or 16:9 |
| Q4 | Final 10 s, second part: he gives way onto her shoulder; she holds him; the settled hold | S2-05a (upright, her hand on his shoulder), S2-05b (he starts to fold), S2-05c (his head reaches her shoulder), S2-05d (settled, her cheek on his hair, eyes open and wet), S2-05e (the same, her eyes closed) | 5 tall panels side by side, 16:9 |

16 pictures, 4 sequence images (revised after the join audit in `S2-PLAN.md`: S2-04c dropped). Q4 is also the key
sheet for the lean: S2-05a and d are its keys, b and c its breakdowns, one continuous movement from one camera, so
the room, the framing and both bodies must hold across them. The lean's remaining in-betweens (about 4) are drawn
later from an in-between sheet built on these four, in the motion step.

**How each frame is used on screen** (so nobody builds a crossfade where a move is meant): pictures held on screen:
S2-01a, S2-01c, S2-02a, S2-02b, S2-03a, S2-03c, S2-03d, S2-04a, S2-04b, S2-05a, S2-05d, S2-05e. Build plate under a
layer: S2-01b. Layer state (her lap, then her left hand, MOVE in and out): S2-03b. In-between breakdowns: S2-05b,
S2-05c. Only four pose swaps exist in the scene, each a registered change on a locked drawing: S2-02a to b (her
eyes, brows, mouth), S2-03c to d (his fingers), S2-04a to b (his mouth, chin, tear), S2-05d to e (her eyes, tear).

Suggested output: `lead-options/frames/S2SEQ-Q1.png` to `S2SEQ-Q4.png` in a new row "Scene 2 sequences" on the
options board (as Scene 1's sequences), full-size frames into `board/frames/S2-xx.png`.

## Pairs and runs that must match (draw the first, then EDIT it)

| Plate | Edits of it | What changes, and nothing else |
|---|---|---|
| S2-01b (camera A wide, empty door) | S2-01c | Mother added in the doorway (one cut-out layer) |
| S2-01b, its box (8.2, 19, 62.5, 62.5) | S2-01a (ordered double size) | the same pose redrawn sharp at full size; the box (7, 7, 83.3, 83.3) of S2-01a is the match frame, laid over S1-08c |
| S2-01a | S2-04a, then S2-04b | her hand on his shoulder and a sliver of her at the right edge; then only his mouth, chin and the tear |
| S2-02a | S2-02b | her eyes, brows and mouth only (head locked, features only) |
| S2-03a | S2-03b, S2-03c, S2-03d | b: her lap and both hands added (left hand drawn as a liftable layer); c: her left hand gone up; d: his fingers let go |
| S2-05a (camera D start key, ordered double size) | S2-05b, c, d as one run; S2-05e from S2-05d | b to d: the two bodies only, same room and framing; e: ONLY her eyes and one tear |

Order: refs approved, then Q1; then Q2 (independent) and Q3 (needs S2-01a) side by side; then Q4 (attach S2-04a so
her hand and his head match the instant before).

## Checks for the drawer

- **The match (S2-01a, S2-04a, S2-04b):** crop the box (7, 7, 83.3, 83.3) of the plate and lay `frames/S1-08c.png`
  (or `s1-recut/frames/S1-08c2.png` if the final cut ends on it) over it at 50%: the hair outline, the crown and the
  shoulders must sit on each other. In S2-04a her hand, wrist and bangles must be inside that box. Numbers in `DETAILS.md` "Scene 2, the match".
- **Hands, at full size:** S2-03 (his ten fingers interlaced: count them; half sleeves, so bare forearms), S2-04a
  (ONE hand of hers: LEFT hand, palm down on his LEFT shoulder, which is on picture RIGHT of his head; thumb on the
  camera side), S2-05d (three contacts: her LEFT hand on his hair, her RIGHT hand on his far shoulder at picture LEFT
  of him, his RIGHT hand on her LEFT upper arm). Two bangles on each of her wrists in every panel.
- **Heights:** he is 173 cm, she 157 cm. Seated upright his head is above hers; in S2-05c to e he FOLDS down so his
  head rests on her shoulder and her head is above his. She never stretches up to him.
- **Body turns with the head:** in S2-01c and S2-02 her whole body faces him; in S2-05 her knees and shoulders are
  turned to him. No head twisted past the shoulders.
- **Mother's age and mood:** about 45 to 48, realistic eyes, no dark circles. Worry and pain for him, never a frown,
  never a smile.
- **Him:** adult, average build, not childlike even when folded onto her shoulder; no wailing mouth; eyes never
  shown. Damp patches in the same places in every frame.
- **The set:** door open at the same angle, hinges on the right jamb; bed unslept; the damp patch on the sheet at
  his hip; window only in S2-05 (far left, behind him); the warm corridor light only through the door.
- **Framing:** nothing important in the bottom 20%; in S2-05 the three contacts sit inside the end box
  (9.3, 6.7, 81.3, 81.3).
- **Layers the motion step needs** (draw so they can be cut out): Mother in the doorway (S2-01c over S2-01b); her
  lap with the right hand, and her left hand separately (S2-03b); her stroking left hand on his hair (S2-05d).

## Camera set (each used once; M twice on purpose)

| Code | Size, angle, height | Cuts |
|---|---|---|
| M | CLOSE on his bowed head and shoulders, from his front right, slightly above (10 degrees down): the Scene 1 match framing, on a plate a little wider | S2-01, S2-04 |
| A | MEDIUM, the same line further back: him knees up, left and low; the bed running away; the open door upper right, Mother in it | S2-01w |
| B | MEDIUM CLOSE on Mother in the door frame, from his seat height, tilted up a little; his head a soft shape bottom left | S2-02 |
| C | INSERT, his lap from his front right, looking down about 40 degrees; the empty place on the bed on the right | S2-03 |
| D | MEDIUM TWO-SHOT from straight in front of the bed's foot, LEVEL at their chest height | S2-05 |

Foregrounds (real objects only): his soft head and shoulder in S2-02. None elsewhere.
