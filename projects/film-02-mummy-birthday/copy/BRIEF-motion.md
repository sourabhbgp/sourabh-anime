# Brief: small motion-design touches (Opus)

Repo root is your cwd. Branch `film/02-mummy-birthday`; do not commit. Read `copy/STAGE-NOTES.md`,
`copy/render/FINAL-NOTES.md` (safe rebuild order, patch steps) and the builder notes. Sourabh: "add a few motion
design touches like smoke coming out of the kheer". Art is approved: do NOT change any panel image; add overlays only.

## Add (subtle, motivated, never busy)
1. **Kheer steam**: soft translucent wisps rising and curling from the pot on the stove in every kitchen shot where
   the pot is visible (hook-c: hk-grip, hk-still, s5k-call; b-s5: s5k-call, s5k-hurt, s5k-spoon), and from the bowl in
   s5k-cover (until the dome closes). Several overlapping wisps, each 2.5 to 4 s rise, slow sideways drift, fade in at
   the rim and out at the top, white/warm at 15 to 35 % opacity, slightly blurred, screen blend. Placed on the pot rim
   measured in the NEW art (use the panel places in `panel-map.d/`). It must ride the Ken Burns (inside `.kb`).
   Loop seamlessly over the shot (random seeds, no visible repeat). Where the art already has drawn steam, sit on it.
2. **Morning dust motes** in the sunbeams of the hall (s1, s3 shots with visible sun shafts): 15 to 30 tiny specks
   drifting slowly, only inside the light, 20 to 40 % opacity. Skip if a shot already has motes (S4 has).
3. **Monitor light flicker** in his room (b-s5 his-room shots, b-s7 game shots): a very gentle brightness wobble of
   the screen glow on him and the wall (2 to 5 %), irregular, as from a game. Not on the S7 dead-game shots after he
   stops playing.
NOT: steam on the S7 kheer (it has gone cold: that is the point), no cloth flutter, no fan spin, nothing on faces.

## Build
Implement in the source the converter reads, or a documented patch step like `new/derived/phones/patch.py`
(`copy/new/derived/motion/patch.py <sid>`), so rebuilds keep it. Rebuild + render only the changed scenes with
`zsh copy/tools/render.sh <sid>` in the safe order from FINAL-NOTES (another agent, fix2, may still be rendering:
the lock handles it). Check each changed shot in motion (extract 1 s of frames, contact sheet in
`copy/render/motion/`): steam reads at phone size but never covers her face or hands. Then ONE join with
`zsh copy/tools/join_final.sh` only after fix2 has finished (its pane is idle and no lock exists); otherwise tell
Claude. Reply with a 5-line summary. Do not use the advisor tool.
