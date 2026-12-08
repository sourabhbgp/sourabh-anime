# r7 diagnosis: freeze, blinking, alignment (find only, nothing changed)

Cut `video/r7/hook-s4-r7.mp4`, measured on every frame: per-frame mean abs diff, luma and warmth (`luma.png`,
numbers in `stats.json`), ECC on every in-shot change (540x960), and SIFT + RANSAC on the source plates
(1440 px wide) for every same-set pair. I looked at each evidence image at phone size.

**Root cause of every freeze:** the push is `RATE 3e-4` (build_r7.py:63). That moves the frame edge 0.16 px per
frame (5 px/s), and the anchor point does not move at all. On a phone that reads as a still. Every held drawing is
a freeze to the eye. CHECK.md's "nothing is frozen" only measured the push. Nothing in the reel is literally
identical: the lowest held runs are mean diff 0.2 (b3) and 0.7 (01a, 03a: the push on the foliage).

| # | Reel s (frames) | What the viewer sees | Cause | Fix | Art? |
|---|---|---|---|---|---|
| 1 | **21.17-24.97** (635-749) | **The trolley freeze.** b3: his foot hangs mid-step for 1.10 s (mean diff 0.21). Then a hard cut to 01a: he is mid-stride, bent over the trolley, held still for 2.73 s. His line "Mummy, flight chhoot jayegi!" plays over 01a from 23.13 s, with no walk and no mouth. That is 3.8 s of two frozen walking poses. `freeze-trolley-b2-b3-01a.jpg` | b3 is one drawing to the honk cut (jump(), :204, `JB3` :190). 01a is one drawing for the whole shot (SH3 :210, plate3 :235). Both use the near-zero push. | 01a: 3-4 walk drawings of him pulling the trolley two steps toward the lane, on threes, looped (GIF whole-drawing method). b3: one landing in-between so the step finishes, then hold the planted foot. Stopgap with no art: push b3 and 01a 1.00 to 1.10 (about 1.2e-3/frame). He still won't walk. | New art |
| 2 | **29.00-31.43** (870-943) | 03a: in the background he is bent over, putting the bag into the cab. The drawing is held 2.47 s with nothing moving (mean diff 0.68, push only). `freeze-cab-03a.jpg` | One drawing (SH3 :213, plate3 :241) | 2-3 small drawings: bag lifted in, he straightens, he goes to the cab door. Do it together with #4 (same drawing). | New art |
| 3 | **34.00-36.70** (1020-1100) | **The blink.** Each time her mouth flaps on "Aaoge toh ghanti aaram se bajana!", the WHOLE frame (wall, door, lamp, corners) gets 1.4 levels brighter and 4.4 warmer, then drops back. That happens 25 times in 2.7 s, a flicker at about 5 Hz. `blink-lipflap-03b.png`, sawtooth in `luma.png` | plate3 :244-245 swaps the full `S3-03b-m-closed` plate for `S3-03b`. Those are two separate renders with different exposure: the background is +1.49 brighter and 5.6 % of the pixels differ. They are registered within 0.4 px, so this is not motion. | Swap only the mouth: `S3-03b * (1-m) + gain * S3-03b-m-closed * m`. `m` = `S3.swapmask("S3-03b","S3-03b-m-closed", box)` with a tight box around her mouth. `gain` matches the patch to 03b (about 0.99). This is the same method 04fg already uses. | Build only |
| 4 | **22.27 > 29.00** (cut 01a > 03a) | Same front door, same morning, two shots apart. In 01a (which matches scene 2's approved S2-02a within 1.4 px) the cab is beyond a far gate, LEFT, with its tail to us. In 03a the gate is near and the cab is RIGHT of it, side-on, with new houses behind it. The cab jumps sides. `align-cab-01a-vs-03a.jpg` | The S3-03a drawing (exterior drawn differently) | Redraw the lane seen through 03a's door to match 01a: same gate, cab beyond it on the left. Draw it in the same pass as #2's in-betweens. | New art |
| 5 | **27.53-28.97** (826-869) | 02c: his hand rests on her foot, held still for 1.47 s. The script says "a hand that barely touches, and he is gone". | plate3 :239: 02c is held from `touch` to the 03a cut | Hold 02c about 12 frames (to 288 local). Then show 02b again for the hand leaving, then cut. Optional: one hand-lifting in-between. | Build only (one in-between optional) |
| 6 | 27.53 (826) | On the 02b > 02c swap inside one shot, the whole frame steps 1.5 brighter (a small pop, no return) | `S3-02c` is exposed +1.49 against `S3-02b` (registered within 0.5 px) | Gain-match 02c to 02b on the background, or paste only the hand and arm region | Build only |
| 7 | 7.10-7.37 (214-221) | Mummy fades in over the empty hall plate: about 6 frames of a see-through ghost over the shoe rack, after the bloom. `fade-00a-empty-plate.jpg` | build_r7.py:171, `("S2-00a-up", 15, 7)`, a 7-frame dissolve from the empty plate (kept on purpose in r7 #1) | Start the shot on 00a at local 0, already there under the white bloom: `S2.SEQ["A"] = [("S2-00a-up", 0, 0)]`. Or hard-cut her in at 214. | Build only |
| 8 | 36.70-38.30 (1101-1149) | Minor: on each of the 14 mouth flips, the patch around his mouth is about 2 levels darker | The 04f/04g swap mask is tight (0.8 % of the plate, mouth only, OK). 04g is 2.0 darker inside it. | Gain the 04g patch (×1.015) in plate3 :246-250 | Build only |
| 9 | 21.17 (635) | Minor: on the b2 > b3 cut the floor and door shift 2-5 px (b3 is a redraw: only 90 matching points vs 2346 for b1 > b2). The legs change too, so the cut hides it. | `S2S3-b3` drawing | Fold it into #1's new b3 drawings (register them to b1) | With #1 |

**Intended holds (not bugs, under the score or a line):**
- 02f her face, 25.0-27.0 s
- 03c close-up, 31.5-34.0 s
- 05cu bell smile, 41.1-46.6 s
- S4-03 her smile, 57.0-62.7 s
- hook floor face, 3.2-5.5 s
- shoes push-in, 15.7-18.5 s (the script asks for a visible push; at 1.00 to 1.019 it does not show)
- switch insert, 11.7-12.7 s

**Checked and clean:**
- Jet in 1b moves the whole time, so it is not frozen.
- Cab-roll road patch: no seam.
- All dissolves are even with no dip or flash: 04b > b1, S3 > S4, 1 > 1b, h3 > 03a, 03a > 03b.
- These pairs are registered within 1 px: every S4 in-between (02c > i1 > i2 > 02a, 03c > h1 > h2 > h3 > 03a > 03b), 05b-cu > 05c-cu, S2 02a > 02b, 03a > 03b and 02c > 02d.
- Front door, lamp and bell switch sit within 2 px across 02f, 03b and 05a.
- The bell switch side is consistent between S2 (inside) and S3 (outside).
- The hook steps are the approved walk and fall drawings.

**Count: freezes 3 (+1 systemic push rate) / blinks 4 (1 major: 03b lip flap) / alignment jumps 2 (1 cross-cut: the cab, 1 minor in-shot).**
