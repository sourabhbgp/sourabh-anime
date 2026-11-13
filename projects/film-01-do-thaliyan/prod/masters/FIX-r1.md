# Fix round 1: Scene 1 set masters

Fixer, 2026-11-13. 19 failed items worked, 24 Codex images (17 + 5 + 1 + 1), weekly limit still 6.0%. Old versions
in `old-r1/`, every raw edit and reference crop in `fix-r1/`, jobs in `jobs-fix1.json` to `jobs-fix4.json` (built by
`make_fix1.py`), register and paste-back helper `fix_tools.py` (needs `.venv-parler/bin/python`). Not checked by a
checker yet: this is the drawer's self-check only. Every final file was opened at full size.

## Cause fixes
- WIDE-N went only to the one edit that needed the post (DOOR-N). Redraws got the board panel and the LOOK style
  ref only (LOW-N also a door-and-bulb CROP of WIDE-N for the look). Every redraw prompt lists what is NOT in the
  picture and says the panel is for camera only.
- Edits: master attached first, "change ONLY ...", then only the changed box is pasted back on the old master
  (feathered), so the rest stays pixel-identical.
- Lota and ring decisions are written into `board/STAGE-SHEET.md` (three lines under Lota) and into
  `board/build_prompts.py` (the sheet's source; builder not re-run).

## Per item
| Id | What was done | Images |
|---|---|---|
| DOOR-N | Plate removed (edit). Post added (edit, WIDE-N as second ref): it landed ON his mat, so a third edit shortened his mat from the left; the post now stands on bare cement | 3 |
| DOOR-M | Redone from the fixed DOOR-N: empty plate at the right end, lota in front, post, door shut. A ring edit failed (plate moved, lota off the mat) and was dropped | 2 |
| LOW-N | Redrawn: low camera at the threshold, open dark doorway, bulb, one post on cement at the far end, bare mat corner bottom left, no plate or lota | 1 |
| TOP-N | Lota moved to the top right corner of his mat (edit). Jamb removed, flat floor and wall foot to the right edge (edit). Both pasted on the old master | 2 |
| TOP-M | Redone from the fixed TOP-N: plate at the right end of his mat, lota below it, ring above it where the night lota stands | 1 |
| LAP-N | One edit: lota removed, maroon flowers all over the saree (colour sheet as second ref). Hands and bangles unchanged | 1 |
| FACE-N | Redrawn with NO board panel (the panel carries her face and a fence): blurred night, soft leaves top left, warm glow at the right edge | 1 |
| POV-M | Lota moved to picture left of the plate on the mat (edit). The ring came out on the cement, so a second edit removed it | 2 |
| HIGH-N | One edit: lota behind the plate (wall side), door leaf now mid-rail with ring as DOOR-N. Pasted box only | 1 |
| HAND-N | Lota pulled toward the camera: it stands behind the plate's far rim, no part on bare cement. Pasted box only | 1 |
| HAND-M | One edit on the old HAND-M: cement ring removed, lota empty inside, ring arc on the mat's back strip behind the plate | 1 |
| BULB-N | One edit: cone shadow removed, door frame corner with dark open doorway added lower right. Resized to 1672x941 (was 940) | 1 |
| DOG-N | Redrawn: lane, far street light, straw stack, bamboo. No house | 1 |
| LATCH-N | Chain removed, iron plate with an empty staple kept | 1 |
| ROOSTER | Redrawn (not cropped: the crop would be 60% resolution): neem, stack, bamboo, sun. No house | 1 |
| PUMP | One edit: far padlocked cluster painted out, no water from the spout | 1 |
| ARRIVE | Crop only: 3 px top, 2 px bottom (a dark line there too), back to 1672x941 | 0 |
| WHEEL | Lota moved in front of the plate, old ring removed (edit). A stray ring on the wall foot patched locally from the strip beside it | 1 |
| OTS | Shoulder and gamchha removed, lota in front of the plate (edit). The lota stood on cement, so a second edit put it on the mat | 2 |
| P2-M | Not failed: resized 1671 to 1672 and nudged 2 px onto P2-N | 0 |

All five morning plates now match their night master: same size, residual shift 0 px (measured on outlines).

## Open, for the main session (RED)
1. **Wet ring not visible in DOOR-M, WHEEL, OTS, POV-M.** In these low cameras the plate fills the mat's depth and
   covers the spot where the lota stood, so a ring "on the mat between plate and wall" is hidden. I removed every
   ring that was on cement and did not invent one elsewhere. The ring shows in TOP-M and P2-M, and as an arc at
   the mat's back binding in HAND-M (close to the edge: check it). DOOR-M is a second fail on the ring: the next
   step is a different method (a redraw with the plate nearer the front), not another edit.
2. **DOOR-N and DOOR-M: his mat is now about two thirds the length of hers.** The drawing had no room for the
   post left of the mat. If that reads wrong, redraw the DOOR pair.
3. **HAND-M lota stays front left of the plate**, not straight in front: straight in front it would cover the
   empty plate, which is the point of S1-32.
4. **POV-N (passed) has its lota on the cement just past the mat edge.** Not touched, but it breaks "on his mat".
5. **LOW-N:** the camera is low but not steeply looking up; her mat corner sits about two steps left of the door.
6. Stage sheet still says "small steel lota" in the Plate places line; the look is brass. Not changed.

## Round 2

Fixer, 2026-11-13, after the re-check in `check-masters.md`. 5 items, 7 Codex images, weekly limit still 6.0%.
Round 1 versions of the touched files are in `old-r2/`, raw outputs in `fix-r2/`, jobs in `jobs-fix5.json` to
`jobs-fix9.json`. Self-check only; every final file opened at full size.

| Id | What was done | Images |
|---|---|---|
| DOOR-N | Method switched: redrawn fresh (WIDE-N, style ref and the door crop as refs). Two full-length mats of equal size, post on bare cement left of his mat, her mat bare, lota on his mat at the plate end on the wall side, door closed, no plate | 1 |
| DOOR-M | Morning edit of the new DOOR-N: empty plate at the right end of his mat, door shut. The lota came out LEFT of the plate, so one edit moved it straight in front, base inside the front binding. No ring visible (the plate covers the spot) | 2 |
| HAND-M | Code only: the ring arc is replaced by the binding and cement 160 px to its left. Changed area 1259,583 to 1420,615. Lota stays front left; `board/STAGE-SHEET.md` line 15 (and `board/build_prompts.py`) now says so for HAND, with no ring | 0 |
| WHEEL | Code only (`fix-r2/wheel_lift.py`): the lota's own pixels lifted 12 px, the uncovered binding and cement filled from the same rows beside it. Base is now on the mat. Changed area 878,602 to 955,696 | 0 |
| POV-N | The lota could not be pulled onto the mat: the plate itself hangs over the mat's far edge, so there was no mat behind it. Instead the mat's far edge was moved a small step back, so the lota stands on the mat and the post stays on bare cement. Three edits: 1 lota still behind the binding, 2 mat reached under the post, 3 kept. Only the corner 1102,697 to 1671,806 pasted on the old master | 3 |
| POV-M | Did NOT line up with the new POV-N corner (the mat edge moved), so it was redone as a morning edit of the new POV-N: empty plate, lota picture left of the plate on the mat, post on cement | 1 |

All five night and morning pairs: both 1672x941, residual shift 0 px.

Open:
1. POV-N took three generated edits (the first two I rejected myself, the checker has seen none of them). If the
   corner fails again, redraw the POV pair.
2. POV-M is a new drawing of the morning light, not the round 1 file the checker passed: check it in full.
3. WHEEL at 6x shows a small bite on the lota's right side where the plate rim meets it, and its rim now overlaps
   the wall foot by a few px. Not visible at full size.
4. Still not done: V-FACE is 1673x940; line 12 of the stage sheet says "small steel lota".

## Round 3

Fixer, 2026-11-13, after "Re-check 2". 1 item, 1 Codex image, weekly limit still 6.0%. The round 2 file is in
`old-r3/`, the raw output and the set crop in `fix-r3/`, the job in `jobs-fix10.json`. Self-check only, opened at
full size and at 4x on the props.

| Id | What was done | Images |
|---|---|---|
| WHEEL | Method switched: redrawn fresh, no edit and no pixel work. Refs: board panel S1-35-P1 (camera only), LOOK-B-morning (style), a crop of DOOR-M (the set). Morning, low camera in the lane, step, his full mat and the start of her mat, wall, post near the left edge on bare cement, gap with bamboo, stack and padlocked hut, weak bulb top right, no door, no bicycle, no people. Empty clean steel plate at the right end of his mat; empty brass lota with its whole base on the weave, inside the front binding; clean outlines, no ring | 1 |

Open:
1. The lota overlaps the LEFT end of the plate's near rim, not its middle: it reads as in front, a little to the
   seat side, the same place the checker accepted in the round 2 WHEEL. If "straight in front" is needed, redraw.
2. WHEEL is a new drawing, so it no longer shares pixels with any earlier WHEEL layer; nothing else used it yet.
