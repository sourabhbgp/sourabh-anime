# Brief: ARM B fixer, S1-29 round 1 (one-image key-frame sequence: it won the A/B on cost and staging)

Repo `/Users/sourabh/Desktop/sourabh-anime`, project `projects/film-01-do-thaliyan/`. Do not commit. Do NOT call the
advisor tool. Do NOT start other agents. No em-dashes. Never `rm` a variable, relative or glob path; delete only
literal paths under `/tmp/`. Load `reel-art` and `continuity-check`.

Read `prod/cuts/check-S1-29-AB.md` (B rows, side-by-side table), `prod/cuts/S1-29-B/NOTES.md` and its files, the
UPDATED card `prod/cards/S1-29.md` (the leaf may now cover her while it opens; sill at master y 682 to 687),
`prod/lib/METHOD.md`. Work only in `prod/cuts/S1-29-B/`, `video/s1-prod/s1-29-B/`, render `render/cuts/S1-29-B.mp4`.

Fix:
1. **Sharpness** (A was clearly sharper: B's figure was drawn at 0.98x master, border motifs blobs, face muddy).
   Redraw the sequence so every cell gives her at about 1.4x master or more: fewer cells per image, or a crop around
   the doorway as the key so the cells are larger. Same one-image principle: all states from ONE key in ONE image.
   Pre-fill cells with the empty set. Budget 1 image, 1 extra allowed with a line in NOTES.
2. **B1** two picture-right hands and the flat board forearm at f17 to f19 and f24 to f26: one hand only, on the
   free edge, forearm drawn round, then the arm drops.
3. **B2** pasted hand patch box on the saree: cut patches to the outline, feathered; better, no separate hand patch.
4. Keep what the check liked: the staging (door opened by her hand, she never travels), the bigger step, head tip
   with the eyes not dropping to the mats. Open at f31 as the card says.

Gate `cutcheck.py` (the picture wins if they disagree, say so), eye check on 1:1 crops plus one strip. Add "Round 1"
to `prod/cuts/S1-29-B/NOTES.md` (images, minutes). Print `FIXB DONE`.
