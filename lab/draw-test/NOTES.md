# Draw test: can we draw anime frames ourselves with open-source tools?

Date 2026-10-29. Question from Sourabh: try how anime is really made (clean line keys, in-betweens,
flat colour plus one shadow tone) with open-source software, driven only by code, and see if we can
draw frames this way.

## Step 1: which tool

| Tool | Scriptable headless? | Line quality | Fill | In-betweening | Verdict for us |
|---|---|---|---|---|---|
| Blender Grease Pencil v3 (5.2.2) | Yes. Full Python, `blender -b`. Tested. | Real variable-width strokes (per-point radius), clean anti-aliasing | Yes, flat fills per stroke | Interpolate tool exists. A quick headless try ran without error but made no frames (unmatched strokes, nothing selected); not investigated further. Per-point lerp in numpy works and is the same maths | **Picked. Tested.** |
| OpenToonz | Partial (toonzscript, CLI render). Not installed, not tested | Best for real anime (it is the Ghibli/Toonz line) | Yes, region fill | Has inbetween tool, GUI-led | Great for a human with a tablet; hard to drive from code |
| Krita | Python plugins, but needs the GUI running. Not tested | Raster brushes, very good | Fill tool, raster | No real stroke interpolation | Not for an agent |
| Pencil2D | No usable scripting. Not tested | Simple vector/raster | Basic | None automatic | No |
| Synfig | Yes (CLI render of .sif XML). Not tested | Vector, cut-out look | Yes | Strong vertex tweening | Good for puppet motion, weak as hand-drawn line |
| Inkscape / SVG + potrace | Yes (CLI). potrace tested | Clean, but potrace gives filled outlines of lines, not strokes | Yes | None | Useful only as a tracing helper |

Note: `/Applications/Pencil.app` here is the Pencil design tool, not Pencil2D.

Grease Pencil 5.2 gotchas found (so the next run is quick): fills only render when the stroke has
a non-zero `fill_id` attribute; draw in the XZ plane facing a front camera; add `opacity` and
`hide_stroke` attributes yourself; turn off `layer.use_lights` or colours come out dark;
`show_stroke` / `show_fill` on the material do nothing now (hide a line with `hide_stroke` or alpha 0).
Harness: `tools/gp_render.py` (JSON of strokes in, PNG frames out; test A's 6 drawings rendered in about 2 s).

## Test A: an original character drawn from code

`tools/genA.py`. 57 strokes, 2954 points: spiky hair silhouette, tapered ink lines, big anime eyes
(lid, iris, pupil, two highlights), flat skin plus one shadow tone (forehead under the bangs, neck,
collar), blush, hair highlight slivers. Key 1 front, eyes open. Key 2 head tilted 7 degrees, eyes
closed. Three in-betweens by interpolation, eased spacing (0.18, 0.5, 0.82), on twos at 24 fps.

- Best image: `out/A/A_strip.png` (key 1, three in-betweens, key 2).
- `out/A/A_eyes_detail.png`: plain interpolation pushes the iris above the closing lid. Clipping the
  iris to the lids (what a GP mask layer does) fixes it.
- Video: `out/A/A_blink_tilt.mp4`.

Judgement: it reads as a clean, simple anime boy, and the motion is smooth with zero drift, because
key and in-betweens share the same strokes. But it is "anime icon" quality, not our film's quality:
symmetric, stiff hair shape, no hand-drawn life. Each new pose costs hand-tuned coordinates. Fine for
a simple mascot, not for the hero.

## Test B: trace our own hero (S1-03)

`tools/genB.py`. Crop of the hero, 3x upscale, dark-line mask, skeleton to centerlines, width from
the distance transform. Thick dark masses (hair) become filled shapes with an outline. Flat colours
by k-means (12 colours) over the non-line pixels. Result: 317 line strokes, 292 fill shapes,
about 15k points, all real Grease Pencil strokes.

- Best image: `out/B/B_compare_full.png` (original, lines only, lines plus fills, potrace look).
- Face close-up: `out/B/B_compare_face.png`.

Judgement: yes, it is clearly our character, and at viewing size the lines plus fills look like cel
art. Close up it is rough: the hair breaks into blotchy dark patches, the eyes lose their whites and
gold iris (the eyes are only about 25 px wide in the source), thin grey halos sit on some edges, and
the line-only version has wobbly hair outlines. The traced lines carry the ChatGPT drawing's style,
so the look matches our other shots.

## Test C: animate the traced hero

`tools/genC.py`. Key 2 = key 1 with points edited, so every stroke matches 1:1 and in-betweens are a
plain lerp.

- Blink: `out/C/C_blink_compare.png`, video `out/C/C_blink_face.mp4` (and `C_blink_full.mp4`).
  Works once two fixes are in. (1) Pick only strokes that belong to the eye. A first try that warped
  every point in the eye box dragged the hair over the face. (2) Paint a skin base coat under the
  traced fills. The traced colours are a jigsaw, so moving any piece opened grey holes. After that,
  the closed eye reads as one lash line and the half-closed in-between is believable. One stray hair
  line stays visible in the closed left eye. Side effect: the base coat is one blob of the whole
  silhouette, so enclosed background gaps (between hair spikes, between arm and head) now show skin.
  It should be per part (face, arm) or the silhouette minus background holes.
- Arm lowering 9 degrees: `out/C/C_arm_compare.png`, video `out/C/C_arm_full.mp4`. This smears.
  A big shirt fill whose corner sits in the arm area shears into a dark triangle, the hair edge next
  to the hand gets dragged, and nothing exists behind the hand to reveal. The motion is small and
  still looks like a warp, not a new drawing.

## Verdict

Can we draw frames this way? Yes for small moves, no for real acting.

- Works (tested): blinks and a small head tilt. Expected to work the same way but not tested:
  mouth flaps, brows, hair sway, anything that moves a few strokes a short distance. Stroke correspondence is perfect when key 2 is an edit of key 1,
  so in-betweens never flicker or drift. That is the one thing ChatGPT in-betweens cannot promise.
- Fails: turns, walks, arm swings, anything that shows a new side or hides/reveals parts. Those need
  a new key drawing, and an agent drawing by code cannot draw a good new key of our hero. Lerping or
  warping toward it smears.
- Quality: code-drawn characters (A) look like a clean simple mascot. Traced (B) looks like our hero
  at viewing size, rough when close.

Compared with our ChatGPT in-between method (our keys, ChatGPT draws about 8 in-betweens in one
image, we assemble): ChatGPT can draw genuinely new poses between keys (head turn) at our art
quality, but frames can drift in detail and line. Grease Pencil gives drift-free, exact, cheap
in-betweens (seconds, local, free) but only for moves that are deformations of one drawing.
Best split for us: ChatGPT (or a human) for keys and big moves; Grease Pencil trace plus lerp for
blinks, mouths and small secondary motion on top of those keys. If we take it further, the next step
is cleaner tracing (fewer colours: one base plus one shadow per part, hair as 2 tones, eyes redrawn
as separate parts) so each part can move on its own layer.

## Files

- `tools/strokes.py` curves, taper, lerp. `tools/gp_render.py` headless GP renderer.
- `tools/genA.py`, `tools/genB.py`, `tools/genC.py`, `tools/mkmp4.py`.
- Rerun (from lab/draw-test, `.venv` has numpy, opencv, scikit-image; BL = Blender binary):
  `.venv/bin/python tools/genA.py $PWD/out/A/drawA_ specs/A.json && $BL -b --factory-startup --python tools/gp_render.py -- specs/A.json`
  `.venv/bin/python tools/genB.py $PWD/out/B/B_ specs/B.json` then render specs/B.json the same way.
  `.venv/bin/python tools/genC.py out/B/B_drawing.npy $PWD/out/C/C_ specs/C.json` then render.
  `.venv/bin/python tools/mkmp4.py <prefix> out.mp4 "1:14,2:2,..." 3` makes the 24 fps clips.
- `specs/` holds generated JSON (rebuilt by the scripts, not kept in git).

## Test D: one finished shot from S1-03 (2026-10-29)

Sourabh liked the B drawing and asked for one real animation from that frame.

- Shot: 3 s, 24 fps, on twos (36 drawings). He holds, blinks, tilts his head 3.5 degrees toward the
  raised hand (eased in and out), holds, blinks again. No arm move.
- Files: `out/D/D_anim.mp4` (1920x1080, original framing over the room), `out/D/D_face.mp4`
  (1080x1080 face), `out/D/D_strip.png` (all 36 drawings, face crop, with blink and tilt values).
- Code: `tools/genD.py` (trace, groups, timeline), `tools/gp_render.py` (now renders transparent at
  150 percent), `tools/compD.py` (composite over the room with the hero inpainted out).

How it was drawn:
- Blink = a lid cel. A skin-coloured shape slides down from the lash top over the eye, with a lash
  line on its lower edge. The eye underneath is never deformed, so nothing smears. Close in 1
  drawing, shut for 2, open in 2.
- Eyes are colour-quantized on their own (6 colours per eye), so the white and the gold iris survive.
- Head tilt is a rigid rotation of the whole head group (hair, face, ears, eyes, lids, head lines)
  about the neck. Body fills are grown 60 px under the head as an underlay, so no hole opens when
  the head moves. The jaw line slides over the neck skin and the collar covers the rest.
- Hair is 2 flat tones (base plus one sheen shape inside the mass), not 12 blotchy colours.
- Every fill also gets a same-colour edge stroke. Without it, the half-pixel gaps between traced
  regions showed the wall as thin light lines all over the shirt.
- Blue clusters are removed below the shirt hem (they had painted navy streaks into the black shorts).

Checked: every drawing at full res and the face crop, eyes in all 36 drawings, the neck at full tilt,
closed frames pulled from the MP4. Body strokes are identical in every drawing, so there is no
flicker. The head only changes by the rotation and the lid.

Remaining faults:
- The traced look is flatter and busier than the original: hair has many small ink islands, the
  shirt has scratchy fold lines, and the eyes are simpler (the source eyes are only about 25 px wide).
- Fixed after review: the shut eye first read as a ring (deep U lash meeting hair lines). Now the shut
  lid is skin over the whole traced eye area plus one gentle tapered lash curve that stops short of
  the hair strand; tiny line loops next to the eyes are dropped.
- The rug under his feet is inpainted, so the contact shadow under the flip-flops is softer than in
  the original.
- The tilt is small (3.5 degrees). A bigger turn would still need a new key drawing.
- About 1.5 minutes to rebuild and render the whole shot. Fully local and free.

## Test E: one frame made to look finished (2026-10-29)

Sourabh asked to try one frame "professional and HD, with colour and lighting". Frame: D drawing 1
(eyes open, no tilt). Code: `tools/genE.py` (lines, regions, paint, eyes), `tools/compE.py`
(composite and lighting). Outputs in `out/E/`: `E_step{1,2,3}_full_3840.png` and `_1920.png`,
`E_step{1,2,3}_face.png` (2160 square), `E_compare.png` (original, D, step 1, step 2, step 3, face).

- Step 1, lines and flats: skeleton pieces are chained through junctions (the straightest pair
  joins), smoothed, resampled every 3 px, width from the trace then median-smoothed, ends tapered.
  Specks under 20 px go. Broken hair strands under 90 px go (the hair is drawn by its shapes plus
  one smooth silhouette line). Shirt folds: only the 3 longest stay. Outer silhouette lines are
  thicker than inner ones. Eyes are rebuilt as vector shapes at the original positions: white,
  gold (left) or brown (right) iris with a lash shadow, dark pupil, two catchlights, thick tapered
  lash, thin lower lid. Flats: one colour per region (hair, skin, navy, yellow, shorts, soles),
  read from the original.
- Step 2, cel colour: per region, one hard shadow shape from the original's own shading (Otsu split
  of the smoothed value, ink pixels ignored), so the light stays upper left as in S1-03. Hair gets a
  big calm shadow mass and one highlight band.
- Step 3, lighting: background vertical gradient, a thin warm rim inside the silhouette on the
  upper-left edges only (no glow outside him), frame gradient light upper left to darker lower
  right, soft bloom on the brightest whites only, fine grain.
- Fixed along the way: the D mask had swallowed the baseboard, the nightstand edge and a wall
  pocket between chin and arm (they turned black); the shorts' base was set by light rim pixels
  (grey halo); the right sole was missing; skin flats spilled a light rim onto the hair; the room
  plate is now inpainted from the E silhouette, so the nightstand and baseboard come back.

Honest faults:
- It is cleaner than D but plainer than the original. The original's painterly hair sheen and
  soft gradients are gone, the eyebrows are mostly lost under the hair, and the face reads a bit
  flat.
- The hair shadow shapes are soft blobs, not the crisp designed shapes a real colour designer
  would draw.
- The room behind him is the 1920 original upscaled 2x, so it is softer than his 3840 vector lines.
- Step 3 is subtle. At phone size it mostly reads as a slightly warmer, graded frame.

## Test E2: the same frame, refined toward the original (2026-10-29)

Code: `tools/genE2.py` (from genE.py), `tools/compE2.py`. Outputs in `out/E2/`:
`E2_step{1,2,3}_full_3840.png` and `_1920.png`, `E2_step{1,2,3}_face.png`, `E2_compare.png`
(original, E step 3, E2), `E2_phone_check.png` (540 px wide, original and E2 side by side).

- Hair: three crisp cel tones read from the original's own light (shadow under 30, sheen over 60,
  a brighter core over 100 on the 0..255 scale), blue-black base, grey-blue sheen, plus the
  original's dark strand lines kept when longer than 45 px (thin, tapered). The silhouette line is
  thicker on the shadow side (lower right) and thinner on the lit side.
- Brows: traced as filled shapes from the original's dark pixels inside a brow box (left one partly
  under the fringe, as in the original).
- Eyes: traced from the original pixels (lash band under the lash-top curve, white, iris split into
  a dark top and gold bottom, true-black pupil, small white catchlights). A 50 percent overlay on the
  original matched the shapes and size.
- Skin shadows crisper; the shirt has a few large crisp shadow masses instead of many streaks.
- Lighting: warm upper left to cool lower right gradient (visible at phone size), stronger thin rim
  on the lit side only, no glow. Leftover hair tips of the original next to his silhouette are now
  inpainted from the room plate (they showed as dark specks on the wall).

Honest faults:
- Closer to the original but still flatter: the hair sheen shapes are traced blobs, not the
  designed zig-zag band an artist would draw; a few spiky tips at the top right are lost.
- The right eye is small in the source and comes out a little muddy; the shorts' grey side stripe
  is gone.
- The rim light does not show at phone size; the gradient does.

## Test F: frame drawn from a model sheet (2026-10-29)

Model sheet in `model-sheet/` (MODEL.md, model.json, model_sheet.png). Code: `tools/genF.py`,
`tools/compF.py`, `tools/sheetF.py`. Outputs: `out/F/F_compare.png` (original, E2, F face),
`F_phone.png` (all three at 540 px), `F_full_3840.png` and `_1920.png`, `F_face.png`,
`F_face_closed.png` (the closed-eye design), `F_face_flats.png`.

- Shapes are traced from the source. Colours, shadows, the designed shine band, the eyes (3-step
  iris, catchlights fixed to the iris, crease, lower lash), brows (one tapered stroke) and line
  weights all come from model.json.
- Spiky top-right hair tips restored. The hair is near-black with grey shine, not blue.
- Fixed while checking: gold iris pixels were classed as collar yellow, so the iris colour leaked
  outside the eye. Eye fills are now clipped to the lid shape.

Honest faults:
- The shine band is designed, but it reads as one stiff arc (headband-like). A real colour designer
  would break it per lock.
- The right eye is tiny in the source, so its iris steps barely show.
- The shorts stripe is lost: it is thinner than the outline. At phone size the shorts are darker
  than in the original.
- Lock shapes still come from tracing. True TV-anime polish would need redrawn lock outlines too.

## Test F2: model sheet v2 (2026-10-29)

Fixes after review. Outputs are in `out/F2/` (F2_compare.png, F2_phone.png, F2_full_3840.png,
F2_face.png, F2_face_closed.png). Code: `tools/genF2.py`, `tools/compF2.py`, `tools/sheetF2.py`.
- Eyes are designed, not traced pixels. The opening is the lash line to the lower lid, and every
  fill is clipped to it, so there is no gold bleed. The iris is an ellipse in 3 hard steps. The far
  eye is one dark iris with one catchlight. The sheet's close-ups are now these designed eyes.
- Shine: 5 separate shapes with zig-zag lower edges and pointed ends, widest at the crown.
- Shorts: lighter base, shadow limited to 4 masses, grey stripe inset on the side seam.

Remaining faults: the shorts shadows are still wavy blobs. The stripe is thin and only reads up
close. The near eye is now a little more open and rounder than the original's sleepy lid. The
shine shapes are small at phone size.

## Test G: a middle-level animated shot (2026-10-29)

First the F2 expression was fixed. The lash bands and lower lids were measured from the original
pixels and are now set in model.json (`eye.design.*.T/thick/B`). This brings back the heavy,
downward, shy lids with the iris partly covered. A 50 percent overlay matches the original. The
shine was also made larger. Outputs were re-rendered in `out/F2/`.

Shot G: `out/G/G_anim.mp4` (1920x1080, 4.5 s, 24 fps, with the voice) and `out/G/G_strip.png`
(all 54 drawings, numbered, with mouth, blink and head values). Code: `tools/genG.py` (drawings),
`tools/compG.py` (plate, lighting, strip, MP4).
- Everything is on twos, hair included. With 2D deformation, on ones looked no smoother in the
  test, and twos keeps the anime feel.
- Head: lifts and turns a little toward camera with an eased spring that overshoots and settles
  (about 3 percent). The 3/4 turn is faked inside the head shape: features shift right and up
  with a gaussian falloff, so the far side compresses. There is also a 7 degree roll about the
  neck and a lift. One continuous deformation field covers the whole drawing, so nothing tears.
  The neck stretches, and the collar stays put (the field is 0 below it).
- Hair: the same field, but hair points use a second, looser spring that lags the head by about
  1.5 frames and overshoots about 8 percent. Tips move more than roots. A small breeze sway is
  added. The shine follows the head, not the locks.
- Blink: a lid cel that rides the head lift (drawings 9 to 12), then the gaze eases toward camera.
- Lips: "ye main hi hoon" (1.6 s, Chinku temp voice, from hero-s103-a.mp3) at 2.25 s. Five mouth
  shapes (X closed, S slight, A open, O round, E wide), hand-timed to the loudness, on twos. A true
  closed X is used on the M of "main" and in the pauses. The jaw drops a little on open shapes.
- The arm moves only where the hand touches the head. The framing ends at the drawing's right edge
  (the elbow is cut by the frame).

Honest faults:
- The turn is a 2D fake: the face shifts inside the same outline, so it reads as a lift and a
  glance more than a real head turn. A real yaw needs a new key drawing.
- The neck shadow does not redesign itself with the pitch; it only stretches.
- The lip sync is hand-timed from loudness, not phonemes, so it is close but not exact.
- The navy shoulder edge behind the arm is wavy (a tracing leftover), and there is a small dark
  sliver between the hair and the hand.
