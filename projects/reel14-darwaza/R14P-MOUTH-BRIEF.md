# Darwaza r14p: MOUTHS at full size, whole reel (Sourabh 2026-12-09, after r14o)

Worker agent. Never call the advisor. No em-dashes. Read `R14M-COMMON.md` (fixer rules) and `video/r14o/R14O-REPORT.md`
(what r14o did, its tools in `video/r14o/build/`, splice `video/r14o/splice_r14o.py`). BASE = `video/r14o/darwaza-r14o.mp4`
(4019 f). Skills: reel-expression, reel-qa. FIX ONLY MOUTH/FACE AREAS. No length change, sound untouched.

## What Sourabh saw (zoomed in on r14o) and the orchestrator confirmed at 1:1
- His crying close (r14o ~3292-3316): the mouth is TWO mouths joined: the left half a squeezed crease, the right half an
  open lip with teeth, with a visible vertical cut between them. See `reviews/r14o/mouth-crops-3250-3360.png`.
- Her finger line (r14o 3360-3510): on many frames a SECOND lip line shows at the left mouth corner (the base drawing's
  old mouth corner left under the pasted mouth), and some lips do not meet the face's own lines. See
  `reviews/r14o/mouth-crops-3360-3510.png` (row 1 frames 2-7, row 2 frames 1-2, row 3 frames 2-4).
Cause: mouth patches pasted on the base without removing the base mouth, cut by a box, mixed from two drawings.

## Do
1. SWEEP: every talking or mouth-changing frame in the whole reel (both characters, every scene). For each shot make a
   mouth crop sheet at 1:1 or larger (about 240x130 around the mouth, every frame or every 2nd), and list every frame
   with: a seam or box edge, a doubled or broken lip line, two mouths joined, a mouth not meeting the cheek/chin lines,
   colour or line weight that differs from the face, a mouth off-centre or the wrong size for the face.
2. FIX each bad mouth properly: each mouth shape is ONE complete drawing of the whole lower face area (corners, chin
   crease, cheek folds) on the locked head, so nothing of the old mouth remains; same line weight and colour as the
   face; feathered into skin only, never across a line. Redraw from scratch (Codex in-place on the locked head, as the
   reel's mouth sets were made) where a shape is wrong; never patch two mouths together. Keep the lip-sync chart
   (closed on m/b/p, mid, open) that r14o set; only the drawings change.
3. CHECK: after the fix, the same 1:1 crop sheets for every changed shot, every frame. Save them as
   `reviews/r14p/mouths-<shot>.png`. Verify outside the changed boxes nothing changed (as in r14o).
4. Splice into `video/r14p/darwaza-r14p.mp4` (+ `~/Desktop/darwaza-r14p.mp4`), report `video/r14p/R14P-REPORT.md`
   (sweep list: shot, frames, defect, fixed how; crop sheet paths). Reply with only the report path.
