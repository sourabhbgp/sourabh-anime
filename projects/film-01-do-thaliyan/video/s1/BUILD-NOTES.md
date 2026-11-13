# Scene 1 picture cut v1: build notes

Work in progress cut to feel the scene: the 18 storyboard frames (greyscale), camera moves, dissolves, the black, the
title. No final art, no lip sync, no sound (the mux is the orchestrator's).

- Output: `render/s1-picture-v1.mp4`, 1920x1080, 24 fps, H.264, 131.0 s (3144 frames), silent.
- Built with **HyperFrames 0.9.20** (`npx hyperframes@0.9.20`), as the pipeline does. It was practical: the whole
  131 s renders in a few minutes with 2 workers.
- Rebuild: `video/s1/tools/render.sh` (build, validate, render). Check: `video/s1/tools/check.sh`.

## Files

| File | What |
|---|---|
| `build_s1.py` | The only file to edit: the `SHOTS` table (transition in, camera from, camera to per shot). Reads `timeline-s1.json`, writes `index.html`, `compositions/s1.html`, `s1-data.json` |
| `s1-core.js` | Time to state maths (opacity and camera per shot). Inlined into the composition and used by the validator, so what is checked is what renders |
| `tools/upscale.sh` | Real-ESRGAN `realesr-animevideov3`, 4x (S1-11 2x), full size kept in `frames-hd/` |
| `tools/validate.mjs` | Every one of the 3144 frames: no image edge in frame, black only where planned, no two frames with the same state |
| `tools/render.sh`, `tools/check.sh` | Render; then stream facts, identical frames, black spans, contact sheets in `check/` |

## How it is built

- Each shot is one upscaled still laid out larger than the frame. A window (centre, zoom over cover-fit) travels over
  it, **linear in time across the whole visible span** of the shot, including the dissolve overlaps, so nothing stops
  under a dissolve (ease in and out would stand still exactly there). Only S1-01's tilt is eased, with a push under it.
- Every zoom sits 1.2% over cover-fit so the window never lies on the image edge. The image box is laid out at the
  shot's largest zoom and scaled down, never up, so push ends stay sharp.
- A dissolve of n frames is centred on the cut time. The director's plain "Cut" became a 6 frame soft cut and "Soft
  cut" 8 frames (rule: no instant swaps). The only hard cut is S1-10 to BLACK.
- Nothing is rotated or warped in part. One whole-image turn of 2 degrees on S1-03b (overhead), as the director asked.

## Per shot

Zoom values are over cover-fit (1.00 = the largest 16:9 window the frame allows).

| id | sec | in | move | crop and framing decisions |
|---|---|---|---|---|
| S1-01 | 0 to 7 | fade up from black, 18 frames | Tilt down bulb to door (eased, settles in the last second) with a push 1.30 to 1.46 under it | The frame is not tall, so the tilt is done inside a 1.3x window: starts on bulb and moths, ends on the door and its lit gap with the bulb at the top edge |
| S1-02 | 7 to 14 | soft cut 6 | Push 1.00 to 1.15, drifting down left | Both thalis kept along the bottom, her face upper left, bulb stays in |
| S1-03 | 14 to 19 | soft cut 8 | Tilt down with push 1.00 to 1.12 | Square frame: 16:9 keeps only 67% of its height. The spare height is used as the move: starts with her bent head at the top, ends centred on the two plates and mats |
| S1-03b | 19 to 23 | dissolve 16 | Push 1.08 to 1.19 with a 2 degree turn | Both mats and plates, lota and bulb. A different drawing from S1-03 (wider, plates changed), so it is a dissolve, not a hold |
| S1-04 | 23 to 34 | dissolve 12 | Slow tilt down, push 1.00 to 1.04 | Square frame. Her head, the steam and both plates do not fit one 16:9 window with room to push (hair top to plates is 72% of the height, the window is 67%). So: starts on her and the tree with the steam rising into frame, settles on her and both plates (hairline at the top edge). The push is far below the 1.5% per second rule; the tilt carries the motion. Needs a 16:9 redraw (see suggestions) |
| S1-05 | 34 to 44 | dissolve 12 | Push 1.00 to 1.16 toward her | Face right, empty dark on the left. The drawing is already tight, so 1.16, not 1.20, to keep the chin |
| S1-06 | 44 to 50 | soft cut 6 | Push 1.00 to 1.12 toward the dark lane | His plate held in the bottom right corner throughout. Faint mist layer drifting right |
| S1-07 | 50 to 57 | dissolve 16 | Push 1.00 to 1.15 | Plate on the right two thirds, the post base stays top left |
| S1-08 | 57 to 67 | dissolve 16 | Push 1.00 to 1.15 toward the doorway | Her silhouette kept clear of the right edge; his plate in the bottom left corner is partly cut at the end |
| S1-09 | 67 to 75 | soft cut 8 | Pull back 1.20 to 1.00 | Starts on the lit verandah, opens to the dark lane. Faint mist layer |
| S1-10 | 75 to 82 | soft cut 6 | Push 1.00 to 1.15 toward fingers and rim | Hard cut to black at 82.0 exactly |
| BLACK | 82 to 85 | hard cut | | Frames 1968 to 2039 (72 frames), not shortened. Frame 2040 is still black (the fade up starts there); the first visible morning frame is 2041. Frame 0 is black too (fade up) |
| S1-11 | 85 to 92 | fade up 12 frames, starting at 85.0 | Push 1.00 to 1.18 toward plate and feet | Source is already 16:9 |
| S1-12 | 92 to 101 | soft cut 6 | Push 1.00 to 1.18 | Eyes on the upper third, plate rim in the bottom left corner at the start |
| S1-13 | 101 to 108 | soft cut 6 | Push 1.00 to 1.12 past his shoulder toward her | He slides out left as we push |
| S1-14 | 108 to 113 | soft cut 6 | One push 1.00 to 1.15 across S1-14 and S1-14b (no reset at 113) | Square frame: forehead cut above the bindi, chin kept in both drawings |
| S1-14b | 113 to 119 | crossfade 8 | (same push continues) | These are two drawings (wall lines up, head sits about 10 px apart), so the face change is a short crossfade. At 12 frames the double face showed |
| S1-15 | 119 to 124 | dissolve 20 | Pull back 1.12 to 1.00 | Amma right, both mats and the empty plate |
| S1-15b | 124 to 131 | dissolve 20 | Pull back 1.18 to 1.00 from the doorway, still moving at the last frame | The director's nested 3.0 to 1.0 pull back is not possible: S1-15 and S1-15b are different camera angles. Faint mist layer drifting left. No fade out at the end |

**Title.** "DO THALIYAN", Didot (macOS system serif), wide spaced capitals, dark ink on the pale sky between the trees.
It is attached to the picture (it pulls back with the sky). Fades up from **126.0 s**, full by 128.5 s, holds to 131.0.
The brief said both "129 s" and "5 s before the end" (which is 126 s), and the director's table says 2:04; 126 was
taken. One constant, `TITLE_AT` in `build_s1.py`.

## Known compromises

- **S1-04** shows both plates fully only in about its last 3 s (the tilt reveals them); its push is about 0.4% per second.
- **Pushes under the 1.5% per second rule** because the drawing is already tight or the subject sits at the edge:
  S1-14/14b about 1.2%, S1-08 about 1.3%, S1-05 about 1.4%. All still drift sideways as well, none is a still.
- **S1-14 to S1-14b** is a crossfade between two drawings (8 frames), against the director's rule.
- **Mist** on S1-06, S1-09, S1-15b is very faint: you may not notice it.

## Not done (frames or states we do not have)

Moths, the door opening (S1-01, S1-08, S1-11), hands setting the plates (S1-03), the hand arriving (S1-10: the one
frame already touches the rim), every face change the director timed inside a shot (S1-02, S1-05, S1-12, S1-14),
rack focus, parallax layers (S1-04), the villager's turn and his layer moving away (S1-13), the bird and the tiny
villager in S1-15b. Steam was tried as a soft particle layer and removed: it read as bars of light, not steam.

## Motion design suggestions (for Sourabh to decide)

| # | What | Cost | Value |
|---|---|---|---|
| 1 | **S1-10 hand arrival:** 2 more drawings (no hand; hand half way, hovering) and crossfade or slide them in | 2 images | Highest. Now the hand is there from the first frame, so the reveal and the "pause like asking leave" are missing |
| 2 | **S1-04 redrawn at 16:9** (same staging, wider: post and his empty mat left, room above her head) | 1 image | High. It is THE frame and the only shot that barely moves; a wide redraw allows the real push 1.00 to 1.18 and the track |
| 3 | **Face changes inside the shot** (S1-05 eyes to the lane, S1-12 the smile arriving, S1-14 the smile going) as eyes, brows and mouth states on the same drawing | 2 to 3 feature states per shot | High. These three shots are the acting; now each is one frozen expression under a push |
| 4 | **S1-14 and S1-14b on one drawing** (S1-14b redone as an edit of S1-14: only eyes, brows, mouth) | 1 image edit | Medium high. Removes the short double face at 113 s and allows the slow 12 frame change |
| 5 | **Door states:** S1-01 door closed (then the drawn open one), S1-08 door closed to a line of light, S1-11 no feet yet | 3 images | Medium high. Gives S1-01 and S1-08 their one action; the S1-08 close is the end of her night |
| 6 | **S1-03 hands:** plate 2 not yet set, then set, then hands gone (S1-03b redrawn in S1-03's layout) | 2 to 3 images | Medium. Now S1-03 to S1-03b is a dissolve between two different layouts |
| 7 | **Steam, drawn:** 3 or 4 steam drawings looped on S1-02, S1-04, S1-07 (and none at the end of S1-07) | 1 grid of steam shapes, or a transparent steam clip | Medium. "Steam thins and stops" is how S1-07 says time passed; nothing shows it now |
| 8 | **S1-15 to S1-15b as a true pull back:** S1-15b redrawn from S1-15's angle (side on, floor level) so the medium frame sits inside the wide | 1 image | Medium. The film's last move becomes one unbroken pull back instead of a dissolve |
| 9 | **Parallax on S1-04, S1-08, S1-13:** foreground (post, plate, villager) cut to its own layer with the hole painted in | 1 cut-out and fill per shot | Medium. Depth in the long shots; S1-13 can also let him move away |
| 10 | **Moths:** two small moth sprites circling the bulb in S1-01 (the drawn ones painted out), a moth shadow in S1-04 | 1 clean plate, 1 sprite | Low to medium. Life in the first seven seconds |
| 11 | **Colour grade:** night blue with the warm bulb, pale gold morning, as a tint over the grey boards | Code only | Medium for feel, but it may fight the final colour art. Left out on purpose |
| 12 | **Stronger mist** on S1-06, S1-09, S1-15b (it is very faint now) or a drawn mist plate | Code only, or 1 image | Low |
