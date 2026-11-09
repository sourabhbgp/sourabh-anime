# Scenes 1 to 3, picture v2 (2026-11-03): `render/s1-s3-v2.mp4`

Sourabh's notes on v1: the instant frame changes hurt the eyes (a pose swaps instantly, a hand is suddenly elsewhere); he
wants it fluid, with slow zooms while a shot plays. v2 keeps every story beat, takes only the SMOOTHNESS of the 50K
intro film (`lab/poster-50k/film/build.py`) and the reel four sad mode, and is built the reel skill's way: a
**HyperFrames** project (`video/`: `index.html`, `compositions/s1s3.html`, GSAP), not the Python compositor. Audio:
`audio-s1-s3/mix-A.wav` as of 21:40 (the new spill and "Ohho, Mummy! Phir gira diya?"), muxed by HyperFrames.
No lip flap, no in-betweens. v1 is kept (`render/s1-s3-v1.mp4`, notes below).

Build: `lab/draw-test/.venv/bin/python projects/everyday-ai-totli-zabaan-hi/build/make_hf_v2.py` (exports the
pre-framed panels to `video/assets/img/`, the S3-05 plate, the dive clip, the audio, and writes the composition),
then in `video/`: `npx --yes hyperframes@0.8.78 lint` (0 errors, 0 warnings) and
`npx --yes hyperframes@0.8.78 render --quality high --output ../render/s1-s3-v2.mp4` (1 min 40 s).
The shot list lives in `build/render_s1s3_v2.py` (`SHOTS`); `make_hf_v2.py` reads it.

## The grammar
- **One picture per story beat**, about 1.2 s or longer (most 1.5 to 3.7 s): 30 shots in 58 s (v1: 33 cuts and 66
  panel changes). Extra pose keys that repeat a beat are dropped (last column: say "bring back X").
- **Every shot moves**: a slow zoom (GSAP `power1.inOut`, like the 50K zoompan but eased) about a focus point on the
  emotion, push-in for hurt, pity and effort, pull-out for loneliness (her alone, the empty edge, the doorway). 1.04 to
  1.15; never fixed (freezedetect finds no still stretch).
- **Joins**: a 0.3 s fade between every pair of shots; hard cuts only on the pill box hit (12.41) and the light-off
  (54.61). Two-pose beats crossfade (6 to 12 frames, ending ON the sound) under the running zoom, backgrounds registered.
- **The dive** stays but slower and without the bar fly-through: the street pushes 1.00 to 1.35 toward our window, a 0.3 s
  fade to the house front, which pushes 1.00 to 1.75 into the glass while the drawn interior hazes and the room appears
  in it (0.90 to 1.50, the glass sound), then the facade fades off the room (1.45 to 1.75). Pre-rendered
  (`video/assets/clips/dive.mp4`, 0 to 2.95 s) because the glass mask and haze are not a HyperFrames job.
- **The cord tilt** is a GSAP translate of the tall plate (05a and 05b's own pixels pasted), `power2.inOut`, 42.60 to
  43.35 (0.75 s, was 0.5): it lands on his hand at the plug pull.
- **Borrowed from the reel four sad mode** (`everyday-ai-mummy-birthday-hi/POSTMORTEM.md`, `video/DESIGN.md`): one slow
  move per shot with a smooth ease, soft dissolves, no pops or comic easing, shots 2 to 4 s in the sad stretch (Scene 2).
  **Not done this pass**: foreground/background parallax (needs a matte per panel: her in bed against the room is the
  first candidate), lamp flicker, particles. The time cut keeps its light-only dissolve.

## Shots (mix seconds)
| Shot | In | Length | Panels | Zoom | Focus (x, y of frame) | Join in | Beat it carries | Keys dropped |
|---|---|---|---|---|---|---|---|---|
| S1-01 | 0.00 | 0.95 | S1-01 | push in 1.00 to 1.35 | 0.61, 0.46 | 0.3 s fade | street, the dive begins |  |
| S1-02 | 0.95 | 0.65 | S1-02 | push in 1.00 to 1.75 | 0.51, 0.47 | 0.3 s fade | house front, into the glass |  |
| S1-03 | 1.60 | 1.20 | S1-03a | push in 1.00 to 1.08 | 0.45, 0.45 | under the dive | his line 1 (Khana kyun nahi) | 03b |
| S1-04 | 2.80 | 1.25 | S1-04a, S1-04b at 3.30 (8 f crossfade), S1-04c at 3.55 (7 f crossfade) | push in 1.00 to 1.08 | 0.45, 0.50 | 0.3 s fade | her push (3.10) and her pat (3.55) |  |
| S1-05 | 4.05 | 3.65 | S1-05b | push in 1.00 to 1.12 | 0.25, 0.36 | 0.3 s fade | her try: Be.. be.. bai.. bai.. | 05a, 05c |
| S1-06 | 7.70 | 2.20 | S1-06a | push in 1.00 to 1.06 | 0.55, 0.26 | 0.3 s fade | his line 2 (Ab kya chahiye) | 06b |
| S1-06R | 9.90 | 1.30 | S1-06Ra | push in 1.00 to 1.10 | 0.35, 0.42 | 0.3 s fade | his mimicry lands on her (kya bol rahi ho) | 06Rb (her reach toward his hand) |
| S1-07 | 11.20 | 1.21 | S1-07a | push in 1.00 to 1.10 | 0.45, 0.55 | 0.3 s fade | her reach, the knock (12.13) |  |
| S1-07F | 12.41 | 1.09 | S1-07Fa, S1-07Fb at 12.75 (9 f crossfade) | push in 1.00 to 1.08 | 0.55, 0.62 | hard cut | THE HIT (12.41): box lands, tablets at his feet |  |
| S1-08 | 13.50 | 1.20 | S1-08a | push in 1.00 to 1.10 | 0.25, 0.36 | 0.3 s fade | her shame | 08b |
| S1-09 | 14.70 | 1.25 | S1-09b | pull out 1.06 to 1.00 | 0.50, 0.30 | 0.3 s fade | the earbud: Haan bhai, aa raha hoon | 09a (his eyes drop to the tablets) |
| S1-09M | 15.95 | 1.20 | S1-09M | push in 1.00 to 1.06 | 0.42, 0.50 | 0.3 s fade | Yahan toh roz ka yahi hai, the handset |  |
| S1-10 | 17.15 | 1.85 | S1-10a, S1-10b at 17.47 (8 f crossfade), S1-10c at 17.73 (8 f crossfade), S1-10d at 18.40 (10 f crossfade), S1-10e at 18.72 (8 f crossfade) | push in 1.00 to 1.09 | 0.50, 0.45 | 0.3 s fade | the button (17.27) and the hand beat: curl, hold, slide out |  |
| S1-11 | 19.00 | 1.40 | S1-11b, S1-11c at 20.05 (10 f crossfade) | pull out 1.08 to 1.00 | 0.60, 0.42 | 0.3 s fade | him leaving: Nurse didi aa jayengi, the door (20.05) | 11a |
| S1-12 | 20.40 | 1.30 | S1-12b | pull out 1.06 to 1.00 | 0.45, 0.45 | 0.3 s fade | pats on the empty edge | 12a (handset sliding off her palm) |
| S1-13 | 21.70 | 2.14 | S1-13b | pull out 1.10 to 1.00 | 0.50, 0.30 | 0.3 s fade | alone, the apologetic half smile | 13a |
| S2-01 | 23.84 | 2.50 | S2-01a, S2-01b at 25.05 (10 f crossfade) | push in 1.00 to 1.08 | 0.50, 0.62 | 0.3 s fade | empty floor, her hand comes over the edge (25.05) |  |
| S2-02 | 26.34 | 3.00 | S2-02a, S2-02b at 27.80 (10 f crossfade) | push in 1.00 to 1.10 | 0.45, 0.25 | 0.3 s fade | the reach, the rail stops her (27.80) |  |
| S2-03 | 29.34 | 1.50 | S2-03a, S2-03b at 30.15 (10 f crossfade) | push in 1.00 to 1.10 | 0.45, 0.55 | 0.3 s fade | a few cm short (tablet tick 30.15) |  |
| S2-04 | 30.84 | 2.50 | S2-04a, S2-04b at 32.35 (10 f crossfade) | push in 1.00 to 1.08 | 0.45, 0.25 | 0.3 s fade | once more, she gives up (32.35) |  |
| S2-05 | 33.34 | 2.26 | S2-05a, S2-05b at 34.15 (12 f crossfade) | pull out 1.10 to 1.00 | 0.25, 0.36 | 0.3 s fade | hand to chest, lies back (34.15) |  |
| S2-06 | 35.60 | 1.44 | S2-01a | pull out 1.08 to 1.00 | 0.50, 0.62 | 0.3 s fade | the tablets stay |  |
| S3-01 | 37.04 | 1.16 | S3-01b | push in 1.00 to 1.08 | 0.22, 0.38 | 0.3 s fade | she tries to drink | 01a |
| S3-02 | 38.20 | 1.05 | S3-02a, S3-02b at 38.78 (9 f crossfade) | push in 1.00 to 1.08 | 0.50, 0.55 | 0.3 s fade | the spill (38.30) and the glass on its side (38.78) |  |
| S3-03 | 39.25 | 2.45 | S3-03a, S3-03b at 40.70 (10 f crossfade) | push in 1.00 to 1.06 | 0.50, 0.45 | 0.3 s fade | he comes in (39.30): Ohho, Mummy! Phir gira diya? and wipes (40.70) |  |
| S3-04 | 41.70 | 0.90 | S3-04a | push in 1.00 to 1.08 | 0.70, 0.50 | 0.3 s fade | phone almost dead (chirps 42.15, 42.62) |  |
| S3-05 | 42.60 | 1.80 | tilt, S3-05b at 43.35 (cut), S3-05c at 43.88 (9 f crossfade) | push in 1.00 to 1.06 | 0.55, 0.50 | 0.3 s fade | the cord tilt, the plug pull (43.30), his charger (43.88) |  |
| S3-06 | 44.40 | 1.20 | S3-06a | push in 1.00 to 1.06 | 0.60, 0.45 | 0.3 s fade | he rushes out |  |
| S3-07 | 45.60 | 1.50 | S3-07a, S3-07b at 46.90 (33 f crossfade) | pull out 1.08 to 1.00 | 0.30, 0.42 | 0.3 s fade | the time cut, dusk to night |  |
| S3-08 | 47.10 | 1.75 | S3-08a, S3-08b at 48.75 (10 f crossfade) | push in 1.00 to 1.06 | 0.50, 0.42 | 0.3 s fade | he is back, takes his phone (48.75) |  |
| S3-09 | 48.85 | 1.30 | S3-09a | push in 1.00 to 1.06 | 0.55, 0.50 | 0.3 s fade | the bell stays unplugged (cable tap 49.70) |  |
| S3-10 | 50.15 | 3.25 | S3-10a, S3-10b at 52.41 (8 f crossfade) | push in 1.00 to 1.15 | 0.22, 0.40 | 0.3 s fade | her call, the hard pat (52.41) |  |
| S3-11 | 53.40 | 4.60 | S3-11a, S3-11b at 54.61 (cut), S3-11c at 55.25 (12 f crossfade) | pull out 1.08 to 1.00 | 0.55, 0.45 | 0.3 s fade | Haan haan, bye! (53.43), the light off (54.61, hard), him gone |  |

Scene 3 times follow the new spill audio: S3-02 from 38.20 (tips 38.30, glass on its side 38.78), S3-03 from 39.25 (door
bump 39.30; Beta on screen entering for his whole line 39.50 to 41.73; 03b at dab 1, 40.70), S3-04 41.70 (both chirps),
the tilt 42.60. Everything from 42.15 on is unchanged in the audio.

## QA v2 (reel-qa technical checks, no lip-flap checks)
- Specs: 1080x1920, 30 fps, H.264, AAC 48 kHz, 58.00 s, both streams start at 0. PASS.
- Black 0, flash 0 (`flicker_scan`), dropout suspects 0. PASS. Freezes (1.0 s, n=0.003): none. PASS.
- Gaps: every exported panel covers 1440x2560 (at most a 1 px rounding row, edge-replicated); the dive 0 gaps.
- Frame-to-frame jumps: only at the two hard cuts; the fades spread a change over 9 frames (peak diff 7 to 12); the dive
  push and the cord tilt are the fastest motion (diff 25 to 33 per frame, continuous and eased, no spike).
- Cut against audio (`build/qa-s1s3-v2/qa.json`): the hit, the pat, the spill, the door, his line, the plug, the charger,
  the cable, her slap, the switch and the front door land within 2 frames of their picture change. Beats now carried
  inside a shot instead of on a cut: the push 3.10 (crossfade ends 3.30), the knock 12.13 (S1-07 is up from 11.20),
  "Haan bhai" starts 0.30 s before S1-09 (a J-cut over her shame), her call 50.45 inside S3-10 (from 50.15).
- Loudness of the muxed file: -17.7 LUFS integrated, -2.3 dBTP (final level set on the joined reel).
- Safe zones: as v1 (no text; bottom 20 % content as drawn). Joins S1/S2 (23.84) and S2/S3 (37.04) are 0.3 s fades.

## Taste review (my own read with the review-prompts.md draft questions; no fresh reviewer agent, per the no-agents brief)
- Stops the scroll: the dive is calmer now; the hook's line plays over the moving street and the room. Fine, not stronger.
- Better than v1: no instant pose swaps, every shot breathes, Scene 2 reads as one slow sad stretch.
- Problems, ranked: (1) crossfades between two poses show a double hand at their midpoint (S1-10 curl/hold/slide, the
  05b to 05c plug, S2-01 hand, S3-11 silhouette fading): proper in-betweens would fix them where he names. (2) S1-06R no
  longer shows her reach toward his hand (06Rb dropped for length); the knock insert carries the reach. (3) S1-07 and
  S1-04 panels carry drawn wiggle marks that read comic in a sad scene (art). (4) S3-04 is 0.9 s, the shortest shot.
  (5) S3-07 time cut is 1.5 s and its window strip is small (art framing, v1 note 6).
- Score: about 6.5/10 as a picture-only draft (no lip flap yet); in-betweens on the hand beat and the plug, and lip flap,
  would raise it most.

---

# Scenes 1 to 3, picture v1 (2026-11-03): `render/s1-s3-v1.mp4`

The approved colour frames cut to the approved audio (`audio-s1-s3/mix-A.wav`, Mix A, no music in the hook, Scene 1 =
v3f). 1080x1920, 30 fps, H.264 CRF 15, AAC 256k 48 kHz, 1740 frames = 58.00 s. **No lip flap, no in-betweens** (this
pass is for how the frames sit on the audio and the emotions). Scene 3 ends at 56.25 (f1688); S3-11c (dark empty
doorway) holds to 58.00 so the mix plays out whole (front door, bike: the head of Scene 4).

Build: `lab/draw-test/.venv/bin/python projects/everyday-ai-totli-zabaan-hi/build/render_s1s3.py` (about 1 min).
QA: `build/qa_s1s3.py` (strips and sheets in `build/qa-s1s3/`, `qa.json`). Frame log: `build/s1-s3-v1-frames.json`.

## Upscale
**Real-ESRGAN ncnn-vulkan, `realesr-animevideov3`** (already in `~/tools/realesrgan`): x3 for every panel (466x832 to
1398x2496), x4 for the two exterior frames (S1-01, S1-02: the dive zooms into them). Then a pre-filtered cubic warp
down to 1080x1920. Compared on S3-10b against Lanczos (soft) and `RealESRGAN_x4plus_anime` (shifts the colours, makes
the pale lip line read as teeth): animevideov3 keeps the colours and the line work. No extra sharpening. The upscales
live in `build/up/` (600 MB, heavy media, not in git; the script rebuilds them if missing).

## Camera (only where the board names a move)
- **S1-01** (0.00 to 0.90): push to the board end box (zoom 2.0 toward the house), ease-in, log rate 0.004 to 0.047 per frame.
- **S1-02 dive** (0.90 to 2.00): hard cut on motion to the house front, then one dolly through the glass. Two planes: the
  facade (scale 1/(1-d)) and the room S1-03a behind it (depth 7.78), so the room grows slower than the facade. The camera
  goes through the pane right of the centre mullion (Beta's pane). The drawn interior in the window hazes over
  (blur 0 to 8 px, amber glaze, f27 to f33); **under the haze it is swapped for S1-03a (f32 to f37)**; the room then
  sharpens (f37 to f46) as the glass clears. The facade leaves the frame on f45 (1.50 s, the end of the glass sound);
  the room eases to a stop on f60 (2.00 s) at 1.055x of its cover crop. 0 gap pixels on every frame.
- **S1-09**: static 4 degree clockwise tilt of the whole plate, 1.125x crop. Direction was my pick.
- **S1-10**: slow eased push 1.00 to 1.087 (board box [4,4,92,92]) over the whole cut, through all five panels.
- **S3-05**: tilt down the grey cord on the tall plate (the plate with 05a's and 05b's own pixels pasted where they differ,
  so his hand is already at the socket), eased (smootherstep), **42.90 to 43.40**; lands exactly on 05b's framing, hard
  cut to 05b, then 05c on the charger click.
- **S3-07**: light-only dissolve 07a to 07b (45.60 to 46.90), same pixels except the window panes.
- Every other cut is fixed. Panels change by hard cut.
- **Registration inside cuts** (whole-frame similarity from SIFT on the static room; only with 40+ inliers and a 4+ px
  jump): S1-03b (drawn 3 % bigger, 15 px off: now holds the room), S1-05c (6 px), S1-06b (17 px, turned 0.45 degree; the
  cut gets a 1.038 zoom so it covers; the strip shows the room holds). Others were within 4 px and are left as drawn.

## Cut list (mix seconds; frame = round(t x 30))
Times are frame starts (frame / 30), so a 0.01 s difference from the board is rounding, not drift.
| Cut | In | Panels (in) | Lands on |
|---|---|---|---|
| S1-01 | 0.00 | S1-01 | street ambience; his line from 0.50 |
| S1-02 | 0.90 | S1-02 (dive) | glass 0.90 to 1.50 |
| S1-03 | 1.50 | 03a 1.50 (stop 2.00), 03b 2.40 | "Dawai bhi khaani hai" (1.89) |
| S1-04 | 3.00 | 04a 3.00, 04b 3.10, 04c 3.53 | scrape 3.10, pat 3.55 |
| S1-05 | 3.90 | 05a 3.90, 05b 5.17, 05c 6.43 | Be 4.00, bai 5.19, bai 6.45 |
| S1-06 | 7.60 | 06a 7.60, 06b 9.40 | line 2 from 7.85 |
| S1-06R | 9.90 | 06Ra 9.90, 06Rb 11.87 | reach rustle 11.88 |
| S1-07 | 12.00 | 07a | knock 12.13 |
| S1-07F | 12.40 | 07Fa 12.40, 07Fb 12.50 | THE HIT 12.41 |
| S1-08 | 12.80 | 08a 12.80, 08b 13.10 | ring, then silence |
| S1-09 | 14.20 | 09a 14.20, 09b 14.40 | "Haan bhai" 14.40 |
| S1-09M | 15.80 | 09M | "Yahan toh roz ka yahi hai" 15.83 |
| S1-10 | 17.10 | 10a 17.10, 10b 17.40, 10c 17.50, 10d 18.30, 10e 18.60 | button 17.27, line 4 17.46 |
| S1-11 | 18.70 | 11a 18.70, 11b 19.03, 11c 20.03 | "Nurse didi" 19.03, creak 20.05 |
| S1-12 | 20.30 | 12a 20.30, 12b 20.43 | pats 20.45, 20.87, 21.30 |
| S1-13 | 21.60 | 13a 21.60, 13b 22.10 | room only, to 23.84 |
| S2-01 | 23.84 | 01a 23.84, 01b 25.03 | hand over the edge 25.05 |
| S2-02 | 26.34 | 02a 26.34, 02b 27.80 | rail creak 27.80 |
| S2-03 | 29.34 | 03a 29.34, 03b 30.10 | tablet tick 30.15 |
| S2-04 | 30.84 | 04a 30.84, 04b 32.33 | gives out 32.35 |
| S2-05 | 33.34 | 05a 33.34, 05b 34.13 | lies back 34.15 |
| S2-06 | 35.84 | S2-01a | the bookend |
| S3-01 | 37.04 | 01a 37.04, 01b 37.50 | glass lift 37.30 |
| S3-02 | 38.44 | 02a 38.44, 02b 38.77 | spill 38.48, rim 38.78 |
| S3-03 | 39.44 | 03a 39.44, 03b 40.90 | door 39.50, dabs 40.95 |
| S3-04 | 42.44 | 04a | chirp 42.62 |
| S3-05 | 42.90 | tilt 42.90 to 43.40, 05b 43.40, 05c 43.87 | plug out 43.30, charger 43.88 |
| S3-06 | 44.53 | 06a | he rushes out 44.60 |
| S3-07 | 45.33 | 07a, dissolve to 07b 45.60 to 46.90 | time cut, night, dog 46.55 |
| S3-08 | 47.33 | 08a 47.33, 08b 48.73 | back 47.55, cable off 48.75 |
| S3-09 | 49.53 | 09a | cable tap 49.70 |
| S3-10 | 50.23 | 10a 50.23, 10b 52.40 | pat 50.30, Be 50.45, bai 52.41 |
| S3-11 | 53.40 | 11a 53.40, 11b 54.60, 11c 55.00 | "Haan haan, bye!" 53.43, switch 54.61, door 55.31 |

Times off the board, on purpose: S3-04 is 0.47 s (board 0.70) and the S3-05 tilt starts 0.24 s early and is 0.5 s (board
about 0.6 s) so the camera arrives on his hand as the plug comes out (43.30) instead of mid-tilt. Board-silent b/c panels
were placed on their audio events (column 4).

## QA (reel-qa, without the lip-flap checks)
- **Specs**: 1080x1920, 30 fps, H.264, AAC 48 kHz stereo, 58.00 s. PASS.
- **Black / flash / dropout**: 0 black, 0 flash (`flicker_scan`), 0 dropout suspects. PASS.
- **Gaps**: 0 uncovered pixels on all 1740 frames (dive and tilt included). PASS.
- **Frozen frames** (`freezedetect` 1.5 s): 7.60 to 9.40 (S1-06a under line 2), 9.90 to 11.87 (S1-06Ra under line 2),
  22.10 to 23.83 (S1-13b), 27.80 to 29.33 (S2-02b), 30.83 to 32.33 (S2-04a), 34.13 to 35.83 (S2-05b), 40.90 to 42.43 (S3-03b),
  45.33 to 47.33 (S3-07: the light dissolve is too faint for the detector), 50.23 to 52.40 (S3-10a under her call), 55.00
  to 58.00 (S3-11c). All are board holds; the two under speech (S1-06, S1-06R, S3-10a) are where lip flap or a named
  in-between belongs. **These are the places for Sourabh to name for the animation pass.**
- **Cuts**: every picture change stripped 6 before / 12 after (`build/qa-s1s3/cut-*.png`): clean hard cuts, no strip
  uncovered, no double exposure, no face over face. The only interior-over-interior mix is the dive's haze swap (tiny,
  blurred faces, 0.17 s).
- **Cut against audio** (`qa.json`): every listed event lands within 2 frames of its picture change, except the
  designed ones inside a held panel (later pats, breaths, dabs). Picture/sound mismatches to know about: the mix has a
  towel (dabs, "towel dropped on the tray" 41.48) but the board and 03b show palm dabs and no towel; the bell plug drops
  (43.56) while 05b still shows it in his hand (05c shows it on the tiles from 43.87).
- **A/V start**: both streams start at pts 0. PASS.
- **Loudness of the muxed file**: integrated **-18.0 LUFS**, true peak **-2.4 dBTP**, LRA 11.2 LU; no silence under
  -45 dB for 1 s. As NOTES.md says, the final level is set on the joined reel.
- **Safe zones** (`safe-sheet.png`, IG UI shaded, bottom 20 % line at y 1536): no text anywhere. Heads and faces are
  clear of the UI. Art content that sits in or on the bottom 20 % as drawn: the tray and plate (S1-04, S1-05, S1-07,
  S1-12, S3-01, S3-02, S3-10), the pill box and tablets on the floor (S1-07F, S2-01, S2-02, S2-06, at about 75 to 80 %),
  the bell adapter on the tiles (S3-05c, S3-09a, about 77 %), her hand with the handset (S1-11, S3-06, S3-11). Framing
  is the drawn one; moving any of these needs a reframe or redraw (his call).
- **Scene joins** (`joins.png`): S1 to S2 at 23.84 (top shot to the floor insert, same room, same light), S2 to S3 at
  37.04 (floor bookend to her single, the grey cord continues). Same style and colour; no jump in look.

## For Sourabh (art issues, not fixed: no art regenerated)
1. **S3-01b jumps at 37.50**: it is a whole-frame edit drawn about 6 % bigger than 01a. Registering it needs a 1.11x crop
   that pushes her face out of the left edge, so it is cut as drawn. A redraw of 01b on 01a's plate would remove it.
2. **S1-08 a to b**: the tray sits a little differently (small, under 4 px registration, left as drawn).
3. **The towel**: the sound has a towel; the picture has palm dabs. One of them should change.
4. **S1-13 pull-out** (board: optional, your call): left fixed.
5. Bottom 20 % content as listed above.
6. **The S3-07 time cut reads weakly**: the only change between 07a and 07b is the window strip at the left edge (38 px
   of 468, 1.2 % of the frame), so at phone size dusk to night is hard to see; the sound (night insects, dog, piano lift)
   carries it. A framing with more window, or a light change on the room itself, would show it.
7. **S3-11b to 11c at 55.00**: his silhouette goes by hard cut (he vanishes from the doorway). The board has no panel of
   him stepping out; a named in-between would fix it.
