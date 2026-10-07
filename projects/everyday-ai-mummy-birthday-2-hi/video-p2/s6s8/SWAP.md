# S6 / S7 v6 / S8 / S2 v7: art swap and re-render (2026-10-07)

All paths from P2 (`projects/everyday-ai-mummy-birthday-2-hi/`). Plan: `video-p2/s6s8/STORYBOARD.md`.

## State

Every storyboard panel had landed in `media/art/` by the time the scenes were built (E5 `p2s7-door-down` last), so the
drafts already use REAL art. Nothing is a placeholder. `video-p2/s6s8/make_art.py` still writes a labelled placeholder
for any panel that goes missing, and real art always overwrites it.

## Storyboard name -> art file (the art agent's names; the code uses the file names)

| Storyboard | File (`media/art/<file>-hd.png` -> `video/assets/img/p2/<file>.png`) | Used in |
|---|---|---|
| A1 `p2s6-room` | `p2s6-desk` (monitor glass painted dark in code: S2 switched the PC off, the art drew it lit) | S6 dk |
| A2 `p2s6-tiptoe` | `p2s6-tiptoe` | S6 tp |
| A4 `p2s6-set` | `p2s6-setdown` | S6 st |
| A3 `p2s6-knock` | `p2s6-knock` | S6 kn |
| E1 `p2s6-knock-mid` | `p2s6-knock-mid` (hard swap 4.10) | S6 kn |
| B1 `p2s6-elbow` | `p2s6-bump` (also the source of the dome sprite `p2s6-dome-sprite.png`, cut in code) | S6 bp |
| B2 `p2s6-plate-open` | `p2s6-open` | S6 op, S7 v6 po |
| B3 `p2s6-lid-floor` | `p2s6-floor-dome` | S6 fl, S7 v6 lf |
| E2 `p2s6-freeze` | `p2s6-freeze` (drawn as a wider camera than knock-mid, so it reads as a cut, which is fine: the inserts sit between) | S6 fz |
| B4 `p2s7-cover` | `p2s6-recover` | S7 v6 cv |
| E3 `p2s7-door-v4-open` | `p2s7-door-v4-open` | S7 v6 ws (dissolve target) |
| E4 `p2s7-door-worry` | `p2s7-door-worry` | S7 v6 wo, ws |
| E5 `p2s7-door-down` | `p2s7-door-down` (hard swap 1.10) | S7 v6 wo |
| C1 `p2s8-take` | `p2s8-take` | S8 tk |
| E7 `p2s8-take-b` | `p2s8-take-b` (hard swap 0.70) | S8 tk |
| C2 `p2s8-feed` (he feeds her) | **`p2s8-bite`** | S8 fd |
| C3 `p2s8-return` (she feeds him) | **`p2s8-feed`** | S8 rt |
| C4 `p2s8-laugh` | `p2s8-laugh` | S8 lg |

## When a panel is redrawn

Save it as `media/art/<file>-hd.png`, then run the art step and the scene's commands below. The push centres in each
`make_*.py` SHOTS table are panel px measured on these files: check them if a redraw moves the people.

```
P=/Users/sourabh/Desktop/instagram-brand/.venv-parler/bin/python
$P video-p2/s6s8/make_art.py            # copies + trims every panel, bakes the dark monitor and the dome sprite
```

## Re-render (from P2)

```
# S6 (9.20 s)
zsh video-p2/s6/mix.sh && python3 video-p2/s6/make_s6.py --sync
python3 ../../scripts/check_framing.py . ; (cd video-p2/s6/render && npx --yes hyperframes@0.8.78 lint)
cd video-p2/s6/render && npx --yes hyperframes@0.8.78 render --quality high --output s6.mp4

# S7 v6 (47.95 s; v5 stays in render/s7-v5.mp4)
zsh video-p2/s7/mix_v6.sh && zsh video-p2/s7/sync_render_v6.sh
cd video-p2/s7/render-v6 && npx --yes hyperframes@0.8.78 render --quality high --output ../render/s7-v6.mp4

# S8 (4.00 s)
zsh video-p2/s8/mix.sh && python3 video-p2/s8/make_s8.py --sync
cd video-p2/s8/render && npx --yes hyperframes@0.8.78 render --quality high --output s8.mp4

# S2 v7 (10.50 s, already rendered high: render/s2-v7.mp4; v6 untouched)
zsh video-p2/s2/mix_v7.sh && zsh video-p2/s2/sync_render_v7.sh
cd video-p2/s2/render-v7 && npx --yes hyperframes@0.8.78 render --quality high --output ../render/s2-v7.mp4

# the reel (picks s6.mp4 / s7-v6.mp4 / s8.mp4 when they exist, else the latest draft; S1 v13 from S1DIR / S1V)
zsh video-p2/join_full_v2.sh
```

## Files

- `video-p2/s6s8/make_art.py` (art copy, trims, dark monitor, dome sprite, placeholders), `scenelib.py` (S6/S8
  composition writer + render host), `bed.py` (music positions and curves for S6, S7 v6, S8).
- S6: `video-p2/s6/` make_s6.py, music.py, mix.sh, sfx/make_sfx.py (dome-scrape.wav, door-fling.wav for S7 v6), stems.
- S7 v6: `video-p2/s7/` make_s7v6.py, music_v6.py, mix_v6.sh, sync_render_v6.sh, foley-v6.txt, *-v6.wav, render-v6/.
- S8: `video-p2/s8/` make_s8.py, music.py, mix.sh, stems.
- S2 v7: `video-p2/s2/` make_s2v7.py, music_v7.py, mix_v7.sh, sync_render_v7.sh, foley-v7.txt, *-v7.wav, render-v7/.
- Compositions: `video/compositions/s6.html`, `s7v6.html`, `s8.html`, `s2v7.html` (ids s6, s7v6, s8, s2v7).

## Changes from the storyboard

1. S6 is 9.20 s (planned 9.40): the clang-to-line gap is the hook's 1.60 s (S1 v13: clang 13.10, line 14.70; decision 7)
   and take L is 1.29 s of speech (planned 1.8), so line 7.10 to 8.39, lamp 8.55, steps 8.70 / 8.88, latch 9.05.
2. S2 v7 starts on the switch shot (0.52 s before the cut to the glass); the bed fades in over 2.0 s there because
   S1 v13 ends silent. The far clock moved to x.75 so its grid still meets S3's.
3. Music positions: S7 v6 starts its bed 0.50 s earlier in the file than v5 did, so S8 (4.00 s) ends exactly where S9 v3
   continues (S9 is not re-rendered). The jump sits inside the silence between the clang and O4.
4. The S7 v5 clock now starts at the hand-over (5.85), not under the silent opening.
5. The door-fling and dome sounds are synthesized (sfx/make_sfx.py, our own); her lamp click is S3's torch click
   low-passed.

## REVIEW-1 code/mix fixes (2026-10-07, drafts s6-draft3, s7-v6-draft3, s8-draft2; join with S1 v13 draft5 = 2:51.90)

- #3 S6 `st`: cool grade (color + multiply layers in make_s6.py extras) to the blue of bp/op.
- #4 S7 v6 `po`: warm lamp spill from the right edge, matching `cv`.
- #6 S6: E1 `p2s6-knock-mid` dropped; knock 2.90 to 4.40, bump insert 4.40 to 5.10 (push 1.00 to 1.04), scrape on the cut.
- #8 S8: C3 `p2s8-feed` (other camera) out; C2 `p2s8-bite` held 1.10 to 3.10, push 1.00 to 1.10 drifting to him. The
  commented `rt` row in make_s8.py goes back in when C3 is redrawn as an EDIT of C2.
- #9 set-down tink 0.8 -> 0.15. #12 lamp click 0.7 -> 6.2 (about -28 dBFS) and the warm glow moved to the visible floor
  at the chest's left foot. #13 door fling 1.0 -> 2.2. #14 her quiet breath at S7 1.60. #9c the `ws` dissolve masked to
  her face only (no double dupatta edge).
- Still ART (after the ChatGPT cap): #1 `lf` door open + warm spill, #2 the card in S8 (landscape, S7 red-and-gold), #5
  the lid on the floor as an upturned dome, #6 if the knock-mid beat comes back, #7 the S8 katli/kheer, #8 C3 as an edit
  of C2, #10 hand under the plate rim, #11 far-room monitors dark.

## Second art pass swapped in (2026-10-07 afternoon; drafts s6-draft4, s7-v6-draft4, s8-draft3; join with S1 v13 draft7 = 2:49.87)

- S6 `st` = `p2s6-setdown2` (fingers under the rim, cool light; the code grade is removed). S6 `fl` = the redrawn
  `p2s6-floor-dome` (upturned dome). S7 v6 `lf` = `p2s6-floor-pov` (door open, warm light).
- S8 v2 = four beats from one camera: `p2s8-two-take` / `-two-bite` / `-two-feed` / `-two-laugh` (her putting the rest in
  his mouth is back). The v1 insert + mixed-camera rows are kept as SHOTS_V1 in make_s8.py.

## Final art + limiter check (2026-10-07 16:10; s6-draft5, s8-draft4; join with S1 v13 draft8 = 2:49.87)

- Redone `p2s8-two-*` and the dark far-room monitors in tiptoe/knock/knock-mid/freeze copied in (make_art.py); S6 push
  centres re-measured for the redrawn hall panels.
- Clang: at gain 1.0 the join's voice/foley gain (+16.4 dB) put it at +11.2 dBFS and the limiter took 12.6 dB off. Gain
  now 0.19: pre-limit peak -3.2 dBFS, limiter gain reduction 0.02 dB (latency-compensated, `gr_check.py` + the 96-sample
  limiter delay). Steps, latch, door fling: 0.0 dB. The clang stays the loudest PEAK of the reel (-3.2; reel limit -2.3),
  but its 50 ms RMS (-14.2) is now under the loudest speech (-7.8).
- Elsewhere (not S6 to S8): speech peaks in S2 v7 (7.65 s), S4 and S5 still hit the limiter by 5 to 8 dB (the G1 14.9 dB
  dialogue gain), as in the v1 join.

## Dome must be off (creator 2026-10-07: the lid STAYS FALLEN after the crash)

The lid lies upturned on the tiles by her door from S6 5.50 to the end. These panels still show the dome ON the plate
(or, in S8, standing beside it). No whole-panel move at or under 1.10 hides any of them (the chest sits inside the frame
in every one), so all need an art edit: dome removed from the chest (uncovered plate: kheer bowl, kaju as below), and
where the floor by the chest is in frame, the upturned dome on the tiles. Reel times from out/p2-full-v2.mp4 (2:53.50,
S7 starts 91.27, S8 139.67, S9 143.67).

| Scene | Shot | Panel(s) | Scene time | Reel time |
|---|---|---|---|---|
| S7 v7 | d1 | `p2s7-door-v4` | 4.60 to 7.58 | 95.87 to 98.85 |
| S7 v7 | m1 | `p2s7-mum-hand-v4` | 7.58 to 10.75 | 98.85 to 102.02 |
| S7 v7 | m2 | `p2s7-mum-hand-v4` | 13.05 to 18.45 | 104.32 to 109.72 |
| S7 v7 | m3 | `p2s7-mum-hand-v4` | 19.65 to 21.30 | 110.92 to 112.57 |
| S7 v7 | d2 | `p2s7-door-concern-v4 (+ swaps p2s7-door-tease-v4, p2s7-door-notice-v4)` | 21.30 to 24.00 | 112.57 to 115.27 |
| S7 v7 | d3 | `p2s7-door-tease-v4` | 25.06 to 27.00 | 116.33 to 118.27 |
| S8 | all four | `p2s8-two-take`, `-two-bite`, `-two-feed`, `-two-laugh`: dome standing BESIDE the plate: must be on the floor | 0.00 to 4.00 | 139.67 to 143.67 |
| S9 v4 | sp | `p2s9-spoon, p2s9-spoon-up (the spoon insert)` | 2.00 to 2.60 | 145.67 to 146.27 |
| S9 v4 | l1 | `p2s9-low` | 6.40 to 6.84 | 150.07 to 150.51 |
| S9 v4 | d1 | `p2s9-side` | 7.86 to 8.56 | 151.53 to 152.23 |
| S9 v4 | l2 | `p2s9-low-glance` | 8.56 to 9.60 | 152.23 to 153.27 |
| S9 v4 | l3 | `p2s9-low-twitch` | 10.34 to 10.84 | 154.01 to 154.51 |
| S9 v4 | l4 | `p2s9-low-twitch` | 11.40 to 11.90 | 155.07 to 155.57 |
| S9 v4 | d2 | `p2s9-side-wince` | 11.90 to 12.40 | 155.57 to 156.07 |
| S9 v4 | l5 | `p2s9-low-brow` | 12.40 to 12.90 | 156.07 to 156.57 |
| S9 v4 | l6 | `p2s9-low-break` | 13.76 to 14.24 | 157.43 to 157.91 |
| S9 v4 | e1 | `p2s9-ears` | 14.80 to 16.30 | 158.47 to 159.97 |
| S9 v4 | e2 | `p2s9-ears` | 16.94 to 19.40 | 160.61 to 163.07 |

Kaju count (S8): the plate had 2. `p2s8-two-take` shows 2 on the plate plus 1 in his fingers: must be 1 on the plate.
`-two-bite`, `-two-feed`, `-two-laugh`: 1 left on the plate (one was eaten between them).

S9 ear pull: `p2s9-pull-b` (an edit of `p2s9-pull`) moves and enlarges his head while the paste seam crosses his neck and
headphones, so every pull <-> pull-b swap made his head jump against the neck (no code part-warp: whole panels only).
S9 v4 holds `p2s9-pull` with the whole-panel push only; the tug swaps return when pull-b is redone (head and neck together).

## Round 3 (2026-10-07 evening): S7 v7, S9 v4, S6 clang and art; join with S1 v13 draft9 = 2:53.50

- S7 v7 (`make_s7v7.py`, `music_v7.py`, `mix_v7.sh`, `sync_render_v7.sh`, render-v7/, `render/s7-v7-draft1.mp4`, 48.40 s):
  the lid-back-on shot (p2s6-recover) cut; a 1.00 s pause before "Arre, koi baat nahi" (m2 holds on her); the step 1.00 s
  and her POV of the photo pose 2.00 s; the grin moved to right after "Happy birthday... Mummy." (card still his), 1.50 s,
  then she takes it; the hand-back cut; S7 ends on the palm with the card in HER hands. All holds are inserted into the
  voice as digital silence between approved beats (INS in make_s7v7.py; no word touched). v6 files untouched.
- S9 v4 (`make_s9v4.py`, `music_v4.py`, `mix_v4.sh`, `sync_render_v4.sh`, render-v4/, `render/s9-v4-draft1.mp4`):
  ear pull held (above); the S7/S8 warm bed carries under her eyes, his panic and the spoon, a sine fade 2.25 to
  2.62, then 0.44 s under -50 dB (measured in the reel) before the throat clear (2.90). v3 untouched.
- S6: new `p2s6-desk` / `p2s6-tiptoe` (hands fixed; the -b variants are not used), push centres re-measured. Clang
  +4 dB: `sfx/clang-near-s6.wav` (strike 3 dB down in the file) at 0.30: in the join pre-limit peak -2.4 dBFS, limiter
  0.1 dB; momentary loudness -11.5 LUFS (was about -13.2; the hook's is -8.8, reached only through the limiter).

## Dome-free art rendered (2026-10-07 18:30; s7-v7-draft3, s8-draft5, s9-v4-draft3; not joined yet)

- All panels in the "dome must be off" table re-copied (s7/make_art.py, s9/make_art.py, s6s8/make_art.py run by the mixes).
- s7/make_art.py: the door-concern/-tease/-notice v4 faces are now taken from the delivered `p2s7-<face>-v4-hd.png`
  (dome removed) instead of the relay from the old face edits, which still carried the dome.
- S9 v4: the ear tug is back (`HOLD_PULL = False` in make_s9v4.py; p2s9-pull-b redone without the head seam); p2s9-mic
  dome-free version included.

## REVIEW-full-v3 mix fixes (2026-10-07 night; s6-draft7, s7-v7-draft4, s9-v4-draft4; not joined)

- (a) S7 v7 music_v7.py: v5's held strings note under the card front (1.1 s, in and out in 10 ms) removed; true silence
  through recognition; the piano returns over 1.5 s (was 0.6) from v5 41.55.
- (b) S9 v4 music_v4.py: the bed fades out in amplitude (cosine) 2.15 to 2.60, then 0.30 s of silence before the throat
  clear (2.90); the bright cue rises in amplitude over 0.28 s on her laugh (14.48) instead of a 0.20 s dB ramp.
- (c) S7 mix_v7.sh: "Abhi" (voice 2.35 to 3.12) +7.4 dB: Abhi -26.0 / nahi -25.7 LUFS (stem).
- (d) S7 mix_v7.sh: "Happy birthday... Mummy." only: compressor (-21 dBFS, 4:1, 2 ms look-ahead, 1/60 ms), 2.5 dB make-up:
  peak -11.5 -> -15.8 dBFS stem; predicted reel pre-limit peak about +0.3 dBFS (limiter about 2.5 dB, was 11.7).
- (e) S6: clang strike -6 dB in clang-near-s6.wav, played at 0.42: predicted reel pre-limit peak -2.45 dBFS (unlimited),
  max momentary -10.1 LUFS (hook -10.0 / -9.1).

## Local art patches rendered (2026-10-07 night; s6-draft8, s7-v7-draft5, s8-draft6, s9-v4-draft5; not joined)

- Dark far-room monitors, stray plate gone from p2s7-him/-him-up, the fallen dome on the floor in the S7 door wides, S8
  and S9 wides: copied in by the scene art steps.
- S6: the tiptoe shot DROPPED (arms ambiguous): desk 0.00 to 1.60, set-down 1.60 to 2.90 (its slide pads removed); the
  row stays commented in make_s6.py. S6 stays 9.20 s.
- S9 v4: p2s9-spoon-up DROPPED (two spoons): p2s9-spoon holds the whole spoon shot (2.00 to 2.60).

## S9 v5: the song re-cut (2026-10-07 night; render/s9-v5-draft1.mp4; joined in out/p2-full-v3.mp4 = 2:51.00)

`make_s9v5.py`, `mix_v5.sh`, `sync_render_v5.sh`, render-v5/, `foley-v5.txt/.wav` (the knee on the new cut). Same audio.
Shots (scene time): w1 0.00, pn 1.10, sp 2.00, mc 2.60 (ahem 2.88), kn 3.66 (Hap-py birth-), hr 4.86 (-day Mum-my),
lo 6.40 HER confused, sd 7.60 (jo banaya, points at the card), hw 9.60 (Aaj bhi wahi bana-, wink), tw 11.40 HER lips
twitch -> eyebrow up 12.40, sg 12.90 strain (karna) -> sing + flap 13.70 (ab tak) -> peek 14.24 (na aaya, the crack),
e1 14.80 HER laughter (Bas karo, beta...), ct 16.30, e2 17.50, pl 19.40 (tugs back), end 29.83. Face-swap layers carry
their own mouth sets (layer 4-tuples). sound-v3/build.py reads s9/foley-v5.wav when present (one-line change).

## S6 tiptoe restored (2026-10-07 late night; s6-draft9, 9.20 s; not joined)

New p2s6-desk (both hands under the plate) and p2s6-tiptoe (toward camera, card at his hip): desk 0.00 to 1.00, tiptoe
1.00 to 2.30, set-down 2.30 to 2.90; the two slide pads back at 1.35 and 1.90. The desk panel's black bottom strip falls
outside the frame (cover crop); re-run make_art.py + mix + sync when the fixed desk lands.

## New him / desk art (2026-10-07 22:00; s6-draft10, s7-v7-draft7, s9-v5-draft2; not joined)

- Copied ONLY p2s6-desk (trim + dark monitor), p2s7-him, p2s7-him-up, p2s9-panic, p2s9-mic (the doorway family is being
  redone: the scene art steps are skipped with SKIP_ART=1 in mix_v7.sh / mix_v5.sh so nothing else is swapped in).
- S7 v7: FACE him (736,1291), himeye (734,1262). The p2s7-him mouth set belongs to the old drawing: no lip flap on
  "Mummy, woh..." until a new set is made on the new face (make_s7v7.py turns the flap off when the panel is newer than
  its box.json).
- S9 v5: panic / mic uncropped (MICC off), face centres panic (758,1253), mic (730,1275); the panic-look and mic-ahem
  swaps are OFF (still old framing) until redrawn on the new panels. s9/make_art.py takes the crops from S9_MAKE.

## Final art round (2026-10-07 22:30; s6-draft11, s7-v7-draft8, s9-v5-draft3; out/p2-full-v3.mp4 = 2:51.00)

- Art steps run normally. S7 v7: FACE door (680,790) for the redone doorway family; the new p2s7-him mouth set
  (610,1160,260) flaps again. The door / door-tease / door-notice mouth sets do NOT fit the redrawn faces (closed-mouth
  difference 73 to 75 vs under 12 for sets that fit; a position/scale search found no clean fit): NO lip flap on her
  "Khaana kha liya, beta?", "Achha..." and "ye peeche kya chhupa rahe ho?" until new sets are made on p2s7-door-v4,
  p2s7-door-tease-v4, p2s7-door-notice-v4 (make_s7v7.py checks the fit and turns a set on by itself when it matches).
- S9 v5: panic-look and mic-ahem swaps back on. S8 unchanged (no door panels).
- join_full_v3.sh now picks S2 v8c (stems voice-v8 / foley-v8 in sound-v3/build.py, music-join-v7) and S9 v5 by default.

## Doorway mouth sets in (2026-10-07 late; s7-v7-draft9; out/p2-full-v3.mp4 = 2:51.00)

MOUTH door / tease / notice box (490, 610, 380): fit check 6.0 / 5.7 / 4.7 (all six S7 sets on). Flap on for "Khaana kha
liya, beta?", "Achha...", "ye peeche kya chhupa rahe ho?".

## ChatGPT doorway redo (2026-10-07 23:05; s7-v7-draft11; not joined)

New doorway family copied (s7 + s6s8 art steps), FACE door (670, 800). Flap OFF on door / tease / notice (their new
sets are being made; make_s7v7.py and s7/make_art.py now skip a set whose mouth0..3 are not all there). Next: MOUTH0
door / tease / notice -> (490, 630, 360), mix + sync + render, join_full_v3.sh with S2 v8d.

## All art in (2026-10-07 23:30; s7-v7-draft12, s9-v5-draft4; out/p2-full-v3.mp4 = 2:51.00 with S1 draft10, S2 v8d)

MOUTH door / tease / notice (490, 630, 360), mum (570, 640, 380): fit 5.0 / 9.1 / 4.9 / 4.0; all S7 flaps on (d1, d2 tease and
notice swaps, d3, h1, m2, m3, o2). FACE mum (775, 850), mumeye (770, 815) for the redrawn mum-hand-v4. S9 v5: the spoon-up
swap restored (one spoon). join_full_v3.sh now defaults to S2 v8d.

## Speaker on screen (2026-10-07 late; s7-v7-draft13, s9-v5-draft5; not joined)

- S7 v7 (v7 time): ha HIM 7.58 to 9.80 ("Abhi... nahi...", his flap), m1 her listening 9.80 to 10.75 (the pause), h1 him
  10.75 to 15.22 (gulp, "Mummy, woh... shaam ko... main..."), m2 her 15.22 to 21.30 (the 1.00 s pause, then "Arre... busy
  the na tum. Sab theek hai."); h2 (his face over her "busy the na tum") cut, m2 + m3 merged.
- Still against the rule: his "Happy birthday... Mummy." (v7 30.82 to 31.96) plays over HER face (of, ots2-offer-v4), the
  approved v5 fallback, because p2s7-pov-him has no mouth set. Needs a mouth set on p2s7-pov-him; then ph can carry the line.
- S9 v5: sd HIM 6.40 to 8.40 (the -my tail, "Class 2 mein jo ba-"), lo her 8.40 to 9.60 (the held -ya + gap), hw him 9.60
  to 10.80 ("Aaj bhi wahi"), tw her 10.80 to 12.00 ("banaya" + gap; brow up 11.40), sg him 12.00 to 14.80 (one close: Kyunki
  drawing with flap, strain on karna, ab tak with flap, peek), ct 16.30 to 16.94 (his caught face in the pause between her
  two lines; under 1.2 s but after the song), e2 her from 16.94.

## ChatGPT him panels (2026-10-08; s7-v7-draft14, s9-v5-draft6; not joined)

MOUTH him (650, 740, 260) (fit 5.5); FACE him (775, 850), himeye (772, 810); S9 PT panic (735, 840), mic (700, 800). All S7
flaps on. Next: the card-section rebuild (card-rethink/PLAN.md, option B).

## Card section rebuilt, PLAN option B (2026-10-08 00:30; s7-v8-draft2, s8v2-draft1, s9-v6-draft2; out/p2-full-v3.mp4 = 2:50.10)

- S7 v8 (`make_s7v8.py`, `music_v8.py`, `mix_v8.sh`, `sync_render_v8.sh`, render-v8; 42.60 s): v7 to 27.00, then h3 27.00
  (him-up 27.60), gv 28.40 (p2s7-give-v8, "Happy birthday... Mummy." 29.62 to 30.76 on his face, mouth set give-v8; give-v8b
  30.95), tk 31.40 (laugh 32.30), o2 32.70 (thanks 32.78 to 34.78; down 35.10), pc 36.10 (thumb 37.60), hg 39.10 (press-v4 ->
  face-only dissolves to hug-v8 39.50-40.10 and hug-v8b 41.40-41.90; piano back over 1.5 s from 39.50, amplitude-shaped).
  INS (19.53, 1.00), (31.30, 0.35), (34.50, 0.56). him mouth set (690, 640, 260), FACE him (830, 770), himeye (828, 735).
- S8 v2 (`s8/make_s8v2.py`, folder `s8v2/`: music.py, mix.sh, stems, render; 6.00 s): tk 0.00, fd 1.50, rt 3.00, lg 4.30.
- S9 v6 (`make_s9v6.py`, `music_v6.py`, `mix_v6.sh`, `sync_render_v6.sh`, render-v6; 32.73 s, LEAD 5.80): qt 0.00 (two-quiet; the
  bed cosine-out 0 to 1.00), hs 1.40 (two-spoon), mc 3.10, yk 4.40 (p2s9-low), ma 5.60 (mic-ahem; throat 5.80), then v5 from
  kn 6.56 (+2.90). PT panic (800, 680), mic (760, 700). Its music now takes its file position from bed.py (S8 v2's end).
- bed.py: S7 from make_s7v8, S8_DUR 6.00. sound-v3/build.py: CARD=1 uses the S7 v8 / S8 v2 / S9 v6 stems (S9 groups and
  the re-entry fix + 2.90). join_full_v3.sh picks S7 v8, S8 v2, S9 v6 (and S5 v3c).

## FINAL card plan (2026-10-08 01:00; s7-v9-draft1, s8v2-draft1, s9-v7-draft2; out/p2-full-v3.mp4 = 2:58.30)

- S7 v9 (`make_s7v9.py`, `music_v9.py`, `mix_v9.sh`, `sync_render_v9.sh`, render-v9): gv on give-v8 only (push onto him);
  pc: pov-card -> redrawn pov-thumb by a 0.30 s crossfade (section 10.45 to 10.75), the push toward her thumb; the card drawing
  composited UNDER her thumb (s7/make_art.py card_on: skin is never paper, dilated 3 px); hg: a CUT to the whole hug-v8 panel,
  hard swap to hug-v8b (eyes opening) at section 14.40; piano back from section 12.30 (amplitude rise, 1.5 s).
- S8: the plan's S8 v3 is identical to S8 v2 (same four panels, same times, 6.00 s): S8 v2 is used.
- S9 v7 (`make_s9v7.py`, `music_v7.py`, `mix_v7.sh`, `sync_render_v7.sh`, render-v7; 40.93 s, LEAD 14.00): qt 0.00 two-quiet
  (no quiet-look panel exists: the quiet is one panel, 3.00 s), pk 3.00 two-pick, ho 4.50 two-offer ("Khaana kha lo, beta."
  file at 4.80, speech 4.97 to 7.10, unity gain, flap gated to it; mouths/p2s8-two-offer), sl 7.70 two-look -> two-idea 9.20,
  mc 10.70, yk 12.00 (p2s9-low), ma 13.50 (throat 14.00), kn 14.76 then v5 + 11.10. Hall clock soft 0.80 to 10.80.
- sound-v3/build.py: FINAL uses S7 v9 / S9 v7 stems, S9 groups + 11.10, a 'khaana' group for her line. measure.py: tolerates a
  shorter v2 baseline. join_full_v3.sh picks S7 v9 and S9 v7.

## Distance-jump fix (2026-10-08 01:15; s9-v7-draft3; out/p2-full-v3.mp4 = 2:58.30)

S9 v7 mc / yk / ma now on the same two-shot camera as the spoon beats: p2s8-two-mic, p2s8-two-yekya, p2s8-two-ahem (timings
unchanged); p2s9-mic / p2s9-low / p2s9-mic-ahem no longer used in the section.

## Music fades >= 1.5 s, smooth (2026-10-08 01:35; s9-v7-draft5; out/p2-full-v3.mp4 = 2:58.30)

- S8 -> S9: one 3.50 s equal-power fade across the join (s6s8/bed.py eqp): S8 v2 4.53 -> S9 v7 2.03 = reel 135.90 -> 139.40;
  the hall clock from S9 0.80 (reel 138.17).
- S7 v9 (music_v9.py): piano re-entry 2.90 -> 4.40 (reel 91.67 -> 93.17, was 0.6 s); the talk's end out over 1.75 s equal-power
  (reel 115.67 -> 117.42); hug piano 128.07 -> 129.57 (1.5 s), hug strings 129.57 -> 131.37 (1.8 s, amplitude).
- S9 v7 (music_v7.py): the bright cue rises over 1.50 s equal-power on her laugh straight to the level under her line (reel
  162.95 -> 164.45); sound-v3/build.py's 1.2 s re-entry fix is off for this build (FINAL).
- Stops left on purpose: the hook crash (5.0) and the same crash from his side (S6 clang, 84.9).
- Prop fixes (p2s9-side / -side-wince plate, the second spoon in kneel / pull / pull-b / ears / low + edits) copied in (S9 only).

## Nothing cut at the frame edge (2026-10-08 01:50; s7-v9-draft2, s9-v7-draft6; out/p2-full-v3.mp4 = 2:58.30)

- S7 v9 hg: the hug panels are shown WHOLE (s6s8/make_art.py CROPBOX emptied; the ots2 crop cut her head and right side),
  push 1.00 -> 1.04 on HUG_C (860, 780), between her face and the card; start and end frames checked. The wider redrawn hug
  panels (same names) drop in with make_art.py + mix_v9.sh + sync + render.
- S9 v7 pl (the ear pull + end card): push 1.00 -> 1.04 on the middle (was 1.10 on her hand: her head cut at the top by the end).
- Audit of the whole reel (1 frame/s + start/end frames): other cut edges are in the art, not the camera: S9 `p2s9-side` /
  `-side-wince` show her only as an arm and the card at the right edge (drawn so). Not mine: none found in S1 to S5.

- 01:55: the final medium-shot hug panels (1440x2562) are in: whole panel, push 1.00 -> 1.04 on HUG_C (900, 930) (face 860,780 /
  card 960,1120); s7-v9-draft3; rejoined 2:58.30. hg follows pov-thumb by a cut (press-v4 is not used, per the FINAL PLAN table).
