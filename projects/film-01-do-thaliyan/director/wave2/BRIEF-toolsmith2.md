# Brief: TOOLSMITH round 2, fix the library, gate and METHOD after the S1-29 pilot (code and text only)

Repo `/Users/sourabh/Desktop/sourabh-anime`, project `projects/film-01-do-thaliyan/`. Do not commit. Do NOT call the
advisor tool. Do NOT start other agents. No em-dashes. Never `rm` a variable, relative or glob path; delete only
literal paths under `/tmp/s1lib/`. No images are made.

The pipeline pilot S1-29 passed `cutcheck.py` on every row, yet the fresh checker failed it on 6 items
(`prod/cuts/check-S1-29.md`). The builder listed 10 method gaps (`prod/cuts/S1-29/NOTES.md`, section "What in
METHOD.md did not work"). Read both, then `prod/lib/` (s1lib.py, s1comp.py, cutcheck.py, METHOD.md, TESTS.md).

## Fix (keep it short; do not rewrite what works)
1. `L.pose`: a `crop=` argument (crop box in master px in, plate-px layer out) and a `matte=` argument (an outside
   matte). `prod/lib/py` loads rembg the way `prod/cuts/g2/rb.py` does (`uv run --with "rembg[cpu]"`, model already in
   ~/.rembg/models, no new download): `matte()` tries rembg first, then the difference matte.
2. Matte edge decontamination: a function that removes the old background colour from soft edge pixels (the brown
   halo around her hair on a dark room, check row 6); `pose` calls it.
3. Tone: `L.tone` must be able to match the inside of an exclude box from a named reference region (gap 10).
4. Gate:
   - the "planned swaps" floor scales with the figure's size on screen, so a real head tip on a 520 px figure counts;
   - layers with `scale` or `slide` are checked, and a sliding multiply layer does not remove its whole box from
     "plate outside mattes" (measure under it instead);
   - a new row, **print**: for every figure layer, consecutive drawings of the same character (any layer, including
     a door or sheet layer that contains the figure) must share the held line art unless marked `"free"`; the S1-29
     door states L3 to L6 plus the base at f31 must FAIL this row (five prints in 12 frames). Prove it on the S1-29
     render and spec, and prove all 22 wave 1 cuts still pass.
5. METHOD.md, add these rules (short):
   - A figure is NEVER inside another object's sheet cells. Layer order carries the overlap: empty plate, then the
     ONE base figure layer, then the moving object's layer (door leaf states drawn on the empty set, alpha only on the
     leaf). A hand touching the object is a part edit of the base.
   - A pose where the whole figure only moves or grows is a layer transform, never an image. Images only for parts
     that change shape (head, arm, feet and hem for a step).
   - A step is a part edit (one foot ahead, hem over it, weight frame with a small head dip), never a slide of the
     whole figure in held positions (that reads as a glide; the even beat is the "stairs" PRODUCTION section 0 forbids).
   - Measure the figure height against the card BEFORE any dependent image; write "head top at y, feet at y" into
     every later prompt.
   - Every figure stands ON something: contact with the floor line, a floor that reads under the feet.
   - The card names where each empty state comes from (open door room etc.).
   - Pre-fill every in-between sheet's cells with the empty set (registration held to 2 px on S1-29).
   - When the gate and the picture disagree, the picture wins: tell the orchestrator, do not change the cut to suit
     the gate.
6. Update TESTS.md with the new numbers. Print `TOOLSMITH2 DONE` with what changed and the test lines.
