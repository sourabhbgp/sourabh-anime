1. Biggest jump, hook > scene 2 at 5.8 s: the hook's contrast is about half of scene 2's (p95-p5 spread 78-114 vs 179-193). Its blacks are lifted to a milky 25-33 (Lab L, line art) where scene 2's are 1-6, and its whites stop at 167-206 where scene 2's reach 242-251. Saturation also jumps, 80-95 to 140.
2. Cause 1, the art and not the code: the S1-H* hook drawings were made flat and hazy (raw board plate S1-H1b: p1 42, p99 180; S2-02a: p1 20, p99 232). build_short_r3 and r4 to r13 pass them through unchanged: plate and output agree within 1 to 3 levels, and no grade is applied to the hook body.
3. Cause 2, the code makes the border worse: the hook's soften, warm and +10 lift, then its bloom to 88 % white (build_short_r3.transition), then scene 2's opening grade (+22 % gain, +18 lift, warm, 15 frames, build_s2_r3.opening). So in about 1 s the picture goes dark and flat, then white, then the brightest and most saturated look in the reel.
4. Scene 2 > scene 3 is a smaller jump. Scene 3 is crisp but sits a little lower (spread 142-186) and swings shot to shot: the cab close 04fg spikes to 223, and the close-ups are warmed and lifted by r8's CU_GAMMA (1.13, 1.09, 1.02). The same hazy look returns wherever old Mummy is drawn (S6 hook replay, S7-1, S9-2, her S10 shots), so in scene 10 it alternates with his crisp shots on almost every cut.
5. Fix: one look taken from scene 3 (crisp line-art blacks around 12; day whites around 242; dusk and night whites around 222, which keeps the darker mood). Per shot, a levels curve on lightness only (Lab L, colour untouched), with gamma set so each shot keeps its own mean brightness. Hook first (shots 00-04, plus the identical S6 replay 33-37), then show him; everything else waits.

Sheets: `before.png` and `after-proposed.png` (a preview on the extracted mid frames, every candidate marked `*`), `plot.png`
(tone per frame, scene borders in red). Data: `frames.json` (every frame), `shots.json` (the 70 shots),
`proposed-levels.json` (the curve for each shot). Scripts: `measure.py`, `shots.py`, `plates.py`, `sheets2.py`, `plot.py`.

---

## 1. What was measured

`video/r13/darwaza-r13.mp4` (= `~/Desktop/darwaza-r13.mp4`, the same render), every frame of the 4981, at 270x480.
Shots come from `darwaza-r13-cam.json` tags plus cut detection, 70 in all. The stats are medians over the middle 60 % of
each shot, so dissolves are left out.

Per scene, Rec.709 luma (0-255) and HSV saturation:

| Scene | Shots | mean | p1 (black) | p99 (white) | spread p95-p5 | sat | Story says |
|---|---|---|---|---|---|---|---|
| S1 hook (0-5.8 s) | 00-04 | 74-100 | **32-41** | **141-180** | **78-114** | 78-98 | dusk, present: darker is right, **hazy is not** |
| S2 (5.8-13.2 s) | 06-09 | 109-177 | 5-48 | 229-249 | **179-193** | 114-148 | bright afternoon, years ago |
| S2>3 shoe jump | 10-12 | 143-147 | 30-33 | 215-225 | 149-177 | 47-145 | cool morning (low sat = white floor and sneakers, content) |
| S3 (18.4-41.2 s) | 13-21 | 111-156 | 5-42 | 200-246 | 142-223 | 70-139 | morning, crisp |
| S4 | 22-25 | 119-140 | 20-55 | 185-240 | 129-185 | 55-135 | dusk sky, jet, snowy airport (blue casts on purpose) |
| S5 | 26-32 | 79-124 | 8-34 | 184-209 | 120-168 | 110-150 | office night shots cool and dark on purpose |
| S6 (hook replay + lane) | 33-39 | 74-134 | 30-41 | 140-194 | 78-129 | 78-142 | dusk, the same haze as the hook |
| S7 | 40-41 | 74-97 | 32-36 | 141-197 | 80-119 | 84-106 | the fall, dusk |
| S8 | 42-48 | 78-114 | 21-32 | 151-208 | 81-141 | 79-121 | night |
| S9 | 49-53 | 112-125 | 13-49 | 202-245 | 123-188 | 59-136 | snow abroad (cold, low sat on purpose); S9-2 is her (hazy) |
| S10 | 54-69 | 89-139 | 15-45 | 163-203 | 118-154 | 88-164 | night porch |

Line-art black point (Lab L p0.3, the darkest ink in the drawing), which is the cleanest test for haze:

- hook / S6 replay / S7-1: **24-33**
- S2: 1-6; S3: 0-19
- S10, his shots: 5-9; S10, her shots (s10-4, -6, -9, -12, -16): **25-38**; S9-2 (her on the phone): **32**

So the hazy look follows **old-Mummy art** (her dusk hall, her chair, her close-ups). It is not a scene grade. Her
plates were drawn as one family with lifted blacks.

## 2. Causes, ranked

1. **Plates drawn with different contrast (main cause).** `plates.py` on the raw board frames, outside any build:
   S1-H1b p1 42 / p99 180 / sat 91; S1-H3c 44 / 142; S1-H9fa-w 34 / 139; then S2-02a 20 / 232 / sat 138; S2-03a-sw
   49 / 239; S3-01a-st 22 / 239 / sat 124. The upscale (`src7/*-hd.png`) keeps it: S1-H1b-hd 42 / 184. The output
   matches the plates, so the build adds no hook grade. Every hook frame is old Mummy at dusk, drawn in a different
   session from the bright young-Mummy plates.
2. **The S1 > S2 transition stacks two grades** (`video/hook/build_short_r3.py` `transition()`, run 21 frames
   earlier since r11: soften up to 4 px, R +7 % B -10 % +10 lift, bloom to [255,247,232] at 88 %; then
   `video/s2/build_s2_r3.py` `opening()`: x1.22 +18 warm for 15 frames). This was built as a bridge, but it starts
   from the flattest picture in the reel and lands on the punchiest, so it reads as "the contrast changed".
3. **S3 close-up gamma** (`video/r8/build_r8.py` `CU_GAMMA` = 1.13/1.09/1.02 on S3-03c-cu, 05b-cu, 05c-cu;
   reused in r12 and r13): warmer and about 8-10 % brighter mids on the close-ups (03ccu Lab a/b 19/26 against
   13-15/20-24 around it). A small pop on each cut into a close-up.
4. **S3 cab close 04fg**: the plate itself has the deepest blacks and hottest whites in S3 (spread 223 against
   142-186). It is a contrast spike at 32 s. Leave it unless he names it.
5. **Not causes:** the gain-matched region patches (`lgain` matches each patch to the plate around it, with no
   shot-level shift), the encoding (one libx264 pass at CRF 16 yuv420p, untagged limited range, the same for every
   shot, and output equals the plates), vignettes (none in the chain). The r12 `flare()` (warm sun bloom at about
   53 s, S4 > S5) is a story transition.

## 3. Proposed fix (one shot at a time; nothing done)

**Reference look = scene 3.** It is the bulk of the daylight reel and already approved in its emotional close-ups.
It sits in the middle: crisper than the hook, calmer than scene 2 (saturation about 120 against the hook's 85 and
S2's 140). Its numbers: line-art black about 12, whites about 242, its own mean. The night and dusk shots (S1, S6, S7,
S8, S10) take the same black with whites at about 222, so dusk stays dusk (darker mean) but stops looking foggy.

**The correction, per shot:** one curve on **Lab L only** (a and b untouched, so the colour does not change and
oversaturation is avoided; a first try that put the curve on R, G and B pushed S10 faces yellow, rejected).
`L' = out_black + (out_white - out_black) * clip((L - in_black) / (in_white - in_black)) ^ gamma`, where gamma is
solved so the shot's mean lightness stays where it was. Only an end that is out of tolerance moves: lifted black
> 24, or white more than 18 from its target. Crushed line-art blacks (0-5) are fine and stay. Applied in
`build_r14`'s `out(f)` as the last step, after everything (patches, layers, camera), never on the art. Over a
dissolve or cut, interpolate the two shots' curves across the dissolve frames. Over the hook bloom (r13 frames
144-185), fade the curve out by the bloom amount so the white stays white. Numbers for each shot are in
`proposed-levels.json`.

Order, each step rendered alone, checked against `before.png`, then shown to him:

| Step | Shots | r13 time | Levels (in black/white > out, gamma) | Why |
|---|---|---|---|---|
| **1** | 00-04 hook | 0.0-5.8 s | 00: 32/206 > 12/206 g0.83 (white in tolerance); 01: 33/170 > 12/222 g1.26; 02: 31/195 > 12/222 g1.03; 03: 27/201 > 12/222 g1.03; 04: 25/169 > 12/222 g1.21 | his note; the main jump |
| 1b | 33-37 S6 hook replay | 71.4-74.3 s | the same curves as 00-04 (the frames are identical) | the replay must match the hook |
| 2 | 40 S7-1 | 77.8-80.9 s | 24/167 > 24/222 g1.41 in the json (its black sits exactly at tolerance); use 24 > 12 here to match the hook | the same floor plate as the hook's H9f |
| 3 | old-Mummy shots: 50 s9-2, 57 s10-4, 58 s10-6, 61 s10-9, 64 s10-12, 68 s10-16 (44/46/48 S8 gate are borderline at black 23: check by eye) | various | blacks 24-38 > 12 | the same hazy family; S10 alternates on every cut |
| 4 (optional) | whites only: 11 jump, 17 03ccu, 22 s4-1b, 30/31/32 s5, 43 s8-3 | various | white to target | content may explain a low white (a face close-up, a dusk sky): only if he sees it |

Not touched: 05-s2 (the bloom out of white), 07-s2, 23-s4-1b, 39, 65 (a wall or sky insert with no dark line
art, so the black point means nothing), and every story-driven colour (S4 blue sky, S5 night office, S9 snow).
Saturation is not in this plan (levels only). After step 1 the hook's saturation still sits below S2 (85 against
140); if he still feels the jump, the next lever is lowering S2's saturation toward S3's 120, not raising the hook's.
The S2 `opening()` lift can stay, because it bridges out of white and once the hook has real blacks the border
reads as one light change.

`after-proposed.png` previews steps 1 to 4 together, on the mid frame of each shot (touched shots marked `*`).
