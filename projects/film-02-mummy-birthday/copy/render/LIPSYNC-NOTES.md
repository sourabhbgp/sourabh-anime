# Lip-sync audit (Sonnet, 2026-11-15)

Method: every talking shot, frames at full size, face cropped at 200% (2 frames per mouth state 0-3, `render/lipsync/shot-*.png` wide, `tight-*.png` lips only; `set-*.png` = each mouth set over its own art face). Geometry: each overlay's art-px box compared with the set's `box.json`. Timing: per-frame voice loudness of `audio/copy-audio.wav` (250-3500 Hz) vs mouth-open per shot, lag search +-8 frames.

## Found and fixed (the one Sourabh saw, 1:53)
- **b-s7 shot f (s5r-angry, his shout, 112.4 s)**: the `fm` overlay had no place in the map, so it fell back to the panel place [0.8,...]. The sprite was drawn 178 art px wide instead of 100 (1.78x too big) and about 55 px up-left, so the mouth sat on the cheek and headphone. Fix: `panel-map.d/b4.json` b-s7 overlays `fm` = [0.4489, 0.4489, 1100.8, 80.7] (same as b-s5 d/f). Mouth set itself was fine (mouth0 = the art's own closed mouth, shapes belong to the angry face).
- **b-s7 shot e (s3h-give, Mummy flash)**: `em` was 5 art px low (y -254.4 vs -260.2 in s3). Fixed in b4.json.
- Rebuilt (`to_wide b-s7`, b4 `patch.py`, phones `patch.py b-s7`) and rendered `render/b-s7-wide.mp4`; shots d, e, f re-checked. NOT re-joined: run `tools/join_final.sh` to pick it up.

## Passed (no change)
Geometry matches box.json exactly for: hook-c a (s5k-call), s1 tw / be / as, s3 g1 / g2 / w2, b-s5 a / c / d / f / k, b-s7 d. Lips-on-mouth, no seam, mouth0 equals art, open shapes match face and mood, in all of them.
Timing (best lag, frames; negative = mouth late): hook-c a +1, s1 tw 0, be -1, as 0, s3 g1 0, g2 0, w2 0, b-s5 a +1, c +1, d +1, f 0, k +1, b-s7 d +1, e 0, f 0. All within 1 frame, mouths close in gaps.
Not checked frame by frame: s4, s6, s8 (no talking mouth overlays).

## Watch
- s3h-wave and s1a-beta sets are older than their art (kept per FINAL-NOTES); they sit correctly in the renders.
