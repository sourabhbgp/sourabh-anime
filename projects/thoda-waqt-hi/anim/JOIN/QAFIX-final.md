# QAFIX final (worker fixq, 2026-11-18): QA-FULL-FINAL items #2 and #3

New files for the full-film join: **Scene 1 = `S1/S1-motion-v13.mp4` (+`-30fps`)**, **Scene 3 = `S3/S3-slideshow-v5g.mp4`
(+`-30fps`)**. Everything else is unchanged. Proof: `qafix-all.html#finalqa` (http://localhost:8771/JOIN/qafix-all.html).

## #2 Scene 3, friend B's closed mouth (film 1:35.40 to 1:38.40): done

- How: a Codex features-only edit of B's face crop (`S3/friends/work/fixq/`, job `B08-closed-v2`; v1 was the other
  try). Codex also closed his jaw (the chin moved), so the whole edit was **not** used. Only the mouth is pasted
  (`make_b08_closed.py`): the old mouth area, right of the plate's own profile line. In the lip-line rows the paste
  goes up to the outline, because Codex's profile matches the plate's there to within 1 px. The result: a firm lip line
  that starts at the profile edge, with the lip notch and a soft lower-lip shadow. The pale fill patch under the old line
  is gone, and the skin is matched to the plate (median offset 0/-3/-4). Head, eyes, the outline above and below, and
  friend A (open eyes) are the plate's pixels.
- New state file `S3/friends/mouths/B08-0-v5g.png`. v5g points B's closed state there, and `B08-0.png` stays v5f's, so
  v5f still rebuilds. His slight, aa and drawn mouths and every chart are unchanged. The closed state is also used
  between his talk flaps (1:34.2 etc.), so those frames get the new mouth too, and it lines up with his open mouths.
- Builder `S3/build_slideshow_v5g.py`, spliced from v5f. It re-renders only the S3-08a/b frames where B is closed
  (105 frames at 24 fps, 132 at 30 fps).
- Checks: the frame count and length are the same (1094 / 1368). The audio packets are byte-identical (md5). The
  picture change falls only inside film px x 864-1002, y 1137-1194 (B's mouth). Frames outside the changed set match
  only to the encoder's error, not to zero (mean at most 1.5, max px 19), and only in the re-encoded GOPs. Every other
  GOP is v5f's own bytes.
- Note: a fresh render of S3 f685-688 (before the 07c>08 dissolve) differs from v5f's file by about 5.7 mean, so those
  frames were not touched.

## #3 Scene 1, top view to hands (film 0:28.6 to 0:29.4): done

- The 1.0 s dissolve is now a **5-frame soft cut** on the same centre, 29.0. 24 fps: the top view is clean to f693,
  f694 to f698 mix (2/21/50/79/98 %), and the hands are clean from f699. At 30 fps it runs on the same clock. Every
  shot's span, camera and timing are v12's.
- Builder `S1/motion/build_motion_v13.py`, spliced from v12. Same length (952 / 1190 frames). The audio packets are
  byte-identical. The only frames that differ are in the re-encoded GOP (24: f566-713, 30: f735-891). Outside the fix
  window they match only to the encoder's error (mean at most 0.96, max px 20).

Renders ran under `anim/RENDER.lock`. No Modal. Nothing committed.
