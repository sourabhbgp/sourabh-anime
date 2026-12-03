# 02 Maa turns and offers the bundle, blink, "Le beta, tera tiffin." (4.23-8.60), Agent A
Built by `work-a/tools/s02.py` (preview `work-a/preview/02.mp4`). 11 drawings, 24 entries.
- **Turn (Codex, GIF method):** `02-start` = in-place edit of S3-02a (head down toward the stove side, looking at the
  bundle, bundle low against her waist). One guide sheet of the move (`work-a/out/02-guide.png`, start to plate in
  4 frames), then each in-between an in-place edit of the plate posed from a guide cell. Order by the move:
  start 4.23 (held through the dissolve), i1 4.70, i3 4.933 (bundle at the ribs, head still low), i2 5.167 (head up
  and turned to him, bundle a little past the plate pose), plate pose 5.40 (settles back). All four sit inside ONE
  union matte over her figure (`work-a/m02.npy`); outside it every drawing equals the plate (asserted, max diff 1).
  Every Codex frame registered at shift 0 on the room. The boy's head, the room and the counter never change.
- **Locked 02a head from 5.40:** only the mouth (one lower-face zone) and the eyes (two eye zones) change, Codex
  face-crop edits of the plate face (`work-a/tools/faces.py`). Closed warm small smile in every silence. Slow blink:
  half 5.90, closed 6.00, half 6.167, open 6.267. Eyes cloudy white, unfocused, dry.
- **Lip chart, by line** (each seq entry has `"line"` and `"rel"` = offset from the line's first sound, so the lead
  can shift the whole line when the pauses are shortened). Line L1 "Le beta, tera tiffin." onset 6.84:
  | rel | shape | sound |
  |---|---|---|
  | -0.007 | slight | L |
  | 0.060 | ee | -e |
  | 0.360 | closed | b |
  | 0.427 | ee | -e |
  | 0.593 | slight | t |
  | 0.660 | aa | -a |
  | 0.827 | slight | tail |
  | 0.893 | closed | pause |
  | 1.027 | ee | te |
  | 1.227 | slight | r |
  | 1.293 | aa | -a |
  | 1.393 | slight | t |
  | 1.493 | ee | -i |
  | 1.560 | slight | ffin |
  | 1.693 | closed | smile, held to the cut |
- **Weak:** the turn drawings are held 7 frames each (four Codex drawings over 1.17 s), so it reads as a held-drawing
  anime turn, not a smooth video move. Inside the figure matte the sari folds are each drawing's own (a little fold
  change per drawing, reads as the body turning; torso width is the same). i2's face is Codex's redraw at a new angle
  (one drawing, 7 frames). "slight" and "ee" are thin at phone size; "aa" carries the line.
