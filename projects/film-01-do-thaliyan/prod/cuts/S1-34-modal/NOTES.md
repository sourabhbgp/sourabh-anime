# S1-34 video-model arm (AniSora V3.2 on Modal). A/B against the drawn walk (option A)

Start 23:06:46, MP4 written 23:21:31, notes 23:24 (2026-11-13). **About 17 minutes wall clock**, of which 9.5 min was
the Modal run. Result: `render/cuts/S1-34-modal.mp4` (1920x1080, 24 fps, 72 f, no audio).

## Cost
| | |
|---|---|
| Modal app | `s1-34-modal-walk` (ap-mZW3HVmA8IDmqojlBHhub8), stopped. Reused the Cloud River image (cached, no build) and the read-only `anime-video-weights` volume |
| GPU | 1x H100 80GB, ONE container for all 3 clips. Container 540 s: model load 111 s + 156, 137, 137 s per clip. Peak VRAM 39.8 GB (flash-attn) |
| Dollars (from container seconds at Modal rates in the script: H100 $3.95/h, memory $0.008/GiB/h x 96 GiB) | GPU $0.59 + memory $0.12 = **about $0.72 for 3 clips, $0.24 per clip** (CPU a cent or two). The CLI has no billing command; check the dashboard for the exact figure. Cap was $3 |
| Images | **0 new Codex images.** Keyframe built by code from existing art |
| Local | Real-ESRGAN animevideov3 x2 on 72 frames: about 20 s |

## Method
1. `key.py`: start keyframe = `S1-34/r3/ext-raw.png` (lane plate) + `r3/base.png` (the side-on base, scaled to 620 px tall,
   at 0.4 of frame from the right, field line at his chest) + the `r3/verge-raw.png` grass band stretched over y 700 to
   941 so the feet hide to the ankle (option A staging). `key.png`.
2. `modal_s34.py` + `jobs.json`: first-frame I2V, 832x480 (model returns 832x464), 73 frames at 16 fps, 8 steps,
   shift 5, guide 1.0. Three prompts: v1 track (motion score 4), v2 "tired" wording (motion 4), v3 = v1 at motion 3.
3. `finish.py v3-track-calm`: first 72 source frames, x2 upscale, scale to 1080 high, centre crop 1920, played ON ONES
   at 24 fps. The 16 fps source is slowed to 0.67x, which gives about 13 to 14 frames per step, the card's pace.

## Viewer check (my own; no checker agent per brief). Sheets: `sheet-*.jpg`, `strips.jpg`, `legs-*.jpg`, `faces.jpg`
- **Smooth: yes.** No vibration or boil. Legs alternate cleanly on every frame (`legs-v3.jpg`, f40 to f55), no tangled
  or doubled legs, knees bend, the body bobs a little. Frame-to-frame difference flat (mean 10.5, max 12.3 of 255):
  no flash, no jump. This is the thing the drawn route has not managed in 4 rounds.
- **Camera follow: yes.** Lane slides about 7 px/f (at 832 wide), far trees about 0.5 px/f, so the parallax is right.
  He drifts about 7% of the frame to the left over the cut (walks a little faster than the camera): reads natural.
  The verge slides at the lane's speed (no extra parallax for the near grass).
- **Same man: mostly.** v3 keeps the face, grey hair streak and grey moustache to the last frame; gamchha stays on
  the LEFT (near) shoulder; small can on the handlebar, big can on the carrier, black roadster with bell all hold.
  Drift: the gamchha's red-white check turns blotchy in the second half (worse after upscale); the chappals become
  bare feet (mostly hidden by the grass). v2 drifted more (hair darker, moustache gone, looks younger by f72): rejected.
  v1 is between the two.
- **Style: mild drift.** Still reads as cel figure on a painted background, but softer and more "painted AI" than our
  flat cel frames: the line weight thins and shading gets airbrushed, more so after the upscale.
- **Background: stable.** Field, tree line, sun and lane do not swim or morph; the sun stays put in the sky.
- **Card deviations** (the option A staging, same as the drawn arm): constant size, no depth growth, no verandah corner,
  no eyes-to-verandah turn at f34 (not prompted; would need a second clip or a cut), sun is in front of him (the
  extended plate's sun is at picture left), not behind him as the card's light. Kit (mist, dust, bird) not added.

## Would this route be cheaper for S1-35 and S1-39?
**Yes, by a wide margin, for body actions.** Drawn S1-34 so far: 35 min + 19 Codex images in round 1, still uneven,
and round 3 in progress. This arm: 17 min, 0 images, $0.72, and the walk is smooth on the first try.
- **S1-35** (lane level, his feet and front wheel passing right to left, slowing step): good fit. Keyframe from the
  same base + plate by code (or 1 Codex image for the low angle). Risk: feet in full view at close size, chappal and
  wheel spoke drift; cut at 2 to 3 s.
- **S1-39** (the same man turns round): fits as a body action, but a turn is where identity drifts most (back of the
  head, gamchha side). Give it the start AND end keyframe (first+last I2V, which the script supports), 2 to 3 s.
- Batch both shots (2 to 3 variants each) in ONE container: about 15 min H100, about $1.2 to $1.5 total.
- Weak points to plan for: the gamchha pattern and the cel line softening. Counter them with shorter clips (cut
  before the drift), motion score 3, 3 seeds and pick the take, and a lighter upscale (Lanczos only, or x2 with less
  denoise) to keep the line.
