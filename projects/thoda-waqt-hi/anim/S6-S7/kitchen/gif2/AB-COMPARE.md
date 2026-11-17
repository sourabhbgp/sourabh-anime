# S7 kitchen gif2: shoulder/body variants (worker kgif2, 2026-11-17). NOT READY: neither variant passes.
Compare: `../kitchen-gif2-compare.mp4` (left GIF2 = lips + faces fixed, middle A, right B; E1 mix, played twice).
Frames: `frames24-A/`, `frames24-B/`. Track: `track.json`, `shoulder-track.png` (line = video shoulder, ring = drawing
as drawn, dot = after fit; plot clips at +-8 deg, the video reaches -17), `fits.json`. Code: `shoulder.py`, `variant_b.py`.
Only the kvid3 clip on disk was used (moves/raw/kvid3-Va-s777.mp4); no Modal/video runs.
Measured: the drawings' shoulders jump (ECC on the shoulder patch vs P1: D03 dy -14 px, D04 -2, D05 +0.4, D07 +6;
angle -3 > -9 > -13 > -9 deg), the video's moves smoothly but much more (dx to +11 px, angle to -17 deg: he leans in
to take from her ladle).
A (GIF arm follows the video shoulder): a rigid fit about the shoulder would move the hand ~60 px off the kadhai,
wrist and lips, so the fit is local (full at the shoulder, zero before the elbow). At 3x: the local warp smears the
collar lines and leaves ghost fingers of P1's raised hand where the matte moved. Worse than the plain GIF. FAIL.
B (video torso + arm pixels below the neck): the video rewrote the action (he takes a potato from HER ladle; he never
reaches into the kadhai), so with her GIF ladle his hand grabs at air, the tap on the wrist cannot happen, and the bite
hand is cut by the locked face. The neck seam and colour are acceptable; the action is not. FAIL.
Recommendation: keep GIF2 (lips + faces fixed) and fix the shoulder at the source: redraw the 2-3 drawings whose
shoulder jumps most (D03, D05; then D07) as Codex in-place edits of P1 with one shared shoulder ("only his right arm;
the jacket shoulder exactly as image 2"), image 2 = a neighbour drawing whose shoulder sits on the smooth line.
Brief item 3 (tap ON the wrist, kadhai potatoes = P1's, no doubling back) not started.
