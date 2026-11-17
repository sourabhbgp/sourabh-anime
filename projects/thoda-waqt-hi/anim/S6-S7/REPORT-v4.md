# Scenes 6+7 v4: Sourabh's round on v3 (worker build67b, 2026-11-17; NOTES-SOURABH-v2 item 27 a-d + orchestrator e)

Files: `S6S7-v4.mp4` (24 fps, 416 frames, 17.33 s), `S6S7-v4-30fps.mp4` (520 frames), `S5S6-join-v4.mp4` (Scene 5 v5
from its file 9.35, then v4 at 30 fps, 19.99 s). Watch: http://127.0.0.1:8771/S6-S7/watch.html (top). Audio alone:
http://127.0.0.1:8772/S6-S7/listen-v6.html (v6 on top, E1 under). Contact sheet 2 fps: `work/contact-v4-2fps.jpg`. QA
frames: `work/qa-S6S7-v4/`, `work/qa-S6S7-v4-30fps/`. Build: `render_v4.sh` (`build_s6s7.py --v4`).

## What changed (v3 > v4): 2.41 s shorter, all before the hall line
| item | v3 | v4 |
|---|---|---|
| a. S6-02 feet | 2.5 to 4.0 (1.5 s + soft cuts) | 0.90 to 1.59 (**0.69 s**) |
| b, c. S6-01 walk + gate | the whole walk from the far lane, the gate swinging fully open (walk-20, then the S6-01b plate) to 2.5 | the walk from its clock 0.75 (he is mid-lane under the end of the S5 dissolve), **ends on walk-19: the gate only a little open**; walk-20 and S6-01b dropped; 6-frame soft cut to the feet at 0.90 |
| d. S6-04b smile | sly half-smirk, narrowed eyes, side glance | **warm, open, boyish smile, soft open eyes** toward her voice (Codex in-place edit, try 1 of 2; eyes, brows, mouth only; head, hair, jacket = the plate's pixels; new blink lids drawn from the new face); still swapped inside the 4.89 blink |
| e. blinks | the S6-04 swap blink only | + **one**: Mummy's slow blink on P5 as her laugh settles, **t' 11.36 to 11.61** (half 2, closed 3, half 2 frames), eyes open before and after |
| everything from S6-03 on | | v3 exactly, 2.41 s earlier (hall 1.59, his call 1.99, kitchen 6.79, P4 10.19, lean 10.89, P5 > X 12.59 to 13.59, final chord 14.41, end 16.99) |

Blinks, all of Scenes 6+7 (item e list): (1) S6-04 at 4.85 to 4.94, the a > b smile swap inside it (existing; its b lids
redrawn for the new smile); (2) NEW: Mummy on P5, 11.36 to 11.61. Considered and not added: a blink under the P4 > P5
laugh cross (it would close laughing eyes, against his "eyes open when laughing"); S6-03 after his call (no picture
change there, so an idle blink). Smile try 2 (a bigger beaming grin) kept as the runner-up:
`faces/smile4/raw/him64b-smile-t2.png`.

## Audio v6 (`audio/S6-S7/S6S7-v6-E1short.wav`, `timing-v6.json`, `mix_s67.py` END_V=E1 V6=1)
- One bar = 2.41 s removed. ONE music splice, centred on the S6-01 > S6-02 cut (t' 0.90): the old walk edit
  (154.40 > 168.80, approved) is replaced by one jump one bar longer, source 153.72 > 170.53 (16.81 s), 0.40 s equal
  power; chroma 0.73 (the approved edit was 0.68); the louder bar after it ridden -3 dB back to 0 by t' 1.75.
- Re-laid from E1's own stems: the walk sounds 1.10 s earlier (gate latch t' 0.85 on walk-19's drawing, the hinge only
  begins and is cut by the feet); the threshold bed comes in on the cut; the bare step in at 1.14; the hall step 1.64.
  The kick-off and left flip-flop sounds go with the shortened feet shot.
- Null test against E1 shifted by 2.41 s: from the hall line (t' 1.99) to the end residual **-149 dB** (bit-equal
  but for float rounding). The S5 handover is unchanged (residual -35 dB vs S5 v5, as v3).

## Scripted QA
| check | 24 fps | 30 fps |
|---|---|---|
| frames / duration | 416 / 17.33 s | 520 / 17.33 s |
| black / flash / dropout | none / 0 / 0 | none / 0 / 0 |
| loudness | -15.3 LUFS, TP **-1.8 dBFS** | the same |
| silence > 1 s under -45 dB | none | none |
| freezedetect | 15.23 to 16.73 (scene t'): the still last hold | 14.88 to 16.78: the same |
| S5S6-join-v4 | -15.0 LUFS, TP -1.8 | |

- True peak: the first mux at AAC 192k read -0.4 dBTP (the codec overshoots on the "Ka" of "Kahan", t' 2.94; the 2.41 s
  shift put it on a different AAC frame; the wav peaks at -1.9 there as in E1). All three v4 files are muxed at AAC
  **256k**: -1.8 dBTP.
- Freezedetect: the camera is still on the house from the final chord to the end by the approved plan; drips, rings,
  shimmer and the window move (about 10% of pixels per 0.5 s; frame step median 0.16), below the detector's noise
  floor. Same as v3 (where only the 30 fps file flagged it). If he wants it "more alive", the fix is more water
  movement in the hold, not camera.
- Mouths (strips): "Mummy! Kahan ho?" per syllable, kitchen (gif2), P4/P5 laughs: all v3's charts, shifted.

## Open / for the orchestrator
- Scene 5 is being re-rendered (qa45: S5-v6). S6+7's first 0.7 s carry Scene 5 v5 (the dissolve picture from
  `build_s5_v5`, the audio head from S5 v5's stems). If S5 v6 is approved, re-run `END_V=E1 V6=1 mix_s67.py` and
  `render_v4.sh` with the S5 v6 builder/stems, or the join will not match.
- The full film was NOT re-joined (per the brief).

## Code
`build_s6s7.py --v4` (frame_v4: the clock warp, walk_v4, the v4 face patches and V4_LIDS), `faces/smile4/`
(build_smile4.py, jobs, raw, states, S6-04b-v4.png), `mix_s67.py` V6 block + timing-v6, `qa_s6s7.py` v4 clock,
`render_v4.sh`, `audio/S6-S7/listen-v6.html`.
