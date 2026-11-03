# Nose (round 3) - nose agent notes

File: `src/parts/head/nose.js` (only this file). Exports kept: `noseSDF`, `NOSE_SHAPE`, `noseInkMask`,
`buildNose`, `updateNoseForCamera` (same signatures).

## Goal
Match the master's nose (`brand/characters/lead/master-face-phase2.png`) in clean anime form: soft bridge shadow on
picture-left, dark edge line ending in a small hook at the tip, one nostril tick, a tiny tip highlight. Round 2
looked like dirt (two tick marks and a spot).

## What it is now
- **Geometry (`NOSE_SHAPE`, `noseSDF`)**: bridge capsule r 4 mm that STARTS INSIDE the face under the brows, so it
  rises out of the face smoothly (round 2 had a 6.6 mm step at the top, which made the cracked ink and hair-cap
  ticks). Straight slope to a small pointed tip (tip about 15 mm off the face at y -0.050), short underside capsule
  back to the face above the lip. Face blend k 0.009 (no concave crease, so no hairline ink in the crease in
  profile).
- **Ink mask (`noseInkMask`)**: region re-centred on the new nose (c y -0.032, z 0.097), exponent 6, so the
  underside crease above the lip gets no stray ink.
- **Front drawing**: traced in MASTER PIXELS (`cp(px, py)` maps master px to the decal canvas with the same scale as
  the match camera), so the front view lands on the master's nose. Two decals in a Group:
  - `nose:front`: soft lit-skin cover (hides the bump's own cel slivers), shadow wedge (SKIN_SH), tapered edge
    line (hairline at the top, firm down the bridge) plus the hook (nostril wing) at the tip, tip highlight.
  - `nose:tip`: the nostril tick right of the tip.
  - Decal grid 54x78 with 1 mm lift (a coarser grid let the ridge poke through the decal as specks).
  - Premultiplied alpha + custom blending (straight-alpha canvas mipmaps made dark fringes). Fade with
    `userData.setFade(f)`, not `material.opacity`. The fade colour is set in sRGB (`setRGB(f, f, f, SRGB)`)
    because blending happens on the sRGB output; a linear scale made the wedge flare brighter than the skin
    mid-crossfade (measured 230 vs 214 red at f 0.5; now 189, correct is ~191).
- **Per camera (`updateNoseForCamera`)**: `nose:front` fades out over yaw 16..34 deg; `nose:tip` stays to 48..62
  deg on the tick side (+yaw), fades 12..26 on the other side. Returned ink uniform: 1.25 by 36 deg (3/4 nose
  line at ~0.69 of the head line), 1/0.55 by 80 deg so the profile nose outline is exactly the face outline
  weight (head.js multiplies by 0.55; returning >1 cancels that, inside my file).
- Debug flags: `?nonose` (no nose geometry or drawing), `?nodecal` (geometry only), `?nosefade=0.5` (force
  both decals to one fade value, ink off).

## Shots
- `shots/nose3-match.png` (front ortho like the master), `shots/nose3-cmp.png` (master left, ours right, same box),
  `shots/nose3-cmp6x.png` (6x nose crop), `shots/nose3-faceq34.png`, `shots/nose3-faceside.png`,
  `shots/nose3-side-q34-zoom.png`, `shots/nose3-phone-strip.png` (360x640 face, 3/4, side).

## Weak / open
- The wedge is one flat shadow tone; the master has a slight gradient darker at the edge line. Kept flat on
  purpose (clean anime).
- Profile tip is pointed but still a little rounded by the ink shell; a sharper point needs a smaller tip and a
  thinner shell at the tip (head.js owns the shell).
- 3/4 nostril tick is a flat decal: fine at 40 deg, will look thin past ~55 deg (it fades there).
- Not seen as a frame: yaw 20 to 30 deg (crossfade from drawing to ink line; colour checked with ?nosefade), head pitch (Phase 2 nods).
- HAIR AGENT: the hair cap (`hair.js capGeometry`, below the hairline it sinks 4 mm under the skin) poked through
  the old nose bridge as two dark vertical ticks between the eyes (they survive `?noink`, vanish with `?nonose`).
  The new smooth bridge removes them in the current shots, but the cap's 4 mm sink is thin anywhere the face has a
  concave fillet; sinking it more (or not extending the cap over the face at all) would be safer.

## Phase 2
- The drawing is a front-view cheat; it fades by yaw only. If the head pitches a lot (looking down), consider also
  fading by pitch.
- `updateNoseForCamera` is stateless (pure function of yaw), so seeking renders stays exact.
