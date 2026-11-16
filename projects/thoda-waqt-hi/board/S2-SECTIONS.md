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

# Variation C (Sourabh's): Q1 and Q2 with the half-open door and his eyes

Added 2026-11-16 by the Scene 2 director, from Sourabh's own sequence. C replaces Q1 and Q2 of the plan above: cuts
S2-01w and S2-02 go, S2-01 and S2-03 stay, and Q3 and Q4 (S2-04, S2-05) stay exactly as they are. Plan only:
`konte.json` is not changed until he picks C. Everything in "Fixed rules for every panel" holds unless listed under
"What C changes" below.

## The story in C (his four beats)

1. **Alone.** The match cut and the slow pull back, as planned. The door behind him is SHUT. Steps come along the
   corridor and stop outside it.
2. **The door opens HALF way.** A thin warm slit in the cool room, and Mother looking in round the door's edge. She
   has not come in. Softly: **"Raat bhar soya nahi?"** He does not answer.
3. **He turns his head and looks at her,** over his left shoulder. For the first and only time in the scene we see
   his eyes: red-rimmed, and they fill. Nothing falls. He holds it in.
4. **She sees, and asks nothing more:** she pushes the door fully open, comes in and sits beside him. Then the
   silence, her hand, his fingers (S2-03 as planned), and Q3 and Q4.

In one line: her question gets its answer from his eyes, not his mouth. It changes when his eyes fill: she stops
asking and comes in.

The scene's arc with C: he HOLDS (C: eyes full, nothing falls), it SLIPS (Q3: one tear from under the fringe when
her hand lands), he GIVES WAY (Q4). The tear in S2-04b is now the water we saw standing in his eyes.

**Positions in C, fixed from the approved Q1C (Sourabh 2026-11-16; in every C prompt):** he sits on the bed's LONG
side nearest the door, near the pillow end, facing the door, and never moves from that spot; she comes in from that
door and sits right beside him on that same edge, on HIS LEFT (toward the door wall), a hand's width away, turned to
him. Every camera from Q2C on stands in front of them on the open floor with the window wall behind them, so he is
screen LEFT and she is screen RIGHT, the door at the right; her nearer hand is her RIGHT (it goes to his left
shoulder, then round his back), her left hand goes to his hair, his head rests on her right shoulder, his LEFT hand
holds her arm lightly. Mother never cries in C: no tears, no wet eyes, no crying face; soft, sad, calm, strong.

## What C changes in the fixed rules (only these)

- **His eyes** are seen ONCE, in S2C-03a and b. In every other frame they stay under the fringe.
- **He looks at her ONCE** (S2C-02c to S2C-03b), then turns back off screen (under her shot). From S2-03 on he is
  bowed and facing front again and does not turn to her: Q3 and Q4 hold word for word.
- **The door has three states:** SHUT (S2C-01, S2C-02a), HALF open, about 45 degrees (S2C-02b, S2C-02c, S2C-04a),
  FULLY open, about 100 degrees (S2C-04b and every frame after it: the angle Q3 and Q4 already show). Still hinged
  on its RIGHT jamb, still opening INTO the room.
- **Light, one exception:** in camera E the window is BEHIND him (picture right), so the cool light rims his hair
  and shoulder from behind and his face is in soft open shade. Every other camera: light from picture LEFT.
- **The warm light** does not exist while the door is shut; it arrives as a slit when the door opens.
- **Tears:** his lower lids wet in S2C-03a (starting) and full in S2C-03b; her lower lids a little wet in S2C-04a
  and b. NO tear on any cheek in Q1 or Q2. S2-04b and S2-05e as planned.
- **Sides hold:** he is screen LEFT and looks frame RIGHT at her; she is screen RIGHT and looks frame LEFT at him.
  All cameras stay on the open-floor side of the bed's foot.

## The shots (C): 5 shots for Q1 and Q2, none under 3 s

| # | Cut | Time | Length | Picture | Move | Join in |
|---|---|---|---|---|---|---|
| 1 | S2C-01 | 0.0 to 3.8 | 3.8 s | Camera M: close on his bowed head (the match); the slow pull back; steps come and stop outside the shut door | still 0.4 s, then pull back 1.20 (about 5.4% a second: the scene's one deliberate move) | HARD match cut from Scene 1 |
| 2 | S2C-02 | 3.8 to 8.2 | 4.4 s | Camera A, the wide: him on the bed's foot, the SHUT door behind him. It opens half way: a warm slit, Mother in the gap. Her line, from the door. No answer. His head starts to turn | the pull back continues, 1.10 (about 2.2% a second) | soft cut, 6 frames, on her steps stopping |
| 3 | S2C-03 | 8.2 to 12.8 | 4.6 s | Camera E: his face over his left shoulder, looking at her. His eyes: red-rimmed, then full. Nothing falls | slow push 1.14 toward his eyes | soft cut, 8 frames, a CUT ON ACTION: his turn |
| 4 | S2C-04 | 12.8 to 15.9 | 3.1 s | Camera B: Mother in the half-open door, her face as she meets his eyes. She does not ask again: she pushes the door fully open and comes | slow push 1.10 | soft cut, 8 frames, on his look |
| 5 | S2-03 | 15.9 to 21.1 | 5.2 s | Camera C, as planned: his locked hands; she sits in the empty place; 2 s of silence; her hand goes up; his fingers let go | slow push 1.15 | soft cut, 8 frames, on her first step |

Then S2-04 at 21.1 to 23.9 and S2-05 at 23.9 to 29.9, unchanged.

**Against the script's 0 to 15 s:**

| Script block | Script time | C time |
|---|---|---|
| Alone on the bed | 0 to 5 | 0 to 4.4 (the door starts to open at 4.5) |
| Mother at the door, the line | 5 to 9 | 4.5 to 8.2 (the line at 5.7 to 7.1) |
| His look, his eyes fill (new in C) | not in the script | 8.2 to 12.8 |
| She sits, the silence, her hand | 9 to 14 | 12.8 to 21.1 (she opens the door fully at 14.1, sits at 16.7, her hand goes up at 19.1, his fingers let go at 20.1) |
| He gives way | 14 to 24 | 21.1 to 29.9 |

C is 29.9 s on paper against 24.8 for the plan above: 5.1 s more (his eyes 4.6 s; the rest is the door). That is the
film's 5 s of slack, all of it. If it must be shorter: take up to 1 s from the silence in S2-03 and from the hold on
her face in S2C-04. Not from S2C-03: the welling needs its time. The final audio sets the real times, as always.

## Why these choices

- **Her line plays over the WIDE, not on her face.** When she asks, both are in one picture and the question is
  whether he will answer: we watch him not answering. Her face then gets its first big picture at the moment that
  matters most for her: when she meets his eyes. One shot fewer, and no lip flap to build (in the wide her mouth is a
  few pixels). If Sourabh wants to see her say it: put camera B before camera E too (B, E, B); that is one more shot,
  one more frame (S2C-04a with lips parted) and about 2.6 s more.
- **His eyes arrive on a cut.** They have been hidden since he knelt in Scene 1. The turn starts in the wide, where
  we see both of them and understand which way he turns; the cut lands on his eyes.
- **Camera E is a side camera, not a reverse.** It stands on the open floor on his left, so the sides hold and its
  background is the window wall from the MAP (a reverse needs its own background: Scene 1 lesson).
- **He stays strong:** one look, level head, mouth shut, no second look. He does not turn to her for help: he
  answers her, then turns back before it falls.
- **Mother adds no guilt:** one question from the threshold; when she sees his eyes she does not ask a second one.
  Her answer is an action: the door goes fully open.
- **Pictures that answer each other:** in S2C-03 his left shoulder is big and bare of any hand in the lower right;
  in S2-04a her hand is on that shoulder. Scene 1 had the close-up of his eyes going empty; here they fill.
- **The half door is the scene's colour turn:** the room is all cool until a warm slit opens behind him; the slit
  becomes a full doorway when she decides to come in.

## Sections and frames (C)

| Section | Beats | Frames, in order | Image |
|---|---|---|---|
| Q1C | Alone; the door opens half way; "Raat bhar soya nahi?"; he turns; his eyes fill | S2C-01 (= S2-01a, the match close: not redrawn), S2C-02a (the wide, door SHUT), S2C-02b (door HALF open, Mother in the gap), S2C-02c (the start of his turn), S2C-03a (his face, eyes on her, the water starting), S2C-03b (his eyes full) | 5 tall panels side by side (02a to 03b), 16:9 |
| Q2C | She meets his eyes; opens the door fully; comes in and sits; the silence; her hand; his fingers let go | S2C-04a (Mother at the half-open door), S2C-04b (the door fully open), then S2-03a, b, c, d (unchanged) | 2 tall panels side by side (04a, 04b); the S2-03 run is the existing Q2 image |

7 new frames (S2C-02a, 02b, 02c, 03a, 03b, 04a, 04b). Reused unchanged: S2-01a as S2C-01, S2-03a to d, all of Q3
and Q4. Not needed in C: S2-01b, S2-01c, S2-02a, S2-02b.

**How each frame is used on screen:** held pictures: S2C-01, S2C-02a (0.7 s, the shut door), S2C-02b, S2C-03a,
S2C-03b, S2C-04a, S2C-04b. Cut on action, about a quarter of a second, running into the join: S2C-02c. The two door
moves (02a to 02b, 04a to 04b) are real movement: each gets ONE drawn in-between in the motion step (door at about 20
degrees; door at about 70 degrees). Never a warp of the door leaf, never a long crossfade (a ghost door). The fill of
his eyes (03a to 03b) is slow: two drawn in-betweens of the lower-lid water line in the motion step. Until those
exist (first animatic): three registered swaps of 8 to 10 frames, on the door region, the eye region, the door region.

Suggested output: `lead-options/frames/S2SEQ-Q1C.png` and `S2SEQ-Q2C.png` in the row "Scene 2 sequences" on the
options board; full-size frames into `board/frames/S2C-xx.png`.

## Which approved ref each frame uses

| Frame | Refs to attach |
|---|---|
| S2C-01 | as S2-01a: `S0-lead-morning`, `S0-bedroom-view`, `frames/S1-08c.png` (the match) |
| S2C-02a, 02c | `S0-bedroom-view` (the camera), `S0-bedroom` (the MAP), `S0-lead-morning` |
| S2C-02b | the same three + `S0-mother` (her door pose) |
| S2C-03a, 03b | `S0-lead-morning` (clothes, hair; the standing figure is his face with eyes open), `brand/characters/lead/master-face.png`, `brand/characters/lead/faces/03.png` (the three-quarter angle), `faces/39.png` (the set mouth), `S0-bedroom` (the MAP: the window wall behind him; the scene view does not show that side) |
| S2C-04a, 04b | `S0-mother` (door pose and the face close-up), `S0-bedroom-view` (the door, its handle, the corridor) |

If Sourabh has approved `lead-options/frames/S2SEQ-Q1A.png`, attach it too as the look of camera A (panels 2 and 3)
and of her in the door (panel 4). Never attach `faces/30.png` (heartbroken) for his eyes: it draws a plea.

## Panel notes (for the art agent, nearly word for word)

**S2C-01** (cut S2C-01, camera M). The note of S2-01a, word for word, with one change: "at the far right edge the dark
soft edge of the open door frame" becomes "at the far right edge the soft dark edge of the door frame, the door SHUT:
no corridor, no warm light". If S2-01a is already drawn with only a soft dark edge there, use it unchanged. Box
(7, 7, 83.3, 83.3) to the full plate, as S2-01.

**S2C-02a** (cut S2C-02, camera A). THE WIDE WITH THE DOOR SHUT (S2C-02b and c are edits of it). The same picture and
the same numbers as S2-01b; only the door differs. Draw it on S0-bedroom-view. Camera on the open floor at his front
right, lens 1.25 m up, tilted down about 10 degrees. HIM as on S0-lead-morning (damp, not soaked: navy ringer tee
with darker wet patches on the shoulders and sleeves, mustard collar and cuffs, damp black shorts, bare feet, hair
half dried and dishevelled, fringe hanging over both eyes; skin dry, no drips, no beads of water): he sits on the FOOT
EDGE of the bed, on the window side of it, feet on the floor, leaning forward, forearms on his thighs, fingers
interlaced TIGHT and hanging between his knees, head bowed about 50 degrees, fringe over both eyes, face turned about
25 degrees toward frame right. His head centre at 36% across, 39% down, head about 15% of the frame height; shoulders
about 50% down; clasped hands at about 38% across, 68% down; knees near 78%; his feet out of the bottom of the frame.
Around him: an EMPTY place on the bed edge to his left (picture right), wide enough for a person; a slightly darker
damp patch on the sheet at his hip; behind him the flat unslept bed, pillow and folded quilt at the far end. UPPER
RIGHT, in depth: the DOOR, SHUT: the panelled wooden leaf closed flat in its frame (the frame about 50 to 90% across,
its top edge near the top of the picture, its foot about 62% down), the steel lever handle on the leaf's LEFT side,
hinges on the RIGHT jamb. No corridor is seen and there is NO warm light anywhere: the whole picture is cool. The wall
hooks with the dark bag, the two framed pictures and the tube light (OFF) as on the ref. His skin is dry: no tears, no
wet streaks or shine on his cheeks. Light: cool soft grey-blue rainy morning daylight from the window on picture LEFT
(out of frame), no lamp on in the room, soft shadows falling to the right. Style: the same as Scene 1 (reel 8 style:
rich illustrated anime, ink outline, natural colours, nothing photo-real), one style for people and room. No text or
numbers anywhere. Box (4.5, 4.5, 90.9, 90.9) to the full plate.

**S2C-02b** (cut S2C-02). THE PICTURE OF THIS SHOT. EDIT of S2C-02a: ONLY the door and what shows through it; he and
the room do not change by a pixel. The door now stands HALF open, about 45 degrees, swung INTO the room on its RIGHT
jamb: the leaf is a narrower slanted panel covering the RIGHT half of the doorway, its free edge with the lever handle
come toward us; the LEFT half of the doorway, between the left jamb and the door's edge, is open: the dim corridor,
with the faint WARM light of the kitchen far down it. That warm light is a thin wedge on the floor tiles just inside
the door and a warm line down the door's edge: the only warm thing in the picture. IN THAT GAP: MOTHER as on S0-mother
(about 40 to 45, a clear adult, round soft face, realistic eye size, dusty rose cotton saree with a thin maroon
border, maroon blouse, pallu over her LEFT shoulder, one loose braid with a few strands out, small red bindi, two thin
bangles on each wrist, bare feet), small and far (her head about 7% of the frame height at about 66% across, 13 to 20%
down; seen from about the knees up above the bed's far corner). She stands on the threshold close to the left jamb and
looks IN round the door's edge: body AND head turned toward him (picture LEFT and down), leaning in a little; her
RIGHT hand on the left jamb at shoulder height (the door pose on her sheet), her LEFT hand holding the free edge of
the door at chest height, just above the handle. She has NOT come in: her feet are on the threshold, the door's edge
still beside her left shoulder. The grey room light is on her front; the warm corridor light edges her hair and
shoulder from behind. Her face is too small to act: posture only (stopped, leaning in toward him). Build note: the
door leaf and Mother are cut-out layers over S2C-02a.

**S2C-02c** (cut S2C-02). EDIT of S2C-02b: ONLY his head, neck and shoulders. The START of his turn (on screen for
about a quarter of a second, running into the cut). His head has come UP about a third of the way (bowed about 30
degrees now, not 50) and has begun to turn to HIS LEFT, toward the door behind him (toward picture RIGHT): the face is
turning away from us, so we see the side of the fringe, his right cheek and ear and the jaw line, still NO eyes. His
left shoulder has started to go back with the head (body turns with the head). Hands still locked between his knees;
legs, bed, door, Mother and room exactly as before. No jolt: a slow turn caught at its start. His skin is dry.

**S2C-03a** (cut S2C-03, camera E). HIS FACE: THE PLATE OF THIS SHOT (S2C-03b is an edit of it). Order it at double
size (upscale x2). The first and only time his eyes are seen in the scene. Camera E: on the open floor at HIS LEFT
side and a little to his front (the door side of the bed's foot), about 1.7 m from him, lens about 1.3 m up (a touch
above his eyes), slightly long lens, shallow depth, looking at the window wall. MEDIUM CLOSE: head and shoulders to
mid chest; his hands are NOT in the frame. HIM as on S0-lead-morning (damp, not soaked: navy ringer tee with darker
wet patches on the shoulders, upper back and sleeves, mustard collar and cuffs; skin dry, no drips, no beads of
water); hair half dried in clumps as on the standing figure of that sheet: with his head up the fringe ends at his
brows and BOTH eyes are clear of hair, one strand between the eyes, never across the gold eye. POSE: he still sits on
the foot edge with his body toward picture LEFT (we see him from his left side), leaning forward; he has straightened
a little out of his slump and turned to look BEHIND him over his LEFT shoulder. The shoulders have turned with the
head, about 50 degrees: his LEFT shoulder, with its darker damp patch, is the near one, big in the lower RIGHT of the
frame; the far shoulder is lower, on picture left. The head is turned about 60 degrees further: his FACE is in
three-quarter view turned toward picture RIGHT (about 35 to 40 degrees off frontal, the angle of face 03 of his set),
chin just above the line of his left shoulder, head LEVEL: not tilted, chin neither lifted nor dropped. No neck turned
further than a person can turn it. PLACE IN THE FRAME: his face about 38% of the frame width; head centre about 42%
across, 34% down; eyes about 33% down; open space on the RIGHT of the frame in front of his look. EYES: the gold eye
is his RIGHT eye, the NEAR eye, on picture LEFT; the brown eye on picture right; never mirrored. Both irises sit a
little toward picture RIGHT and a little UP: he looks at his mother in the door (out of frame, to the right), not at
us; each iris whole and round, white showing on its picture-left side. FACE, state a (body parts): inner ends of the
brows lifted only a LITTLE and drawn together (one short crease), the rest of each brow level: found out and guarded,
not pleading; upper lids a little heavy (no sleep) but BOTH irises fully visible; lower lid rims and inner corners
pink, the whites faintly pink at the corners; the eyes glassy: the usual small highlight plus one smaller highlight
low in each iris, and a thin wet gleam along the lower lids only at the inner corners (the water is just starting:
about a third of S2C-03b); mouth closed, lips together in a straight firm line, corners level; jaw set. Cheeks, nose
and chin DRY and matte: no tear, no wet streak, no shine below the lower lashes. Adult, 19 to 20, the wide jaw of his
master face. No sparkle or star highlights, no blush lines, no sweat drops, no shaking lines. BEHIND HIM, soft focus,
from S0-bedroom (this is the window side of the room): behind his head the gathered pale curtain with the blue leaf
print; on picture RIGHT the window above the bed's long side (iron grille, still rain drops on the glass, grey sky and
wet green leaves) and below it the flat unslept bed with the folded quilt at the far right; on picture LEFT the soft
edge of the pin board and the shelf with the trailing plant. No door, no Mother, nobody else. LIGHT (the one camera
where the light is not from picture left: the window is BEHIND him here, on picture right): cool grey-blue daylight
rims the back of his hair, his neck and the top of his left shoulder; his face is in soft open shade, lit evenly by
the pale room, every feature clear (never a dark or shadowed face). The half-open door he looks at lets in the faint
warm corridor light: it shows ONLY as a faint warm tint in the eye highlights and on the wet lower lids. No lamp on.
Style: the same as Scene 1 (reel 8 style: rich illustrated anime, ink outline, natural colours, nothing photo-real),
one style for people and room. No text or numbers anywhere. Box: the full plate to (5.4, 4.1, 87.7, 87.7).

**S2C-03b** (cut S2C-03). Same drawing as S2C-03a, ONLY the eye region, the mouth and the chin (head, hair,
shoulders and room locked: a registered feature paste). His eyes have FILLED and he holds it in. LOWER LIDS: pushed up
a little and tense, rims pink; along EACH lower lid, between the lashes and the eyeball, a standing line of water: a
bright pale band 2 to 3 times thicker than a normal lid highlight, thickest at the inner corner, where it gathers into
one small bright bead that stays ON the lid. EYEBALLS: wet and glossy: the usual highlight plus one smaller highlight
low in each iris, touching the water line; the lowest part of each iris a little lighter, as if seen through water; a
faint warm tint in the highlights. Whites a little pinker at the corners. UPPER LIDS as before: irises fully visible,
still on her, steady; no white above the iris. BROWS: the inner ends a touch higher and closer than in a, the crease a
little deeper; the outer halves still level (never the steep sad slope of a plea, never pulled down). MOUTH: lips
pressed harder, a straight line, the lower lip pushed up by the chin (a small dimpling of the chin), the jaw muscle
showing at the angle of the jaw. NO TEAR HAS FALLEN: nothing wet below the lower lashes; cheeks, the side of the nose
and the chin dry and matte; no streak, no drop, no shine line. Eyes open, not squeezed; mouth shut; head still level.
He is strong: this is a look, not a plea.

**S2C-04a** (cut S2C-04, camera B). MOTHER AT THE HALF-OPEN DOOR, seen from his place: she has just met his eyes. THE
PLATE OF THIS SHOT (S2C-04b is an edit of it). Camera low and near him, lens about 1.0 m up, tilted up a little (we
look up at her slightly, from where he sits), slightly long lens, shallow depth. A clean single: he is NOT in this
picture (no soft head in the corner). MOTHER as on S0-mother (about 40 to 45, a clear adult, round soft face,
realistic eye size, dusty rose cotton saree with a thin maroon border, maroon blouse, pallu over her LEFT shoulder,
one loose braid with a few strands out, small red bindi, two thin bangles on each wrist): WAIST UP, standing on the
threshold in the GAP of the half-open door, her face about 30% of the frame width at about 58% across, 30% down, body
AND head turned toward picture LEFT and a little down, at him (body turns with the head: no twisted neck), leaning in
a little. THE DOOR: the left jamb runs down the frame at about 25% across, her RIGHT hand flat on it at about 30%
across, 42% down (her sheet's door pose); on the RIGHT the half-open door leaf (hinged on the RIGHT jamb, swung into
the room about 45 degrees, toward us) fills the frame from about 74% across to the right edge, its free edge with the
steel lever handle nearest us; her LEFT hand holds that edge at about 76% across, 52% down: four fingers curled round
the edge on our side, thumb behind it; her left shoulder is just behind the door's edge. She is framed in a narrow
slot between jamb and door: half in, not yet inside. Behind her the dim corridor wall, soft, the faint warm kitchen
light edging her hair, braid and shoulder from behind. FACE (body parts): inner ends of the brows lifted and drawn
together, one soft crease between them; eyes open, realistic size, looking down-left INTO his eyes and staying there
(she does not look away); the lower lids a little wet: one thin glossy line, no tear fallen; lips CLOSED and pressed
softly together, as if a second question stopped behind them, corners level, chin steady; head tilted a few degrees
toward him. Pain for him and love, never a frown: brows never pulled DOWN, no hard stare, no reproach, no shake of
the head, no smile. No tears on her cheeks, no wet streaks. About 40 to 45, round soft face, smooth forehead, only
fine lines, realistic eye size. Cool grey room light on her face from picture left. Nothing important in the bottom
20%. Style: the same as Scene 1 (reel 8 style: rich illustrated anime, ink outline, natural colours, nothing
photo-real), one style for people and room. No text or numbers anywhere. Box: the full plate to (5.3, 2.7, 90.9, 90.9).

**S2C-04b** (cut S2C-04). EDIT of S2C-04a: ONLY the door, her LEFT arm and what shows behind her; her face, head,
braid, right hand and saree are locked. She has pushed the door FULLY open: the leaf has swung away to about 100
degrees and is now only a narrow strip at the far RIGHT edge of the frame (from about 90% across, as the open door on
S0-bedroom-view); the whole doorway behind her is open: the dim corridor, and more of the faint warm kitchen light,
now along her hair, the edge of her cheek and her left shoulder. Her LEFT arm has followed the door and is coming down
to her side: the hand open and relaxed, low on the right, at or below the bottom edge. Nothing stands between her and
the room now. From this frame on the door stays at this angle (the one every Q3 and Q4 frame shows).

## Face plan (reel-expression, mode A)

| Cut | Thought (one line) | Feeling, intensity 1-3 | Recipe row | Master face to attach | Voice take | ChatGPT wording |
|---|---|---|---|---|---|---|
| S2C-03a | "Maa. Do not ask me." (found out; he answers with a look) | holding back hurt, 2 | Holding back hurt, the lead's strong version | `master-face.png`, `faces/03.png` (angle), `faces/39.png` (mouth) | none: he is silent | the FACE, state a block of S2C-03a |
| S2C-03b | "If I speak, it comes out." | holding back hurt with the eyes of Quiet crying, NO tear, 3 | Holding back hurt + the welling eyes below | the same three | none; one held breath in the sound | the whole S2C-03b note |
| S2C-04a, b | "Something broke him. Do not ask. Go to him." | hurt for him, held, 2 | Hurt + Holding back hurt (as S2-02b, but her eyes stay ON his) | `S0-mother`, the face close-up | none: she does not speak again | the FACE block of S2C-04a |
| S2C-02b | (too small to act) | posture only | | `S0-mother`, the door pose | her line plays here, from the door | stopped, leaning in toward him |

**The welling eyes, his (the recipe for S2C-03b):**

| Part | What it does | Never |
|---|---|---|
| Brows | inner ends up a LITTLE and together, one short crease; outer halves level | the steep sad slope (a plea); pulled down (anger at her); one brow raised |
| Upper lids | a little heavy from no sleep, irises fully visible, steady on her | wide, white above the iris (fear); half shut (sleepy); squeezed |
| Lower lids | pushed up and tense, rims and inner corners pink | puffy bags, dark circles drawn heavy |
| The shine | a standing line of water along each lower lid, 2 to 3 times a normal lid highlight, a small bright bead at each inner corner ON the lid; one extra small highlight low in each iris; the low part of the iris a little lighter; a faint warm tint | star or sparkle highlights, big double highlights (cute), shine on the cheek |
| Cheeks | dry and matte: nothing wet below the lower lashes | any tear, streak, drop or wet line: the tear is kept for S2-04b |
| Mouth, chin, jaw | lips pressed in a straight line, lower lip pushed up by the chin, jaw muscle set | open mouth, trembling lip drawn big, teeth, a smile or half smile |
| Head | level, three-quarter, still | tilted, chin lifted to her (asking), dropped (weak) |
| Blink | ONE slow blink early (the eyes come back wetter); none after they are full: a blink would spill it | a squeeze blink, fluttering |

Wrong readings to guard: a plea (brows too steep, mouth open), a glare at his mother (brows down, hard eyes), crying
(a tear, squeezed eyes), cute (big sparkling eyes). Phone check (1/8 size, the face cell alone): it must read "eyes
full, mouth shut, holding". If it reads dry, thicken the water line and the inner-corner beads; never add a tear.
State a to state b is one feeling growing, not two feelings: only the water, the lower lids, the inner brow ends and
the pressure of the mouth change.

## Motion, timing and sound per cut (C)

- **S2C-01 (3.8 s):** as S2-01, shorter. HARD match cut in. Still 0.4 s, then the pull back 1.20 to 1.00, still
  moving at about 3% a second at the join. Sound: the rain bed unbroken; bare steps and bangles from 2.4 s, stopping
  at 3.7 s OUTSIDE the shut door (the cue).
- **S2C-02 (4.4 s):** soft cut in, 6 frames. The pull back continues 1.10 to 1.00. 0.6 s: the latch clicks, the lever
  dips. 0.7 to 1.5 s: the door swings in to half (S2C-02a to b; a drawn in-between), the warm slit grows, a slow
  hinge. 1.5 to 1.9 s: her layer leans in its last 2%. 1.9 to 3.3 s: her line, from the door (soft, a little worried,
  the room's small echo on it; lip flap optional at this size). 3.3 to 4.1 s: no answer: rain only, nothing moves but
  the rain shadows. 4.1 s: cloth; S2C-02c comes in over 6 frames and runs straight into the cut.
- **S2C-03 (4.6 s):** soft cut in, 8 frames, on his turn. Slow push 1.00 to 1.14 toward his eyes, never stopping.
  0 to 0.4 s: the head arrives: the figure settles 3 px toward picture right, one damp tuft of hair swings and rests.
  0.4 to 1.5 s: state a, eyes on her. 1.5 s: ONE slow blink; 1.75 to 2.9 s the eyes fill (two drawn in-betweens, on
  the blink and after it). 2.9 to 4.4 s: state b held: the water line trembles 1 px, the highlights wobble, one
  swallow at 3.6 s, NO blink. Sound: rain; his one breath in through the nose at 2.0 s, held. No music change here.
- **S2C-04 (3.1 s):** soft cut in, 8 frames, on his look. Slow push 1.00 to 1.10. One blink of hers within 6 frames.
  0 to 1.3 s: her face; she does not ask again. 1.3 to 2.1 s: she pushes the door fully open (S2C-04a to b; a drawn
  in-between), the hinge, one bangle click. 2.1 to 3.1 s: her pallu end swings; her first bare step at 2.8 s (the cue).
- **S2-03 (5.2 s, was 5.6):** as planned; her steps now 0 to 0.8 s (she is already walking), she sits at 0.8 to
  1.2 s, the 2.0 s silence, her hand lifts at 3.2 s, his fingers let go at 4.2 s.

## Join audit (C), against the Part 2 checklist

| Join | At | From, to | Type and why | Same person across it | Cue | Moves right after |
|---|---|---|---|---|---|---|
| in | 0.0 | S1 bowed head, S2C-01 | hard match cut, unchanged | him: MATCHED | the rain bed runs across | breath, rain shadows |
| 1 | 3.8 | S2C-01 close, S2C-02 wide | soft cut 6 frames: same moment, same line, further back | him: 1.5 times smaller, lands within 10% | her steps stop outside the door | rain shadows; the latch at 0.6 s |
| 2 | 8.2 | S2C-02 wide, S2C-03 his face | soft cut 8 frames, CUT ON ACTION: the turn starts in the wide and ends in the close | him: about twice the size, head lands within 10% (36, 39 to 42, 34) | cloth as he turns | the head arriving, a tuft of hair |
| 3 | 12.8 | S2C-03 his face, S2C-04 Mother | soft cut 8 frames: same moment; we cut to who he looks at | nobody shared; her face lands 16% of the frame width from his eyes (limit 25%) | his look | her blink within 6 frames |
| 4 | 15.9 | S2C-04 Mother, S2-03 hands | soft cut 8 frames: same moment; she comes, and we are at the place she is coming to | nobody shared | her first step | rain shadows, his thumbs; her steps arriving |
| 5, 6 | 21.1, 23.9 | S2-03 to S2-04 to S2-05 | as planned | as planned | as planned | as planned |

| Check | Limit | Scene 2 with C |
|---|---|---|
| Picture changes | at most 1 per 2.5 s | 12 in 29.9 s = 1 per 2.5 s (6 soft cuts + 6 swaps: door half, eyes fill, door full, his fingers, his lips, her eyes). AT the limit. With the two door in-betweens drawn: 10 = 1 per 3.0 s |
| Time mid-blend | at most 20% | about 3.9 s = 13% |
| Shot length | at least 2 s | 2.8 s the shortest (S2-04, unchanged); in Q1C and Q2C 3.1 s |
| Swap near a join | never within 0.5 s | the nearest 0.6 s; S2C-02c is not a swap: it is the start of join 2 (cut on action) |
| Push speed | 2 to 3.5% a second, one move up to 6% | 2.2 to 3%; the opening pull back 5.4% (the deliberate one) |
| Camera through a join | moving to moving, same direction | pull back through join 1; push in through joins 3 to 6. ONE direction change, at join 2 (new subject, new angle), as before |
| Dissolve, dip to black | time only | none in Q1C or Q2C |

## Pairs that must match (C): draw the first, then EDIT it

| Plate | Edits of it | What changes, and nothing else |
|---|---|---|
| S2C-02a (wide, door shut) | S2C-02b, then S2C-02c | b: the door leaf at 45 degrees, the corridor in the gap, Mother, the warm wedge; c: his head, neck and shoulders |
| S2C-03a (his face, ordered double size) | S2C-03b | eyes, lids, inner brows, mouth and chin (head locked, features only) |
| S2C-04a (Mother, door half) | S2C-04b | the door leaf gone to the right edge, the open corridor behind her, her left arm |

Order: Q1C first (the wide run, then his face), Q2C beside it (independent). Then Q3 and Q4 as already planned.

## Checks for the drawer (C, on top of the checks above)

- **The door:** hinges on the RIGHT jamb in all three states; it swings INTO the room, toward the camera; the handle
  is on its free (left) edge. Half open = the leaf covers the RIGHT half of the doorway, the gap is on the LEFT.
- **Her hands at the door:** RIGHT hand on the left jamb, LEFT hand on the door's edge; count the fingers at full
  size in S2C-04a. Two bangles on each wrist. In S2C-04b only the left arm has moved.
- **She has not come in** until S2C-04b: feet on the threshold, the door's edge beside her shoulder.
- **His eyes:** gold on picture LEFT (his right eye, the near one), brown on picture right; no strand across the gold
  eye; both irises whole. Lay S2C-03a beside `faces/03.png`: the same person, the same jaw.
- **No tear on any cheek** in S2C-03a, S2C-03b, S2C-04a, S2C-04b: zoom to full size, wet marks hide at phone size.
- **The turn is possible:** shoulders about 50 degrees, head about 60 more, chin above the left shoulder. A head
  turned right round on square shoulders is a fail.
- **The shoulder:** the damp patch on his left shoulder in S2C-03a is in the same place as in S2-04a, where her hand
  lies on it.
- **Camera E's background** is the window wall from S0-bedroom (curtain, window, pin board), soft. Not the door, not
  the picture wall.
- **Face size:** his face about 38% of the frame width in S2C-03a (about 43% at the end of the push); hers about 30%
  in S2C-04a. The room still readable behind both.

## Camera set (C)

| Code | Size, angle, height | Cuts |
|---|---|---|
| M | as above | S2C-01, and S2-04 |
| A | as above; the door shut, then half open | S2C-02 |
| E (new) | MEDIUM CLOSE on him from the open floor at his LEFT side, a little to his front, lens 1.3 m, about 1.7 m away, slightly long lens; his face three-quarter toward picture right over his left shoulder; the window wall behind him | S2C-03 |
| B | as above, but a clean single (no soft head of his), her in the slot of the half-open door, then the door fully open | S2C-04 |
| C, D | as above | S2-03, S2-05 |

Each camera once, M twice on purpose. Foregrounds: none in C (his near shoulder in camera E is part of him).

## How C joins Q3 and Q4

- After S2C-04 the door is fully open, she is walking to him, and he has turned back to the front, bowed, hands
  still locked (his turn back is not drawn: it happens under her shot). That is exactly where S2-03 begins, so
  S2-03a to d, S2-04a and b and S2-05a to e are used unchanged; only their times move 5.1 s later.
- **Her hand on his shoulder:** as planned. Her LEFT hand leaves her lap in S2-03c, his fingers let go in S2-03d, and
  in S2-04a the hand lies on his LEFT shoulder (picture right of his head). C makes it land harder: we last saw that
  shoulder big and alone in S2C-03, and we know his eyes are full under the fringe.
- **The tear in S2-04b** now has a cause the viewer has seen: he held it at the door; her hand lets it go. Its note
  stays as it is (one thin line from under the fringe).
- "He does not turn to her" in Q3 and "his eyes stay hidden" in Q4 still hold: he looked once, and not again.
- Lines to edit when C is picked: the fixed rules "his eyes are not seen in this scene", "He never looks at her" and
  the door "stands open at the same angle in every frame"; `DETAILS.md` Scene 2 (door, cameras, light, "he does not
  turn"); `S2-PLAN.md` point 6 ("His eyes are never shown"); `konte.json` (cuts S2-01w and S2-02 out, S2C-02 to 04 in).

## Risks (the director's honest notes)

1. **Length:** 5.1 s more, all of the film's slack. The levers are named above; his eyes are not one of them.
2. **Three steps of breaking** (eyes fill, one tear, the fold) can feel like he breaks three times. It works only if
   C stays SMALL: level head, shut mouth, nothing falls. If S2C-03b is drawn as a plea, Q3 and Q4 lose their force.
3. **The look over the shoulder** is the hardest drawing here (a turned neck, two different eyes, wet lids). If it
   fails twice, do not keep editing: redraw it from `faces/03.png` as the head, then the features.
4. **The line over the wide** is my choice, not his words: he may want to see her face say it (the B, E, B option
   under "Why these choices").
5. **Two door moves** need a drawn in-between each, or they are two more swaps and the scene sits at the change limit.

**Sourabh, 2026-11-16 (Variation C):** Mother does NOT cry anywhere in Scene 2 (no tears, no wet eyes): soft, sad,
calm, strong for him. She sits right beside him on his side of the bed, continuing the approved Q1C layout.
**Sourabh, 2026-11-16:** in ALL of Scene 2 his eyes may be filled with tears, but NO tear runs down his cheek
(no streaks, no drops on cheek or chin). The planned "one tear" beats are cancelled. His head stays the right size
(about 8 heads tall; a face-only edit must not enlarge the head or puff the hair).

## Final frame list, variation C (konte.json, 2026-11-16; from the approved sequences S2SEQ-Q1C to Q4C)

Plan A's Scene 2 cuts (S2-01 to S2-05) are removed from `konte.json`; their ids are never reused.

| Cut | Frames | From the sequence | Plate and edits |
|---|---|---|---|
| S2-11 | S2-11a door shut, S2-11b door half open + Mother, S2-11c his head lifts | Q1C panels 1 to 3 | 11a plate; b, c edits |
| S2-12 | S2-12a eye close-up (zoom-out start), S2-12b his face (zoom-out end) | Q1C panels 4, 5 | 12b plate; 12a its sharp crop (framed like SEQ1-P3) |
| S2-13 | S2-13a Mother at the half door, S2-13b door fully open | Q2C panels 1, 2 | 13a plate; b edit |
| S2-14 | S2-14a both seated, S2-14b her hand rising, S2-14c hand on his shoulder, his fingers let go | Q2C panels 3 to 5 | 14a plate; b, c edits |
| S2-15 | S2-15a her hand on his shoulder, he holds it, S2-15b eyes fuller, jaw tighter | Q3C panels 1, 2 | 15a plate; b edit |
| S2-16 | S2-16a start, b, c breakdowns, d settled, e her eyes closed | Q4C panels 1 to 5 | 16a key; b to d from it; e edit of d |

Hero refs on every job (packed in `board/work/s2c/HERO-REF.png`: master-face, faces 02, 03, 05, 29, body.png,
S0-lead-morning), plus S0-mother, the room, the cell (`board/work/s2c/cells/`) and the Scene 1 style frame S1-03c.
**Sourabh, 2026-11-16:** the lead in Scene 2 must match Scene 1's lead (he looked more muscular, fuller face): the
master references for him are Scene 1's frames (face S1-03c, S1-02a; build S1-07a, S1-01) plus master-face.png.
**Sourabh, 2026-11-16 (lead):** the target for him is EXACTLY Scene 1's S1-03d (approved): average build, normal adult
neck, defined jaw, same face, rich rendering. Not muscular (first S2 draft), not skinny (the over-correction).
**Sourabh, 2026-11-16:** never squeeze a body to fit the 9:16 frame; close shots crop naturally (shoulders may run out
of frame). S2-12b v7's face is approved as the face reference.
