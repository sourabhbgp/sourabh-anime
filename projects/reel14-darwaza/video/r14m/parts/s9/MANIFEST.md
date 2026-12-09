# r14m package s9: scene 9, the swipe point (R14M-S9-BRIEF.md)

## Replaced range (one clip)

| r14l frames [a, b) | clip | frames | length change |
|---|---|---|---|
| [2343, 2857) (1:18.10 to 1:35.23) | `s9-r14l-2343-2857.mkv` | 514 (= b - a) | none |

- Encode: FFV1 level 3, lossless, 1080x1920, 30 fps, pix_fmt bgr0 (the rendered RGB exactly; checked pixel-exact
  against the PNGs at 2343, 2600, 2856). r14l is x264 yuv420p, untagged colour; feed this clip to the splice as RGB
  frames (as shot_splice reads PNGs) and encode once with the master's x264 settings.
- Frames 2343-2389 and 2394-2417 are pixel-identical to the unchanged chain render (only the codec differs from
  r14l). 2857-2886 (colleague wide) is not in the clip: keep r14l.
- Audio: **unchanged**. No picture was removed, so no audio edit. Every line keeps its place on the clock.

## What changed

| r14l frames | shot | before (r14l) | after |
|---|---|---|---|
| 2343-2417 | corridor, his line | mouth flap only | + one blink at the pause "...hoon. / Kaisi ho?" (2390-2393: half, closed, closed, half), eyes only |
| 2418-2640 | HER face | her face 2418-2499 only (2 mouths, the closed one on the open-laugh jaw), then the corridor still 2500-2652 under her line | her face carries her whole line (7.4 s): lip sync charted, 3 mouths each with its own jaw, a happy blink, a blink that turns her eyes to the front door, push into her face |
| 2641-2856 | HIS close | 04a (look away) 2653-2692, a 6-frame whole-drawing dissolve to 04c, 04c frozen 4.5 s, dissolve to 04d | one locked head (04c), features only: eyes widen, "...Mummy?" charted, lips parted under "Rakhti hoon", one slow blink, 04d sad face on "bahut kaam hai", a quick blink after it |

### Her face (2418-2640)
- Mouths: closed = r13 `S9-02a-m1`, mid = r13 `S9-02a-m2`, both upscaled with `scripts/upscale_art.sh` (the same
  Real-ESRGAN step that made the plate: it reproduces `S9-02a-hd` exactly), ECC-registered on the upper face, pasted
  through ONE lower-face mask (mouth, chin and the whole jaw line, not the hair bun or the phone), so the jaw rises
  on closed and drops on open. Open = the plate. Files: `art/r14m-s9/feat/her-m0.png`, `her-m1.png`,
  `her-mouth-mask.png`.
- Chart (voice stem `sound/r14/stems-r14k-voice.wav`, r14l clock, words from whisper: `art/r14m-s9/prep/words.json`,
  per-frame level and brightness: `prep/vlev.txt`, `prep/feat.txt`), picture leads by 1 frame. Closed on the B of
  "Beta" (to 2423), the m of "aaram" (2609-2613) and the b of "bajana" (2619-2620); open on "taa", "ho", "ga",
  "dhaa", "ar", "aana", "au", "an", "aa-raa", "ba", "jaa", "na!"; mid on the rest; one closed frame on the
  stops inside long mid runs (2457, 2466, 2475-2476, 2522, 2579, 2589), so no shape holds still over 0.4 s while she talks.
- Eyes (Codex edits of her face crop, eyes only, `art/r14m-s9/raw/her-eyes-*.png`, registered, eye mask): happy blink
  2502-2505 after "gayi?"; at "aur ghanti" a blink (2554-2557) that opens with her eyes on the front door
  (picture left, behind her), held bright on the door through "aaram se bajana!" (2558-2640).
- Push: the old s9-2 rate (6e-4 per frame) through the shot, anchored on her face (0.60, 0.38), plus one eased push
  (+0.03, smoothstep) from 2584 to 2640 on "aaram se bajana". Hard cut to him at 2641, on the end of her line
  (the old cut was at the same moment on the corridor).

### His close (2641-2856)
- Locked head = the chain's S9-04c plate (the `-gr` grey-temple plate, as r14l). Feature drawings: Codex edits of the
  04c face crop (`raw/b04c-eyes-mid|wide|half|closed.png`), and S9-04d registered onto 04c for its sad eyes and closed
  lips (`feat/b04d-on-b04c.png`). All changes are straight swaps (a features dissolve doubled the brows).
- 2641-2650 eyes as 04c, lips closed; 2651 mid-wide; 2662 wide (the realisation, in the silence after her line).
- "...Mummy?" (2669-2694): closed through the M hum to 2672, parted 2673-2678 ("u"), closed 2679-2680 ("mm"),
  parted 2681 on ("my?"), lips stay parted under "Rakhti hoon".
- Slow blink 2747-2755 at "Rakhti hoon, Beta. |" (half, half, 5 closed, half, half); eyes come back as 04c (the
  shock settles). 2800 half-lid, 2801 S9-04d's sad eyes and closed lips on "bahut kaam hai"; quick blink 2836-2839.
- Push: the old s9-4 rate (`zrate(204)`) and anchor (0.40, 0.32), from 2641. Snow layer as the chain (`s9-4`).

## Not done (and why)
- **Her small head bob on "Seedha ghar aana"**: a nod is a new head pose (whole-head drawings plus her mouth on the
  nodded head); not drawn in this package. Her blinks, the glance and the push carry the shot.
- **Her free hand or the pallu**: her free hand is out of frame; a pallu move needs new body drawings. Not done.
- **His phone hand drop (10-15 px) and the breath**: Codex's hand-down drawing dropped the hand about 100 px and lost
  the watch (unusable, `raw/b04c-hand-down.png`); a rigid arm cut-out needs a clean arm mask and no segmentation model
  is installed (a download is a side effect I did not take). Not done.
- **Length**: 0 s saved. The only silent picture inside the scene is 2641-2668 (0.9 s before "...Mummy?") and
  2829-2856 (0.9 s after "kaam hai"); they now carry his eyes widening and the sad face, so I kept them.

## Step 0 (baseline)
`render_s9m.py --old` = r14l's chain (`video/r14/render_r14l.py`) unchanged. Chain frame = r14l frame + 603 for
r14l [2294, 2887) (r14l = r14k; r14k = r14j + 85 after 1720; r14j = r14i - 344 in [2209, 2802); r14i = r14h - 479;
r14h = r14h-c + 135 after 2812; r14h-c = r14f below 3720). Re-rendered 593 frames vs decoded r14l: mean abs 2.7
(max 4.4, on the colleague wide), a flat level offset of -1.1 to -3.9 (encode generations), blurred structural
residual at most 3 after the offset: codec level, no structural difference. PASS.

## Files
- `render_s9m.py` (the build; `--old` = r14l's chain), `s9-r14l-2343-2857.mkv`, `before-after.png` (top strip:
  r14l, every 12th frame; under it the new frames; then full-size face crops before/after), `REPORT.md`.
- Art: `art/r14m-s9/ref` (crops sent to Codex), `raw` (Codex output, `codex-images.jsonl`), `feat` (registered
  plates and masks the build reads), `prep` (the registration scripts as run, with scratch paths, plus the charts).
