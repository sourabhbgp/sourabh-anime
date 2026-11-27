# 03 throne, boss line (2.40-6.20)
- Fix 3 (2026-11-27, `day-tools/fix03b.py`): lip sync redone. Base = the approved plate `board/frames/S1-03.png`,
  head LOCKED (no chin-up swap, no feet kick). The plate's grin is erased (skin fill) and one new mouth set is painted at
  the plate grin's scale in its colours: `03_m-closed` (smug closed smile, right corner a bit higher), `03_m-mb` (lips
  pressed), `03_m-small`, `03_m-aa` (the plate grin, no fang), `03_m-ee` (wide, upper and lower teeth), `03_m-o`. No
  teeth on closed shapes. Only the mouth area changes (x 465-539, y 640-704, feathered); checked at full size and at
  phone size.
- Timeline per syllable from `audio/timing-A3.json` (02-boss) snapped to the voice stem's own onsets
  (`audio/stems/A2/voice.wav`, same timeline before 6.2): Mum-my = mb aa mb ee, aaj = aa + closed on j, se = ee,
  is = small, ghar = aa, small, ka = aa, boss = mb (b) o + closed (ss), main = mb (m) aa ee, hoon = o, then the smug
  closed smile held to 6.20. Closed in every gap over 0.12 s; every drawing 2+ frames at 30 fps; mouth opens one frame
  ahead of a vowel (anticipation). Stem check: no open mouth in silence, no closed mouth on a loud vowel.
- No blink: the eyes are behind opaque sunglasses (no lids to draw); the glint overlay in `build.py` stays.
- Old drawings (`03_head-*`, `03_feet-up_*`) are no longer used by seq.json. Preview (plate res, no upscale):
  `step2/day-work/03/preview-fix3.mp4`. `build.py` upscales the six new drawings on its next run.
