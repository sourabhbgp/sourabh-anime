# Hook v1: Scene 1 (S1-01 to S1-09), 2026-11-02

Output: `render/hook-v1.mp4` (1080x1920, 30 fps, 396 frames, 13.2 s, H.264 crf 14 + AAC 256k 48 kHz).
Silent picture: `render/hook-v1-silent.mp4`. Audio: `render/hook-audio-v3.wav` as is, added in one mux step.

## Build (one process each, `lab/draw-test/.venv/bin/python`)

1. `build/fix_layers.py`: compositing fixes on plates and layers found in QA (below) -> `build/fixed-layers/`.
2. `build/hd_parts.py`: every drawing composited over its plate at 1024, then Real-ESRGAN animevideov3 x4 + Lanczos to
   1440x2160, the same path as the `-hd` keys (checked: S1-07 through it is bit-identical to S1-07-hd) -> `build/hook-hd/`.
3. `build/render_hook.py`: frames rendered one at a time, piped to ffmpeg, then the mux.
4. `build/hook_qa.py`: strips and checks read back from the mp4 -> `build/qa/` (strip per cut, `strip-hands.png`,
   `hook-qa.json`, `hook-qa.txt`).

**Swap the audio** (Mummy re-voice): `render_hook.py --mux-only NEW.wav` (or the ffmpeg line in its docstring). No re-render.

## Frame map and charts

| Cut | Frames | Picture |
|---|---|---|
| S1-01 | 0-44 | dive code (`build/render_dive.py`, imported unchanged) |
| S1-02 | 45-83 | dive code |
| S1-03 | 84-119 | dive camera continues, easing to the stop at f119; hands K1 6, c1 3, c2 2, c3 2, c4 2, c5 3, c6 3, K2 15; head plate 15, c5 3, c6 3, K2 15 |
| S1-04 | 120-149 | thumb chart as timing.json (two strokes, T2 on f128 and f138), fixed |
| S1-04b | 150-182 | pull chart as timing.json (65 % speed: 22 f pull + 11 f hold); push 1.00 to 1.04 smoothstep toward her hand, on ones |
| S1-05 | 183-197 | palm chart as timing.json (p6 lifts the handset on f193) |
| S1-06 | 198-212 | m1 2, q1 2, q1b 2, q2 2, contact 2 (f206), K2 5. The S1-05 key already holds f195-197, so press K1 is dropped here |
| S1-07 | 213-302 | lip flap f220-293 from the voices stem (`scripts/lipflap.py`, 4 mouths, true closed state); blink half/closed/half f251-256 (in the 8.31-8.58 pause); exit h1 f295-296, h2 f297-299, 07b f300-302 |
| S1-08 | 303-332 | face 08a 8, e1 3, e2 3, 08 16; fingers start 4 f later: open 12, f1 3, f2 4, 08 11 |
| S1-09 | 333-395 | 08 9, s1 3, s2 4, 09 24, half 2, closed 3, half 2, 09 16 |

One change to the dive: the room plane's axis moved from hd x 720 to 650 (the approved S1-03 crop centre), because
at the stop Mummy's head was cut by the left edge. Room depth search unchanged (ZR 5.47), 0 uncovered pixels on all
396 frames. Cut lengths match `board/konte.json`.

## QA results (render 3)

- 396 frames, 13.200 s both streams. No black, white or flash frames (own check + `flicker_scan.py`).
  `dropout_scan.py`: 9 suspects at f128-140 = the thumb stroke cycle returning to T0/T2 (expected, looked at).
  33 frames identical to the one before: all are the second frames of drawings on twos or holds; none in f0-118
  (camera moving every frame there).
- Stroke face: picture-left (her right) mouth corner stays low in every Mummy frame, e1/e2 included (f311-316). Eyes
  dry in every frame, blink included.
- Background stability, fixed cuts: 99.9th percentile change outside every layer of the cut, 2 to 3 grey levels
  (encoding). S1-04b moves by design (push).
- Lip flap: every frame of S1-07 checked on a face strip; closed in pauses and before/after the line, the four mouths
  all used.
- Continuity checked by eye: his phone in his LEFT hand (S1-03, S1-07, 07b); her LEFT hand holds his right hand's
  index and middle fingers; handset in its clip until p6 (f193), then one handset only, empty clip on the rail in S1-05,
  S1-06; one coiled cord; bare forearms in every insert; cord from the wrist end of the handset in S1-08/09.
- Safe zone: nothing important below 80 % of the height (S1-08 her hand ends at about 76 %).
- Loudness of the muxed file: **-16.7 LUFS integrated, -2.0 dBTP**. Below the -14 to -15 target in HOOK-BUILD; left to
  the audio pass (the mix is being redone for Mummy's calls), not normalised here.

## Fixed after render 1 (`build/fix_layers.py`, no new drawings)

Render 1 had broken frames the part QA had not caught:
1. Insert plate (plateA/B/D): notched rail and a diagonal seam where S1-04's arm had been removed. Rail and wall left
   of the clip rebuilt from the clean INS-plate, colour-matched to plateA with a smooth gain.
2. Pull g2/g3 (f152-155): his hand looked severed (a half-faded, mis-joined borrowed arm). Now the K2 hand cel sits
   under the drawn fingers, and his arm is continued to the top edge along its own edges.
3. Pull r1..g7 (f159-171): his hand hovered, then vanished, leaving a fingertip fragment. Now the K2 hand cel leaves
   up-right on an ease-in (0.08, 0.25, 0.52, out). Her hand is still from the cells.
4. Stray rail strips cut out of the pull and palm layers.
5. Palm (f183-194): two handsets, a floating cord piece, a half-transparent forearm, his arm fading out at the top.
   The layers are cut to the hands, the plate's handset and cord show until the pinch, and her forearm is continued
   down to the blanket. p6 is now the S1-05 key's hand, handset and cord as one cel, moved down to the handset's place
   in the cell, with his arm continued up.
6. Press: the second, cut-off cord strand in q1/q1b and the rail and wall blocks stuck to the cord removed (one cord kept
   along its path).
7. Catch c1..c6 (f90-104): whole redrawn boxes with an offset rail, posts, gown, jeans and a yellow patch on his
   forearm. Now only the cells' skin (hands and her forearm) is used, colour-matched to the key, over a plate with the K1
   hands removed. Small K1 leftovers are filled from around them. The head cells c5/c6 lose the curtain box.
8. Beta exit h1/h2: the whole box moved the window and curtain for 5 frames. Now only what changed is kept.
9. Mummy smile s1/s2: whole-head cells made her hair boil. Only the mouth and cheeks are kept.
10. Mummy half-blink: it redrew her cheek and jaw edge and left a white fleck under her eye (read as a tear). Only the
    lids are kept.

## The three doubts from the parts agent (judged in motion)

- Press start K1 -> m1 (7.7 %): at phone size it reads as the hand starting down. Kept.
- Catch head c6 -> K2 (5.6 %): **shows**. On f105 the head jumps from tilted down to turned and up, and the K2 head is
  drawn bigger. It reads as a quick glance but pops. A drawing c6b between cell 7 and the S1-03 head would fix it. Not
  drawn (no generation in this pass).
- Arms past the drawn area: the borrowed arms were the broken parts (fixes 2, 3, 5). They are now continued along their
  own edges as plain forearms, which reads fine at phone size. The forearm in p5/p6 is thin.

## Open items

1. **Audio sync (the next mix should follow the picture; the audio was used as is):**
   - Catch: the grip closes on c4 at **3.23 s** (f97), and the glance-back follows by 3.5 s, as konte asks. The v3 mix
     puts the catch foley at 3.95 and her call breaking off at 3.93. Cannot be met without losing the glance (the cut is
     at 4.0). Move the catch foley to about 3.25 s and place her line-2 break around it (her calls are being re-voiced
     anyway).
   - Clip-off foley at 6.25 s; the handset leaves the clip on f193 (**6.43 s**). Move it to about 6.43.
   - CLICK at 6.80; contact drawing on f206 (**6.87 s**). Two frames late. Move it to 6.87 or accept.
   - Thumb strokes 4.30 and 4.68 match T2 on f128 (4.27) and f138 (4.60) closely enough.
2. S1-07 -> 07b: the task asked for a 3-4 frame dissolve (ART-MAP). Used the drawn h1/h2 as hard cuts instead
   (ANIM-NOTES drew them to replace the dissolve; a dissolve of one face over another is what the general rule forbids).
   h1/h2 hair is a bit ragged, with a small smear by his hand in h2.
3. S1-08 e1/e2: whole-head cells (the head moves between 08a and 08), so her hair changes for 6 frames (f311-316).
   Kept as drawn.
4. f349: the S1-08 -> S1-09 key swap changes her hair texture slightly (both approved keys).
5. f183: K3 -> p2, her hand pose changes more than a step (cells P vs key).
6. q1/q1b (f200-203): a small fragment of his thumb tip next to the handset.
7. Catch: a soft lighter band where his wrist joins the plate forearm (f90-104), and a small smudge where her arm meets
   the gown. Both minor at phone size.
8. Loudness (above).
