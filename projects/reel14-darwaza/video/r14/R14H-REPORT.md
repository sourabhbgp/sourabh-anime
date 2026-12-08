# r14h: `video/r14/darwaza-r14h.mp4` (= `~/Desktop/darwaza-r14h.mp4`), 2:48.63 (168.633 s, 5059 frames; r14g 2:44.13): ONE candidate, nothing approved by him yet
1. Shoes v3, true size (sneaker 1.60x the school shoe): S2S3-c1/c2/c3 at 0:14.17-0:18.43 (f425-552), same clock as r14b. Studio: v3 sheet never got his yes.
2. Scene 8 new shoe beat LIFT / POLISH / SET (R14-S8-PLAN.md), 7.8 s in place of 3.3 s at 1:25.93-1:33.73 (f2578-2811): everything after moves +4.5 s.
3. Scene 8 gate: S8-04 redrawn in the lost look (+ aa/oo mouths) on all her gate shots, 1:33.73-1:42.6 (f2812-3077); the boys are unchanged.
4. Scene 10, her lost-mind redraws (R14-DEMENTIA-PLAN.md): S10-04 2:05.53-2:08.47; S10-09/11/12 2:12.90-2:31.17; S10-14/15/16/17 2:32.80-2:48.6. Beta, lines and lip clock unchanged.
5. Verify: every step PASS. Outside the changed frames, 0 packets and 0 decoded frames differ. Sound PCM before the gap is identical; after it, identical shifted by 216000 samples; every voice sample keeps its offset to the picture.
6. Whisper on the final AAC vs r14g: 40 lines, every one similarity >= 0.96, no word lost. Loudness: -14.2 LUFS (0.2 under, from 4.5 s of quiet beat), -1.8 dBTP, LRA 9.9.
7. Weak or skipped: S10-15 pallu WIPE dropped (p1-p3 not redrawn, RED from s10lost-b), so shot 15 holds with only her mouth moving. S10-14a/b still show the OLD adult-size shoes inside the door. S10-14 has a small pop where her pallu edge vanishes at h1.
8. Plan changes (mine): shot 1's lift moved out of the dissolve (f22, not f12) so it reads. Shot 3 has no "pair coming down" drawing, so the pair is already on the tile at the soft cut (taps at j156 read as the settle). Shot 2 has no hum or breath.
9. Not done: no blind QA score (the 7.5 gate) on r14h. Every S8 (17), S10 and shoe frame is still needs_approval in Studio (no verdicts posted, per brief).
10. LOOK FIRST: 1:25.9-1:33.7 (the new beat, with its sound), then 2:39.3 (S10-15 without the wipe), 2:12.9-2:31 (her faces), 2:32.8 (adult shoes in the door), 0:14-0:18 (shoes v3).

Contact sheet (one frame per changed shot, time + id): `reviews/r14/r14h-changed.png`.

## Steps (each from the previous file, `video/shot_splice.py` GOP splice + `--verify`, strips in `reviews/r14/`)
| step | file | frames | result | strip |
|---|---|---|---|---|
| a shoes v3 | r14g > r14h-a (deleted) | [396, 553) | PASS, 128 differ (425-552; 396-424 pixel-identical = the render reproduces the master) | `r14h-a-shoes-strip.png` |
| b S10-04 | > r14h-b1 (deleted) | [3631, 3720) | PASS | `r14h-b1-s10-strip.png` |
| b S10-09..17 | > r14h-b (deleted) | [3852, 4924) | PASS (s10-13, the switch, differs at codec level only: same pixels, re-encoded GOP) | `r14h-b2-s10-strip.png` |
| c gate S8-04 | > `darwaza-r14h-c.mp4` (kept: the insert's master) | [2677, 3021) | PASS (first try [2677, 2990) left 31 master frames re-encoded inside the GOP and fell back: deleted, redone to the GOP edge) | `r14h-c-gate-strip.png` |
| c insert beat | > `darwaza-r14h.mp4` | old [2578, 2677) > new [2578, 2812) | PASS: packets [0, 2578) + [2677, end) stream-copied; 0 packets / 0 of 4825 decoded frames differ (shifted +135); beat vs PNG codec mean 2.0 | `r14h-s8-insert-strip.png`, `SPLICE-r14h-s8-insert.md` |

## Scripts
- `render_r14h.py`: the r14f chain with the new drawings looked up first (plates `src-s10/`, art ids `NEW_ART` + `s10b-art.txt`); the whole r10-r13 scene 10 logic runs unchanged on them. Changes: 11b uses its new round mouth; 16a/16b/17 plates = the new -e drawings (r13's diff-mask swap dropped); S10-15 = plate + his sob face + her flap, new MBOX (0.42, 0.345, 0.53, 0.40), wipe pastes dropped. Also renders the gate with the new S8-04.
- `render_r14h_s8.py` + `s8-ids.json`: the beat (S7 last frame f2577 from the chain, push run on, 0.7 s dissolve; then 1A, lift on threes j22-30, 1B; hard cut; shot 2: rubs A/i/B/i on threes j60-95, A to j101, blink j102-107 (S8-02c-bl), C from j108 (eyes to the doorway); 6-frame soft cut; shot 3: 03a j150, 03b j162, 03n j168, 03d j177, 03c j186-233). Camera: R8.view, house rate.
- `insert_r14h.py`: the length-changing insert and its verify. `sheet_r14h.py`: the contact sheet.
- `video/shot_splice.py` fix: a strip whose range ends at the last frame no longer asks for a frame past the end.
- Sound `sound/r14/mix_r14h.py` > `reel-r14h.wav` + `reel-r14h.json`. Voice: 4.5 s of silence inserted at 87.0. Scene: old sound kept to 85.48 and from 88.70 (the lane J-cut, now 93.20, which is j218). In between: new hall room tone at dusk (fs-635732 at new positions, EQ and level matched to the old bed). From shot 2, birds very low through the open door. Foley at the old scene-8 levels: tin knock j25, rubs j60/72/84, taps j156/159, scrape j169. Score: the held Sa extended by two Sa-to-Sa repeats of 1.88 + 2.62 s at 89.06 (120 ms equal-power joins, unequal so no loop). The r13 glue + limiter chain reproduces r14g to -132 dB.
- `sound/r14/whisper_r14h.py` > `whisper-r14h.json`.

## Art agents (all panes closed)
- s10lost-a: done, 17 ids + 10 mouths (art/r14/s10a/NOTES.md, `board/reviews/r14-s10-lost-A.png`).
- s10lost-b: done except S10-15-p1..p3 RED (alternative that changes his face: art/r14/s10b/alt-v3-wipe/, not used). Notes: S10-14 pallu pop, adult shoes in 14a/b (art/r14/s10b/NOTES.md, `board/reviews/r14-s10-lost-B.png`).
- s8art: 17 drawings incl. 2 mouths (`board/reviews/r14-s8-frames.png`). I asked it to make C's eyes clearly picture-LEFT, at the doorway; done.
