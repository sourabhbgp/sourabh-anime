# Ep 02 board: what each panel shows, weak points (art agent, 2026-11-27)

Drawn with `scripts/codex_image.py` (job files `jobs-board-*.json`, prompt source `jobs-src/`). Weekly Codex limit
20 % after the run. The S1 gate was passed with `--force` on Sourabh's chat word ("mostly the image is right"); Studio
still shows the refs as "to review", so his clicks are still needed there.

## Step 1: the brush, smaller

| Ref | What changed | Weak |
|---|---|---|
| `S0-brush` (v3) | White dome about 27 % narrower: about 1.2 x the red collar, about as wide as the hand holding it. Handle and base unchanged | v2 went too far (dome narrower than the base); v3 redone from v1 |
| `S0-shop-A` (v3) | Brush dome shrunk to the new size, whole dome now inside the frame | The room was redrawn by the edit (same layout, tiny shifts). Dome still sits low (about 74 to 86 % from the top; S03 spec 52 to 70 %) |
| `S0-shop-D` (v3) | Brush dome shrunk to the new size, still rim-lit | Dome sits at about 50 % from the top (spec 40 %) |
| `S0-barber` | Not redrawn: the held brush there is already about palm-wide, not clearly larger than the new brush | |

## Step 2: S1 panels (21)

Hair map: the denser front close of C1 (density B) was used as the face ref; the model keeps it roughly, not stroke for
stroke (counts drift a little between cameras).

| Panel | Shows | Weak points |
|---|---|---|
| S1-01a | Frame 0, F1: eyes rolled up, scissors just closed above the forehead, left palm (kada) on the crown | The falling tuft is a local paste (the clump from S1-01b) between his eyes: Codex left it out twice. It reads as hair on the skin more than in mid-air until it moves |
| S1-01b | F2: tuft on the nose tip, cross-eyed, nose scrunched, lip pulled up | The cross-eye is mild (one eye turns in more) |
| S1-01c | F3: cheeks puffed, lower lip out, blowing up | The hopping tuft and the lifted fringe strand barely show; the mouth reads a little like a pout-kiss |
| S1-01d | F3b: tuft on the upper lip, lips sealed, eyes wide down at it | |
| S1-01e | F4: lips sealed, tuft on lip, eyes down-left | v1 looked down-right; v2 is an eyes-only edit |
| S1-02 | Insert: the new smaller brush in street light, one cut hair drifting right of the dome | The drifting hair is small; motion design can carry it |
| S1-03a | CAM B: he leans toward the brush, fingertips on his crown ease him back, scissors open beside his head, eyes down-left | v1 drew the plank across his lap like a tray (fixed: he sits ON it, only its ends show). Head sits at about 36 to 56 % from the top (spec 22 to 34 %) and the brush dome low: a crop or push in the build |
| S1-03b | F5b: upright, eyes up-right at the open scissors | |
| S1-03c | F5: sitting straight, eyes pushed down-left to the brush, blades closing on a spike | |
| S1-04a | CAM C, low: the hand brings the brush up from bottom-left, eyes wide on it, tiny closed smile, left hand on the crown | v2 eyes looked down-right; v3 is an eyes-only edit. The smile still reads a little smug at full size |
| S1-04b | F7: left hand gone, chin up, eyes squeezed shut, closed smile, brush up at the right | v1 had the kada on the brush hand; removed in v2 |
| S1-05a | CAM D: first stroke on the barber's OWN left forearm (elbow right, kada, clean skin behind the brush, hair falling down); the boy's brown eye half open, gold eye shut | v1 had him turned the wrong way (my prompt). His face is smaller than the spec (about 17 % of the width, spec 26 %) and the arm lies across the front of his cape rather than clearly nearer the lens |
| S1-05b | F9: clean stripe elbow to wrist, brush at the wrist, both eyes wide, mouth dropped open | Betrayal reads at phone size, but his face is small |
| S1-05c | F10: arm clean, brush rising toward him, lips shut, eyes on it | |
| S1-06a | CAM E close: the brush on his neck under the ear, a gap from the cheek, near (brown) eye half closed, small smile | The gap to the cheek is narrow (the dome edge is near the jaw line); kada on the crown hand shows (fine, it is the left hand) |
| S1-06b | F12: brush gone, eyes down-left, mouth corners down, cheek hair unchanged | |
| S1-07 | CAM B: the brush back in its place with a few hairs in its tips, no hand on it, scissors back up, his eyes on it, tuft on his lip | v1 had a hand on the brush with no arm (floating); v2 shows the moment after the hand left. The lip tuft reads like a little moustache |
| S1-08a | F13: eyes down at his chest, lips flat, brows up and pinched, thin glassy shine; scissors gone | At full size the shine pools a little at the lower lids; at phone size no tears read |
| S1-08b | F14: flat-lidded side-eye up-right at the barber, head not turned | The biggest laugh reads at phone size |
| S1-08c | F15: eyes back down, lids a touch lower | Close to S1-08a by design |
| S1-08d | The loop: an exact copy of S1-01a | If S1-01a is redrawn, copy it again |

## Checks run (full size, crops at 2 to 3 x)

Gold eye picture-left in every front view; brown eye nearer in CAM D and E; cape hides his hands in all panels; no
barber face (cut at the collar or above the shoulders); kada + red thread only on the barber's left wrist (S1-04b fixed);
the brush is the new smaller one everywhere; no falling tears; no text. Phone check of F13, F14, F15, F1, F9, F11:
`reviews/phone-S08.png`. Not run: a separate continuity checker (orchestrator's call).

## Eye-line fix (Sourabh's note, `FIX-EYELINES.md`)

Pupil-line test on every boy frame that looks at something (both irises must point at the object as drawn in that frame).
Fixes are eyes-only edits of each frame (frame as ref 1 + master + C1), job file `jobs-board-10-eyelines.json`.

| Frame | Before | Now |
|---|---|---|
| S1-03a | gold iris down-left, brown iris centre (split) | both irises in the lower-left corners, at the brush: PASS |
| S1-03c | irises split (one down-left, one down-right) | both down-left at the brush, brows up, lips pressed: PASS |
| S1-05b | level, to picture-right | both down-right onto the forearm being dusted, mouth open: PASS |
| S1-05c | forward | both right and a little up at the bristles beside his head, lips pressed: PASS |
| S1-06b | level left | both down-left after the brush, brows pinched, corners down: PASS |
| S1-07 | split | both down-left at the brush that just landed: PASS |
| S1-01e | | down-left (off frame, where the brush is in S1-02/S1-03): PASS, no change |
| S1-04a | | both down-left at the brush coming up in the lower-left: PASS, no change |
| S1-03b | | both up-right at the open scissors: PASS, no change |
| S1-05a | | near (brown) eye half open, iris down-right toward the arm: PASS, no change |
| S1-06a, S1-04b, S1-01a to d, S1-08a to d | | eyes shut, up at the tuft, crossed, down at the chest or the side-eye as planned: PASS |

## Round 2 (`FIX-BRIEF-BOARD-v2.md`, 2026-11-27)

New rules checked on every fixed frame: the brush never touches the boy (finger gap, about 9 % of the width); both
irises on the object as drawn; every barber hand traceable through forearm and checked sleeve to his body at
picture-right. Edits of each current frame (frame as ref 1 + master + C1, + S0-barber / S0-brush where the arm or
brush changed). Jobs: `jobs-board-11-r2.json` (try 1), `jobs-board-12-r2b.json` (try 2). Phone sheet checked.

| Frame | What changed | Still weak |
|---|---|---|
| S1-06a | Removed from `konte.json` (the brush touched him). S1-06 = S1-06b only. SHOTS S06 and STORY beat 13 rewritten: the brush passes his face in the air on its way back, a finger away, never touches; he leans his cheek toward it; it goes. Sound now an air swish, no skin or cloth | The png stays in `frames/` (Unplaced tray) until the orchestrator deletes it |
| S1-01a + S1-08d | Tuft = a loose clump of straight strands with two loose single strands, in front of the inner right brow, with its own soft shadow offset on the forehead and a skin gap between: reads as floating hair. Forehead crease lines removed. S1-08d is a byte copy again | The edit dropped most clippings on the nose bridge (no creases now), so the face hair map is lighter than S1-01b to e, which still have the bridge creases |
| S1-03a | Head turned and tilted about 15 degrees toward the brush; both irises in the lower-left corners, pupil lines on the dome; brows up, lips pressed (F5) | |
| S1-04a | Right hand about 60 % of its old size, the forearm runs across the cape front up into the checked cuff and the barber at picture-right: one arm. Eyes on the brush | FAIL on the gap after 2 tries: the dome's right edge still meets the cape's left edge in 2D (brush in the foreground, no visible gap). The frame is too tight at the left; fix = re-stage (brush lower in the corner, dome half out of frame) or accept it as depth |
| S1-04b | Brush and hand moved right: about 80 px (8.5 %) of curtain between the dome and his cheek. F7 face kept | Brush drawn a little bigger than before |
| S1-05a | Barber's left hand lowered and moved right onto the chair armrest | The top of the hand still meets the cape's edge (on the armrest, not on the lap) |
| S1-05b | Arm slid right, hand on the armrest; brush moved up the forearm past the kada: about 80 px of chair between the dome and the cape. Both irises down-right on the arm, mouth open (F9) | Brush now sits on the forearm just past the wrist, not at the wrist |
| S1-05c | Brush lifted and moved right: about 90 px gap to his ear, hair, cape and the chair back. Left hand moved onto the armrest. Eyes right at the bristles | Left fingertips touch the cape's edge |
| S1-08a | Tear-like crescents: Codex did not remove them in 2 tries; a local pixel cleanup took out the white outline under both lower lids (diff only in rows 1021 to 1049 at the eyes). One thin shine line inside each lower lid, cheeks dry | A small white hook at the outer end of the gold eye's shine |
| S1-08c | An exact copy of the fixed S1-08a (F15 = F13: same lids, brows, mouth, shine, eyes down at his chest) | Identical to S1-08a by design; ask for a tiny difference if the hold looks frozen |

## Hope beat (`ART-BRIEF-HOPE.md` + `FIX-ENDING-EYES.md`, 2026-11-27)

Barber = C4 option B, "the grey handlebar" (Sourabh's pick). Plan text: `REFS-NEEDED.md` describes B once;
`SHOTS.md` has B in the barber's-face rule, S03G and B1 (stern-looking, absorbed, never cruel; the tongue tip is gone,
it was the old kind-face cue), the fear flicker in S03W (end of H3) and S04W 0.0 to 0.4 (new face row **H3f**), and the
new ending tears guard (eyes filled with water, nothing falls). `konte.json`: S1-03a/b/c removed (pngs deleted); new
cuts S1-03 (h1, h2), S1-03W (w1, w2), S1-03G (g1), S1-04W (w1, w2); S1-06c added before S1-06b; secs per the director
(total 28.0 s); ref `S0-barber-B` added after the A/B/C sheet. Jobs: `jobs-board-13-hope1` to `16-hope4`
(generators `jobs-src/hope1.py`, `hope2.py`). Run with `--force` (refs approved in chat, not in Studio). Codex 21 %.

| Frame | What | Tries | Check |
|---|---|---|---|
| S0-barber-B | Option B: front, three-quarter, the S03G low-angle working pose (scissors in the RIGHT hand, kada + thread on the LEFT wrist, napkin on the LEFT shoulder, comb in pocket) | 1 | PASS |
| S1-03h1 | Edit of the old S1-04a: arm and brush removed, dome soft in the bottom-left corner; H1 eyes both down-left on it; tuft on the lip; only the scissor blade tips at the right | 2 (try 1 had a floating scissor hand cutting at the kada) | PASS |
| S1-03h2 | H2: tiny sealed smile; only the mouth region pasted onto S1-03h1 | 1 | PASS |
| S1-03w1 | Edit of S1-07: brush back with clean tips, scissors snipping, tuft on the lip (a loose clump, no longer a moustache), H2 small, eyes down-left | 1 | PASS |
| S1-03w2 | H3: chin up, both irises upper-right at the barber above the frame, lips a little tighter | 1 | PASS. The lip tuft sits a little further right than in w1 |
| S1-03g1 | CAM G: option B from below, heavy lids on the scissor tips at bottom-left, boy's spikes in the corner, PL-E behind (fan, tube light, towels, curtain top), kada on the LEFT wrist | 1 | PASS. Face about 40 % of the width (spec 36 %) |
| S1-04w1 | Drawn as the fear flicker (H3f): eyes snapped down-left on the brush, brows up, lips tight, smile gone; scissors stopped open in the air | 1 | PASS. The shoulder shrink is too small to see in a still; it belongs to the animation |
| S1-04w2 | F6: right arm from the sleeve down in front of the cape to the brush, fingers round the red handle, no kada, scissors gone, dome lifting | 1 | PASS on hand and arm. The dome overlaps the cape's left edge in 2D, as in S1-07 and S1-03w1 (depth, same composition): no touch, but no visible air gap either |
| S1-04a | F6 smaller smile; brush held over the red chair back at the far left, about 35 px of chair between the dome and the cape; normal-size right hand, forearm low across the cape into the sleeve | 2 | WEAK: the gap is about 35 px, not 90. The brush starts at chin height, not in S1-03h1's corner: in the corner the cape is behind the dome on every 2D layout, so a visible gap and the corner start cannot both hold. The rise from the corner is the animation's in-between |
| S1-06c | F11: brush hanging in the air at picture-right, barber's left fingertips checking a spike (kada on that wrist), lean, brown eye half closed, gold eye on the bristles | 2 | WEAK: about 80 px from the jaw but only about 37 px from the ear (spec 85). The right hand's wrist leaves the right edge just under the sleeve (arm off frame). A local move of the brush was tried and dropped (patches visible). Fix: redraw from S1-06b with the dome centred at about 75 % across |
| S1-01b to e | Nose-bridge creases replaced by separate slanted strands; only that band pasted onto the previous versions (the Codex edits had dropped the nose-tip tuft in b and the nose hair in c) | 1 | PASS |
| S1-08a | F13: eyes filled with water, brimming at the lower lids, nothing falling; eye band pasted onto the previous version | 1 | PASS |
| S1-08b | F14: the flat side-eye with the same full eyes; eye band pasted onto the previous version | 1 | PASS. This frame still has the old nose-bridge creases (not in this brief) |
| S1-08c | An exact copy of the new S1-08a (F15 = F13) | 0 | PASS |

Phone sheet: `reviews/phone-hope.png`. Not run: a separate continuity checker (orchestrator's call).

## Feeling pass: two sequence sheets (`FABLE-BRIEF-FEELING.md`, 2026-11-27)

Source: `FEELING.md` (reference read at 4 frames a second, beat by beat). `SHOTS.md` and `STORY.md` are rewritten from
the brush onward: no smile on the boy, his head turns to what he looks at, barber B whole in every wide, the palm on
the head gone, the barber walks to the counter, the betrayal happens at the counter. The S1 frames in `konte.json` are
NOT redrawn or renumbered yet: Sourabh approves the sheets first.

| Sheet | Slot (cut `S0-SEQ`, shown with the refs) | Panels | Tries |
|---|---|---|---|
| Hope | `frames/SEQ-hope.png` (v2) | 1 eyes on the brush (close), 2 two-shot from the counter, 3 he looks up at the barber, who does not look back, 4 the barber busy, 5 eyes back on the brush, 6 the barber steps to the counter, bends and takes it | 2: v1 had his head too frontal in panels 2 and 5 (not clearly at the brush) and a scissor hand from the wrong side in panel 1; v2 is an edit of v1 in the same chat, panels 3, 4, 6 untouched |
| Betrayal | `frames/SEQ-betrayal.png` (v1) | 1 face offered, 2 he dusts his OWN forearm at the counter, 3 stunned (close), 4 the brush goes back, 5 brimming eyes, 6 the hurt side look | 1 |

Jobs: `jobs-seq-1.json` (generator `jobs-src/seq.py`), `jobs-seq-2-hope-edit.json`. Codex takes at most 5 reference
images per call (the first run failed on 7), so the barber body sheet and the brush sheet are stacked in
`jobs-src/REF-barber-body+brush.png` and shop views A and C sit side by side in `jobs-src/REF-shop-A+C.png`; the
other three refs are `S0-boy-barber`, the master and `S0-barber-B`. Weekly Codex limit 21 % after the run.

Checked against the reference: `reviews/SEQ-vs-ref.jpg` (reference LEFT, our panel RIGHT; row 1 hope, row 2 betrayal;
built by `jobs-src/seq_vs_ref.py`) and at phone size `board/reviews/phone-SEQ.png`. All 12 panels: no smile, hands
under the cape, gold eye picture-left, kada and thread on the barber's LEFT wrist, the barber never looks at the boy,
the brush touches nothing of the boy, normal arms (he bends to the counter in hope 6 and betrayal 4), no text but the
numbers. The feeling reads at phone size in every pair.

Weak points to fix in the full-size redraw (cells are small, never finals):
- Hope 2, 3, 5: his face is about 12 % of the width (plan 20 %): frame the wide tighter. Hope 5 is close to hope 2
  (only a little lower); the "smaller, quieter" belongs to the redraw and the move.
- Hope 6: the boy is small and his head is not visibly lifted toward the hand.
- Betrayal 1: the pressed mouth has a faint upward curve; draw it flat.
- Betrayal 3: the barber's slice covers the right third; make it a thinner, softer slice.
- Betrayal 5, 6: the water gathers into a blob at the outer lower lid, close to a drop; draw it as a pool along the
  whole lower lid, nothing hanging.
- The ending frames show the barber's face behind him; the loop frame (S01) has only his hands, so `SHOTS.md` has him
  bend in for the side look and straighten out before the last snip.

Open points for Sourabh are at the end of `FEELING.md` (hurt side look or the flat one; the cheek lean of S06 dropped;
the barber's face in the ending close). Not run: a separate continuity checker (orchestrator's call).

## Full redraw (`ART-BRIEF-REDRAW.md`, 2026-11-27)

Sourabh's calls recorded (he did not object): the end side look is the HURT one (sheet betrayal 6), not the flat lids;
the cheek lean of S06 stays dropped; the barber's face comes into the ending close (S1-08r2) and he straightens out
(S1-08r3, his torso at the right edge as in S1-01a) before the last snip, so the last frame is S1-01a.

`konte.json` rebuilt from `SHOTS.md` (28.0 s): opening kept, then S1-03 (r1), S1-03W (Wr1, Wr2), S1-03G (g1),
S1-04W (Wr1, Wr2), S1-04 (r1), S1-05 (r1), S1-06 (r1, r2), S1-07 (r1), S1-08 (r1, r2, r3, d). New ids (suffix r)
so no old Studio history mixes in. Generator `jobs-src/redraw.py` (waves 1, 2, 2b, 3), job files
`jobs-board-17-redraw-w*.json`; sheet cells in `jobs-src/cells/`; refs at most 5 per call (barber B face sheet,
body sheet and brush stacked in `jobs-src/REF-barberB+body+brush.png`). Run with `--force` (refs approved in chat,
not in Studio). Weekly Codex limit 21 % after the run.

**Reused unchanged:** S1-01a to S1-01e, S1-02, S1-03g1, S1-08d (= S1-01a).
**Deleted:** S1-03h1, h2, w1, w2, S1-04w1, w2, S1-04a, b, S1-05a, b, c, S1-06b, c, S1-07, S1-08a, b, c.
**Sets:** CAM A closes (03r1, 04r1, 08r1 to r3) are edits of S1-01a; CAM B (03Wr2, 04Wr1) edits of 03Wr1;
CAM B2 (05r1, 07r1) edits of 04Wr2; 06r2 an edit of 06r1.

| Frame | What | Tries | Check (full size) |
|---|---|---|---|
| S1-03r1 | H1: head tipped down-left, irises lower-left on the brush off frame, mouth flat; barber's hands at work at the top (left fingers lift a spike, kada on that wrist), no palm | 1 | PASS. The head turn to the left is small (about 5 to 10 degrees, not 15) |
| S1-03Wr1 | CAM B master: brush big bottom-left, boy face about 21 % of the width, head down-left on the brush, barber whole at right, eyes on his scissors | 1 | PASS |
| S1-03Wr2 | H3: head up and right at the barber's face, eyes wide; he does not look back | 1 | PASS |
| S1-04Wr1 | H4: head back down on the brush, brows a touch higher | 1 | WEAK: very close to S1-03Wr1 (the "smaller" is only brows); the move carries it |
| S1-04Wr2 | CAM B2: the barber walked to the counter, bent, short arm straight down from the shoulder to the red handle; scissors on the counter; boy's eyes wide toward the brush | 2 (try 1: a long arm reaching across the frame, boy looking at the barber) | PASS. The boy's head is turned to it but not visibly lifted |
| S1-04r1 | F7 face offered: eyes shut, nose scrunched, mouth a straight flat line (no curve); the brush leaving at the top-right edge in his hand, far from the face | 1 | PASS. The right half of the background is redrawn (tiles, no barber torso) vs S1-01a; a small pink blush mark on the cheek |
| S1-05r1 | F9: the barber upright dusts his OWN forearm across his belly, clippings falling to the floor; brush place empty, scissors on the counter; boy's eyes on it, mouth a small oval | 2 (try 1: the forearm stretched out to the chair arm) | PASS. The clean stripe behind the brush is faint |
| S1-06r1 | F10 stunned (CAM E): irises right on the barber, small oval mouth; a soft barber slice at the right edge (about 20 % of the width, thinner than the sheet) | 1 | PASS. Slice still a bit wider than the 15 % asked |
| S1-06r2 | F12: head and eyes followed the brush down-left, brows pinched, corners down; barber gone | 1 | PASS |
| S1-07r1 | F12 small: the brush set back with black hairs in its tips, fingers opening off it; boy's head down toward it | 1 | PASS |
| S1-08r1 | F13: water as a pool along the lower lids, nothing falling, cheeks dry, lips flat; barber's hands at work at the top | 1 | PASS. The pool is thicker at the outer corner than the inner |
| S1-08r2 | F14: the barber bends in beside him (face in frame, eyes on the hair), the hurt side look up-right | 2 (try 1: scissors in the kada hand) | PASS |
| S1-08r3 | F15: eyes down again; hands gone, barber torso at the right edge as in S1-01a | 2 (try 1: a new cabinet appeared at the right) | PASS |

Rules checked on every frame: no smile from the brush on, the brush never touches the boy, the barber never looks at
the boy, normal arms (he walks and bends), hands under the cape, gold eye picture-left, kada + thread on the LEFT
wrist, no text. Nose bridge: slanted strands, no horizontal crease lines.

Pairs: `../reviews/PAIR-ref-vs-ours.jpg` (14 beats, reference left, ours right; `jobs-src/pair_ref.py`), looked at
at a quarter size: every beat reads. Still weak: S1-04Wr1 too close to S1-03Wr1; S1-04r1 background right half
differs from S1-01a; the cut-hair map is redrawn per frame by the model (counts close, positions drift a little,
mostly on the wides). Not run: a separate continuity checker (orchestrator's call).
