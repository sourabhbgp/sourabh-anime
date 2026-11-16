# Director brief: Scene 2 blinks, far fewer (Sourabh: "too many; blink when a change of frame needs it")

Worker (director + light builder). Never call the advisor. Do not commit. Load `reel-direction`, `reel-expression`.
Read `anim/blinks/PLAN.md` (the 10 blinks now planned), `anim/blinks/S2/README.md`, `anim/blinks/S2/s2_blinks.py`
(`EVENTS`), `anim/S2/S2-TIMING.md`, `anim/S2/REPORT-v10.md`, memory cut-inside-blink, alive-crying-face. Watch the current
Scene 2: `anim/S2/S2-slideshow-v10b.mp4`.

## Sourabh (2026-11-17)
"Too many eye blinks. Blink when a change of frame needs it." Also: "ask the director, I feel it is too much."

## Decide (write `anim/blinks/PLAN-v2.md`, short)
- Keep a blink ONLY where it hides a same-face picture change (the cut-inside-blink technique: lids close on the old
  picture, the change happens while they are shut, they open on the new one): find every such change in Scene 2's cut
  (e.g. his head lift 11b>11c, the lean cut 16a>16b, any face-on-face soft cut) and say if a blink there helps.
- At most ONE expressive slow blink in the whole scene, only if it truly carries a feeling (e.g. his eyes filling in
  S2-12), or none. No idle "alive" blinks; stillness is fine in grief.
- List what you removed and why, in one line each.

## Apply
Edit `EVENTS` in `anim/blinks/S2/s2_blinks.py` to the new set (draw nothing new unless a change-of-frame blink needs
lids that do not exist yet: then Codex image edits, lids only, as the existing files). Build Scene 2 v11 = v10b's build
(`anim/S2/build_slideshow_v10*.py`, copy to v11) + `s2_blinks.install(globals())`, render (+30 fps), rebuild the join,
check each blink frame by frame, put v11 on top of `anim/S2/watch.html`. Report in 3 lines, stop.
