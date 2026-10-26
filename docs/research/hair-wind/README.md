# Hair in the wind (research 2026-10-26)

Question: how anime animates a breeze through a character's hair, and how we reproduce it on our AI-still lead.
Trigger: `lab/expression-test-v4/out/ten-minute-v4.mp4` (lead on the phone, night platform). Sourabh: "it looks like
two layers of hair, one at the back, going and coming. Very unnatural, very bad." Wanted: "air is flowing and his
hair moves because of the air."

## 1. What we did wrong (three separate bugs)

Looked at `art/face/k1/{src,hl,hr}.png` side by side and at the video head crop every second frame.

1. **Two hairstyles, not one hair moving.** `hl` and `hr` are independent klein edits. Each one redraws the lock
   layout: different spikes, different silhouette, slightly different head scale. `compose_v4.patch()` blends the new
   drawing in wherever it differs from the old one, with a soft mask, so the old and the new silhouettes both show at
   partial opacity. That is exactly "two layers of hair".
2. **Ping-pong.** The cycle `None 14 / hl 8 / None 8 / hr 8` throws the hair left, back, right, back. A breeze has one
   direction; the hair leans downwind and flutters, it never swings to the upwind side. Kuzillon's tutorial names
   ping-pong as the classic failure (`FdrnsmDNOwY` 03:46-04:13).
3. **Nothing travels.** Each swap moves the whole mass at once, in one frame. In anime the root moves first, the tip
   follows later, so the lock bends into C and S curves (section 2). Our drawings had no in-betweens and no lag.

## 2. How hand-drawn anime does it

### Sources read (captions pulled with yt-dlp, timecodes given)
- **Dong Chang** (works in the Japanese animation industry), "How to animate Blowing Hair (And the seaweed exercise)",
  youtube.com/watch?v=8kZlbMPSw0c. The core method, in his words:
  - 01:02-01:51: seaweed exercise. Root fixed. Key 1 = C curve, key 2 = S curve (base already moving the new way,
    tip "delayed", still going the old way), key 3 = mirrored C, key 4 = mirrored S.
  - 02:07-03:14: two in-betweens per key. The lower half in-betweens evenly, but **the tip moves in a figure eight**,
    slows down and overshoots the key, spacing favouring the S key.
  - 03:20: all drawings **on threes**. 08:03-08:16: "for relatively laid back timing I would hold each key for 9
    frames with two in-betweens", i.e. 4 keys x 3 drawings = **12 drawings, 36 frames = 1.5 s per cycle at 24 fps**.
  - 03:51-04:20: hair grouped into a few large clumps; split into 3 layers: upper hair, head and body, back hair.
  - 05:30-06:50: "too uniform" fix = **overlapping action between sides of the head**: a breeze hits the upwind side
    first, so the downwind side is the same animation **one drawing later** (he copies the left side into the next
    drawing number).
  - 09:09-09:31: more clumps, some single strands on their own cycle, "make everything more random"; pro tip:
    **delete one key** to make the timing less uniform.
- **Kuzillon**, "How to animate HAIR & FUR in wind!", youtube.com/watch?v=FdrnsmDNOwY.
  - 00:16-00:41: short stylised hair: two keys, in-betweens bunched near the keys (slow in, slow out).
  - 00:47-01:03: **wind from the side = the two sides of the head move opposite**; wind from front or back = sides
    mirror each other.
  - 01:23-02:31: long strand: the pull starts at the top and travels down; keep the strand length constant.
  - 03:24-04:13: waves travel from the head to the ends; **the loop must keep moving in one direction, never
    ping-pong back**.
- **Ruben Schultze-Seehof**, "How to Animate Hair in Anime: The No 1 Hack", youtube.com/watch?v=Doe0LkCMR-g.
  00:02-00:34 C curve to S curve to C curve; 00:50-01:09 hair follows the head **one drawing late** (follow-through).
- **Tuts+ Toon Boom hair** (design.tutsplus.com/tutorials/how-to-animate-hair-on-toon-boom--cms-31138): 10 drawings,
  20 frames at 12 fps (on twos); bangs and side streaks use the same cycle length or a divisor of it; keep one wind
  direction; push the last drawings back toward drawing 1 so it loops.
- **Clip Studio tip** (tips.clip-studio.com/ja-jp/articles/4821): head on one cel, hair on its own multi-cel layer;
  only the hair changes.
- **Furukawa and Nakata 2018** (ICEC, LNCS 11112, doi 10.1007/978-3-319-99426-0_31, dl.ifip.org/hal-02128610v1) and
  **SIGGRAPH Asia 2019 poster** "A Method to Create Fluttering Hair Animations That Can Reproduce Animator's
  Techniques" (doi 10.1145/3355056.3364582): abstracts only (PDF behind a bot wall). Both formalise the same
  anime technique: periodic hair motion, **tip moves in a figure eight, the rest of the bundle animated as a wave
  propagating from it**, controlled by two parameters: swing speed and propagation delay.

### Measured on real shots (frame by frame)
Clips (not committed, `*.mp4` is gitignored) in `clips/`, cut from Hobbes Sakuga "Hair & Fabric" compilation
(youtube.com/watch?v=XMFKrUizGXg; credits are in its subtitles). Tools: ffmpeg crops of the hair region at native
24 fps, consecutive-frame diff to find holds, pairwise diff of the drawings to find a loop length.

| Shot (compilation time, credit) | File, seconds | Holds at 24 fps | What moves |
|---|---|---|---|
| Beyond the Boundary CM, KyoAni (04:58, Naoko Yamada ?) | `hobbes-298.mp4` 0.6-5.9 | close-up on 2s; medium shot **3-2-3-2 alternating, about 10 drawings/s**, amplitude decaying after a gust (diff 25 to 4.5) | Face, eyes, glasses never change. Bang tips shift a few px, crown flyaways and side-hair outline sway. The mass and the hairline stay put. |
| Tales from Earthsea, Ghibli (05:04, Shinji Hashimoto) | `hobbes-298.mp4` 6.6-12.5 | strictly **on 2s** (12/s), no repeating loop in 6 s | Strong wind: long hair streams downwind, whole locks whip, dress moves with it. |
| Violet Evergarden PV, KyoAni (00:40, Yoshiji Kigami ?) | `hobbes-0.mp4` 40.3-44.8 | mix of 2s and 1s (about 15/s) | Long hair streams, petals blow the same direction as the hair. |
| Night Raid 1931 OP (00:31, Masashi Ishihama) | `hobbes-0.mp4` 33-39.5 | on 1s; drawings repeat at **lag 13 frames** = a cycle of about 13 drawings, 0.54 s | **Short spiky hair (closest to our lead).** Spike bases stay rooted, every spike leans downwind, tips flick, a ripple runs across the spikes; the silhouette never changes design. |
| Wolf Children (03:09, Toshiyuki Inoue), Spirited Away, The Wind Rises, Kaguya-sama NCED2 | `hobbes-187/222/429.mp4` | not analysed in detail (running, camera moves) | reference only |

Caveat: the hold pattern is reliable; the "unique drawing" count is an upper bound, because camera pans, compositing
light and YouTube compression also change pixels (Night Raid's 72/72 is the rotating background, not 72 hair drawings).
Films and PVs above draw unique drawings throughout; the 12-drawing repeating cycle (Dong Chang) is the TV method.
`miyashita-hair2.mp4` ("髪なびき sakuga MAD Vol.2", youtube.com/watch?v=8EpJMfUuqI8, no credits) was not
downloaded (stopped, too slow) and not analysed; a good next source for calm breeze shots.

### The rules that come out of it (5)
1. **Roots pinned, tips move.** Hairline, scalp and the bulk of the mass hold; bang tips, side locks and crown spikes
   carry the motion, amplitude growing toward the tip. Face and head never change with the hair.
2. **The wave travels root to tip** (C to S to mirrored C to mirrored S); the tip lags and traces a figure eight. This
   lag is what reads as "air", and it is what our swaps lacked.
3. **One wind direction, no ping-pong.** Locks lean downwind and flutter around that lean. Upwind side moves first,
   downwind side one drawing later.
4. **Limited timing.** Gentle breeze: 8 to 10 drawings/s (on 3s, or KyoAni's 2-3 alternation); stronger wind on 2s
   or 1s. A TV cycle is about 12 drawings / 1.5 s; break the uniformity (vary clumps, drop a key, random strands).
5. **Everything shares the wind.** Petals, dust, cloth move the same way as the hair; in the Earthsea shot the dress
   and hair move together. (Observation from the clips; we found no sakuga-blog article stating it.)

Not found or not read (do not cite as read): no Sakugabooru blog post on hair wind turned up; The Animator's
Survival Kit was only seen as a contents list (Flexibility, Overlapping Action, Wave and Whip chapters exist, their
text was not read); the Furukawa paper and the SIGGRAPH posters were read as abstracts only.

## 3. How digital and indie studios fake it

- **Live2D** (docs.live2d.com/en/cubism-editor-manual/physics-operation/, .../physical-calculation-settings/,
  .../cubism-ae-plugin-wind/): hair split into parts (bangs, sides, back), each part a mesh deformed by parameters;
  physics groups are pendulums driven by head angle; "Hair 2-step / 3-step pendulum" presets give root-to-tip lag.
  A wind force exists in the Cubism 5 After Effects plugin (Max Force, Force Multiplier). Needs a hand-layered PSD,
  one fixed angle per rig, Cubism editor (free for small business) and paid After Effects for wind. Too much setup
  for one shot; we copy its idea instead (pinned meshes, chained lag).
- **After Effects**: Puppet pins on the hair layer with wiggle or a sine offset script (Anthony Possobon's), or a
  duplicated hair layer with Wave Warp (Creative Cow advice). Paid tool, not allowed, but it is the same maths we can
  write in numpy.
- **What looks rubbery:** whole hair mass deforming as one sheet; smooth 30 fps continuous warp (no holds); large
  amplitudes that stretch line width; wobble at the roots; symmetric back-and-forth sine; old hair revealed under a
  moved lock. **What looks good:** small tip-only motion, chained lag per lock, held drawings, a lean that never
  reverses, the revealed area filled with background.
- **Blender 2D** (Grease Pencil with lattice or noise modifiers): possible, but means re-tracing the hair as strokes.
  Not worth it for this.

## 4. AI options (as of 2026-10)

- **Wan 2.2 first-last-frame on Modal** is already proven in this repo (`docs/research/anime-video-models-2026-10.md`,
  `lab/anime-video/wan22_i2v.py`): about $0.40 and 5 min per 5 s 480p clip, holds the look when given an end frame.
  For hair only: give the **same still as first and last frame** (a loop), prompt "a gentle night breeze moves the tips
  of his black hair, he stays completely still, static camera", then take **only the hair region** from the video
  (feathered mask, zero at the roots) over our still, and hold every 3rd frame to hide AI shimmer. Untested for this.
  Risks: the model moves the head or face (then the hair will not sit on the still head), line boil on black hair,
  480p is soft for a 1080 head crop. ComfyUI masked-region and SAM2 mask workflows exist (runcomfy.com workflow pages),
  not verified by us.
- **AniSora V3.2** (Wan 2.2 based, anime): same use, crisper lines, left a smudge on the cheek in our test.
- **Hair blowing in still portraits** (arxiv.org/abs/2309.14207, ICCV 2023): segments hair wisps, animates each wisp;
  photo-trained, code availability not confirmed. Shows the right structure (wisp layers), not a tool for us.
- **LivePortrait and talking-head tools** do not move hair. **Independent AI redraws per frame** (our v4 method) cannot
  work: every redraw is a new hairstyle.

## 5. Recommended method

### Rule question first
The "no part warps" rule came from bending part of a flat scene still so the room shook. A cut-out hair layer moved
over an untouched background plate is a different operation, and it is the standard Live2D / After Effects method.
It is a fair exception **only** if: roots are pinned (zero displacement at the scalp), only tips and loose locks
move, the background and the face are never deformed, and the result is baked into held drawings, not played as a
smooth warp. It is Sourabh's rule, so the exception is his call; the reviewer check is that face, ears, hairline and
background are pixel-stable across the whole clip (diff map).

### Method A (rank 1): pinned travelling wave on a cut-out hair layer, baked to held drawings
Free, local, deterministic, no identity drift, timing fully ours.

1. **Hair layer.** On the key still, hair = dark pixels (lum < 70) inside the head box, above the eye line, minus an
   eye and brow ellipse, closed and filled (the code in `compose_v4.py` already does this for `reg`). Black anime hair
   on a bright bokeh is easy; check the mask by eye. Keep alpha soft (1-2 px) for the line edge.
2. **Clean plate.** What is behind each tip must exist, or the old hair shows again (the v4 bug). Plate = the still
   with a band around the movable part of the hair inpainted: `cv2.inpaint` (Telea) on the bokeh for the outer
   edges; for bangs over the forehead, flat skin tone sampled next to them plus inpaint. Do not inpaint over the
   brows: cap bang motion near the eyes instead (step 3).
3. **Weight map (the pin).** Fit a skull ellipse inside the hair. Weight `w = clip((d - d0) / L, 0, 1) ** 1.5`,
   where `d` = distance outside the skull for outer locks, distance down from the hairline for bangs; `w = 0` at the
   roots, 1 at the tips. Multiply by `(1 - eye_ellipse)`. Split the hair into 5 to 8 locks (bang tips, two side
   locks, crown spikes, nape) with a lock id map.
4. **Displacement (per lock).** Wind unit vector `u` (picture-right to left, from the track side), perpendicular `p`.
   `phase = 2*pi*t/T_lock - phi_lock - kappa*w` with `kappa` about pi/2 to pi (tip lags root by a quarter to half
   cycle: this makes the C and S curves). `disp = A(t) * w * (u*(0.6 + 0.4*sin(phase)) + p*0.3*sin(2*phase))`.
   The `u` term never goes negative (lean, no ping-pong); the `2*phase` term gives the figure-eight tip path.
   `T_lock` 1.3 to 1.9 s, `phi_lock` random, the downwind side locks lagging about one drawing. Breeze `A` = 8 to
   14 px at the tips for a head about 450 px wide at 1080 x 1920; gusts up to about 22 px.
5. **Render.** Backward warp of the hair RGBA (`scipy.ndimage.map_coordinates`, order 3, at 2x then downsample to
   keep line width) over the clean plate. Order: plate, then mouth/blink patches, then hair layer on top.
6. **Hold.** Evaluate the displacement only at drawing times: at 30 fps hold each drawing **3 frames** (10 drawings/s),
   with an occasional 4 to break the pulse (the 3-2-3-2 KyoAni cadence at 24 fps is about the same rate). Never
   output the smooth version. Different `T_lock` values mean the whole head never repeats exactly.
7. **Shared wind.** One global `W(t)`: base 0.5 plus a gust every 5 to 8 s (rise 0.6 s, fall 1.5 s). Dust motes and
   moths drift along `u` at speed `W(t)`; the gust shows in the background first (dust on the upwind side), the hair
   amplitude follows `W(t - 0.15 s)`, tips later still through `kappa`. Later: tee sleeve hem on the same `W`. Sound:
   a soft wind swell on each gust (sound-ambience skill).

### Method B (rank 2): Wan 2.2 loop, hair region only
Use if A reads as "cut-out" after review. Head crop (the 512 box upscaled) as first and last frame, prompt as in
section 4, 5 s. Discriminating test: **face drift**. Mean abs diff of the face and ear box between every video frame
and the still must stay under about 2 levels; if the head moves, B fails, because the masked hair will not sit on the
still head. If it passes: composite hair via the method A weight map (zero at roots), hold on 3s. Cost about $0.40
a try.

Not recommended: more AI-edited hair variants cycled (the v4 method), with any mask: each one is a new hairstyle.

## 6. Test plan (5 s, lead on the bench, wind in his hair)

- Shot: v4 key `k1` (bench, phone at ear), static camera, no push-in (so motion is judged alone), one blink, no lines.
  Wind from picture right. 30 fps, 1080 x 1920, 150 frames.
- Build: `lab/hair-wind-test/wind_a.py` (method A). Outputs: `wind-a.mp4`, a head-crop contact sheet of every
  drawing, a max-diff map over all frames (white = pixels that ever changed).
- Internal comparison (reviewer only, not for Sourabh): same clip rendered smooth on 1s vs held on 3s, to confirm
  holds read as drawn.
- Method B in parallel only if A fails review: one Modal run, about $0.40.
- **Fail if:** two hair silhouettes visible at any frame; the hairline, ears, face or brows move (diff map); any
  background pixel away from the hair tips changes; the hair swings to the upwind side; the motion pulses like a
  metronome; line width visibly stretches.
- **Pass if:** a fresh-eyes reviewer (reel-qa rubric) says the breeze reads as air moving through the hair, tips lead
  the motion with visible lag from root to tip, dust and hair agree in direction and gust timing, and the taste score
  is 8.5 or more. Then show Sourabh the finished 5 s clip.

## 7. Test result (2026-10-26, method A built)
`lab/hair-wind-test/wind_a.py` (exception approved by Sourabh: cut-out hair layer only, roots pinned, held drawings).
Out: `out/hair-wind-test.mp4` (5 s, 1080x1920, 46 drawings, holds 3/4), `out/drawings-sheet.png`,
`out/changed-pixels.png`, and `out/hair-wind-test-smooth.mp4` (same motion on 1s, reviewer comparison only).
- Helpers from klein on Modal (4 images, $0.02, 47 s): two "hair painted green" mattes (only a guide for the
  mask; no redrawn pixel is shown) and one "hair removed" plate. Render: about 33 s on the Mac.
- Mask lessons: a plain darkness test catches sky, roof and shirt. What worked: matte region AND dark AND
  different from the bald plate, then grow through neutral black (not blue) pixels outside the skull, local-contrast
  strands, and a 1 px outline ring. Roof/sky edge blends are neutral dark and leak in; one per-shot exclusion box.
- Behind the outer tips use a fill from the original's own bokeh, not the klein plate (its roof edge sits in a
  slightly different place and shows as a mark). Pin locks near the eyes and the ear (the plate's eyes and ear
  differ from the original).
- Measured: no change in eyes, face or body; the downwind lean never reverses (tip offset 1 to 12 px base).
- Known gaps: a tiny bluish nub at the top-right roof corner when the spike moves off it; dust is faint; the
  tee does not move with the wind yet.
- v2 (Sourabh: "better and smooth"; asked for the front hair too): the fringe moves at 0.42 of the outer locks
  (gust tips about 8 px on the 1080 frame), pinned at the hairline, half damped over the eyes. Gaps behind it are
  filled by extending the original's own warm forehead skin (only skin pixels as sources); below the hairline no
  AI-plate pixel is used, and in the face the swap covers the hair pixels only (no margin). v1 kept as
  `out/hair-wind-test-v1.mp4`.
- v2 verdict (Sourabh): "nothing is moving". At 2 to 8 px the motion is invisible at viewing size; calm vs peak
  differed in ~3,100 of 2 million pixels. Lesson: judge motion at normal size and count calm-vs-peak pixels.
- v3 (`wind_v3.py`, `out/hair-wind-test-v3.mp4`): whole-mass lean plus tip wave, outer tips 53 px, fringe 29 px on
  the 1080 frame, calm/build/peak/ease gust, wind streaks; ~43,000 changed pixels calm vs peak. Needed: skin removed
  from the hair mask, a static left-brow band (short dark runs = brow, tall runs = strands crossing it) painted
  behind the fringe, klein plate as the background outside the head. Weak: fringe strands go wavy at the peak.
- Method B (`wan_composite.py`, `out/hair-wind-wan.mp4`): Wan 2.2 A14B on Modal, still as first and last frame,
  704x704, 81 frames, $0.66, 8.5 min. Head did not drift (0 px shift on every sampled frame), so a hair-only
  composite works; motion is natural (real redrawn locks) but moderate (~14,000 px) with no clear gust.
- v3 verdict (Sourabh): Wan dropped for good (cost, little motion). Method A only, local only. "Front hair not
  moving much, back hair too much."
- v4 (`wind_v4.py`, `out/hair-wind-test-v4.mp4`): fringe is its own layer drawn over the back hair (one shared
  layer cannot let a big fringe move over the hair beside it: it smears). Fringe = hair over the forehead columns
  (left eye outer edge to the right eye's inner corner, found from the eye whites), rotated about the hairline (arc,
  keeps strand length; a plain shear near slope 1 folds the warp and makes curls), faded to still where it meets the
  back layer. Back hair in 9 angular lock sectors with their own phase and amplitude, small whole-mass lean.
  Measured peak: fringe 35 px, back 23 px on the 1080 frame. Warp inverse with one fixed-point step.
- v4 verdict (Sourabh): "much better, about 80%, but the flow looks very zigzag".
- v5 (`wind_v5.py`): smooth flow. Causes of the zigzag and fixes: big hops between drawings (adaptive holds, a new
  drawing when tips moved CAP_PX = 7 px on the 1080 frame, else 2 frames moving / 3 calm); neighbours fighting
  (one coherent slow wave starting on the upwind edge, no random phase per lock); hard starts (quintic eased gust,
  hair follows it through a damped spring: lags, eases out, settles with a slight overshoot); pale forehead streaks
  (strand edge pixels had been called skin and stayed behind; stricter skin test, fill from bright unshadowed skin
  only, a 2 px fill ring around the fringe, thin strand tips grown into the fringe but never into the eyes or lashes).
  Measured, breeze to steady: fringe peak 34 px, back 23 px, largest tip change between drawings 3.6 px
  (`out/v5-per-drawing.txt`). Strong, 3 s: fringe 45, back 46, largest step 5.6 px, holds 3 to 2 to 1 and back.

### Wind controls (the skill's table)
`wind_v5.py --wind-speed breeze|steady|strong|storm|0..1|LOW:HIGH --wind-from right|left|DEGREES [--dur S]`.
LOW:HIGH = a gust from LOW up to HIGH and back (quintic eased); one value = a gust from 0.65 x that value up to it.
The direction (degrees: 0 = from picture right, 90 = from above, 180 = from picture left) sets the travel vector,
the side the fringe swings to, where the wave starts (the upwind edge of the hair), and the dust/streak direction.
Every parameter below is interpolated between the presets by the speed the hair feels (spring-followed):

| Parameter (1080 frame) | still 0.0 | breeze 0.2 | steady 0.45 | strong 0.7 | storm 0.95 |
|---|---|---|---|---|---|
| Back/outer tip travel, px | 3 | 8 | 16 | 30 | 48 |
| Whole-mass lean, px | 0 | 0 | 5 | 12 | 24 |
| Fringe swing about the hairline, rad | 0.10 | 0.32 | 0.72 | 0.90 | 1.05 |
| Fringe bend near the roots (0 = only loose tips) | 0.05 | 0.10 | 0.45 | 0.60 | 0.80 |
| Flutter cycle, s | 3.0 | 2.6 | 2.0 | 1.2 | 0.7 |
| Choppiness (sideways figure-eight) | 0.04 | 0.06 | 0.12 | 0.20 | 0.30 |
| Motion starts this far from the roots, base px | 40 | 30 | 12 | 5 | 0 |
| Hold while moving fast, frames | 3 | 3 | 2 | 2 | 1 |
| Hold in the lulls, frames | 3 | 3 | 3 | 2 | 2 |
| Dust motes | 30 | 60 | 120 | 180 | 260 |
| Dust speed factor | 0.3 | 0.5 | 0.8 | 1.3 | 1.9 |
| Wind streak lines | 0 | 0 | 6 | 16 | 30 |

Always on: max tip travel per drawing change 7 px (a drawing is added sooner if the tips moved more); one wave
from the upwind edge (0.8 rad per 100 px downwind); root-to-tip lag 2.4 rad. Not built yet: clothes in storm
(sleeve layer), a "from above/below" fringe swing (the fringe swings sideways only).
