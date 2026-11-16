# Scene 1 motion v3 (2026-11-16)

1. The final shot (32.15 to 39.67) is only `S1-08c4q`: full picture (zoom 1.00) at its join, one steady creep (+0.75% a second) to 1.019 at the cut (34.67, the Scene 2 match frame is now this slightly tighter framing) and 1.056 at the last frame; S1-08b/b4q are not used.
2. Sourabh's air-flow rule: no wind on any close element (his hair, her hair, her hem and skirt, near leaves, every plant in a close-up); only distant foliage moves (`KEEP_LEAVES` / `CUSTOM_LEAVES` in `build_motion_v3.py`, which only patches v2). Rain, rings and drips are unchanged.
3. Outputs: `anim/S1/S1-motion-v3.mp4` (24 fps, 952 frames, 39.67 s) and `S1-motion-v3-30fps.mp4`, top of `watch.html`; checks: no frozen stretch (freezedetect 0.3 s), wind maps per plate in `motion/work/v3/wind-moves.png` and `wind-fix.png`.

## What still moves in the wind, per shot

| Shot | Plate | Wind (distant only) | Still now |
|---|---|---|---|
| 1 | S1-00w | far tree up the lane, far houses' plants on the left | overhanging canopy at the top |
| 2 | S1-01 | creeper over the porch and pot at the gate (behind him), plants over the far wall | her hair, her hem, his hair, top canopy |
| 3 | S1-02a | none | every plant (close-up) |
| 4 | S1-03c/d | far trees down the lane at the right edge | his hair, eave leaves |
| 5 | S1-03ha | far trees above the fence | her skirt, the bushes right behind the fence |
| 6 | S1-04sa/sb | none | every plant (close-up) |
| 7 | S1-04ea/en | none (never had) | |
| 8 | S1-05ta | far trees top right, wall flower bed (seen from high) | near canopy top left |
| 9 | S1-05ja/jb | none (never had) | |
| 10 | S1-05pb/pc | flowering tree by the house down the lane | top canopy, near wall plants on the right |
| 11 | S1-06a/b | none | roof leaves, bush by the gate, his hair |
| 12 | S1-07a/b/c | porch plant, creeper over the porch, wall bush, far tree right (wide) | top canopy, his hair |
| 13 | S1-07t | yard plants, house creeper, wall flower bed far below | canopy near the lens, his hair |
| 14 | S1-08ga/gb | none (never had) | |
| 15 | S1-08c4q | none | potted plant and window bushes close behind him, his hair |

Judgement calls for Sourabh: shot 2 (the porch creeper sits just above his head, in a medium-wide shot) and shot 12 (the porch
plant at his depth) count as distant because their leaves are small on screen. Shots 3, 6, 11 and 15 now have rain and drips
but no wind at all.
