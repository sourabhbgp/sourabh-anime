# Reel 14 Darwaza r14g: CUT the 2:05 door shot (her leaning out onto the empty lane), picture + sound, then STOP

Never call the advisor. Time box 90 min. Master: `video/r14/darwaza-r14f.mp4` (Beta's new scene 9 line, being made by
build14f: WAIT until it exists and its SPLICE md says PASS). Tool `video/shot_splice.py`; read `video/r14/SPLICE-*.md`.

His note (2026-12-09 00:01, r14d at 2:05: Mummy seen from behind in the open door, arms out, leaning toward the empty
lane at dusk, then going back): "this shot is not needed." Find the exact shot (S10-06a/b/c, S10-07 or the in-betweens
`S10-06-i*`, `-n` versions; cam json of r13 + the r14 offsets) and its first/last frame.
1. Remove the whole shot: the cut joins the shot before to the shot after (check the join reads: same moment, her
   eye line, no jump in her position; if it needs a 4-6 frame soft cut, say so; never a dissolve between poses).
2. Sound: remove the same span from the mix (`sound/r14/reel-r14f.wav` or the r14f audio): dialogue must not lose a
   word (if a line overlaps the shot, report and STOP before cutting); the score and beds get a short equal-power
   crossfade at the join (20-80 ms beds, music at a matching beat/phrase if possible, `sound-mix` skill); the bell /
   door sounds that belonged to the cut shot go with it unless the next shot needs them. Prove outside the join the
   audio is sample-identical to the master's (offset by the cut).
3. The picture after the cut is the master's frames shifted (stream copy where the GOPs allow; re-encode only the GOP
   at the join). Verify: every frame before the cut identical, every frame after = master frame + cut length.
Out `video/r14/darwaza-r14g.mp4` (+ `~/Desktop/darwaza-r14g.mp4`), `SPLICE-r14g-cut.md`, strip of the join
`reviews/r14/r14g-cut-strip.png`, loudness of the file. Reply in 5 lines: shot cut (ids, frames, seconds), join,
sound proof, new length, anything odd. STOP.
