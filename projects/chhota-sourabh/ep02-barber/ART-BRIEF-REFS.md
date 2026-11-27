# Art brief: ep 02 characters, props and places (refs only)

Do not call the advisor. You are the art agent. Draw ONLY the references for Sourabh's approval in Studio. No scene
frames: those are drawn after he approves every ref (the board gate enforces it; never use `--force`).

## Read first
- `projects/chhota-sourabh/ep02-barber/REFS-NEEDED.md` (what to draw, in words), `SHOTS.md` (cameras, light, hair
  map), `STORY.md`.
- Skills (load): `studio` and `studio/CONTRACT.md`, `reel-art`, `reel-expression`, `continuity-check`.
- `brand/characters/chhota-sourabh/README.md`: KC-6 is the boy; attach `master.png` (and `turnaround.png`) to every
  image of him. His RIGHT eye GOLD = on the LEFT of the picture when he faces us.
- Do NOT open or use `look-test/`: Sourabh rejected those drawings.

## Overrides on REFS-NEEDED.md (mine, follow these)
1. **The barber must not look like Papa.** Ep 01's Papa is also hand-only with a watch on the left wrist
   (`brand/characters/chhota-sourabh/papa.png`: look at it). The barber gets NO watch: a plain steel kada plus a thin
   red thread (kalava) on his LEFT wrist, nothing on the right. Pale blue small-check half-sleeve shirt as written.
   Forearms only lightly haired, so cut hair lying on his forearm reads clearly as cut hair.
2. **Hair on the boy's face:** strokes a third to half an eye long, irregular and curved, a few sticking out past the
   cheek and nose outline. Follow the updated hair map in `SHOTS.md`. Draw C1's front view at two densities in the
   same sheet if one does not settle "cut hair, not dirt" at phone size (check by shrinking it to 360 px wide).
3. Expression sheets (C2) wait: draw C1, C3, P1 to P4 and the places first. C2 only after Sourabh approves C1.

## Board
- Board = `projects/chhota-sourabh/ep02-barber/board`. Write its `konte.json`: first the refs cut `S0-REF`
  (`"refs": true`, `"secs": 0`, panels for C1, C3, P1, P3 (P2 and P4 may share one props sheet), PL-A, PL-B, PL-C,
  PL-D; `kind` character or place; image paths `frames/S0-<name>.png`; character sheets 16:9), then one cut per shot
  from `SHOTS.md` (ids S1-01... with `secs` and the action as the cut text, `"img": "frames/S1-NN.png"`), so Sourabh
  sees the whole board waiting behind the refs. Format: `studio/CONTRACT.md` and the top of
  `.claude/skills/rough-board/scripts/ekonte.py`.
- Studio must be running (`curl -s http://127.0.0.1:4747/api/health`); if not, say so in your report and stop: the
  orchestrator starts it.
- Draw with `scripts/codex_image.py --jobs <file>` with `"board"` set and `out` = the slot paths, parallel up to 6.
  Then `node studio/cli.mjs open projects/chhota-sourabh/ep02-barber/board`.
- Same anime style for places and characters (clean outlines, flat cel colour, one or two shade tones). No readable
  words anywhere in the shop.

## Check before you report
Every image at full size: gold eye side, five fingers on every hand, no face on the barber, cape covers the boy's
hands, no text, brush white bristles on a red handle. The C1 phone-size test written down honestly. Fix what fails
(up to 2 tries per image), then stop.

## Output
The refs in the board, and `board/REFS-NOTES.md` (each ref: what it shows, what is still weak). Time box about
60 minutes. Reply with one line when done.
