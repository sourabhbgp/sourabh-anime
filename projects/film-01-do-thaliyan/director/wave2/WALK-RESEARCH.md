# WALK RESEARCH: a smooth walk from AI stills (S1-34, milkman walking his bicycle)

2026-11-13. Read-only research. Inputs: `prod/cuts/S1-34/NOTES.md` (rounds 0 to 2), `lab/gif-test/REPORT.md`,
`prod/lib/METHOD.md`, memories walk-physics, walk-tests, real-walk-new-reveal, continuous-movement-grammar, gif-approach.

## 1. Why our walk vibrates (most to least visible)

1. **Travel happens only at drawing changes.** The spec moved the body "only at a drawing change", so the whole man
   jumps 39 to 50 master px every 3 to 4 frames (round 0: 16 to 103 px) while nothing else in the picture moves.
   A big object stepping in jumps 6 to 8 times a second is strobing, the same thing cinematographers fight on fast
   pans at 24 fps [5][6]. This is the main "vibrating, painful for the eye". TV anime never does this: position
   (a pan or a cel slide) changes on ONES, every frame, in small even steps; only the drawings change on twos or
   threes [1][3][7].
2. **The legs are different drawings under one frozen drawing.** Foot length 130 to 152 D px, the legs at 0.71 of the
   torso's resolution, edges cut by colour. Each swap changes line weight and shape a little: that is line boil,
   seen as shimmer when drawings are not close to identical [8]. Pasted under a pixel-identical torso, the seam is
   exactly what Sourabh called "cut and paste".
3. **A dead upper body.** No bob, arm locked, head locked, cans locked. "Body calm" (walk-physics) does not mean zero:
   a real walk rises and falls about 1 to 2% of height twice per stride, smoothly. Legs churning under a rigid block
   read as a puppet, not as a calm man.
4. **Scale in steps.** He grows 13% (458 to 517 px), and the scale was set per drawing from the planted foot, so the
   head pops bigger at each change. That is "after half the video the head size increased".
5. **Uneven holds and advances** (rounds 0 and 1: 3 and 4 f mixed, advance 16 to 103 px). Fixed in round 2 for holds,
   not for the jumps in point 1.

The eye reads 1 and 4 as vibration, 2 as pasting, 3 as fake. Fixing the leg drawings alone will not make it smooth.

## 2. How TV anime does it cheaply

- **Walk in place on a pan.** One cycle of about 8 drawings (2 steps), held on twos or threes, the character fixed
  on screen and the background pulled every frame. The planted foot should slide back at pan speed; on soft ground
  and at TV size the small slip inside a hold is accepted [3][7]. At 3 f holds a step of 12 f is 4 drawings.
- **Hide the feet.** Frame at knee or waist, or put a foreground (grass, a wall, a cart, another person) over the
  feet. Then only the upper body bob and the head carry the walk, and slip cannot be seen [2].
- **Body-only walk.** With feet hidden, one upper-body drawing (or two) with a small up-down bob on ones, plus the
  footstep sound, reads as walking. This is the standard cheap shot for a walk that is not the point of the shot.
- **Held pose plus camera move.** A deliberate stop holds one drawing while the camera keeps moving, so the frame
  never freezes (continuous-movement-grammar).
- **Pan speed.** Keep a painted background under about one frame width per 4 to 7 s (about 11 to 20 px per frame at
  1920) [5][6]; following a subject allows a little faster because the eye tracks the subject [5]. A soft
  horizontal blur on the moving background layer (1 to 3 px) helps.
- **For S1-34:** 3 s, slow tired man, bicycle as the big object. Camera follow pan, feet covered by a foreground
  verge, whole-figure cycle on threes, scale constant. The bicycle wheels turn on ones by code (already built).

## 3. AI image models and walks today (what works, what does not)

- **Sprite sheets in one image work best for consistency**: drawings made together share line, proportion and
  colour; vendors and the Sprite Sheet Diffusion paper both find drift grows with frame count and with separate
  generations, and still advise a manual pass [9][10]. Our own data agrees: S1-29 door (one 4x4 guide, each cell
  as an edit of the WHOLE action region through one fixed mask) passed; S1-34 legs made one by one boiled.
- **Image models draw a natural in-place cycle, not a world-pinned one.** Our 4x4 guide "never slid the planted
  foot": that is correct for a walk in place (contact forward, passing under hips, push off behind). It was wrong
  only for our pinned-feet spec. Use the model for what it draws well.
- **Pose-guided per-frame generation** (ControlNet style, done 2026-10-23): identity flicker, sliding feet; rejected.
- **Frame interpolation (RIFE, FILM)** blurs or loses moving parts on line art with large motion [11][12]; fine for
  tiny changes, not for limbs swinging 50+ px. **ToonCrafter** (open, 512x320, 16 frames, about 12 GB GPU) is too
  small for 1080p and adds flicker from its autoencoder [13]. Not for this shot.
- **Video models**: the strongest path to a natural walk (Sourabh's call; AniSora on Modal exists in the stack).

## 4. Recommendation for S1-34 (all headless: codex_image.py + Python)

**A. Camera-follow walk in place, feet covered (recommended). About 10 images.**
1. Card change: side-on lateral walk, constant size (drop the depth growth, or scale on ONES by a smooth curve, never
   per drawing). Man at about 0.4 of frame from the right edge, held there.
2. 1 image: 4x4 guide, IN-PLACE walk cycle of this man with the bicycle, side view, 8 drawings (2 steps), whole figure.
3. 8 images: each guide drawing as an edit of the base of the WHOLE figure (head, torso, arm, cans, legs; bicycle
   kept), "pose as image 2", through ONE fixed union mask (S1-29 method). No part pasting, no colour cut-outs.
   Onion-skin check by code: overlay all 8 at 50% on the hip line; shoulders and head should trace a small even
   wave, the cans and frame stay the same size; redo a cell that jumps.
4. Code: plate layers slide on ONES at constant speed (about 10 to 12 px/f, eased in over 6 f), a foreground verge
   layer (from the plate, faster for parallax) covers the feet to the ankle, wheels turn on ones from the pan speed,
   cycle on even 3 f holds (12 f per step). Footsteps on contacts.
5. The look: he slows over the last step and stops on a contact drawing (deliberate stop); 1 image: head turn of that
   drawing, swapped on a hold while the pan eases out. Total about 10 to 11 images.

**B. Same, feet visible, no foreground.** Same 10 images; accept a small slip (match pan speed to stride / 12 f).
Riskier at this size; try only if A's verge looks forced.

**C. Fallback, guaranteed smooth: body-only walk. 0 to 1 images.** Feet hidden (verge or crop at the knee). The one
base drawing, pixel identical, moved as a whole layer: slide on ones at constant speed (or camera follow), plus a
smooth bob of about 1.5% of his height, 2 dips per stride, on ones (a sine, eased, no holds). Wheels turn on ones,
footsteps on the dips. Nothing redraws, so nothing can boil or jump. Risk: with the legs visible this would be the
"still sliding under footsteps" Sourabh rejected (2026-10-28); it only works because the legs are out of sight.

**Never again on this shot:** travel only at drawing changes, legs pasted under a frozen body, scale changes per
drawing, RIFE between limb poses.

## Sources
1. Walk cycles lesson (twos, threes, keys on twelves): https://sites.google.com/view/art379/lessons/walk-cycles
2. Limited animation (holds, cel reuse, camera tricks): https://en.wikipedia.org/wiki/Limited_animation
3. Animation fundamentals, background pans and sliding the contact foot: https://people.wku.edu/joon.sung/edu/anim/3d/theory/fundamentals.html
4. Anime walk cycles, Ebata walk, 2-frame limited run: https://medium.com/@emiliahoarfrost/the-wealth-of-anime-walk-cycles-sprightly-ebata-walk-and-the-organic-overlapping-action-5aee6b1b86a3
5. RED, panning speed and judder at 24 fps (7 second rule, tracking a subject): https://www.red.com/red-101/camera-panning-speed
6. PremiumBeat, smooth pans at 24 fps: https://www.premiumbeat.com/blog/cinematography-tip-capture-smooth-panning-shots-at-24fps
7. Matching walk speed to scroll speed to stop foot slide: https://idearocketanimation.com/27285-animate-a-walk-cycle/
8. Line boil (drawing-to-drawing variation): https://www.premiumbeat.com/blog/how-to-create-line-boil-animations
9. Sprite Sheet Diffusion (consistent sprite action sequences): https://arxiv.org/html/2412.03685v2
10. AI sprite sheets, consistency and frame-count limits: https://www.seeles.ai/resources/blogs/how-we-create-ai-sprite-sheets
11. AnimeInbet, ICCV 2023 (RIFE blurs, FILM loses moving parts on line art): https://openaccess.thecvf.com/content/ICCV2023/papers/Siyao_Deep_Geometrized_Cartoon_Line_Inbetweening_ICCV_2023_paper.pdf
12. Thin-plate spline inbetweening, AAAI 2025 (large motion causes blur): https://arxiv.org/html/2408.09131v1
13. ToonCrafter model card (512x320, 12 GB, flicker): https://huggingface.co/Doubiiu/ToonCrafter
