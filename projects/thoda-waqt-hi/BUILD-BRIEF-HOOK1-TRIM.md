# Brief: build the FINAL trial version "TIME HEALS TRIAL" (worker, Opus). Never call the advisor. Do not commit. NEVER share or post.

Sourabh watched `hook-options/HOOK1-trim-preview-45s.mp4` and approved it: "everything looks right". Build it for
real exactly as `DIRECTOR-HOOK1-TRIM.md` says (read it whole): Trim A + Trim C, Repeat option **R1** (shortened on the
right to 2.3 s). Also read `audio/edits-hook1/NOTES.md` and `EDITS-BRIEF-HOOK1.md` (how HOOK1 was built and checked).

## 1. Master
From `anim/JOIN/thoda-waqt-HOOK1-30fps.mp4` (4323 frames) make `anim/JOIN/thoda-waqt-TRIAL-30fps.mp4` (4197 frames,
2:19.9), all frame numbers HOOK1 numbering at 30 fps:
- Trim A: keep 0 to 596; a 9-frame dissolve from frames 597-605 into frames 678-686; then 687 onward.
- Trim C: remove 967 to 1011 (hard cut to the morning room stays a hard cut). Check the last kept frame at full size
  (beads at his chin mid-fall?) and move the cut up to 5 frames either way if needed; say what you chose.
- Sound cut with the picture, short crossfades (about 0.2 s at A, 0.1 s at C) so nothing clicks; the sound after each
  cut stays in sync with the picture (new 20.2 = old 22.9; prove it by cross-correlation).
- Encode like HOOK1 (h264 High, crf 14, yuv420p, 30 fps, AAC 48 kHz). Copy to `~/Movies/edits-import/`.
- Checks: frame count, no black/flash/freeze except the designed ones, A/V sync after each cut, no click at the cuts.

## 2. Edits
- Do NOT change "THODA WAQT POST" or "TIME HEALS HOOK1". New project **"TIME HEALS TRIAL"** = the TRIAL master + the
  10 song clips with the times in the director's "After A + C" table (source in/out, volume floats, fades and stacking
  copied from HOOK1; Repeat = 29.500 to 31.800 with fade-out 1.4667 kept; the silent Kadhal lead kept). Build them the
  way POST and HOOK1 were built (fresh from the library, shorten on the right, slip, move; no left trims).
- Read back every element: table HOOK1 vs TRIAL; `licensedMusicStatus` all available; licensed audio < 60 s.
- Export FHD 1080x1920 (resolutionType HD, nineBySixteen), 30 fps, SDR, High to
  `~/Movies/edits-import/TIME-HEALS-TRIAL-export.mp4`, then move it to `audio/edits-trial/`.

## 3. Check (copy `audio/edits-hook1/check_hook1.py` to `audio/edits-trial/check_trial.py`, new times)
Songs in, cry dips, K hit now at 20.73, K3b end on the cut at 29.53, the Repeat gone before the first Scene 2 sound
(~31.9), Kadhal entry (no 45 ms burst at ~37.6), music gone before Simple Duet, null test after Scene 2 vs the TRIAL
master, loudness, clicks at every clip edge, picture vs master. Write `audio/edits-trial/NOTES.md` (PASS/FAIL).
Leave Edits on "TIME HEALS TRIAL", saved. Copy the export to `~/Desktop/TIME-HEALS-TRIAL.mp4`.
Reply in 3 lines: export path, PASS or failures, anything Sourabh must hear.
