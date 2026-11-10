# Walk physics rulebook: the hero's walk

Which parts move in a walk, which way, how much, when, and what must stay still. For the anime-walk shot (3/4 view, drawings
on threes or twos, camera on ones). Hero: 19, strong and confident, 1.72 m, loose oversized ringer tee, knee-length shorts,
flip-flops, big clean hair clumps.

Check a walk against it: `node shots/anime-walk/physics/measure.mjs` (Vite on 5181 must be running). Result: `REPORT.md`.

## Summary

### The five rules that matter most

1. **Legs and arms do the walking. The trunk and head only ride.** Pelvis, chest and head bob together twice a cycle
   (1 to 3% of his height, about 2 to 5 cm), sway over the standing leg, and turn a few degrees. The head does not rotate
   more than about 6 degrees in any direction and adds no bounce of its own. (P1 to P6, H1 to H4, V4)
2. **Everything works in opposites.** Left leg forward means right arm forward. The hip of the leading leg is forward,
   and the shoulder on that side is back: shoulders turn against the hips, and stay level while the hips drop. (A1, A2, C2, C3, C4)
3. **A quiet part moves on a smooth wave or not at all.** Up and down has 4 direction changes a cycle, sideways has 2.
   More changes, or anything left above about 3.5 Hz bigger than half a pixel, is shake. And a held drawing is held in
   the frame: if the camera moves while the drawing is held, the whole body vibrates. (V1, V2, V3, V6)
4. **The contact is clean.** Heel first with the toes up, front knee nearly straight (0 to 10 degrees), then the knee
   gives (10 to 25 degrees, the down pose) and the planted foot never slides. (L1, L2, F1, F2, F5, T2)
5. **Loose things follow late and small.** Hair clumps, tee hem and sleeves answer the body one drawing late, tips more
   than roots, fringe least (it frames the face). A few degrees, a centimetre or two. Never rigid, never slammed
   against a limit every step. (R-fringe to R6, K1 to K3)

### How the current walks score (2026-11-11, every number in `REPORT.md`)

65 rows a walk: 59 judged pass or fail, 2 not measurable from bones, 4 information only.

| Walk as played | Pass | Fail | Rule 1 trunk quiet | Rule 2 opposites | Rule 3 smooth, no vibration | Rule 4 contact | Rule 5 overlap |
|---|---|---|---|---|---|---|---|
| **Proud**, threes, camera on ones (`?shot=anime-walk` today) | 43 | 16 | Mixed: sway just short (1.3%, limit 1.5), swing hip does not drop, head travel against the hands 0.41 (limit 0.4: on the line, it was 0.39 one bake earlier) | **FAIL: shoulders turn WITH the hips** (phase 14 degrees, limit 60 to 180). Arms pass (-1.00) since job 3b | **FAIL: the held figure moves 8.9 px a frame in the frame** (saw 37 px); shoulder turn changes direction 6 times a cycle | Pass at the strike (5 degrees). R knee then gives too much (32) | **FAIL** |
| **Proud**, camera on the drawings (`&cam=held`) | 44 | 15 | same | same | Held figure: pass (0.0 px, saw 12 px). Shoulder wobble stays | same | **FAIL** |
| **old** (CMU 35_02), twos, camera on ones | 46 | 13 | **FAIL: arms too small** (13 to 16 degrees, wrist travel 10% of height): the head moves 0.55 as much as the hands. Sway just short (1.45%) | Pass (phase 169, arms -0.99) | **FAIL: held figure moves 7.8 px a frame** (saw 26 px). Bone paths pass | **FAIL: bent knee at the strike** (18 and 22 degrees) | **FAIL** |
| **clean** (job 3b), twos, camera on ones | 46 | 13 | same as old | Pass (171) | **FAIL** the same way (7.8 px); bone residue down from 0.12 to 0.08 cm | **FAIL** (20 and 22) | **FAIL** |
| **clean**, camera on the drawings (`&cam=held`) | 47 | 12 | same as old | Pass | Pass (0.0 px, saw 9 px) | **FAIL** (20 and 22) | **FAIL** |

The Proud numbers are from job 3b's working tree while it was still being edited (`walkAnime.json` hash in `REPORT.md`);
rerun after its next commit.

Rule 5 fails the same way on every walk, because the overlap is one shared piece of code (`src/shot/hairKeys.js`):
top, side and back clumps swing up to 18 degrees and the hem lifts 4.8 cm, both sitting on their clamp (0.16), and the
sleeve lag bones do not move at all (0.0 degrees).

**The vibration Sourabh saw on the old walk.** This check agrees with job 3b's finding (`../NOTES.md`, "The vibration:
it is playback, not the walk data"). The old walk's bone paths are smooth: residue 0.12 cm (under half a pixel), every
direction count right, so V1 to V3 pass. What fails is V6: the drawing is held for 2 frames while the camera pans every
frame, so the whole held figure slides 7.8 px a frame in the frame and jumps back on each new drawing. Every part of the
body does it together, which is exactly "the full body vibrates". With the camera moved on the drawings it is 0.0 px.
Two smaller things add to it and stay after that fix: hair and hem flipping to their limit on every bob (rule 5), and
the old walk's weak arms: with the hands travelling only 25% of his height against the trunk's 13%, nothing leads the
eye, so the bob reads as the whole figure moving. Cloth mesh buzz is not visible to this check (K5).

**What to fix first, in order:**
1. Make `cam=held` the shot's default (main's or Sourabh's call, job 3b left it off): V6.
2. Hair and hem amounts: cut to about a third and stay off the clamp; wire the sleeve lag: rule 5.
3. Proud's shoulders (C2, C3). Measured cause: the chest already turns against the pelvis (phase 169 degrees between
   them), but only 7 degrees against the pelvis's 10, so in the world the shoulders still go 6 degrees with the hips.
   It is a size problem, not a timing one: tried on the measured curves, playing the chest turn earlier (as job 3b did
   for the arms) makes it worse (phase 9 to 34), while making the chest's counter-turn 2 to 2.5 times bigger with no
   shift gives phase 111 to 143 and a shoulder turn of 6.5 to 8.6 degrees, inside C1 and C2. Do not shrink the pelvis
   turn instead: that leaves almost no shoulder turn.
4. Proud's uneven arms (L swing 35 degrees, R 22: A4, A7) and R knee dip (32 degrees: L2).
5. If the old or clean walk is the pick: straight knee at the strike (L1, T2) and bigger arms (A3, V4).

## How to read the tables

- **Cycle**: 0% = heel strike of one foot, 50% = heel strike of the other, 100% = the first again. A step is half a cycle.
  Toe off is at about 60 to 62% (so both feet are down for about 10 to 12% after each strike).
- **Real** = adult gait at about 1.1 to 1.2 m/s from the sources below. **Ours** = the target for this hero, and the
  limit `measure.mjs` uses. Where the two differ the reason is in "Anime style".
- Amounts are peak to peak over a cycle unless said. % is of his height (1.72 m: 1% = 1.7 cm).
- Ids (P1, C2...) are the rows of `REPORT.md`.
- Limits were written from the sources before the first run. Changes made after seeing results, in full:
  - Three bugs in the check itself: foot slide across the cycle wrap, toe-out on a walk with no "flat" label, the
    direction counter (it returned 0 for everything).
  - **V4** limit re-derived from 0.25 to 0.4: the first figure was a guess; the sourced numbers give 0.2 to 0.36. This
    moved Proud from fail to a marginal pass (0.39) on one bake; on the next bake it reads 0.41 and fails. Old and clean
    fail either way (0.55).
  - **S1** changed from a bone angle to the lag column of the walk table, with new limits, once it was clear the slipper
    lag is a mesh bend and no bone carries it. All walks went from fail to pass. How the mesh shows it is S3, not measured.
  - **K3** (job 8) now reads the sleeve bone against the upper arm, as the rule is worded, not against the shoulder bone.
    The sleeve bone sits about 9 degrees off the shoulder bone at rest, so a 4.5 degree lag read 1.0 there (a small angle
    added to a fixed one almost at right angles). A welded sleeve reads 0.0 either way. Limits unchanged.
  - **V6** was information only; after reading job 3b's result it became a rule with a limit of 1 px a frame (a held
    drawing should be held on screen; 1 px is about what the eye resolves at 1080p). The camera-on-ones walks fail it.

## Body

### Pelvis and hips: the source of everything above them

| What moves | Direction | Real | Ours | When | Faults |
|---|---|---|---|---|---|
| Bob (P1 to P4) | Up and down, two even beats a cycle | 2.7 cm at 0.7 m/s to 4.8 cm at 1.6 m/s [1] | 1 to 3% of height (1.7 to 5 cm) | Lowest 0 to 15% after each strike (both feet down). Highest at 20 to 40% (passing, standing leg straight) | One beat bigger than the other (limp). Bob over 3% reads bouncy and childish, the opposite of confident |
| Sway (P5, P6) | Sideways, toward the standing leg, one beat a cycle | 7.0 cm at 0.7 m/s down to 3.9 cm at 1.6 m/s [1] | 1.5 to 6% of height | Furthest over a leg at its mid stance (20 to 40% after its strike) | No sway: he walks on a rail. Sway away from the standing leg |
| Turn (P7, P8) | Hip line turns about the vertical: the hip of the leading leg goes forward | About 4 degrees each side, 8 in all [7, not opened] | 4 to 14 degrees | Most forward at that leg's heel strike | Turning the wrong way; no turn (stiff, short step) |
| Drop (P9, P10) | Hip line tips: the hip of the swinging leg drops | About 5 degrees [7, not opened] | 3 to 12 degrees | Lowest in early stance of the other leg (10 to 30%) | Swing hip hiked up instead (reads injured or swaggering) |
| Tilt (P11) | Forward and back | A few degrees | Under 6 | Twice a cycle | Rocking pelvis |

Still: nothing else. No twitch between the beats.

### Chest and shoulders

| What moves | Direction | Real | Ours | When | Faults |
|---|---|---|---|---|---|
| Shoulder line turn (C1 to C3) | Against the hips: the shoulder on the leading leg's side goes back | Phase between pelvis and chest turn about 100 degrees (SD 39) at 1.08 m/s, 20 at very slow, 140 at fast [3, 4]. Not a perfect mirror in real people | Phase 60 to 180 degrees, 3 to 14 degrees of turn. Craft target: full opposite [10] | Shoulder furthest back at the same-side heel strike | **Shoulders turning with the hips** (the whole trunk swings like a door: Proud does this). No turn at all (robot) |
| Shoulder line level (C4) | Stays near level while the hips drop | Small | Under 6 degrees | | Shoulders rocking with each step (waddle) |
| Chest pitch (C5) | Stays up | Small | Under 4 degrees. Chest up, lean about 0 to 3 degrees forward at most | | Nodding chest. Leaning back reads comic |
| Bob and sway | Rides the pelvis exactly | Same as pelvis | Same | Same | Chest bobbing more than the pelvis |

Still: the shape of the chest and the collar. The arms are passive dampers hung from it [5]: the trunk does not chase the arms.

### Head and neck

| What moves | Direction | Real | Ours | When | Faults |
|---|---|---|---|---|---|
| Bob (H1) | Rides the body up and down | Follows the trunk; main content 0.4 to 3.5 Hz [2] | Head bob / pelvis bob 0.7 to 1.3. Anime reference 308866: about 2% of height | With the pelvis | Head bouncing on its own; head lagging like a spring |
| Rotation (H2) | Almost none: the head is held steady in space | "Within a few degrees"; the small pitch that remains works against the bob [2]; head yaw works against the side sway [6] | Yaw, pitch, roll each under 6 degrees | | **Head shake**: yaw following the chest turn. Nodding with each step |
| Sway (H3) | Sideways with the body | With the trunk | Under 6% of height (308866 measured about 6% on a slow stroll) | Over the standing leg | Head staying on a rail while the body sways under it |
| Neck (H4) | Takes the chest's turn out, so the face stays on the goal | | Head yaw no bigger than chest yaw | | Neck locked to the chest |

Still: the face. Eyes on where he is going. Blinks are the only face motion in a plain walk.

### Arms

| Part | What moves | Real | Ours | When | Faults |
|---|---|---|---|---|---|
| Both (A1, A2) | Opposite to the legs: right arm forward with left leg | Arm swing is mostly passive, driven by the legs through the trunk [5] | Hand lead against foot lead: correlation under -0.7, phase over 150 degrees | Hand furthest forward at the opposite foot's heel strike | **Same-side arms** (pacing: reads wrong at once) |
| Upper arm (A3, A4) | Swings front to back from the shoulder, like a pendulum | Shoulder range about 20 to 25 degrees in a plain walk [8, snippet only], more when fast or proud | 15 to 45 degrees, left and right within 35% of each other. Confident: toward 30 | | Tiny swing (timid, and the trunk then reads as the moving thing). Uneven arms. Elbows standing out from the body |
| Forearm (A5, A6) | Elbow always a little bent; bends more at the front of the swing, opens at the back | | Never under 3 degrees (locked) or over 60 (marching). Front bend greater than back bend | Most bent as the hand reaches the front | Locked straight arms (comic strut). Forearm level across the belly (marching) |
| Hand (A7, A8) | Drags behind the forearm: arrives last, a loose fist | Wrist travel about 20 to 35% of height (from the angles above) | Wrist reaches its front 0 to 15% of a cycle after the upper arm. Never crosses the body's centre line | | Hand arriving before the arm (stiff). Hand in front of the belly |

Still: fingers hold their pose. No finger motion in a plain walk.

### Legs

| What moves | Real | Ours | When | Faults |
|---|---|---|---|---|
| Knee at the strike (L1, T2) | About 5 degrees [7, not opened] | 0 to 10 degrees, and it must be a drawing | 0% | **Bent contact knee** (the old walk: reads tired, creeping) |
| Knee gives, the down pose (L2) | 15 to 20 degrees | 10 to 25 | Peak 10 to 15% after the strike | No give (stilts). Too much (he sinks, squats) |
| Knee straightens, passing | Near straight | | 25 to 40% | |
| Knee folds in swing (L3) | 60 to 65 degrees | 55 to 70 | Peak about 70 to 75% | Stiff swing leg; toes dragging |
| Stance share (L4) | 60 to 63% [9] | 58 to 64% | | Under 55 is a run; over 66 a shuffle |
| Left and right alike (L5 to L7) | | Step time 50% +/- 4, down-pose knees within 8 degrees, low points within 0.5 cm | | Limp |

Still: the standing leg's foot. The stance limb sweeps about 30 degrees like an upside-down pendulum [11]; that sweep is what lifts the pelvis.

### Feet

| What moves | Real | Ours | When | Faults |
|---|---|---|---|---|
| Heel strike (F1) | Heel first, toes up | Sole 10 to 30 degrees toes up. Show the sole to camera in 3/4 view | 0% | Flat-footed landing; toe first |
| Roll to flat | Foot slaps down | Flat by about 10% | 0 to 10% | Foot hovering |
| Flat (F5, F6) | Planted, no slide | Slide under 0.5 cm, never under the floor | 10 to about 35% | **Sliding feet** |
| Heel off, push from the ball (F2) | Heel rises, foot rolls over the ball | Heel raised at least 25 degrees on the last planted drawing (reference 313440: the heel is shown to camera on every push off) | About 35 to 62% | Foot lifting flat like a plate |
| Toe out (F3) | About 7 degrees for men [not opened] | 0 to 15 degrees | | Pigeon toes; duck feet (over 20 reads comic) |
| Step width (F4) | About 8 to 12 cm heel to heel [not opened] | 3 to 9% of height. A confident male walk is a little wide, never on one line | | Crossing feet (catwalk); very wide (waddle) |

## Hair

No gait paper measures hair; these are craft rules (overlap, drag and follow through [12]; tips lag more the further they
are from the head [13]) and our own targets. Short thick clumps on a walking head barely move in life. They move in anime
because they are the only soft thing on the head, so the amounts stay small.

| Clumps | What moves | Ours | When | Still | Faults |
|---|---|---|---|---|---|
| Fringe (front) | Tips dip a touch after each strike and recover | 0.5 to 4 degrees | One drawing after the body's low point | The roots, and the gaps that show the eyes. Never covers the gold eye | Fringe flapping over the face; fringe moving as much as the back |
| Top spikes | Tips nod down and back up | 1 to 6 degrees | One to two drawings late | Roots | Spikes whipping (ours: 18 degrees) |
| Side | Tips lift out a little as he drops, settle as he rises; trail the sway | 1.5 to 8 degrees | One to two drawings late | Roots; the ear line | Both sides moving as mirror copies with the same timing |
| Back | Biggest and loosest: bounce at each step | 1.5 to 8 degrees | One to two drawings late, the longest clump latest | Roots | One rigid helmet (0 degrees). Every clump at the same angle on the same drawing |

Rules for all clumps: the root never moves on the scalp. Longer and flatter clumps move more and later than short upright
ones (R5). Hair answers the head, never leads it (R6). In a steady walk hair never settles; when he stops, it overshoots
once and settles within 2 to 3 drawings. No wind in this shot, so nothing streams. An overlap that reaches its clamp on
every step is a flip, not an overlap: keep the peak under two thirds of any limit.

## Clothes

| Part | What moves | Ours | When | Still | Faults |
|---|---|---|---|---|---|
| Tee body | Hangs from the shoulders. Shoulder seams ride the shoulder line; the chest panel does not deform | No motion of its own | | Chest, collar, print | **Cloth buzz**: the surface trembling with every bone (K5, not measured here; `tools/cloth-buzz.py` reads pixels) |
| Tee hem (K1, K2) | Still falling when the hips have turned up, still rising when they drop; trails the sway; the front hem is kicked forward by the leading thigh | 0.5 to 3 cm of lift, one drawing late; side trail up to about 1.5 cm | One to two drawings after the hips | | Hem glued to the hips (rigid). Hem pumping 5 cm every step (ours: 4.8 cm, at the clamp) |
| Sleeves (K3) | Wide open cuff lags the upper arm: cuff hangs back as the arm goes forward, swings through after | 2 to 12 degrees behind the arm, one drawing late | Peak lag at the arm's fastest point (mid swing), zero at the ends | The shoulder seam | Sleeve welded to the arm (ours: 0.0 degrees) |
| Shorts hem (K4) | Stiff knee-length shorts: the leg tube follows the thigh almost exactly; the hem swings a little past the knee at the end of the forward swing; the back of the hem stays on the back of the thigh in stance | A small trail only (report shows 0.2 to 0.4 degrees, bone level) | With the thigh | The waistband, under the tee | Shorts flapping like a skirt; thigh poking through |

## Flip-flops

| What moves | Real | Ours | When | Faults |
|---|---|---|---|---|
| Stride | Shorter stride and shorter stance than in shoes; larger ankle angle in swing (toes gripping to keep the sandal on) [14] | Do not shorten the hero's stride for this: a confident lead wins over the footwear | | Shuffling |
| Sole under a flat foot (S1) | Flat on the ground | Lag 0 | Flat stance | Sole floating |
| Heel lifts off the sole | The heel rises, the sole stays on the ground, held by the toe post | Gap opens as the heel peels | About 35 to 62% | Sole glued to the heel like a shoe |
| Sole hangs, then slaps the heel (S1, S2) | After toe off the sole hangs from the toe post, swings up and slaps the heel | Widest at or just after toe off, shut by mid swing | 62 to about 80% | Sole hanging all through the swing; still open at the strike |
| Strike | Sole back on the foot | Lag 0 at the strike | 0% | |

Sound, later: the slap is one soft tick in early swing, not on the heel strike. (The intro film currently has all footsteps removed.)

## Anime style: what changes for us

- **Fewer drawings, so every drawing is a pose.** On threes the Proud walk has 5 drawings a step (15 frames); reference
  308866 (a strong man in a tee walking toward camera) is on threes at about 8 drawings a step, a slow stroll; 313440
  is drawings on twos with the camera on ones. Contact, down and passing must each be an actual drawing (T2).
- **Confidence reads level and slow, not bouncy.** Keep the bob at the low end (2% of height is the reference), keep the
  side sway, hold the planted foot. Professional anime runs and walks keep up-and-down small and put the weight into the
  sink after landing instead [13].
- **Simplify the trunk.** TV anime keeps: contact pose, the sink, the opposite arm and leg, a small shoulder turn against
  the hips, the head level. It drops: pelvis tilt, chest pitch, finger motion, small asymmetries. A part either moves
  enough to be read as moving (a couple of pixels a drawing) or is held exactly still. A change of half a pixel between
  drawings reads as boil.
- **Overlap is keyed, one drawing late.** On threes one drawing is 1/8 s, already a long lag: one drawing for hem and
  short clumps, two for the longest back clumps, never more. Amounts shrink as holds get longer, because each change is
  seen as a jump.
- **Hold versus camera.** A held drawing must be held in the frame too. If the camera moves on ones while he is held 2
  or 3 frames, the whole figure slides in the frame every frame and jumps on each new drawing (V6: 8 to 9 px a frame, a
  26 to 37 px saw): that reads as the full body vibrating. Move the camera on the drawings (`cam=held`): 0 px, and the
  feet still stay on their ground spot (V5). The background then steps on twos or threes with him, which is normal for a
  follow shot. The 9 to 12 px saw that remains is the walk's own stepping from drawing to drawing.
- **Symmetry.** Real people are uneven; a lead character's cycle is repeated many times, so every unevenness becomes a
  tic. Even out left and right (A4, L6, L7).

## The check: `measure.mjs`

- Read-only. It loads `?shot=anime-walk` headless (plain ground, no finish), seeks every frame, and reads bone world
  matrices through `window.__shot.hero`, plus `__shot.sole`, `.stance`, `.knee`, `.drawingAt`. It edits nothing.
- Two reads a walk: dense (`&dense=1`, every sample) for the gait rules, shipped timing for drawings, hair and cloth.
- `node shots/anime-walk/physics/measure.mjs [proud] [proudheld] [old] [clean] [cleanheld] [name=&query]`; `--from data` judges saved JSON again.
  Per-frame JSON goes to `physics/data/` (about 0.75 MB a walk, not committed: rerun to rebuild).
- Signs come from the data (which side is his left, which foot strikes), and height and leg length from the rig.
- Shake limits differ from `tools/walk-calm.mjs` on purpose (independent check): here the residue above the 4th harmonic
  (about 3.5 Hz, where real head motion ends [2]) must stay under 0.15 cm and 0.5 degrees; there it is above the 3rd,
  0.25 cm and 0.6 degrees.
- **Cannot see:** cloth and hair mesh surfaces, fold flicker, the slipper sole's bend (S3), line boil, anything in the
  finish pass. Those rows say NOT MEASURED. Hair and cloth limits are our craft targets, not measured from a source.
- A pass here means the numbers are inside the ranges. It does not mean the walk looks good at speed: that is still
  Sourabh's eye on the MP4.

## Sources

Opened and read (abstract or page) on 2026-11-11:

1. Orendurff et al. 2004, "The effect of walking speed on center of mass displacement", J Rehabil Res Dev. Abstract: https://europepmc.org/abstract/MED/15685471
2. Pozzo, Berthoz, Lefort 1990, "Head stabilization during various locomotor tasks in humans. I. Normal subjects", Exp Brain Res. Abstract: https://europepmc.org/abstract/MED/2257917
3. "Coordination of Axial Trunk Rotations During Gait in Low Back Pain. A Narrative Review" (healthy controls: Prins 2016, Lamoth 2002): https://pmc.ncbi.nlm.nih.gov/articles/PMC7877281
4. Bruijn et al. 2008, "Coordination of leg swing, thorax rotations, and pelvis rotations during gait", Gait Posture. Abstract: https://europepmc.org/abstract/MED/17669652
5. Pontzer et al. 2009, "Control and function of arm swing in human walking and running", J Exp Biol. Abstract: https://europepmc.org/abstract/MED/19181900
6. Yamamoto et al. 2002, "Effects of caloric vestibular stimulation on head and trunk movements during walking", Gait Posture. Abstract: https://europepmc.org/abstract/MED/11983502
9. Wheeless' Textbook of Orthopaedics, gait (stance 63% of the cycle): https://www.wheelessonline.com/joints/gait/
10. "The Anatomy of the Walk, part 1" (contact, recoil, passing, high point; hips with the legs, shoulders against the hips; arms drag a few frames; head level; credits Richard Williams, The Animator's Survival Kit, and Preston Blair, Cartoon Animation): https://artbyvaldez.blogspot.com/2010/04/anatomy-of-walk-part-1.html
11. Lee and Farley 1998, "Determinants of the center of mass trajectory in human walking and running", J Exp Biol. Abstract: https://europepmc.org/abstract/MED/9866878
12. Twelve basic principles of animation (follow through, overlapping action, drag, arcs, secondary action): https://en.wikipedia.org/wiki/Twelve_basic_principles_of_animation
13. Clip Studio, anime run and walk drawing guide (4 to 5 drawings a step on twos or threes, little up-and-down, hair tips lag more the further from the head): https://www.clipstudio.net/oekaki/archives/151955
14. Shroyer and Weimar 2010, "Comparative analysis of human gait while wearing thong-style flip-flops versus sneakers", J Am Podiatr Med Assoc. Abstract: https://europepmc.org/abstract/MED/20660875
15. TV anime walks measured frame by frame in Job 1 (`../NOTES.md`): https://www.sakugabooru.com/post/show/308866 and https://www.sakugabooru.com/post/show/313440

Not opened: numbers are the standard textbook values as widely quoted, marked "not opened" or "snippet only" above:

7. Saunders, Inman, Eberhart 1953, "The major determinants in normal and pathological gait", J Bone Joint Surg (pelvic turn about 4 degrees each side, drop about 5 degrees, knee about 15 degrees in stance). Record, no abstract: https://europepmc.org/abstract/MED/13069544 . Knee 5 / 15 to 20 / 60 to 65 degrees, toe out about 7 degrees and step width 8 to 12 cm are the usual clinical gait textbook figures (Perry, Gait Analysis); no page was opened for them.
8. Van de Walle et al. 2018, Gait Posture (shoulder flexion range about 20 to 25 degrees): seen in a search result only.
- Richard Williams' and Preston Blair's books themselves were not opened; their walk rules are taken through source 10.
- Toshiyuki Inoue's walk book (stride, up-and-down, how much sole shows) is described at https://animeanime.jp/article/2018/06/26/38376.html but the page gives no numbers.
