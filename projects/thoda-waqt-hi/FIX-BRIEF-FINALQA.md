# Brief: last fixes from the final QA (worker "fixq", Opus). Never call the advisor. Do not commit.
Report: `anim/JOIN/QA-FULL-FINAL.md` (Issues table). Do:
- #2 Scene 3 (film 1:35.40-1:38.40, S3-08 tea-stall three-shot): friend B (light blue shirt, right) reads as having NO
  MOUTH: his closed mouth is a faint 1-2 px stroke set back from the profile edge. Make a clear closed mouth (and any
  mouth states he uses there) as a Codex FEATURES-ONLY in-place edit of his face crop: a visible natural lip line at
  the right place on the profile with the lip notch, his line weight, head/eyes/everything else pixel-identical; keep
  friend A's open eyes. Proof strip at 1x and 2x. New Scene 3 v5g (from v5f's builder `anim/S3/build_slideshow_v5f.py`).
- #3 Scene 1 (film 0:28.6-0:29.4): the 0.9 s dissolve from the top view to the hands insert lays a giant hand/knee over
  the small kneeling figure: make it a 4-6 frame soft cut or a hard cut on the hands. New Scene 1 v13 (from v12's builder).
Keep everything else identical (null-test audio; frame diff outside the fix windows = 0); same length. Render 24 + 30 fps.
Put #2's before/after on `anim/JOIN/qafix-all.html` (a new section "final QA"). Write `anim/JOIN/QAFIX-final.md`.
RENDER LOCK (anim/RENDER.lock). No Modal. Report in 2 lines. Worker build6 waits for your files to build the full film.
