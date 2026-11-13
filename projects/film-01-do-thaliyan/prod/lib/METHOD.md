# METHOD: one cut with the shared library (wave 2 on)

One library (`prod/lib/s1lib.py`, comp in `s1comp.py`), one gate (`prod/lib/cutcheck.py`). Do not write a new toolkit.
Run every script with `prod/lib/py <script>` from `projects/film-01-do-thaliyan/` (numpy, pillow, scipy, opencv
through uv; nothing is installed in the repo). Temporary files under `/tmp/s1lib/` or the cut's own `prod/cuts/<CUT>/`.

## Steps

1. **Read the cut card.** Crop on the master, who is where, the one base drawing, image budget. No image before this.
2. **Plate.** `L.up2(master, plate.png)` (1672x941 to 3344x1882, once per master). The plate is the EMPTY set: no
   figure, no moving prop.
3. **Base drawing** (one per character per camera): a Codex edit of the master with the character in, upscaled
   with `L.up2` to the plate size first (a smaller file is only Lanczos-resized on load). Then
   `full, m, info = L.pose(path, base=plate, plate=plate, exclude=[figure box], inbox=generous box)`.
   It registers (whole-image scale + shift, never a warp), tone matches, mattes the figure only (rembg, then the
   difference matte), cleans the old background out of the soft edge, pastes through the outline, and prints the
   matte check. `MATTE FAIL` = fix now, not at the gate. Options, all boxes in plate px:
   - `crop=[x0, y0, x1, y1]` (MASTER px) when the card asks a crop of the master drawn bigger; the layer still comes
     out in plate px. `plate` must be the EMPTY state the figure stands in (see the empty-state rule below).
   - `matte=<file or array>`: a matte made outside, carried by the same registration.
   - `inside=[(box, ref box)]`: tone the inside of an exclude box from a reference region (a patch of room seen in
     both), when a sheet comes back with a darker room.
   - `decon=24`: also cut solid matte that is still the old room near the outline (a brown patch between hair
     strands). Look at the 1:1 crop: a part coloured like the room can go with it.
   **Measure now:** figure height and feet against the card, before any dependent image.
4. **Every other pose = an edit of the base**, same call with `base=<registered base full frame>` and
   `exclude=[the boxes where this pose differs]`. Split a part off as its own layer (an arm, a hand, a head) only where
   the rest of the figure does not move; then the rest stays the base drawing, pixel for pixel.
5. **Layer files.** `box = L.save_rgba(info['fg'], m, L.bbox(m), 'assets/amma-k2.png')` (`info['fg']` = the drawing
   with clean edges; the pasted frame carries plate colour in its edge). All poses of one layer use ONE box (the
   union), so they sit on each other. Shadow: `S = L.shadow(X, plate, m)`, `L.save_shadow(S, box, ...)`, comp it as a
   layer with `"blend": "multiply"` under the figure. Never put the shadow or any plate inside the matte.
6. **Spec** (`spec.json`, format in the `s1comp.py` docstring): frames, cam keys (last key at `f = frames`), layers
   bottom to top (plate first; figure layers get `"figure": true`; a door leaf or post `"rigid": true`), states and
   `sched` (frame, state), dissolves as `op` ramps, kit (dust, glow, steam, fade_black). A swap that truly is a new
   drawing (a walk cycle): `"free": true` on the layer; the gate then says so in its row.
7. **Build and render.** `prod/lib/py prod/lib/s1comp.py spec.json video/s1-prod/<cut>/ render/cuts/<CUT>.mp4 <assets dir>`.
   One render at a time (shared lock `/tmp/s1-render.lock`); it raises unless 1920x1080, 24 fps, exact frame count.
8. **Gate.** `prod/lib/py prod/lib/cutcheck.py render/cuts/<CUT>.mp4 --spec video/s1-prod/<cut>/spec.json`.
   Green before you say done. A FAIL names frames: fix those, re-render, run again.
9. **Look** (after green): `L.crops(mp4, frames, box, out)` = 1:1 crops of the changed region at the swap frames,
   plus ONE `L.strip(mp4, frames, out)`. Whole frames only first and last. Never thumbnails.

## Rules from wave 1

- **One base drawing per character per camera.** Every pose is an edit of that base, pasted through the figure
  outline. Fresh redraws per pose gave the lurching body, the changing saree and 5 check rounds on S1-03.
- **Figure-only mattes, made locally.** Order: rembg (`prod/lib/py` loads it), then the difference from the empty
  plate: alone when rembg finds nothing, added when rembg lost part of the figure; the printed line says which. A
  Codex mask image is never used. The inbox only limits where a figure may be; make it generous, a box side must
  never cut the figure.
- **The plate is one file.** Nothing outside a matte may differ from it. Shadows are multiply layers.
- **Nothing is warped.** Whole-image scale + shift to register; a layer only moves, scales or turns as a whole.
- **Parallax only for a real separate foreground or far layer** (`par`). No cloth or hair flutter without wind.
- **Image budget** is on the cut card. Each Codex image is logged in the cut's `codex-images.jsonl`. Mattes, shadows,
  registration and tone cost no images.
- **Two fix rounds per cut**, then simplify (crop to the board framing, fewer poses) or Sourabh decides. A second fail
  on one drawing = switch method for the cut, not another patch.
- **cutcheck green before done**; it measures, it does not judge drawing. The eye check stays: 1:1 crops of the
  changed region plus one strip.

## Rules from the S1-29 pilot (wave 2)

- **A figure is NEVER inside another object's sheet cells.** Layer order carries the overlap: the empty plate, then
  the ONE base figure layer, then the moving object's layer (door leaf states drawn on the EMPTY set, alpha only on
  the leaf). A hand touching the object is a part edit of the base. (S1-29: her saree was a new print in the leaf
  states and again in the base; the gate's print row fails that.)
- **A pose where the whole figure only moves or grows is a layer transform** (`slide`, `scale`), never an image.
  Images only for parts that change shape: head, arm, feet and hem for a step.
- **A step is a part edit**: one foot ahead, the hem over it, a weight frame with a small head dip. Never a slide of
  the whole figure in held positions: that reads as a glide, and the even beat is the "stairs" PRODUCTION section 0
  forbids. The gate's held slide row fails it.
- **Measure the figure against the card BEFORE any dependent image** (height, head top, feet). Write "head top at
  y, feet at y" into every later prompt.
- **Every figure stands ON something:** contact with the floor line, and a floor that reads under the feet.
- **The card names where each empty state comes from** (open door room, lifted mat). No empty state = no matte.
- **Pre-fill every in-between sheet's cells with the empty set.** Registration held to 2 px on S1-29.
- **When the gate and the picture disagree, the picture wins.** Tell the orchestrator; do not change the cut to
  suit the gate.

## What the gate checks

Always: format, length, black, flash, duplicate, dropped. With `--spec`: planned swaps on screen (the floor scales
with the figure's size), matte (pinholes, dead-straight outline with no ink line, box cut), registration of the held
line art at each swap and each whole-layer jump, one base (a swap whose two drawings share no line art), centroid and
scale backstops, tone step, **held slide** (a figure layer moved as a whole by over 3 render px in one frame with its
drawing held), **print** (at every swap of ANY layer with the character on screen before and after, its line art
must hold; the character is also looked for inside door or sheet layers while its own layer is off), plate changed
outside the mattes (layers measured where their slide or scale puts them; under a travelling multiply layer, not
around it). `"free": true` on the figure layer, or `"free": [frames]` in the spec, excuses a planned new drawing or
jump. Thresholds are the constants at the top of `cutcheck.py`; test numbers in `TESTS.md`.

## rembg
`prod/lib/py` loads rembg from the uv cache (isnet-anime model in ~/.rembg/models, no download; the first run builds
the environment, about a minute). `L.pose` and `L.figmatte` use it by themselves.

## Method choice per cut (wave 2, proven on S1-29, approved by Sourabh 2026-11-13)
- **Focus = a body action** (a hand pulls a door, a walk, a bird lands, an arm pumps): GIF APPROACH, headless.
  1. ONE `codex_image.py` job: a 4x4 sprite sheet (16 frames, left to right, top to bottom) of the whole action on
     the locked camera, from our key frame + the colour sheet. No Chrome needed (75 s, 1 image).
  2. Pick 8 to 13 frames for one smooth action. Each = an in-place edit of OUR sharp picture ("change ONLY ... as
     image 2"), colour sheet attached; start every edit from our own figure so the size holds (S1-29 lost 6 images to
     size drift before this).
  3. Paste through ONE fixed feathered mask over the action region; hold drawings 2 to 4 frames, no crossfades.
  4. Speed from the card: an old woman is SLOW (S1-29 door ended at 1.8 s for a 1.0 m door). Small print shuffle
     between drawings is accepted (as S1-17).
- **Focus = a face** (eyes, smile, mouth): FACE method of the S1-38/40 pilot (locked head, registered patches).
- **Camera only** (no drawn change): CAM with the library; Sonnet can build it.
- Never: a hand or arm whose owner is not visibly joined on that frame; a door or object that moves with no cause.

## Every walk, any character, any method (Sourabh, 2026-11-14)
A walk is a FULL cycle: left contact (left foot front) -> right passing -> right contact (right foot front, left
back) -> left passing -> left contact. Each leg takes its turn in front. Before any walk render, list the front foot at
every contact drawing; it must alternate L, R, L, R. Label every guide cell with which foot is in front. The checker
fails any walk where one leg never comes to the front.
