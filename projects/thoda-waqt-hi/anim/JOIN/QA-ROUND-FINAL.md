# QA ROUND FINAL: every QA on the final Thoda Waqt (worker "qaall", 2026-11-18). Report only; nothing changed, nothing committed

Files: the Instagram file `audio/edits-final/THODA-WAQT-POST-export.mp4` (reviewed frame by frame) and the masters
`anim/JOIN/thoda-waqt-FULL-30fps.mp4` / `thoda-waqt-FULL.mp4` (scripted checks). All times are POST times (30 fps; frame = t x 30).
Proofs: `anim/JOIN/work/qaround/` (scans `*-ff.txt`, `*-flicker.txt`, `*-dropout.txt`, `framecmp.json`, `audio.py`,
`safezone.png`) and per range `r1-S1/`, `r2-S2/`, `r3-S3a/`, `r4-S3bS4/`, `r5-S5S7/` (each with `FINDINGS.md` + images).
Picture review ran as 5 parallel reviewers (one per range, rubric `work/qaround/PICTURE-BRIEF.md`); the blocker and the
top should-fix items were re-checked by eye by me.

## Verdict: NOT READY TO POST: 1 blocker (a 5-drawing fix), 4 should fix, the rest nice

The blocker is new, and every earlier QA missed it. The Instagram specifics all pass: the songs play in the right places,
no music sits under a line, Kadhal Rojave is gone before Simple Duet starts, the picture matches the master frame for frame,
and sync is within 1 ms.

## PASS / FAIL per QA type

| QA | Result |
|---|---|
| Format (reel-qa 1) | PASS. POST: HEVC 1080x1920, 30/1, 4520 frames, 2:30.667, AAC stereo **44.1 kHz** (masters 48 kHz; fine for IG). Masters: H.264, 4520 / 3616 frames, 2:30.667 |
| 30 fps cadence | PASS. All 4520 frame times are evenly spaced. Each POST frame matches the same master frame (mean diff 1.54, max 3.36 = HEVC). 0 frames match a neighbour better, so there are no dropped, doubled or shifted frames |
| Black / freeze / flash / dropout (all 3 files) | PASS. No black; flicker 0 flash, dropout 0 suspect at both rates. The only freeze is the designed last hold (masters 148.47, 2.0 s; the POST's HEVC noise hides it from freezedetect). Near-still 0.57 s after the P5 cut (144.77-145.30): under 1.5 s, the same in the master |
| A/V sync | PASS. Export vs master audio lag 1.0 ms at 1, 90, 120 and 140 s. Picture identical in timing. Lip sync MATCH on every line (say-see below) |
| Loudness (sound-mix) | PASS with a note. POST -15.6 LUFS I, LRA 16.1, true peak **-1.1 dBTP**, max short-term -10.6 LUFS. Masters -15.2 / 22.8 / -1.5. Target -14 / -1.5: about 1.6 dB quiet and the peak 0.4 dB hot, but under -1. Edits has no limiter (already known) |
| Songs in place, no music under lines (Instagram) | PASS. Music layer (export minus master, 300 Hz-4 kHz) under every line in Scenes 1-2: girl 24.9 / 23.6 / 22.8 dB under, him 19.7, Mummy "Raat bhar" 20.9, "Thoda kha le" 23.2, "Haan maa" 24.3 (in fact the AAC floor; no song plays there). Song layer: P1 from 14.5, K/peak 30-38.8, repeat fading 39-41.5 (gone by 41.8), Kadhal from 49 (no burst at 48.0-48.6), out by 68.0 |
| No overlap with Simple Duet | PASS. Layer -50 to -75 dB from 68.0 to 81.5 (AAC floor). Simple Duet's first cue comes in our master at ~81.5 |
| Clicks / dropouts / mono | PASS. No export step above the master's own except low-level song detail where the master is near silent (63-66 s, steps 0.02). No digital-zero run of 10 ms or more. L/R corr 0.78, mono fold-down -0.5 dB (same as the master) |
| Frames, cuts, faces (reel-qa 2, reel-expression) | FAIL: #1 (blocker), #3 #4 #5 (two faces in dissolves) |
| Hands at full size / hand-action (kitchen) | PASS in the kitchen (one right hand reach to bite, ladle on the wrist, her right hand keeps the ladle, other hand flat, shoulder2 steady, no smudged patches). #2 (the girl's feet) is the only anatomy issue |
| Continuity (continuity-check) | PASS (no break). Two nice items: the potato is gone in P4, and the girl's puddle step is next to him |
| Eyes open when laughing | PASS: S3-08 A, S5-04 all three, P4, P5 |
| Mouths frame by frame | PASS: one mouth style per shot, shut in every pause. B's closed mouth is now a firm line (his 1:37 note fixed) |
| Blinks only at changes | PASS: the S1 hard cut 78.23, S2 hard cuts 57.17 / 59.37, S6 smile change 138.5 and turn 139.67 all fall inside blinks |
| Close-up = same set scale | PASS (P4 and P5 are crops of the wide at true scale) |
| No part-warps | PASS (backgrounds steady through every drawing change; kitchen room even in 6 regions) |
| Safe zones / readable type / no sticker info | PASS with known kept items (thali rim, phone, scooter in the bottom band). Nice: friend B's face edges the right rail; "LATER" is 1-2 px into the rail. Title readable 1.2-1.5 s, no em-dash, no info stickers. `check_framing.py` does not apply (it reads HyperFrames HTML; this film is python-built) |

## Issues by film time

| # | POST time (frame) | Severity | What is wrong | Proof | Exact fix |
|---|---|---|---|---|---|
| 1 | 95.400-95.800 (f2862-2874) | **blocker** | A line of **white Chinese characters** (subtitle text the video model invented) sits on the bench between his knees for 13 frames, at film x ~265-380, y ~1785-1810. It is baked into the AniSora handover drawings `anim/S3/handover-video/frames/s1234/S3-07v01..v05.png`; v00 and v06 on are clean. It is in the bottom band, so the IG caption may cover it, but it shows on any pause. It is in every film since that handover went in | `work/qaround/r4-S3bS4/F1-chinese-text-f2868.jpg`, `F1-text-strip.jpg` | In v01-v05, paste v00's pixels over plate box x 160-320, y 1505-1550 (the bench does not move there; check no hand enters the box). Rebuild S3 (v5h) at both rates, re-join (`work/run-final.sh`), re-import into Edits "THODA WAQT POST" (replace the video, keep all 10 song clips and the silent lead), re-export FHD 30 fps, then re-run `check_post.py` and check the Kadhal burst |
| 2 | 17.83-18.37 (f535-551); also 17.27-17.80 | should fix | In the new footsteps walk the **girl's shoes are missing**. The figure mattes `S1/steps/assets/fig-p*.png` keyed the dark shoes out as road: p3 shows two pale bare stump feet, p4 a pale leg ending in a see-through grey sole. Elsewhere she wears brown ankle boots (10.0, 19.3). Her walk is the focus of the shot | `work/qaround/r1-S1/walk-shoes-matte.jpg`, `walk-feet-4x.jpg` | Re-cut the six mattes to keep the shoe pixels (alpha 1 from the hem to the sole), re-run `build_steps_v14.py` at 30 and 24 fps (splice 16.83-18.71 only), re-join, and fold it into the same re-export as #1 |
| 3 | 53.100-53.333 (f1593-1600) | should fix | The 8-frame soft cut from his eyes (S2-12) to Mother at the door (13a) puts her face on his forehead, with his eye through her arm (f1594-1597). Two faces at full screen, the same kind of problem as S10, which was made a hard cut | `work/qaround/r2-S2/soft1596-strip.jpg` | Hard cut at f1597 (53.233), or a dissolve of at most 2 frames |
| 4 | 55.233-55.533 (f1657-1666) | should fix | The 10-frame soft cut 13b > 12b: her face inside his hair; four eyes for about 4 frames (f1660-1663) | `r2-S2/soft1661-strip.jpg` | Hard cut at f1661 (55.367), or a dissolve of at most 2 frames |
| 5 | 140.37-140.57 (f4211-4217) | should fix | The hall MCU > kitchen dissolve lays his small kitchen face on the big face's mouth and chin (two of him, face on face, worst 4213-4215) | `r5-S5S7/s6s7-dissolve-faces.jpg` | Hard cut at 140.47 (the kitchen plate is locked), or a 2-frame dissolve |
| 6 | 74.200-74.467 (f2226-2234) | should fix (his call, open since his 23:53 note) | The 1:11 arm fade: a hard swap to lifted hands at 74.200, then see-through hands for 5 frames (35 / 50 / 65 % ghost, the plate rim through her hand). It no longer slides like a cutout, but it is not the one-frame v5d vanish he asked for | `r3-S3a/arm-fade-perframe.jpg` | (a) Set FADE to 0 frames in `S3/build_slideshow_v5f.py` (the exact v5d), or (b) 3 drawn in-betweens of her hands rising out over ~0.3 s. Keep it only if he says it reads fine |
| 7 | 17.47-17.60, 18.13-18.27 | nice | The girl's planted foot slides 13 px between the two holds of one contact drawing | `r1-S1/walk-girl-feet-518-553.jpg` | Keep scale and position fixed across the two ticks of a contact pose in `state()` |
| 8 | 18.63-19.97 | nice (from before, slightly worse now) | She walks two steps up the lane, then her boot splashes beside his feet at 19.3 | `r1-S1/puddle-560-612.jpg` | Leave it, or frame the puddle step as her boot leaving |
| 9 | 48.567-48.767, 43.767-43.967 | nice | Short soft cuts: her small face shows through his big face (f1460-1461); his ghost head over the small figure (no face) | `r2-S2/cut1460-strip.jpg`, `soft1316-strip.jpg` | A 3-frame dissolve or a hard cut |
| 10 | 137.77-137.97, 143.77-143.97 | nice | Hall wide > MCU and P3 > P4 soft cuts show two of him (four figures in the kitchen) for about 4 frames | `r5-S5S7/s6-hall-mcu-softcut.jpg`, `k-p3p4-softcut.jpg` | 4-frame soft cuts or hard cuts (137.3 / 143.73) |
| 11 | 141.500 > 141.533 | nice (in the approved move) | Both his arms jump in one frame from palms up to the reach | `r5-S5S7/k-arm-pop-4243-4248.jpg` | One half-lowered in-between, held 2 frames |
| 12 | 97.4-102.3, 119.4-120.8 | nice | Friend B's eye and mouth at x 905-952 straddle the right rail (940). "LATER" ends at x 941 (N6 said ~15 px clear) | `r4-S3bS4/B-face-rail-3x-f3000.jpg`, `title-right-rail-4x-f3600.png` | Move S3-08's push centre ~40 px left; `TDX = -30` in `S4/build_s4_v5.py` |
| 13 | 150.467-150.633 | nice (designed) | The 6-frame end fade lands near black (luma 7.9) | `r5-S5S7/end-fade.jpg` | Only if he wants it: fade the picture to ~60% |
| 14 | 82.33-83.97; 126.8-131; 124.5-131.3; 143.8 | nice | No thumb tap seen on the phone insert; his eyes amber vs brown in the S5 over-the-shoulder; "J"-hooked drips; the potato gone in P4 | the r3/r5 folders | None needed |
| 15 | whole film | nice (note) | -15.6 LUFS, TP -1.1 dBTP (Edits has no limiter) | `work/qaround/post-ff.txt` | Accept; or limit the master to -1.5 TP and raise it 1 dB before the Edits import |

Order to fix (one rebuild): #1 and #2, then the dissolve trims #3 #4 #5 (join-level, no new art), plus #6 if he decides.
Then one re-join and one Edits re-export.

## Verified (no regressions from the last rebuilds)

- **S1 footsteps 16.8-18.7:** drawings change on threes and the front foot alternates L and R. Contacts at 17.47 / 18.13 land on the step sounds. No fused legs, steady background (the shoes are #2).
- **S1 > S2 cut 40.300 (f1209) with the loop repeat:**
  - The live frames past S1's file end (39.633) carry the push and the rain at the same rate; the seam is +0.7/255, invisible.
  - Clean hard match cut; head size within ~5%.
  - The repeat strikes at 38.79 and is gone by 41.8.
  - S2-10 zooms out from its first frame (no hitch).
- **S2 lean (v14, as kept):** drawn steps at 62.03-62.60. One-frame hand jump at f1860 > 1861 noted, approved state. Hard cuts 57.167 and 59.367 clean. Eyes off the right rail. Wet lids.
- **S3:**
  - Friend B's closed mouth (v5g) is a firm line from the profile notch and reads at phone size. Open only on his story.
  - A's eyes open on every laugh.
  - Grille hand flat; the thali settles on the clink (74.03).
  - Hard cuts 78.233 and 90.800; quilt grey-white with the blue flowered pillow; the fist on the rustle (108.07).
  - Every dissolve has one drawing each side.
- **S4:** the title is readable 1.2-1.5 s and gone before the 121.083 centre; no em-dash.
- **S5:** B's hands empty; all three laugh with eyes open; mouths shut in pauses.
- **S6:**
  - The walk ends on the touch of the SHUT gate (134.433), arm in front of the bars, latch on the touch, 4-frame soft cut to the feet. No video-model text in the walk frames (`work/qaround/s6walk-check.jpg`).
  - Feet > hall 4-frame soft cut; barefoot from the door.
  - The hall mouth closes at 136.267.
  - The turn is a hard change inside closed eyes at 139.667: same head size, warm open smile.
- **Kitchen and shoulder (shoulder2 in):**
  - Steady shoulder; one right hand from reach to bite; the ladle on his wrist at 142.167.
  - Her right hand keeps the ladle; her other hand flat on the counter; heads upright; no face patches.
  - P4 at true set scale.
- **The lean hard cut** P4 > P5 at 144.733 is clean on her laugh, with no two-Mummies dissolve.
- **The ending:** the P5 > house dissolve, the camera stops on the final chord (148.13), a 2.3 s still hold, the 6-frame fade, and the film ends on the picture.

## Say-see (all MATCH; detail in each range's FINDINGS.md)

| Time | Line | Verdict |
|---|---|---|
| 0.33-14.45 | Girl's four lines and his "Tumne kaha tha... kabhi chhodkar nahi jaogi" | MATCH |
| 46.13-47.82 | Mummy "Raat bhar soya nahi?" | MATCH |
| 69.24-72.90 | Mummy (off) "Thoda kha le beta", him "Haan maa, rakh do" | MATCH |
| 77.52-80.59 | The old message (his mouth closed) | MATCH |
| 91.39-94.45 | Friend A "Tu aaya kar..." | MATCH |
| 97.7-113.7 | B's story, A's laughs, B's far murmur | MATCH |
| 123.47-133.0 | "Aur suna, tera kya chal raha hai?", A's reply, the laughs | MATCH |
| 135.70-139.46 | "Mummy!", "Kahan ho?", Mother (off) "Yahan hoon, pehle haath dho le" | MATCH |
| 140.90-144.9 | "Dho liye!", the ladle tap, "Chal hat!" (opens ~2 frames early), the bite, the laughs | MATCH |

## Sourabh's decision (2026-11-18 ~05:00)
"None of this is visible and worth fixing." Nothing changed; the film posts as built (master 2:30.667, Edits "THODA WAQT POST").
