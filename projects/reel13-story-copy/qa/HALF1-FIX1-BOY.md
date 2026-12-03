# First half fix round 1: Part BOY (Scene 3 shots 04, 05, 06), 2026-12-02

Drawings only, no render (MAA+BUILD renders). Audio and timing unchanged (shot bounds and lines as `timing-s3.json`).
Codex was congested (about 40 image calls running at once across agents; many 600 s timeouts), so the edits took
several retries; 12 Codex face-crop edits used in the end (`s3anim/work-b/fix1/`, jobs in `jobs.py`).

| Issue | Status | How |
|---|---|---|
| VISUAL #1 tears must read at phone size | DONE | New wet eye zone (Codex edit of the wet 04a crop, `fix1/w2-open.png`): a bright pooled water line along both lower lids, a second big catch light, wet clumped lashes, no red. Matching half, closed and tear versions. Pasted only in the eye zone on every wet drawing; dry->wet fill 13.2-14.5 kept. Checked at 1/4 scale (`fix1/phone.py`): the water band reads clearly. |
| VISUAL #1 forced smile, not a happy grin | DONE | The smile is now drawn on the SAME sad 04a face (worried brows, wet eyes): a small pressed closed smile (`fs-closed`) and talking shapes inside it (`fs-slight`, `fs-aa`, `fs-ee`), clearly smaller than the old 04b grin. The 04b smiling plate is no longer used by the shot, which also removes the cheek/brow jump at the face change. |
| Brief: one tear at the edge ready to fall on "Sach mein" | DONE | `w2-tear`: a drop on the outer end of the picture-left lower lid, appearing out of the blink at 16.35-16.5, held from 16.6 to the cut (never falls). |
| VISUAL #2 eyes close with the mouth flat, smile only after they open | DONE | half 14.85, closed 14.917 flat; swallow as a lip press (press2/press/press2) 14.983-15.2; half 15.2 and open 15.267 still flat; corners rise 15.333 (`fs-mid` in-between), forced smile 15.4, "Achha tha" 15.6. No smile while the eyes are shut. A throat/chin move for the swallow was NOT drawn (lip press only). |
| VISUAL #3 S3-06 visible eye is his RIGHT eye = gold | DONE | `fix1/gold06.py`: luminance-to-colour table from the gold iris in S3-05a, applied inside the iris ellipse only (asserted), plate `board/frames/S3-06a.png` and all 13 `shots/06` drawings (half-closed: iris under the lid only; closed: untouched). Originals in `art/s3/edits/pre-gold06/`. The script recolours the current file in place and skips an eye that is already gold, so MAA+BUILD can run it last after redrawing the touch (`out/BOY-06-GOLD.md`). |
| VISUAL #4 / TECH #9 lip sync through "Thank you, Mummy" | DONE | Re-charted from the stem (20 ms bands): Tha aa 17.867, nk slight 18.033, you o2 18.167, M closed 18.367, u aa 18.467, mm closed 18.533, my ee2 18.633, tail 18.8, closed 18.867. New bigger 'you' (o2) and 'ee' (ee2) mouths so they read on a phone. |
| VISUAL #7 S3-05 opens on a smug half-lid blink | DONE | Blink dropped; eyes open from the first frame (no time for a blink after the line: it ends 18.9, cut 19.05). |
| TECH #6 S3-04 small mouths, "Mummy" closed | DONE | Taller sad "aa" (`a-aa2`); line 1 re-charted from the stem with an open on "Mu-" (o 14.4), closed on M and mm, b of "baat" closed 13.867. |
| TECH #7 "Sach mein" one open for two syllables | DONE | Opens: S ee 16.6, a aa 16.7, ch ee 16.8, m closed 16.9, -ein ee 16.967, n slight 17.067, closed 17.133. |
| VISUAL pace note (+0.5 s before "Achha tha") | NOT DONE | Brief: keep audio and timing. Instead the eyes reopen earlier (15.267) so the wet eyes and the forced smile are seen together for about 0.33 s before he speaks. |
| TECH #8 Maa's hands release in S3-05 | NOT MINE | Maa's hands (MAA+BUILD). `s05.py` builds the hands track (`HANDS`) separately from the face, so in-betweens can be added there; I did not change the hands. |
| VISUAL #14, #15 (S2-06 eye side, welling) | NOT DONE | Sourabh's call, S2 is approved. |

## Checks made
- Every new drawing asserted pixel-identical (max diff 1) outside the eye, brow, mouth and tear zones (head locked).
- Full-size zooms of every new mouth: no ghost line, no paste edge; full-size eye zone: no seam, no red, hair over the
  eye kept.
- Phone-size strips (1080 -> 270) of 04 and 05 key drawings and a contact sheet of each shot's plate-size preview
  with the mix (`work-b/preview/fix1-04.mp4`, `fix1-05.mp4`).
- Gold iris: brown->gold check by colour ratio; the closed-eye drawing untouched.

## Files
- `s3anim/work-b/tools/s04.py` (rewritten), `s05.py`, `s05face.py` (bigger mouths, new chart, no blink); originals in
  `work-b/fix1/*.orig.py`, old seqs in `work-b/fix1/seq0*.orig.json`.
- `s3anim/shots/04/` (36 drawings, 48 entries), `shots/05/` (8 drawings, 13 entries), `shots/06/*.png` (iris only),
  `board/frames/S3-06a.png` (iris only).
