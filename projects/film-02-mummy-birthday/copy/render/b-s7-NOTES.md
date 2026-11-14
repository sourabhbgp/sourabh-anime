# b-s7 and s8 notes (b4)

Rebuild order (never `--all`): `python3 tools/to_wide.py b-s7 s8 && python3 new/derived/b4/patch.py && zsh tools/render.sh <sid>`.
If a screen panel changes: `.venv-parler/bin/python new/derived/b4/build.py` first (rebuilds masks + `patch_data.json`).

## What is measured (art px of the 1672x941 files)
- Monitor screen quad in s7a-game-b / s7a-freeze (same room): TL 1016,333 TR 1186,302 BR 1175,527 BL 1010,494. In s7b-guilt2: 1470,281 / 1629,254 / 1619,473 / 1461,445. Phone (voice note) in s7a-phone: 350,514 / 496,477 / 644,671 / 491,708 (thumb stays in front: mask is cut from the screen's own colour).
- Screens are now the whole monitor (2133x1200 game, HUD left-aligned as before), not the old sliver; ELIMINATED is centred, 200 px.
- Screen quads, masks, the lit phone on the desk (polygon + glow), muzzle-flash x and the s8 end-card band are INLINE in the compositions, so `new/derived/b4/patch.py` edits `video/wide/<sid>.html` after `to_wide.py`. The hd overlay wrappers use place [1.7778,1.7778,0,0] so the 1440 hd canvas covers 16:9.
- Push origins: a keyboard/monitor base, b phone, c monitor left edge, g/i dome, h his head; s8 clock dial centre, door middle, guilt head. d, e origins at the mouth centres (from b1's `twm` / `g1m` places).
- s8 clock: dial face ellipse centre 1571,309 frame px, 131 x 141 -> place [0.571,0.595,1228,-58.7]. The hands/numerals are dim ink on a dim face; hyperframes check shows contrast warnings (1.3:1) but the render reads (check a frame at full size).
- s8 end card: left column, place [1.15,1.15,54,-431]: title 92 px (posted 80 x 1.15), smallest line 57 px; dark gradient from the left instead of the horizontal band.
- Door-light glow: scale 1 onto the new strip (1410,735).

## Not final yet (waiting on others / approvals)
- Frames still REJECTED by Sourabh: s7a-freeze, s7b-guilt2 (used by b-s7 c, h and s8 gu), s3h-give. Re-measure the screen if the monitor moves (the masks come from the art, so `build.py` again is enough if the monitor stays).
- b-s7 shot f (s5r-angry-b, s5-game, `fm` mouths, its screen mask `s5r-angry-scr.png`) belongs to b2: no b2 fragment yet, the draft shows the old art there. `em` mouths 1-3 (s3h-give) 404 until b1 makes them. `dm`/`em` places are b1's `twm` / `g1m` values copied.
- Draft only: `render/b-s7-wide.mp4`, `render/s8-wide.mp4`. No final render until all frames are approved.
- hyperframes check on b-s7: the Neha card heuristics (name over "voice note" line) are the posted card, unchanged.

## Handed off (2026-11-15)
- Shot b (s7a-phone, the Neha voice-note screen: `bkb`, `bgl`, the phone quad/mask in `build.py`/`patch.py`) now belongs to the `phones` agent. b4 makes no further changes to it. My current values stay as a starting point only; the lit desk phone in shots a and c (not a phone UI) stays mine.
