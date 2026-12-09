# r14n package n9: scene 9 shorter and alive, scene 5 trims (R14N-S9-BRIEF.md)

All frames are **r14m frames** (`video/r14m/darwaza-r14m.mp4`, 4231 frames). Apply the scene 9 edits first, then
scene 5 (scene 5 is earlier on the clock, so doing it last keeps every number below valid).

## Length
| edit | r14m frames removed | frames |
|---|---|---|
| scene 9: her "Rakhti hoon..." line, rest of his close, colleague wide | [2732, 2875) | -143 |
| scene 5: call-ended screen tail | [1547, 1575) | -28 |
| scene 5: "next evening" wide head | [1575, 1586) | -11 |
| scene 5: "next evening" wide tail | [1626, 1635) | -9 |
| **total** | | **-191 (-6.37 s): 4231 > 4040 frames, 2:14.67** |

## Picture

Revision 2 (2026-12-09, after the orchestrator's notes): the door insert is redrawn from scratch at child scale, and her
hand on the pallu is REMOVED (Sourabh rejected it: the hand turned the wrong way for her left hand). Her hand stays out of
frame as in r14m. Only r14m 2496-2628 changed against revision 1 (checked: 133 frames, contiguous).

### 1. Replace r14m [2406, 2732) with `s9-r14m-2406-2732.mkv`
- 326 frames (= b - a), 1080x1920, 30 fps, FFV1 level 3 lossless, pix_fmt bgr0 (the rendered RGB exactly: pixel-exact
  against the PNGs at 2406, 2560, 2731). r14m is x264 yuv420p, untagged: read the clip as RGB and encode once with
  the master's x264 settings (as r14m's s9 clip).
- Build: `render_n9.py` (imports r14m's `video/r14m/parts/s9/render_s9m.py`, which imports the r14l chain).
  The corridor [2331, 2406) is not in the clip: keep r14m.

| r14m frames | before (r14m) | after |
|---|---|---|
| 2406-2628 her face | mid mouth = a thin teeth line under a closed smile, held up to 17 frames under full voice (S-n3) | re-charted on the voice stem: the open mouth on every loud open vowel, mid and closed alternate on the rest, no shape held over 4 frames while she talks; closed on the B of "Beta", the m of "aaram", the b of "bajana"; picture 1 frame ahead |
| 2555-2584 | her face | **cutaway (30 frames, 1.0 s)** on "ghanti aa-": the shut front door from standing height, scene 8's pair (the s10 shoe master: small dusty grey-brown child's school shoes, black toe caps) at its foot, in the same spot as in the wide behind her, afternoon sun on the floor; her voice runs on. It follows her eyes going to the door (2546). Slow push to the shoes. Hard cut in and out. **v2** (`door-day3a`, drawn from scratch after the orchestrator rejected the first insert's adult-size shoes). Scale at full size: door leaf 520 px wide, each shoe 68 px (0.13 of the door width), the pair 140 px (0.27), seen toe-on. Small frame (insert, no face): orchestrator approval on full size |
| 2585-2628 | her face | back on her face for "...ram se bajana!"; the soft eased push into her face now runs from 2585 (was 2572) |
| 2629-2731 his close | 2629-2844: eyes wide before "...Mummy?", thin parted "Mu" (n-9), lips parted under "Rakhti hoon", blink, sad 04d face | normal eyes, mid eyes at 2639 (the dawning), "...Mummy?": closed on M (to 2660), a round "oo" on "Mu" 2661-2665 (new feature drawing), closed on "mm" 2666-2667, parted from 2668. **The line goes dead** (tone from 2690): eyes go wide at 2692; the phone hand drops 2698-2706 (slip 2698-2701, collar 2702-2703, chest 2704-2705, bottom edge 2706, gone 2707); stunned hold with the push to 2731. Then the cut to scene 10 (r14m 2875, his finger on the bell) |

Drop method (hand-action): Codex arm-only edits of the locked plate, Real-ESRGAN like the plate, ECC-registered
(cc 0.996 to 0.999). One revealed under-layer (the "gone" drawing inside the old arm's region) under every in-between,
so the ear, collar and sweater never change between drawings; each in-between adds only its own arm. The arm masks
do not touch the mouth masks; they meet the eye mask's outer edge by the old phone (x 935-968, y 930-1018), where
the arm layer wins (otherwise a sliver of phone would stay).

### 2. Remove r14m [2732, 2875) (picture and audio)
No clip. The cut 2731 > 2875 is his stunned face to his finger on the bell (scene 10's first frame, unchanged).

### 3. Scene 5: remove r14m [1547, 1586) and [1626, 1635) (picture)
- Shot edges only, so no zoom jumps inside a push: the call-ended screen [1521, 1575) keeps 1521-1546 (0.87 s, the
  red icon and its beeps); the "next evening" wide [1575, 1635) keeps 1586-1625 (1.33 s), the whole age dissolve
  (about 1596-1614) inside. Cuts: screen 1546 > wide 1586 (hard cut, as before), wide 1625 > bell insert 1635.
- No clip; no art.

## Audio (the integrator does it)

### Scene 9
1. **Voice stem**: mute r14m [2693, 2732) (20 ms fade-out ending at 2693.0; her "Rakhti" starts at 2695). His
   "...Mummy?" has decayed below -85 dB by 2690, so nothing of his is touched.
2. **All stems**: remove [2732, 2875) (89.733 s to 95.833 s, 4.767 s). No score under scene 9 (the music stem is
   silent from before 2620 to after 2900), so no score join. Scene stem (office bed about -45 dB on both sides,
   scene 10's bell bed starts at old 2879 = new 2736): 100 ms equal-power crossfade at the join.
3. **Disconnect tone**: `disconnect-tone.wav` (48 kHz stereo float, 1.09 s: three short beeps, 425 Hz with a little
   850 Hz, band 300-3400 Hz like an earpiece, -28 dBFS RMS while on, -24 dBFS peak) placed at **r14m 89.667 s
   (frame 2690)**, before the cut, so the same time on the new clock. It is the dead line heard from the phone at his
   ear: dry, centre, no reverb, under nothing (no voice or score there). Beeps at 2690-2697, 2702-2709, 2714-2721;
   eyes widen on the first, the hand starts dropping between the first and second. Raise or lower it by ear, but keep
   it small (heard from his phone, not a sound effect over the picture).

### Scene 5
4. **All stems**: remove ONE audio segment **[1547, 1595)** (51.567 s to 53.167 s, 48 frames = the picture total),
   not the three picture ranges: the echo's ring starts at old 1633 and must stay 2 frames before the cut to the bell
   (old 1633 > new 1585; bell cut old 1635 > new 1587). The call-ended beeps (scene stem 1526-1540) stay on the
   screen. Nothing between 1541 and 1632 is synced to picture (bed and score only), so the audio cut need not match
   the picture cuts.
5. **Scene stem**: 60 ms equal-power crossfade at the 1547|1595 join (bed about -44 dB both sides).
6. **Score (E2 exit before the hook echo)**: the old E2 glide (0 dB at 51.8 s > -40 dB at 54.1 s, gone 54.4) lands
   inside the removed segment, and the swell peak (52.1 s) is cut out. Re-lay E2 on the cut, pre-E2 score (join the
   raw score at a matching point with `lag_of`, 40 ms crossfade): 0 dB at **50.6 s** > -40 dB at **52.75 s** (2.15 s
   raised-cosine glide, as QA asked: no 1.2 s drop), gone by 52.85 s, silent under the ring (new 52.83 s). If the lost
   swell is missed, the other choice is to cut the audio at [1566, 1614) instead (keeps the swell under the age
   dissolve) but then the exit glide is only 0.6 s; I recommend the first.
7. Whisper the reel after: no line is touched in scene 5; in scene 9 only her "Rakhti hoon..." is gone.

## Step 0 (baseline)
`render_s9m.py` (r14m's own s9 build) re-rendered r14l [2343, 2857) unchanged and compared with r14m [2331, 2845):
mean abs 1.83, max 2.17 (her face range 2.00, corridor 1.69, his close 1.69): codec level, no structural
difference. PASS (`step0.txt`). Scene 5 needs no render (frames are only removed).

## Files
- `s9-r14m-2406-2732.mkv`, `disconnect-tone.wav`, `before-after.png` (top: r14m [2406, 2875) every 6th frame;
  under it the new clip every 6th; then full-size crops: her open vowel new and old, the door insert and its shoes at
  full size, his "oo", the four drop drawings, the stunned hold), `render_n9.py`, `step0.txt`,
  `tools/` (sheet, mouth strip, level and step 0 scripts).
- Art `art/r14n-s9/`: `ref/` (the exact chain plates, Codex refs), `raw/` (Codex output, `codex-images.jsonl`),
  `up/` (Real-ESRGAN), `feat/` (registered arm and mouth plates and masks the build reads; the pallu plates are deleted), `prep/` (dump_plates.py,
  limbs.py, mouth_u.py as run), `jobs-1..5.json` (door v2: jobs-5 `door-day3a`; `door-day3b` not used: its shoes read black and polished).
