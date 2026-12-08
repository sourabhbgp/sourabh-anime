# Reel 14 Darwaza r14c: one look for the hook + scene 2 (and the hook echo), spliced shot by shot, then STOP

Never call the advisor. Time box 90 min. Do not touch r8-r13 files or any shot outside the ranges below.
Master = `video/r14/darwaza-r14b.mp4`. Tool = `video/shot_splice.py` (GOP splice, `--verify`), render pattern
`video/r14/render_r14b.py` (read both, and `video/r14/SPLICE-r14b-shoes.md`).

## His note (2026-12-08 23:17, screenshots: the hook's old Mummy at the chair, dull and flat, then 0:08 scene 2's boy
at the door, very bright and saturated): "the contrast became too high in scene 2 after the fall [the hook]."
The diagnosis is `reviews/r14/contrast/REPORT.md` (read all of it, and `proposed-levels.json`, `shots.json`): the hook
art is flat/hazy (blacks 25-33, whites 167-206), the hook ends soft + warm + lifted, then the bloom to white, then
scene 2's opening grade (+22 % gain, +18 lift, warm, `build_s2_r3.opening`) makes scene 2 the brightest, most
saturated look in the reel.

## Do (target look = scene 3 per the report: crisp line-art blacks about 12, day whites about 242, dusk/night about
222; lightness only (Lab L), colour untouched except where noted, each shot keeps its own mean brightness)
1. Hook shots 00-04 (r14b 0.0-5.8 s): the report's per-shot levels curve. Keep the hook's mood (her dim old-era hall);
   only lift the milky blacks and dull whites.
2. The hook > scene 2 border: keep the approved bloom transition (its timing), but scene 2's opening grade must land
   ON the target look: drop the +22 % gain / +18 lift / extra warmth, so there is no "brightest frame in the reel"
   after the bloom. Bring scene 2's saturation down toward scene 3's (report: 140 vs about 95): a gentle chroma
   scale, skin must stay warm and natural.
3. The rest of scene 2 up to the shoe shot (r14b frame 396, already spliced: do not touch it): the per-shot curves.
4. The identical hook echo in scene 6 (report shots 33-37): the SAME curves as step 1, so the echo matches the hook.
Render only those ranges (one splice per range, or one per contiguous run), chain the splices > 
`video/r14/darwaza-r14c.mp4`, `--verify` each (0 frames / packets differ outside the ranges, audio equal). Before |
after strip of one mid frame per changed shot plus the first scene 3 shot unchanged as the target:
`reviews/r14/r14c-contrast-strip.png`. Measure the new spread/blacks/whites/saturation per changed shot (the report's
`measure.py`) and put the before/after table in `video/r14/SPLICE-r14c-contrast.md`. Copy to
`~/Desktop/darwaza-r14c.mp4`. Reply in 5 lines: path, ranges, verify, the hook > S2 > S3 numbers before/after, odd
things. STOP.
