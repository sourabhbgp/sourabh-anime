# S1-32 (HAND-M, the drop, 36 f)

Start 2026-11-13 20:21. End 2026-11-13 20:45. Output `render/cuts/S1-32.mp4` (1920x1080, 24 fps, 36 f). cutcheck: PASS every row
(`cutcheck.txt`). Build: `prep.py` (plates and templates for S1-27, S1-28, S1-32), `build.py --render`.

## Images: 1 used, budget 1. Codex quota 12%
| # | File | What | Used |
|---|---|---|---|
| 1 | `drop-sheet-raw.png` | 2x2 sheet of the master crop (720,560)-(920,760): rest (kept), swollen, stretched, gone + bead | yes, cells 2 to 4 |

## Method per moving part
- Focus: the drop letting go at f21. KEY: ONE fixed feathered mask (the card box 770,590,100,130 master); state 1 = the plate's
  painted drop (no layer), s2 f14, s3 f18, s4 f21 to f35. Each cell registered on the plate outside the box (under 1.5 px)
  and tone matched; lota outline and shine hold through the mask.
- CAM: push 1.00 to 1.06, linear, about the lota lip (815, 640): the lip stays put on screen.
- Kit (code): leaf shadows = a soft multiply copy of the plate's own sun patches on the wall and floor, drifting 12,5 plate px
  (as S1-29 dapple); one glint on the plate's near rim (opacity up f6 to f12, out by f20).

## Eye check (10 questions, `chk-crops.jpg` 1:1 at f0 13 14 18 21 35, `chk-glint.jpg`, `chk-strip.jpg`)
1 n/a. 2 n/a (nobody). 3 pass (brass lota empty, left of the plate; plate empty; no ring). 4 n/a. 5 pass (no hand, no wet
ring, no new drop elsewhere). 6 pass. 7 n/a. 8 n/a. 9 pass. 10 pass (gate 0 px).

## Open issues
1. In s4 the bead sits on the lota's outline at its shoulder (picture-right), with a faint wet trail: as the card.
