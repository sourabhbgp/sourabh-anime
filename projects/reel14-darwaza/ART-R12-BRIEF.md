# Reel 14 Darwaza r12: the motion plan's new drawings (in-betweens and patches), then STOP

Never call the advisor. Time box 90 min. One full-size look per drawing, at most ONE fix each, no review agents, no
build. Load `reel-art`, `reel-expression`, `hand-action`, `continuity-check`. Sourabh said "do all the fixes" (2026-12-08):
these are small in-betweens of APPROVED frames, so they need no new refs. Method: in-place Codex edits on the LOCKED
approved plate (`scripts/codex_image.py`, the frame as image 1), only what the id says changes, then paste back only the
changed region with one feathered mask so everything else stays pixel-identical and registered (ECC < 1 px). Never a
redraw of the whole frame. Faces LIGHT, no red; under-eye soft warm-brown, never black lines; his tears allowed in
scene 10 only.
`board/konte.json` is shared: re-read before every write, add only your ids, tmp + rename. Put each new drawing in
`board/frames/<id>.png` as needs_approval and ALSO copy it to `video/r12/art/<id>.png` (the builder reads that folder).

## Draw (from `reviews/r11/motion-plan.md` section 2: read each row first)
1. `S2-02d-sq` (#8 hug): "the squeeze": her arms tighten round him, his head tucks into her neck, both eyes shut. Plate S2-02d.
2. `S3-02f-br` (#15): a breath: shoulders and open arms about 1 % up. Plate S3-02f. Whole-drawing pair.
3. `S3-03c-cu-bl` (#18): her eyes closed (a blink patch) on the locked head. Plate S3-03c-cu.
4. `S3-05bc` (#22): in-between of S3-05b-cu > S3-05c-cu: half smile, eyes dropping; plus `S3-05bc-bl` its blink patch.
5. `S8-02-th` (#41): her thumb wipes the dust off one shoe's toe (`hand-action`: one small contact move, the other hand
   still, the shoes and face locked). Plate S8-02.
6. `S10-03-bl` (#57): his blink patch. Plate S10-03.
7. `S10-14b-sob` (#67): his back and shoulders lifted (a sob) and `S10-14b-hands`: her hands lifting halfway. Plate S10-14b.
8. `S10-15-w1`, `S10-15-w2` (#68): the pallu at two points along his cheek (one locked plate, in-place edits, one shared
   shoulder; her hand holds the pallu). Plate S10-15.
9. `S10-17-sob` (#70): his shoulders lifted (a sob). Plate S10-17.
Optional only if time is left: `S2-01-bnc` (#5, heels up).
Make one sheet `board/reviews/r12-art.png` (each new drawing next to its plate, 360 px, labelled). Reply: the sheet
path, the ids done, any that failed. STOP.
