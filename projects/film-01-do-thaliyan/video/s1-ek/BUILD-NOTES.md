# Scene 1 e-konte animatic v1: build notes

The new board (`board/konte.json`, re-cut 2) as a moving film: only the existing board panels, camera moves,
dissolves, the black, the title, and the motion pass as overlays. No new images, no sound.

- Output: `render/s1-ek-animatic-v1.mp4`, 1920x1080, 24 fps, H.264, 134.5 s (3228 frames), silent.
- 42 cuts (41 with picture and the BLACK), 106 panel layers (104 drawings, 2 reused), 195 overlay items.
- Built with HyperFrames 0.9.20, the approach of `video/s1/` (which is untouched).
- Rebuild: `video/s1-ek/tools/render.sh` (upscale if missing, build, validate, render, 2 workers).
  Check: `video/s1-ek/tools/check.sh` (stream facts, repeated frames, black spans, contact sheets in `check/`).

## Files

| File | What |
|---|---|
| `build_ek.py` | The only file to edit: `CAM` (camera per cut), `TIN` and `PIN` (dissolve lengths), `FX` (overlay kit per panel), title and grade constants. Reads `board/konte.json`, writes `frames-hd/`, `index.html`, `compositions/ek.html`, `ek-data.json` |
| `ek-core.js` | Time to state maths (opacity and camera per panel). Inlined into the composition and used by the validator, so what is checked is what renders |
| `tools/upscale.sh` | Real-ESRGAN `realesr-animevideov3`: 4x for panels under 960 px wide, 2x for the rest, into the cache `.up-cache/` |
| `frames-hd/` | Each upscale fitted (Lanczos) to cover-fit times the largest zoom its cut uses: 1982 to 2818 px wide, never scaled up on screen |
| `tools/validate.mjs` | All 3228 frames from the maths: no image edge in frame, black only in the BLACK cut, no two frames with the same camera state, every panel alone on screen at least once and in board order |
| `tools/render.sh`, `tools/check.sh`, `tools/sheets.py` | Render; then the checks on the MP4 and the contact sheets in `check/` |

## How it is built

- One layer per panel. All panels of a cut share ONE camera, linear in time across the whole visible span of the cut
  (its slot plus the dissolve overlaps), so the move carries across the panel dissolves and never stops under one.
- Zoom numbers are the director's (the camera line of each cut). The red and blue boxes in `konte.json` are the same
  generic box on every push, so they were read as "push, centred", not as exact crops.
- Every zoom sits 1.2% over cover-fit. The build pulls each wanted window centre back inside the picture, so a push
  from 1.00 starts centred and drifts toward its subject as far as the zoom allows.
- Panel to panel: 5 frame dissolve centred on the panel time. Cut to cut: 6 frame soft cut centred on the cut time.
  12 frame dissolves into S1-14, S1-15, S1-21 (time passes). Hard cut S1-24 to BLACK at 73.0 s; BLACK is frames
  1752 to 1823 (3.0 s, not shortened); S1-26 fades up over 12 frames from 76.0 s. Picture at frame 0, no fade out.
- Exceptions: S1-15 P1 to P2 is the director's 1 s dissolve (24 frames, the food goes cold); S1-18 P3c (a cut in)
  6 frames; S1-42 12 frames between its drawings.
- **Cover-fit.** 91 drawings are 16:9 (within 1%): nothing lost. 13 drawings are about 2:1 (S1-01, S1-05, S1-16,
  S1-18 P1 and P2, S1-22, S1-36): cover-fit by height, so about 6% is lost on each side at zoom 1. The spare width
  is used to aim the window: S1-01 toward the door, S1-18 toward her, S1-22 toward the plate, S1-36 toward Amma;
  S1-05 and S1-16 (overheads) stay centred so both mats stay in.
- Nothing inside a panel is cut out, warped, rotated or skewed. Two whole-picture turns, as the director asked:
  S1-03 (minus 1 to plus 1 degree) and S1-05 (0 to 2 degrees).

## Per cut: camera

Zoom is over cover-fit. "creep" = the director wrote Locked; a 2% push is added so no frame is frozen.

| Cut | Sec | Move |
|---|---|---|
| S1-01 | 2.5 | Push 1.00 to 1.06 toward the door |
| S1-02 | 3.0 | Push 1.00 to 1.08 toward her face |
| S1-03 | 4.0 | Zoom held at 1.05, slow 2 degree turn |
| S1-04 | 3.5 | Push 1.00 to 1.08 toward her hands |
| S1-05 | 2.5 | Push 1.00 to 1.10 with the 2 degree turn |
| S1-06 | 5.5 | Track right 4% with push 1.04 to 1.10 (starts at 1.04, a track needs room) |
| S1-07 | 1.5 | Push 1.00 to 1.06 |
| S1-08 | 2.0 | Push 1.00 to 1.06 toward the bulb |
| S1-09 | 3.0 | Push 1.00 to 1.08 toward the hands |
| S1-10 | 5.5 | Push 1.00 to 1.12 toward her face |
| S1-11 | 2.5 | Push 1.00 to 1.08 toward the dark lane |
| S1-12 | 3.5 | Push 1.00 to 1.05 toward the dog |
| S1-13 | 4.0 | Continues S1-10: 1.12 to 1.18, starts on the exact window S1-10 ended on |
| S1-14 | 2.0 | Pull back 1.10 to 1.00 |
| S1-15 | 2.5 | Creep 1.00 to 1.02 |
| S1-16 | 2.5 | Pull back 1.10 to 1.00 |
| S1-17 | 4.0 | Push 1.00 to 1.06 |
| S1-18 | 3.5 | Push 1.00 to 1.10 toward her face |
| S1-19 | 3.5 | Creep 1.00 to 1.02 toward the door |
| S1-20 | 1.5 | Creep 1.00 to 1.02 toward the latch |
| S1-21 | 2.5 | Pull back 1.15 to 1.00 from her pool of light |
| S1-22 | 2.5 | Push 1.00 to 1.08 toward the plate |
| S1-23 | 1.5 | Tracks right 3%, zoom 1.06 to 1.07 |
| S1-24 | 4.0 | Push 1.00 to 1.10 toward fingers and rim, hard cut to black |
| S1-25 | 3.0 | BLACK |
| S1-26 | 3.5 | Push 1.00 to 1.08 toward the empty plate |
| S1-27 | 1.5 | Push 1.00 to 1.03 |
| S1-28 | 2.0 | Creep 1.00 to 1.02 |
| S1-29 | 3.5 | Push 1.00 to 1.06 toward the door |
| S1-30 | 2.5 | Push 1.00 to 1.06 toward her face |
| S1-31 | 2.5 | Push 1.00 to 1.10 toward his plate |
| S1-32 | 1.5 | Push 1.00 to 1.06 toward the lota |
| S1-33 | 5.5 | Continues S1-30: 1.06 to 1.18, starts on the window S1-30 ended on |
| S1-34 | 3.0 | Creep 1.00 to 1.02 |
| S1-35 | 2.0 | Pans left 4.5% (the director's 5% needs more zoom than 1.10), zoom 1.09 to 1.10 |
| S1-36 | 2.5 | Push 1.00 to 1.06 past his shoulder toward her |
| S1-37 | 4.5 | Push 1.00 to 1.06 toward his face |
| S1-38 | 4.5 | Push 1.00 to 1.08 toward her face |
| S1-39 | 3.0 | Push 1.00 to 1.05 |
| S1-40 | 6.5 | Continues S1-38: 1.08 to 1.19 in the first 5.0 s, then a creep to 1.20 for the last 1.5 s (the director stops the push there; it slows to almost nothing instead of freezing) |
| S1-41 | 2.0 | Push 1.00 to 1.05 |
| S1-42 | 8.0 | One straight pull back 1.45 to 1.00 across all four drawings, starting on Amma in her door (head in frame). Title from 5.5 s |

**Title.** "DO THALIYAN", Didot, wide spaced capitals, fixed on screen on the open ground left of the verandah
(33%, 88%). Fades up from 132.0 s (5.5 s into S1-42, the director's time), full by 133.5 s, holds to the end.
It is dark ink, as the old build was, not white: the last drawing is pale and white did not read. To try white:
`TITLE_COLOR` in `build_ek.py`.

## Motion pass: the kit and which cut got what

All overlays are separate transparent layers over the flat panel, placed per panel in % of the panel, moving with the
camera, and pure functions of the film time (so they run on across the panel dissolves of a cut).

| Kit item | What it is |
|---|---|
| glow | Soft warm-white radial over the bulb (or over the pool of light when the bulb is out of frame), breathing about 2 to 3% over 6.4 s, smooth sine, never off |
| moth | One small pale sprite on a slow loop round the bulb, wings beating (the drawn moths stay as drawn) |
| moth shadow | One small soft shadow sliding across wall or floor once in the cut, fading in and out, peak 13% |
| steam | Blurred curling ribbons (stroked curves, the curl travelling up, leaning a little left with the breeze). full = 3 ribbons, thin = 1 fainter ribbon, none when the ledger says cold |
| mist | One soft band in the named part of the frame, drifting 8 px per second. Grey at night, near white by day |
| dust | 5 to 8 slow specks inside the bulb light or the morning sun, each fading in and out |
| bird | A small far bird crossing free sky, wings beating |
| smoke | The thin steam ribbon, leaning right, on the drawn chimney smoke |
| grade | Morning only: a faint warm soft-light veil, a touch stronger on each cut from S1-26 (3%) to S1-42 (20%), growing inside each cut |

| Cut | Got |
|---|---|
| S1-01 | glow, moth, dust; small steam on the plates in her hands (P2, P3) |
| S1-02 | glow, full steam from both plates |
| S1-03 | pool glow, moth shadow on the floor, full steam on each plate where that panel has it |
| S1-04 | full steam, dust |
| S1-05 | pool glow, full steam on both plates, moth shadow across his mat |
| S1-06 | glow, full steam on both plates, dust, mist low in the gap, moth shadow on the wall |
| S1-07 | full steam, dust |
| S1-08 | glow, one moth, dust |
| S1-09 | thin steam (the last thread) |
| S1-10 | nothing (face: the eyes own the frame) |
| S1-11 | mist across the lane, full steam on his plate |
| S1-12 | thin mist low on the lane |
| S1-13 | nothing (face) |
| S1-14 | glow, thin steam on both plates, thicker mist in the gap, dust, moth shadow |
| S1-15 | thin steam on P1 only, so it fades to none across the 1 s dissolve |
| S1-16 | pool glow, moth shadow (no steam: cold) |
| S1-17 | glow, moth, dust |
| S1-18 | glow, moth |
| S1-19 | glow, moth, mist entering from the left |
| S1-20 | glow, moth shadow on the wall |
| S1-21 | glow on her pool, mist across the lane |
| S1-22 | dust, mist in the gap |
| S1-23 | dust in the warm light |
| S1-24 | pool glow, dust |
| S1-26 | grade, day mist in the gap, dust in the sun |
| S1-27 | grade, day mist, two small birds |
| S1-28 | grade, day mist, smoke thread |
| S1-29 | grade, dust in the sun |
| S1-30 | grade only (face) |
| S1-31 | grade, dust |
| S1-32 | grade, dust |
| S1-33 | grade only (face) |
| S1-34 | grade, day mist (lighter once he is near), one bird |
| S1-35 | grade, dust low by the tyre |
| S1-36 | grade, dust |
| S1-37 | grade, day mist behind him |
| S1-38 | grade only (face) |
| S1-39 | grade, day mist, one bird |
| S1-40 | grade only (face) |
| S1-41 | grade, thinner day mist, dust |
| S1-42 | grade, day mist over the gap (the bird in P4 is the drawn one) |

Left out of the kit, on purpose:
- **Cloud drift:** no cut has free sky wide enough (S1-21 is all tree and night, S1-42 sky is a slot between tree and roof).
- **The moth past the lens (S1-11), the smoke thread and sun edge in S1-42, glints, leaf shadows, the water drop:**
  either a sudden shape in the dark (guard) or they need the art in layers.
- **Leaves, hair, saree, breathing, blinks, parallax of the post, the far street light halo:** need layered art.

## Known compromises

- **Panels of one cut are not always the same framing.** Where the drawings line up (door cuts S1-01, S1-19, S1-29
  P1 to P2, the faces, S1-06, S1-12, S1-17) the 5 frame dissolve reads as motion. Where they do not (S1-22 P1 to P2,
  S1-24 P1 to P2, S1-26 P2 to P3, S1-28, S1-33 P1 to P2, S1-38, S1-40) it reads as a soft cut to a slightly different view.
- **S1-42 is not a true nested pull back.** Its four drawings are four different compositions, not one inside the
  next, so the 3.0 to 1.0 pull is not possible: it is one 1.45 to 1.00 pull with a 12 frame dissolve at each drawing.
- **"Locked" cuts creep 2%** (S1-15, S1-19, S1-20, S1-28, S1-34) and S1-03 turns, so no frame repeats.
- **The drawings already hold painted steam, moths and mist.** The overlays move on top of them; the painted ones stay still.
- **S1-38 and S1-40** (morning faces) show a lit bulb in the drawing; no glow was added there.
- S1-42 P3 and P4 are 1080 px sources shown at up to 1.24x in the pull: slightly softer than the rest.

## Suggestions (for Sourabh to decide)

| # | What | Why |
|---|---|---|
| 1 | Redraw S1-42 as three truly nested frames from one master wide | The real pull back the director asked for |
| 2 | Re-register the off-frame panels (S1-22 P2, S1-24, S1-26 P3, S1-38, S1-40) as edits of the cut's first panel | Their dissolves would read as motion, not a view change |
| 3 | Clean plates without painted steam and moths | Then only the moving ones show |

## 2026-11-13 changes
- S1-22 P2 removed (Sourabh: the creeping forearm read as haunted); S1-22 is P1 alone, 2.5 s.
- Title card (TITLE_* in build_ek.py): veil from 130.3 s, ivory Didot title with blur-in and slow tracking-in, hairline,
  "TWO PLATES" subline (TITLE_SUB = "" drops it), picture to black under the title over the last 1.2 s.
- Output: render/s1-ek-animatic-v2.mp4, with sound: render/s1-ek-animatic-v2-sound.mp4.
