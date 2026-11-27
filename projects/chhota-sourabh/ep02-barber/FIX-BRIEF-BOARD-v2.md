# Fix brief: ep 02 board round 2 (Sourabh's notes + my review + visual QA)

Do not call the advisor. You are the fixer. Board = `projects/chhota-sourabh/ep02-barber/board`. Follow
`studio/CONTRACT.md` (Fixing rejects). Load skills: `reel-art`, `reel-expression`, `continuity-check`, `hand-action`.
Read `reviews/QA-BOARD-VISUAL.md` and `reviews/ORCH-BOARD-REVIEW.md` for detail. Do NOT open `look-test/`.

## New rules from Sourabh (2026-11-27)
1. **The brush NEVER touches the boy**: not his face, neck, ear, nor his cape. A clear gap of at least a finger width
   (about 9 % of frame width) wherever it passes near him.
2. **Eye-lines**: both irises point at the object where it is drawn in that frame (pupil-line test).
3. **The barber's arms connect to his body**: every hand traceable through the forearm and the checked sleeve to the
   barber at picture-right, at the right size for the camera distance.

## Fix list (each as an edit of its current frame: frame as ref 1, plus master.png and S0-boy-barber.png for the boy,
S0-barber.png for arms, S0-brush.png for the brush; change only what is listed)

| Frame | Fix |
|---|---|
| S1-06a | Remove the panel from `board/konte.json` (Sourabh: the brush touches him). S1-06 keeps only S1-06b. In `SHOTS.md` and `STORY.md` rewrite beat S06 / story beat 7 so the brush never touches him: it passes near his face in the air (finger gap) on its way back to the counter, he leans his cheek toward it, it goes. No em-dashes |
| S1-01a and S1-08d (same picture, keep them byte-identical for the loop) | The tuft reads as a spider on his forehead. Redraw it as a small loose clump of straight cut hair strands clearly IN THE AIR above his nose (visible gap to the skin, tilted, a couple of loose strands), no blob |
| S1-03a | Sourabh: "looks down, not at the brush". Turn and tilt the head a little toward picture-left (toward the brush), push BOTH irises into the extreme lower-left corners, pupil line aimed at the brush dome bottom-left; longing face F5 |
| S1-04a | Sourabh: giant hand from the bottom-right corner, not connected. Redraw the barber's RIGHT hand at about 60 % of its current size, lifting the brush from the counter at lower-left; the checked half-sleeve cuff and forearm run back visibly to his body at picture-right (one continuous arm). Boy's irises on the brush. Left hand on the crown stays |
| S1-04b | The brush almost kisses his cheek. Move the brush right/away: a clear finger-width gap between the dome and his cheek. Keep F7 face |
| S1-05b | Brush dome overlaps his cape hem. Slide the barber's forearm, wrist and brush about 12 % of frame width to picture-right (or lower) so a visible gap clears the cape. Boy: both irises DOWN-right onto the forearm, mouth open (F9) |
| S1-05c | Brush tips touch the cape shoulder. Lift the brush about 8 % of frame height and move it picture-right so a gap shows. Keep the eyes (right, at the bristles) |
| S1-05a | If cheap: the barber's left arm reads as resting on the boy's lap; lower it so the chair arm edge is between, the hand not touching the cape |
| S1-08a | The wet shine reads as small tear streaks. Thin it to ONE thin shine line along each lower lash line, nothing below the lashes; cheeks dry |
| S1-08c | Heavier than F13 (lids lower, bigger shine). Use exactly S1-08a's lid height, brows, mouth and shine (after its fix); only the eyes look down at his chest |

On every frame you redraw: no horizontal crease lines across the nose bridge or forehead (they read as wrinkles or a
frown); the clippings are separate short strands at varied angles, as on C1. Gold eye on picture-left when he faces us.

## Check, then report
Every fixed frame at full size against the three rules and its line above. Up to 2 tries per frame. Run one
`codex_image.py` job file at a time on this board (with `--force`: Sourabh approved the refs in chat). Append a
"Round 2" section to `board/BOARD-NOTES.md` (frame: what changed, still weak). Reply with one line when done.
