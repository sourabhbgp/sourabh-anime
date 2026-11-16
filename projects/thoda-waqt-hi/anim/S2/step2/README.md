# Scene 2 step 2: lip flap and in-betweens (patches for v9)

Built 2026-11-17 on the approved frames in `board/frames`. Each patch is a set of key-sized pictures (941x1672). The
S2 builder treats them like plates: same camera box as their key, same push. Times are SCENE seconds at 24 fps; at
30 fps, use the picture whose time span covers the frame.

## 1. Mom's lip flap ("Raat bhar soya nahi?", 5.79 to 7.50) on S2-11b
- `lipsync/states.json`: one entry per 24 fps frame from `first_frame` 132. The values are 0 closed, 1 slight,
  2 aa, 3 o. "o" is used only on "so".
- `lipsync/mouth1..3.png` are RGBA patches the size of `face.png` (160 px). Paste each one at `box` (650, 560) of
  S2-11b, before the camera crop. State 0 = no paste: the plate's own closed mouth shows, so nothing flickers.
- Made by `cut_mouths.py` from the Codex sheet `lipsync/sheet.png`. Registered at scale 1.02, shift (-1, 1). The
  timing is from `make_states.py` (`scripts/lipflap.py` on `stems-norain/voice.wav`).
- It reads at phone size. `test/T1-mouth-phone.jpg` shows the frame at 390 px wide: the open mouths show as a dark
  opening.

## 2. In-betweens: `inbetween/moves.json` (`build_moves.py`, drawings in `inbetween/draw`)
- Key a shows until the first swap. Each in-between holds 2 frames (on twos), then key b shows from `b_from`. All
  swaps are HARD.
- **Remove v8's dissolves at these points:** shot 2 at 7.80 (2 fr), shot 6 at hand_lifts and at fingers_let_go, and
  shot 7 at 24.21 and 24.83.

| Move | Swaps (24 fps frame: picture) | Key b from |
|---|---|---|
| S2-11bc-head (his head lifts) | 183 h17, 185 h50, 187 h83 | 189 (7.875) |
| S2-14ab-hand (her hand rises) | 462 r40 (0.35), 464 r50 (0.8) | 466 (19.417) |
| S2-14bc-touch (hand settles, his fingers let go) | 482 p40+f50, 484 p50+f83 | 486 (20.25) |
| S2-16ab-lean (he gives way, her arm round him) | 583 l40 (0.4), 585 l50 (0.75) | 587 (24.458) |
| S2-16bc-lean (head to her shoulder, her hand to his head) | 595 l50 (0.55), 597 l85 (0.85) | 599 (24.958) |

- **Part moves** (head, hand, touch): only the moving region of the Codex edit is pasted on key a. Every drawing
  registered at scale 1.0, shift 0.
- **Figure moves** (16): the whole people area comes from the drawing (a solid mask down to the frame bottom). The
  room above blends from a to b.
- I did not touch S2-16c's hold; it is the video-model agent's.

## Checks (by me, at full size)
- Hands and fingers counted on every drawing, thumbs on the inner side. Faces are on model, with no tears.
- There are no ghosts. Two were found and fixed in the touch move:
  - Half of 14b's arm was showing through. Part moves now use key a only, with no blend.
  - A scrap of 14b's elbow was left by the finger patch. Her elbow area is now excluded from it.
- No seam at the curtain or at the box edges.
- Strips of every frame: `test/strip-*.jpg`. Short tests (static full frame, scene audio): `test/T1..T3*.mp4`.

## Known small points
- Codex drew some of the "middle" drawings further along than asked. Their fractions above are as measured.
- In 16a to l40, her right arm goes round his back in one step (no drawing with it half way).
- r12 (hand at her chest) is drawn but not used: it made the hand zigzag sideways.
- The saree's border drape differs a little between l85 and 16c. Over 2 frames it is hard to see.
- Codex used 40% of the weekly limit (15 images).
