# Hook v6: locked cut table (2026-11-15, agreed plan: keyframes + motion design)

Audio: `audio/film-audio-v5.wav` 0 to 13.90 s, untouched. Events (from `audio/timeline.json` hook_events, picture
must meet these): her call 0.005, his shout 2.512, swell/fall 6.212, clang 8.412, rewind 10.912, clock ticks 12.912,
S1 starts 13.90. 24 fps, 1920x1080, 334 frames.

Art in: `frames/A-hook-s1-s2/h5/v4/` (existing plates) and `frames/A-hook-s1-s2/h5/v6/` (new drawings, two drawers).
Only two moments get new drawn frames (the face change and the slip-and-fall). Everything else is camera, light,
steam, flame. No video models. No feathered feature pastes, no dissolves between face states.

| Cut | Time (s) | Frames | Image | Motion |
|---|---|---|---|---|
| K1 | 0.000 to 2.752 | 0 to 65 | `v4/K1b.png` (ARCH wide, calling) | slow eased push 1.00 to 1.20 toward her; steam rising, flame flicker, faint warm light breathing. HARD cut at 2.752 (shock) |
| K2 | 2.752 to 5.000 | 66 to 119 | `v4/K2a-stove.png` -> `v6/K2-mid.png` -> `v4/K2-hurt-end.png` (-> `v6/K2-hurt-blink.png`) | very slow push 1.00 to 1.04. Hard swaps, no mixing: smile 2.752 to 2.96, mid (smile gone, mouth closing) 2.96 to 3.90, hurt 3.90 to 5.00 with one blink (2 to 3 frames) about 4.55. Steam alive behind her |
| K3 | 5.000 to 6.212 | 120 to 148 | `v4/K3.png` (HIP) | slow push 1.00 to 1.06 toward the hand; milk drip falling from the ladle bowl |
| K3b | 6.212 to 7.400 | 149 to 177 | `v6/REL-1..4.png` + `v6/REL-empty.png` (closer cut-in on the hand, = crop of K3 [300,400,1260,940]) | SLOW MOTION release on the swell: REL-1 to REL-4 held 5 to 7 frames each, then REL-empty while the ladle slides out of frame bottom. Hard cut out at 7.400 |
| K4 | 7.400 to 8.950 | 178 to 214 | `v4/F5-clean.png` + falling ladle sprite (`v4/F5.png` minus `F5-clean`), then `v6/F6-contact.png`, `v6/F6-splash.png`, `v6/F6-settled.png` | ladle falls in from frame top accelerating, about half a turn, milk drops; CONTACT exactly on frame 202 (8.412, the clang); splash 2 to 3 frames; settled from about 8.60; hold; hard cut at 8.950 |
| K5 | 8.950 to 10.912 | 215 to 261 | `v4/K5-final.png` (the approved main frame) | she does not move; steam and flame alive; slow eased push 1.00 to about 1.30 toward her bowed head |
| K6 | 10.912 to 12.912 | 262 to 309 | reversed picture of this cut (K5 -> K4 -> K3b -> K3 -> K2 -> K1), then `v4/CLOCK-close.png` | REWIND look (desaturated, faint scan lines, small "<<" glyph), speed ramps up; lands on K1's smile about 12.30; then a real WHIP: directional blur out (6 frames), cut, blur in on the clock; clock hands (code) spin backward and land on 7:30 at 12.912. No cross blend |
| K7 | 12.912 to 13.900 | 310 to 333 | `v4/CAL-morning.png` | slow push; code overlay: dates in the grid, a red heart beside 19 and "Mummy" written in the 19 cell, big enough to read on a phone; sun patch drifting |

If a v6 drawing is missing or fails its check, the builder falls back: K2 uses the two v4 states only (hard swap at
3.40); K3b uses the 4 cells of `v4/mo/SH-releaseA.png` upscaled; K4 uses `v4/F5-puddle.png` + the ladle sprite placed
to match K5-final.
