# Blender 2D cutout walk (side view)

Full run log, every version's numbers and tool list: `lab/blender-walk/NOTES.md`. Best render: `side_v7.mp4`.

## Setup
- Blender 5.2.2 with the Blender MCP addon (port 9876). Start it with a `--python` script that calls
  `bpy.ops.blendermcp.start_server()` from a timer. In 5.x `action.fcurves` is gone: use `bpy_extras.anim_utils`.
- One profile drawing of the hero (ChatGPT, rig source) plus a room plate. See-through (SIGGRAPH 2026, code
  Apache-2.0) on Modal L40S splits it into inpainted layers (~3 min, ~$0.10):
  `projects/youtube-01-intro/final/tools/seethrough_modal.py`. It supplies only HIDDEN pixels; every pixel seen
  at rest stays the original pixel. It drops sleeves: cut them from the original by hand polygons.
- Meshes: import as planes, trace the alpha outline, triangulate (`delaunay_2d_cdt`), weights written by script.
- Heavy jobs: one at a time (16 GB Mac). A second agent can run its own headless Blender (`blender -b`) while
  another drives the live one by MCP.

## Physics lives in a 2D planner, not the rig
- World fixed, hip moves forward; feet planted in world space; analytic 2-bone IK (law of cosines, knee always
  forward) keyed as FK, so the knee never flips (Blender's IK flips planar chains).
- Leg poses per frame from `leg-spec.md` (strike heel 0.38 step ahead, front leg straight at contact, stance
  straight passing to up, heel peel about the ball from frame 9, toe tip, toe-off frame 16, swing skims the floor).
- Hip height from what the loaded legs can reach, dropped in the last 3 frames before a strike (bob ~2 % of height).
- Arms opposite the legs, extreme at the opposite contact, about +18/-14 deg, forearm 1 frame and hand 2 frames late.
- Cloth: rigid pieces on their own bones, damped spring toward ~0.85 of the limb angle, 1 frame lag, clamped to
  measured cloth limits so no hidden limb pixel shows. A soft band at the hip/shoulder takes the fold.
- Flip-flop sole pivots at the toe post: flat in stance, stays on the floor at heel-off, hangs off the heel in swing.
- Hair clumps as damped rotational springs driven by head acceleration (2-bone chains still to do).

## Render and composite
- Hero alone on transparent film at 1:1 source px, camera = hip x; composite in Python: scale by where the feet
  stand, room moves exactly scale x camera travel (planted foot drift 0 px), contact shadow per foot (fades with
  lift), floor reflection (mirror about the floor line, fades, slight blur), warm grade to the room, darker side
  away from the window, thin rim inside the silhouette only (never a glow).
- Ones, not twos: the room pans; on twos the whole picture must hold or the planted foot slides.

## Checks to run every version
Planted-foot drift on delivered frames, knees forward only, holes/gaps at joints, stretch per piece, leg crop
strip at 6 cycle frames, sleeve/hand crops at 2x, one full frame at phone size.

## Faults he caught, in order (each cost a version)
v1 cloth glued to skin, jerky bob -> v2 cloth on springs; legs bent like rubber -> v3 rigid thigh/shin;
legs still wrong -> study tutorials, v4 planned from the spec; looked like a pasted child -> v5 scale, shadow,
reflection, light; hands open and shorts a skirt and arm cut -> v6; sleeve twice the arm's width -> v7.
