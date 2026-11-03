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

## Round 4 (judge r3: nose 8.5, same boy 3/4 6, side 5)
- **Wedge**: starts ~3 master px lower (y 307) with a thinner point; two tones (SKIN_SH, then NOSE_SH2 0x8c4f31
  toward the tip, soft diagonal boundary).
- **Tip hook**: short and bold, near-black (HOOK_INK 0x1c0e08), thick corner, short soft tail (was a long thin
  line). Edge line down the bridge a little heavier.
- **Profile**: tip ~3.8 mm further forward (15.1 to 18.8 mm off the face) and sharper (smaller tip ellipsoid,
  tighter blends). Ink-off region re-centred for the longer nose.
- **3/4**: the front wedge sits on the side that turns away at +yaw, so the nose almost vanished. New decal
  `nose:q34`: a 2-tone shadow strip just inside the ridge on the near side, widening to the tip, kept off the tip's
  underside (a front projection smears there). Fades in 16..32 deg, out 58..72, +yaw only. Nose ink at 3/4 is
  1.25x the head line (LINE.head was thinned by the line-art agent), exactly the head line in profile.
- **Decals**: four now (`nose:cover`, `nose:q34`, `nose:front`, `nose:tip`), one ShaderMaterial each that keeps the
  canvas in sRGB, premultiplied, written raw to the sRGB canvas (no colour round trip): no dark fringe, no bright
  rim (the round 3 material put a 255-red rim around the highlight). `userData.setFade(f)` sets uFade. This assumes
  the page renders straight to the canvas (no post pass); if a composer is added, revisit.
- Patch now offset along +Z (view axis), not the normal, so lines on the steep bridge sides do not slide sideways.
- CORRECTION (round 5): I called the gap in the edge line a Lanczos zoom artifact. That was wrong: my NEAREST crop
  was taken while depth test was off. The seam was real; see round 5.
- Shots: `shots/nose4-cmp.png`, `nose4-cmp6x.png`, `nose4-side-q34-zoom.png`, `nose4-phone-strip.png`, plus
  `nose4-match`, `nose4-match_ref_0.5`, `nose4-face`, `nose4-faceq34`, `nose4-faceside`, `nose4-q34`.

### Round 4 weak / open
- Profile: faint thin brown crease lines from the inner eye down the bridge (skull ink in the nose-face crease, now
  brown after the line-art change). Barely visible at phone size.
- 3/4: the dark tone under the tip ends in a small horizontal point toward the nostril tick.
- Front cover is flat lit SKIN; if the skin shading gets a gradient under the nose it may show as a patch.

## Round 5 (judge r4: nose 8.5)
- **Seam**: real. The skull's triangles and hair cap sit above the decal beside the bridge line and hid a strip of
  it (row y 330 read ink 69, light 143, dark 126; now 69, 67, 126). A bigger Z lift (3 mm) did not clear it. Fix:
  `decalShader` has a depth-only bias (12 mm toward the camera, `uBias`) on cover, front and tip. Depth only, so
  nothing slides at any yaw and a hand in front of the face still hides the nose. `nose:q34` has bias 0.
- **Shadow**: one soft linear ramp (SKIN_SH to NOSE_SH2) in the wedge and in the 3/4 strip; no step.
- **Bridge ink**: gradient COLORS.lineSkin at the top, BRIDGE_INK 0x472613 mid, NOSE_INK at the bottom. Hook stays
  near black.
- Skin cover radius 26 master px, so the small shading specks right of the highlight are hidden too.
- Measure seams on raw pixel rows, not on resampled zooms.
- Shots: `shots/nose5-cmp6x.png` (master bicubic, ours NEAREST), `nose5-side-q34-zoom.png`, `nose5-match`,
  `nose5-match_ref_0.5`, `nose5-face`, `nose5-faceq34`, `nose5-faceside`.
