# Art brief: S3-07b EYES fix (worker "eyes07b", Opus, fresh). Never call the advisor. Do not commit.

Load `reel-expression`, `reel-art`, `studio`; follow `studio/CONTRACT.md` (board `projects/thoda-waqt-hi/board`).
Sourabh (v5b, 0:27): in S3-07b "the complete eye moved to the right; only the eyeball inside the eye should move".
So: the eye SHAPES (lids, lashes, outline, the whites' outline, brows) must stay EXACTLY as in the approved
`board/frames/S3-07a.png`; only the IRIS + PUPIL (and its highlight) slide toward picture right (toward Friend A), inside
the unchanged eye opening. Same iris colours (his gold right eye = picture-left eye; brown left eye), same size.
## Method (no generative redraw of the eyes needed)
Start from 07b's current file (body/arm pose of 07b is approved; only the eye band changes): take 07a's eye band pixels
(lids, whites, lashes, brows) and paste them over 07b's eye band (07b is an edit of 07a, same head: check the
registration; shift 0 expected). Then move only the irises/pupils right inside each eye's white area (repaint the white
where the iris left, clip the iris to the eye opening). If a clean code move is not possible, ONE Codex edit of a tight
eye crop of 07a ("move only the irises to look right, keep the eyelids and eye shape exactly"), pasted through a mask of
the eye openings only. Check at full size and 4x: the lids identical to 07a, irises inside the openings, looking at A,
no doubled lashes, both eyes consistent (both look the same way).
Write as a new version of `board/frames/S3-07b.png` (.json note "eyes: only the irises move right, lids = 07a"), tmp +
rename. Save the iris-only eye band to `anim/S3/work/eyes07b/` for the builder. Report in 3 lines, stop.
