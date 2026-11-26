# Board fix v2 notes (2026-11-27)

Brief: `../FIX-BRIEF-BOARD-v2.md` (from `reviews/qa-tech-step1-v1.md` and `reviews/qa-visual-step1-v1.md`).
Jobs: `jobs-fix-v2.json`, `jobs-fix-v2b.json` (12 Codex images; weekly limit 14 %, unchanged). Every frame checked at
full size: gold eye, hands and fingers, left/right, props, light. Edits were composited onto the original frame
(feathered mask), so everything outside the change is pixel-identical to the frame before (diff 0 outside the mask).

## Geography decision: Mummy enters S1-16 from picture-RIGHT, not LEFT (deviation from the brief)

The brief said: him at the right side of the doorway by the door leaf (done), Mummy arriving from the LEFT. Checked
against 17 and 18: those cameras also face the bedroom doorway, with him picture-LEFT and her picture-RIGHT. If she came
from the left in 16 she would stand on his left; the cut to 17 would swap them again, and 17 and 18 (17 approved, 18
liked except for the crop) would both need mirrored redraws. With her entering from picture-right (the board's original
night geography, `BOARD-NOTES.md`) she ends on his right, so **16 > 17 > 18 keep the same sides: 17 needs no redraw,
18 keeps its sides (no mirror)**. If you still want her from the left, 16, 17 and 18 all need redrawing.

## Frames

| Frame | What changed | Method | Check |
|---|---|---|---|
| S1-11 | Redrawn from S1-08: side table at the sofa's LEFT end (plate, glass, black phone face-down, lenses up), Mummy on the left seat next to it, leaning in, her RIGHT hand frozen just above the plate, head turned to him, brows up, lips pressed (caught). Boy picture-RIGHT, three-quarter facing left, stern, RIGHT palm out "stop", LEFT fist on hip, glasses up on his hair | new image, S1-08 as image 1 | gold eye picture-left; her hand 5 digits, thumb toward her body; his palm and fist right; no line cross with 08. Weak: the biscuits are round brown lumps (as in S1-08), while 09m/09n show flat dotted biscuits; small at this size |
| S1-16 | Boy now at the RIGHT side of the doorway, beside the door leaf (hinged on the right jamb, open into the room), both hands on its free edge, looking up to picture-right, worried. Mummy walks in from picture-right along the wall, smiling down at him | new image (S0-bedroom, S0-boy, S0-mummy, S1-17 as light/look ref) | matches S1-15 (leaf side) and 17/18 (sides); gold eye picture-left; her hand curled, bangle on; night light as 17 |
| S1-16b | New close shot: his head and shoulders at the door edge (edge picture-right of his face), both small hands on it, looking up to picture-right at Mummy off frame, brows up, lower lip out, mouth a little open | new image, crop of the new S1-16 as image 1 | gold eye picture-left; fingers over the edge (thumbs behind); warm lamp light as he has in 16 (he is inside the lit doorway, so no blue on his face) |
| S1-17 | unchanged | | sides agree with the new 16 (see above) |
| S1-18 | Wider: Mummy's whole face in frame, face about 19 % from the right edge, bun about 5 %; boy still left, hand rubbing his head, tugging his hem, shy smile; her hands on her knee | the old frame shrunk to 78 % on a grey canvas, Codex filled and redrew the whole picture | gold eye picture-left; hands 5 each. Note: a full redraw, so the boy is a little smaller and his drawing differs slightly from v1; no mirror needed |
| S1-12 | Held-in laugh: lips pressed tight and wobbly, cheeks puffed, eyes half squeezed but open, brows lifted and relaxed, shoulders up a touch | edit of S1-12 (2 tries, picked the second; first read as a soft sheepish smile) | head outline and hair registered with v1 (only the eyes, brows, mouth and cheeks moved). The shoulders and stole moved, so for the step-2 face swap paste only the face, or dissolve the whole drawing |
| S1-09m | NEW, merges 09+10: the S1-10 camera and plate, her RIGHT arm in from the right edge, hand flat on the black phone laying it face-down at its spot | edit of S1-10, arm pasted onto a clean plate | 4 fingers + thumb on the near side; phone, plate, glass, plant identical to 09n |
| S1-09n | NEW: the same plate, her hand reaching toward the biscuit plate, phone stays down | = S1-10 exactly (it is that drawing on that plate) | identical room to 09m: the cut 09m > 09n is only the arm |
| plates/S1-09-plate.png | the empty table plate (no arm) for the step-2 hand move | edit of S1-10, pasted inside the arm zone only | room = S1-10 pixels outside the arm zone |
| S1-06 | Sunglasses now seen from behind: the back of the frame across his hair and the two temple arms running back to camera | edit, pasted in a box around his head | rest pixel-identical. Weak: the frame reads thinner (wire-like) than the chunky front view; soft foreground, fine at phone size |
| S1-01 | Face softened: brows neutral-up, a small proud closed smile, eyes still up at Papa | edit, pasted in a box around his face | rest pixel-identical; gold eye picture-left |
| S1-05a | NEW start pose, same camera as S1-05: sitting on the seat's front edge, hands on the cushion beside his hips, legs dangling (feet well above the floor), looking down, determined, glasses up | edit of S1-05, pasted on the changed region | chair and room pixel-identical to S1-05 outside the boy, so 05a > 05 is the slide; toes and fingers right |

## Board (konte.json)

New slots: S1-05a (first panel of cut S1-05), S1-09m and S1-09n (added to cut S1-09), S1-16b (added to cut S1-16).
Studio shows 31 slots. The old S1-09 and S1-10 frames are still in their cuts: they are superseded by 09m/09n once the
timing moves to one merged 09 shot (2.9 s), and can then be removed with the cut S1-10. S1-07 and S1-02 are untouched
(cutting them is a timing call, not in this brief).

## For step 2

- 05a > 05: slide on the chair-slide SFX (8.18). 09m > 09n: one plate, phone contact 16.86, reach 18.26; use
  `plates/S1-09-plate.png` for the in-between arm drawings (hand-action method).
- 16 > 16b: hold wide for "Kya hua boss?", cut to 16b for his plea.

## Round 3 (2026-11-27)

Jobs `jobs-fix-v3.json` (3 Codex edits, limit 14 %). Each pasted back with a feathered box; diff outside the box = 0.

| Frame | Change | Box |
|---|---|---|
| S1-08 | biscuits = the flat round dotted crackers of S1-09m/09n (crop of 09n as ref) | plate only (x 20-170, y 1060-1135) |
| S1-11 | same crackers; her frozen fingers above the plate untouched | plate only (x 10-195, y 1085-1165) |
| S1-12 | both eyes clearly open (half squeezed, iris and highlight visible), crow's feet and under-eye creases removed; the held-in laugh mouth and cheeks unchanged | eyes only (x 240-650, y 520-720) |
