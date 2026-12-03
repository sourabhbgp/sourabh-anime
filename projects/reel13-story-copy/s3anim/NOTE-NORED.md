# No red on the crying boy (Sourabh 2026-12-02): files changed under you

Sourabh: tears only when the boy cries, no red rims, no red under the eyes, no blush on the cheeks or nose
(S456-DECISIONS.md "Changes"). S3-04a had no red and is unchanged. S3-04b (the wet smiling face) had a soft pink blush
on both cheeks and the nose bridge; it is removed. Lines, lids, lashes, irises, the wet eyes and the tear pools are
pixel-identical; only skin colour on the cheeks changed (max 16 levels), inside x 203-576, y 918-1064.

Changed (originals in `art/s6/edits/pre-nored/`):
- `board/frames/S3-04b.png` (the 04b plate)
- `s3anim/shots/04/b-closed-plate.png`, `b-half-plate.png`, `b-open-aa.png`, `b-open-ee.png`, `b-open-plate.png`,
  `b-open-slight.png` (the same colour field on each, so plate and drawings still match outside the eye and mouth zones)
- `s3anim/work-b/out04/b-half.png`, `b-closed.png` (the eye-zone crop edits), so a re-run of
  `work-b/tools/s04.py build` stays free of red
Not changed: every `a-*` drawing, the mouth edits, `seq.json`, timings. The HD copies (`s3anim/hd/04/b-*-hd.png`,
`hd/frames/S3-04b-hd.png`) are stale; `build.py` re-upscales them on the next build (source newer than the HD file).
Made by `art/s6/nored_paste.py` (re-runnable from the originals).
