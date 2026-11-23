# drawer2, v3 frames: the end (E1, E2, E3), 2026-11-22

Codex chats (one per section, sequence sheet first):
- E1 chat `01a202d7-4d0c-7472-91af-744e0b03b84e`: SEQ `work/v3/E1/SEQ.png`; E1-02a, E1-02b, E1-04, E1-01a (raw), E1-03a, E1-03b (raw), E1-03c (raw)
- E2 chat `01a202d7-4d0c-7a10-822b-eed6b4e0cd7c`: SEQ `work/v3/E2/SEQ.png`; E2-01a, E2-01b, E2-02
- E3 chat `01a202d7-4d0c-7b12-9be6-96b8b02663f8`: SEQ `work/v3/E3/SEQ.png`; E3-01a, E3-01b, E3-02a, E3-02b, E3-02c, E3-03a, E3-03b, E3-03b2 (raw), E3-03c, E3-03c2 (raw)
- E3-03a2 raw: a fresh chat `01a202ec-173e-72e2-94cb-31deb02f5490` (the resumed try turned the head)
- Job files: `work/v3/jobs-drawer2-*.json` (seq, p1 to p9). Weekly Codex quota after the run: 9%.

Method notes
- `edit_last` failed in the E3 chat ("only 0 images available"); edits there were done as resume + the a frame as image 1.
- Feature or limb changes inside a locked shot (E1-01a, E1-03b, E1-03c, E3-03a2, E3-03b2, E3-03c2): the Codex edit is
  `*-raw.png` in `work/v3/E*/`; only the changed box was pasted back feathered on the locked frame (registration 0,0,
  diff 0 outside the box). Helper: a 30-line numpy paste (box + ring registration).
- E3-03b and E3-03c are outpaints: the inner layer at half size on a grey canvas, fixed point her face (x 51%, y 33.5%),
  inner box x 25.5 to 75.5%, y 16.8 to 66.8% (canvases kept in `work/v3/E3/`). Codex redraws the inner part a little,
  so the build registers the layers by features as planned.

Fixed once (first try failed my check)
- E1-02a: first draw too wide, then the phone at his place; now a closer insert, the phone beside HER plate.
- E3-02a: the sweater stood above the chair rail (floating torso); now hung on the rail. Glasses made crooked.
- E3-02b: palms were up (offering); now palms down hovering over the shoulders.
- E2-02: the camera moved and the parcel grew, a bare shoulder; redrawn locked to E2-01a.
- E3-03a: gaze went to picture right; turned to picture left (the sweater).

Open (for Sourabh or the build)
- E1-01a and E1-03a/b/c are built on S3-07j, which is still to review: if S3-07j is redrawn, they need a redo.
- E1-01a's eye move is subtle (irises shift toward the camera); fine for the 8-frame paste, weak as a still.
- E1-03c: the hand lifts and reaches toward the door side more than toward the camera.
- E3-03c/E3-03c2 are outpaints of E3-03b (as the note says), so his plate sits where it was before the push in E3-03b2.
- Bindi: E1 frames keep S3-07j's bindi; E2/E3 follow the S0-mummy-hurt sheet (no bindi).

## Round 7 (QA stand-in), 2026-11-22
- E1-02a: Codex edit, pasted above the table only (y 0 to 812, table edge at 810): chair shoved back and turned, night.
  E1-02b: the old b's phone box pasted on the new a.
- E3-02a: outpainted 200 px at the bottom (now 941x1872); rows 0 to 1611 are v2 pixels, a 60-row blend into the new
  band. E3-02b/c: a's head, eyes and cracked glasses kept; the old b/c palms (box y 1060 to 1520) and mouths pasted.
- E3-03b, E3-03c: true outpaints. Codex always redraws and rescales the inner picture, so: outpaint, warp the result so
  its inner lines up (scale search), a "join the seams" edit pass (repeat until it keeps scale 1.0), then the exact inner
  (0.4995 scale, x 240-710, y 267-1102) pasted with a 40 px feather band inside the box edges and the outside colour-
  matched near the box. Tools: scratchpad `tools/nest.py`, `tools/nestblend.py`, `tools/paste2.py` (copy into scripts/
  if kept). E3-03b2 and E3-03c2: in-place limb edits pasted on b and c.
- E1-01a: S3-07j v2's glasses pasted (residual diff to S3-07j outside the eye box: 0).
- Open: the far door's foot (slips, his tipped parcel) lies inside the nested inner layers (a2's room), so E3-03c could
  not get the parcel without editing a2/b; the neglect is carried by the outside (dust film, webs, skirting dust).
  The 40 px feather band inside each box is the only place b and c differ from the layer inside them.

## QA r2 (round 8), 2026-11-22
- E3-03b: a2's foreground strip painted out (QA's box), seam joined, slips under the door (outside the box). His parcel
  left of the door is behind her head in this camera (and in c), so it cannot show without moving her.
- E3-03b2: rebuilt on b with a polygon matte (arm, hand, plate, drag line, lap area); a plain diff matte carried the old strip.
- E3-03c: true outpaint of the new b2; b2's own foreground sweater (the box's bottom-left corner) painted out, as for b.
  Outside redrawn to S0-hall-gone-master in four Codex passes (outpaint, seam/window fix, light blend, second sofa out).
  The stack right of the door and the plant are not in the inner layers (a2's room has the window wall right of the
  door), so they cannot appear in c without changing a2.
- E3-03c2: fresh in-place edit of the new c, pasted by polygon (old arm path + new arm + face).

## QA r3 (round 9), 2026-11-22
- Switched method: no limb mattes. b2 and c2 are each ONE clean Codex in-place edit of the fixed layer, pasted as one
  soft-edged rectangle (ring diff 5 to 7, no visible edge). c: one Codex edit for the outside, then `tools/seam.py`
  (box exact, outside corrected by a smooth low-frequency field from the box border so tones meet; 16 px band).
- Not done (QA optional): the ceiling rose stays without fan blades.
- QA r4: E3-03c2 hand redrawn from a 2.6x crop edit (work/v3/E3/hand-crop*.png), pasted x 80-250, y 820-1000.
- Polish r1: H-06a/b flakes out, H-06a glasses fall straight down (work/v3/H6/).
- Polish r2: E3-03a/a2 face matched to E3-02a (work/v3/P2/); new work frame anim/V3/step2/S3/edits/S3-A3-door-ajar.png (S3-A3b plate, door a hand's width open, box a few cm nearer the door; paste x 120-941, y 160-1520).
