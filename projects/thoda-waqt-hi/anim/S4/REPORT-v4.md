# Scene 4 v4 report (title4, 2026-11-17)

Brief: `../../ANIM-BRIEF-S4-V4-TITLE-IN.md`. Sourabh on v3: the title "appears on the screen instantly"; v1/v2's
entrance felt soft. Only the title's entrance (and a touch of its exit) changed.

## Why v3 popped

v3 (and v2, same code) faded in over 0.45 s with an ease-out cubic: the FIRST visible frame was already about 25%
opacity, and the text was readable within 3 frames. v2's text was small and thin, so the jump showed less; v3's larger,
heavier Eczar plus the shade made it read as a pop. (Also: v3's "rise" was signed the wrong way, so the text came down
from above, not up from below.)

## What changed (`build_s4_v4.py`, title section only; the rest is v3's code unchanged)

- **Opacity:** ease-in-out, cubic-bezier(0.42, 0, 0.58, 1), 1.25 s per part.
- **Hindi words one after another:** the three words fade up 0.15 s apart, starting 4.88 (after the first warm sun,
  f 117 = 4.875; the first visible frame (>1%) is 4.99, on the settled bloom). Line 1 is fully in at 6.37.
- **English line and rule** 0.40 s after line 1 (5.28), the same curve; fully in at 6.45 (24 fps). The rule draws out
  from the centre over 1.5 s (ease-out).
- **Blur** 12 > 0 px over 1.45 s, ease-out with a long tail (sharp from about 6.3).
- **Rise from below:** one continuous decelerating move from +30 px (below) to -5 px at 7.55 (power 2.5): about 25 px
  while the words fade in, then a slow settle that never stops, so there is no landing snap.
- **Shade, frame dim and glow** follow the text's own opacity (same curve, no pop).
- **Exit a touch softer:** 7.00 to 7.55 (v3 7.20 to 7.55), cosine, blur 0 > 6. It sits inside the scene's out-dissolve.
- Readable (every part over 85%): Hindi about 6.1 to 7.14, English about 6.2 to 7.14 (v3 had 5.6 to 7.2 at full).
- **Font:** kept Eczar B2 (Sourabh's pick, the director's look: size, position, shade, glow unchanged). Checked against
  Noto Serif Devanagari Medium and Tiro Devanagari Hindi with the same look (`make_title_v4.py`,
  `work/title-v4-font.jpg`, close crop `work/title-v4-font-crop.jpg`): Noto is quieter but thinner on the window, Tiro is
  calligraphic; neither reads clearly more natural, and the complaint was the entrance, not the face. All shaped in
  headless Chrome, joins correct.

## Curve check (`work/qa-v4/curve-check.txt`, every frame 4.70 to 7.60)

| | 24 fps | 30 fps |
|---|---|---|
| Largest opacity step a frame, entrance (each word, English) | **5.74%** | **4.59%** |
| Shade / dim / glow step (follows the max part) | 5.74% | 4.59% |
| Blur step | 0.79 px | 0.63 px |
| Rise step | 1.33 px | 1.07 px |
| Exit step (7.00 to 7.55) | 11.8% (v3 about 19%) | 9.5% |
| v3 for comparison: first visible frame | about 25% in one frame | |

Entrance passes the brief's 8% rule. The exit is above 8% (brief: "as v3 or a touch softer"); a sub-8% exit needs
0.82 s (6.73 to 7.55) and would cut the English line's full hold to 0.2 s. In the reel the exit also sits under the
S4 > S5 dissolve, which softens it further. The rendered title alone changes the text box by at most 2.15/255 mean a
frame during the entrance.

## Outputs

`S4-v4.mp4` (24 fps, 191 frames, 7.958 s), `S4-v4-30fps.mp4` (239), `S3S4-join-v4.mp4` (10.6 s, 255 frames),
`timing-s4-v4.json`, `build_s4_v4.py`, `make_title_v4.py`, QA in `work/qa-v4/` (`entrance.jpg` sheet 4.85 to 7.30,
`mp4-strip.jpg`, `phone-6.45.png`, `curve-check.txt`).

## Checks

| Check | Result |
|---|---|
| Same as v3 outside the title | raw frames before 4.875 identical (max diff 0); outside the title band only the 4% dim, which follows the title |
| Audio | bit-identical to v3 (same MD5); -25.2 LUFS, true peak -12.8 dBFS |
| Length, cut | as v3 (191 / 239 frames) |
| black (0.2 s) / freeze (1.0 s) / silence (-45 dB, 0.5 s) | none (24, 30, join) |
| flicker_scan | 0 flash frames (24 and 30) |
| Flash rate (`work/flashcheck.py`) | worst 2.5 a second, PASS (as v3) |
| dropout_scan | 0 suspects |
| Join | -24.9 LUFS; S3 v4's last frame held under the fading half, as v3 |

## Open

- Re-run `--join` once Scene 3's final file exists (as v3).
