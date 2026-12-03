# v5 opening check (agent `v5-open`, 2026-11-28)

**Output:** `frames5/f0000-f0175.png` (176 frames, 5.867 s, unchanged length), `timing-open5.json` (the cue contract),
`checks5.json`. To rebuild, from `final/open/`: `HAIR=v5 uv run --with opencv-python-headless --with numpy --with scipy python build_open.py`.
The v4 and v3 paths are unchanged (`HAIR=v4` gives the same frames4 as before).

## What changed vs v4
- **Snips:** 8, 36, 60, 80, 100, 132 (gaps 28, 24, 20, 20, 32). Snip 5 brings only the nose tuft, plus 2 cape locks.
  Falls are quicker (7 + dist/28 frames) so each snip's hair lands before the next one.
- **Hair:** the same dense end map. The final hair alpha equals HAIR_A (`N-dense`) exactly: max diff 0.0, 14,789 px,
  the same as v4. It builds 109 > 2,498 > 5,413 > 8,986 > 10,330 > (tuft) > 14,789. The nose bunches (nose_r, nose_l)
  now land at snip 6, after the gag, so the nose tip is clear while the tuft sits on it.
- **Featured landings (bold locks, one tick each):** 22 forehead, 52 picture-left cheek, 93 under the brown eye,
  116 the nose tuft, 150 the picture-right cheek clump.
- **The gag:** a 5-hair bold lock drops slowly from the blades (101 to 116) onto the nose tip, jiggles on the sniff
  (126), and the blow (mouth round on 140) sends it up past the brows at 142. It flips and lands on the cape at about 165.
  The old upper-lip strand is gone, so nothing ends on the lip.
- **Faces** (new in-place edits of `N-clean`, `jobs-v5.json`, `jobs-v5b.json`; registered at scale 0.4784, under 0.2 px):
  `F-scrunch` (closed lids, crease marks, 3 wrinkles on the bridge, nostrils up), `F-pout` (short tight pout,
  corners down, brows a touch together), `F-wince` (brown eye squeezed to a slit, mouth pulled to that side),
  `F-crosslook` (irises down and in, light), `F-blow2` (a round "o" half the mouth width, lower lip forward, cheek
  outline unchanged). The first `F-blow` ("o" one third of the mouth width) was too small to read in the blind sheet,
  so it was deleted.
- **Timeline:** 27 to 35, a full blink into the scrunch (closed lids held 28 to 33), opening into the pout eyes. The
  pout mouth dissolves in over 30 to 38. 56: nose twitch. 94 to 105: the wince, in and out inside a blink (a 6 frame
  dissolve ghosted a double eye at frame 96, so it was replaced). 117: a blink that opens into the cross-look (full on 120).
  126: the sniff. 134 to 140: dissolve to the blow, held to 147, back to the pout by 153. 150: a blink back to the
  front pout. 161: a blink into the brush look (open on 164), held to 175.
- **Kept:** the amber eye at picture-left, hands under the cape, the barber's hand on the crown, the same push, no text.
  Plate outside the mattes: max diff 0.021 (per channel, 0-255).

## Phone checks (`look/`)
- `v5-strip.jpg` (every 4th frame at 360 px), `v5-strip-a.jpg` / `-b.jpg` (halves), `v5-faces-1to1.jpg` and
  `v5-face-*.png` (1:1 crops of each face, plate space), `v5-faces-360.jpg` (each beat at phone size).
- At 360 px wide, every face change shows: the scrunch, the pout mouth, the one-eye wince, the cross-look, and the
  blow's "o" (now about 4x the old 6 px dot). None goes as far as v1: no full cross-eye, no blown cheeks, no anger
  marks, no tears.
- **My own stranger read:** I first see that it bothers him at the scrunch (0.93 s), and the pout holds it from 1.2 s.
  It keeps growing: wince, then the lock on his nose, cross-look, sniff, blow, and another clump with no relief.

## Codex blind checks (strip only, no context)
1. Before the fixes: the first bother read came at 2.0 s, the scrunch read as a plain blink, the reaction was "small",
   the tuft was not named, and the hair read as smudges or whiskers. Fixes: the pout grows out of the scrunch, a nose
   twitch at 56, the tuft flies higher, the wince goes in inside a blink.
2. After the fixes (`F-blow` still the small one): "squeezes his eyes shut briefly, then opens them with furrowed
   brows. Starts looking uncomfortable", **first known 0.9 to 1.1 s, clear by 1.2 s**. It grows "gently": frown,
   one-eye squint, looks down at his nose, "O" lips "possibly trying to blow hair away", eyes shut tight, a displeased
   sideways glance. **Size: small.** Still open: the clippings sometimes read as smudges or facial hair, and the blow
   is "not completely clear". After this check `F-blow2` (a bigger "o") and a longer tuft went in. They have not been
   blind-checked again.

## Open
- The size reads as "small", and the target is small to medium. The next step up while staying LIGHT: a
  shoulder-hunch frame under the cape, or a small head nudge from the barber's hand on each snip. Neither is built.
- **Stretch not done:** the clump edges (dirt or whisker look) are unchanged.
