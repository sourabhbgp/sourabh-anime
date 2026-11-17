# S7 kitchen shoulder2 (worker shoulder2, 2026-11-18): READY as a drop-in. Not swapped into the builder (the builder's call).

Watch: `compare.mp4` (v5 | new, 1080x960, v7 sound, 3 passes), `compare-phone.mp4`, `compare-zoom.mp4` (his upper body 1:1).
Plot: `shoulder-plot.png` (numbers `track.json`). Drop-in: `frames24/0216..0301.png` + `frames24/chart.json` + `hook.py`.

## What was done
Seven drawings redrawn with Codex as in-place edits of the frame that already carries the steady shoulder, one fresh job
each (`jobs-r1/r2/r3.json`, log `draw/codex-images.jsonl`, picks `pick.json`):
| drawing | frames (24 fps) | edited from | pick |
|---|---|---|---|
| D03 hand at chest | 246-247 | D07 (gif2 f253) | N03b |
| D04 reach | 248-249 | D07 | N04b |
| D05 over the kadhai | 250-252 | D07 | N05b |
| D08 ladle lifted | 257-260 | D07 | N08a |
| D09 the tap | 261-265 | D07 | N09a |
| D14 potato below chin | 273-279 | D11 (gif2 f266) | N14a |
| D16 the bite | 280-301 | the new D14 (pose from a head + hand close-up of the old D16) | N16b |
P1 (216-245), D07 (253-256) and D11 (266-272) are gif2's files bit for bit. Build = gif/'s own matte build on the new
drawings with gif2's lips.py + faces2.py (`build_s2.py frames measure`), room = P1 outside the limb mattes.

## Drop-in proof (same speed, same frames)
- `frames24/chart.json` has the same 21 distinct frames on the same frame numbers as gif2's chart (checked equal).
- Through the real builder on v5's clock (`compare.py`): frames outside the redrawn drawings are identical to v5 (builder
  stills with gif2's hook vs this hook at 8.0, 11.0, 11.4: difference 0.0); only the frames of the seven drawings differ
  (`check.json`: file frames 211-217, 222-230, 238-266 + the soft out that holds the last drawing).
- Audio untouched (v7). No retiming, no camera change.

## Shoulder, before > after (px at 941 wide, relative to D07; x = lean, y = bob)
Top line + yoke seam (does not turn with the arm):
| | D03 | D04 | D05 | D07 | D08 | D09 | D11 | D14 | D16 |
|---|---|---|---|---|---|---|---|---|---|
| v5 x | -2.4 | -2.4 | +0.1 | 0 | +2.4 | +4.4 | -0.5 | -3.3 | -1.6 |
| new x | -1.4 | -1.3 | +0.5 | 0 | -0.1 | +0.3 | -0.5 | -0.9 | -1.3 |
| v5 y | -1.8 | -2.5 | -3.6 | 0 | 0.0 | -1.9 | -0.4 | +0.5 | 0.0 |
| new y | 0.0 | -0.5 | -0.6 | 0 | +0.3 | -0.3 | -0.4 | -0.3 | -0.5 |
Sleeve head (the cap shoulder/steady.py measured; it also turns with the arm): v5 -12.3/+3.2, -5.0/-2.6, -0.3/-4.1, 0,
+5.3/-0.7, +5.0/-1.8, -1.1/-0.8, -10.3/+4.5, -6.4/+2.3 > new -5.3/+1.8, -2.8/-0.3, +1.0/-1.0, 0, +0.1/+0.2, +0.2/-0.2,
-1.1/-0.8, -1.9/-0.3, -2.1/-0.9. The bob is under 1 px everywhere except D03 (arm folded, the sleeve head sits lower).

## 3x check
Jacket continuous on every redrawn frame (one jacket design now: D07's collar, pocket and seams in D03-D09; before, each
drawing had its own jacket). Right hand: fingers and thumb side read right on all seven; D16's thumb is behind the potato
as in v5. One ladle in every frame. No seam at the face join on D14/D16 (upper face P1, lower face the drawing, as gif2).
No room cracks, no halo where P1's raised hands were.

## Different from the brief, on purpose
- Her ladle is the new drawing's own (D07's ladle pose, held from 246 until it lifts at 257), not gif2's per-frame ladle:
  splitting the picture between his hand and her ladle would put a seam through the potatoes on D04/D05.
- D08 and D09 were also redrawn (the brief named D03, D04, D05, D14): they carried the +2.4 / +4.4 px lean. Side effect:
  on D09 the ladle bowl now rests ON the back of his wrist (gif2's open item); the tap frame number is unchanged (261).
- Tried and dropped: locking the base drawing's pixels and showing the redraw only where it differs (`build_s2.py lock`).
  Codex re-renders the jacket enough that the mask became patches over most of it; no gain over the plain build.

## Open
- The tap's handle behind his elbow still changes shape between drawings (lever on D11/D14, cross on D16), as in v5.
- D03 > D04 still shows the sleeve head rise about 2 px as the arm unfolds (the arm's own move).
- Compare frames (`work/`) were deleted after the check; `compare.py` rebuilds them in about 90 s.

## To swap in (builder)
`build_s6s7.py` main(): the two `HERE / "kitchen" / "gif2"` paths (sys.path insert and hook.py) become `"shoulder2"`.
`hook.py` here is gif2's hook unchanged; it reads `shoulder2/frames24`. Then `render_v5.sh` as before.
