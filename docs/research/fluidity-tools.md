# Fluid motion: what studios use and what we can drive (2026-10-28)

Question (Sourabh): anime artists surely use software that saves them drawing every frame; can we use it (with an MCP),
or build one? Image models alone cannot give close consecutive frames.

## What studios actually do

- TV anime is still drawn: key animators (genga) draw the poses, in-betweeners (douga) draw the frames between, mostly
  in Clip Studio Paint, TVPaint, Toon Boom Harmony or OpenToonz (open source, Toonz was used by Ghibli). The software
  does NOT invent the frames. It gives onion skin, timesheets, fast colour fill, and the camera and compositing stage
  (After Effects style "satsuei"). In-betweening is often outsourced (Korea, China, Philippines), not automated.
- Fluidity in TV anime comes from: drawing on twos or threes (12 or 8 drawings a second), held poses, smears, camera
  moves over layered art, compositing light, and 3DCG for anything hard (cars, crowds, dances, more and more characters,
  toon shaded so it reads as drawn: Guilty Gear Xrd, Blender pipelines like B-water's TV series).
- Auto in-between tools exist: CACANi (paid, Windows), Harmony morphing (paid), Blender Grease Pencil "Interpolate
  Sequence" (free, scriptable), Cascadeur AI in-betweening (3D). All need clean line strokes that correspond between
  two keys, and all break when new parts appear (a head turn shows a face the back view does not have).

So the software that "saves drawing every frame" is a RIG: the character is built once (2D layers with meshes, or a 3D
model) and then posed for free, any number of frames, always the same. The cost moves from drawing frames to building
the puppet once.

## Routes for us, ranked

| # | Route | Gives | Fails at | Driveable by me |
|---|---|---|---|---|
| 1 | **3D toon lead in Blender** (cel shading, outlines or Line Art strokes, rendered on twos, drawn 2D eyes/mouths swapped on the face) | Walks, turns, waves, body language; perfect frame-to-frame consistency | Making the 3D face match the master face; can look "3D" if timed on ones | Yes: Blender MCP is configured (Blender must be open with the addon running; it was not on 2026-10-28); our 2026-10-24 Blender walk "felt like anime" |
| 2 | **2D mesh rig on our own art** (See-through splits one image into inpainted layers, SIGGRAPH 2026; rig in Inochi2D/nijigenerate (open source) or StretchyStudio (open source, DWPose auto-skeleton)) | Close-up acting: blinks, breathing, brows, hair sway, talking, head turn up to ~30 degrees | Walks, big turns, anything showing new sides | Partly: no MCP; Inochi2D has a library API, StretchyStudio is JavaScript we can script |
| 3 | **Grease Pencil interpolation** (keys as strokes, Blender makes in-betweens) | Effects, simple shapes, small moves | Needs line keys drawn as strokes; I cannot hand-draw keys well; breaks on turns | Yes (bpy) |
| 4 | **Held keys only** (ChatGPT one-image 6-panel turn sheet, ~3% drift on 2026-10-28, redrawn locally per panel) | A turn in 3 to 5 held drawings, anime limited style | Walks and real in-betweens; ChatGPT pixels may not go in the film (2026-10-27), so each key needs a local redraw | Yes |
| 5 | Per-frame AI redraw over 3D guides | Single keys and held frames | In-betweens: flicker (walk test rejected 2026-10-24) | Yes, but do not use for motion |

Not worth it: building our own drawing app (it would still need someone to draw every frame; Blender already is the
scriptable tool). Krita has a Windows-only Codex MCP; OpenToonz has no MCP.

Route 2 is not the rejected puppet of 2026-09-28: that was rigid paper parts swapped; this is inpainted layers that bend
(mesh deform), background untouched, so the room cannot shake (the no-part-warps cause). Its ceiling is small acting;
pushed further it goes stiff, the same failure as before. See-through: code Apache-2.0, weight licences to verify on
their HF cards; needs ~8 to 16 GB CUDA (no Mac support stated), so it runs on Modal.

Route 1 changes the 2026-10-27 call "the local model draws every film frame": motion frames would be 3D renders.
Last time walking stalled on SCENE FIT (scale, ground contact, parallax, light, line weight next to drawn plates), not
on the walk, so that is the first gate.

## Recommended plan (same opening shots: walk S1-02i, look-back turn S1-02m/n, wave S1-03b)

1. Route 1, ordered by risk: walk S1-02i first (face unseen: proves motion and scene fit), then the wave S1-03b, then
   the look-back turn S1-02m/n (face risk). Toon shaded, on twos, inside the existing plates. Gates: fits the plate
   without looking pasted, reads as anime, then (turn) same boy as the master face.
   Model source options: hand-built in Blender by script (slow, all ours), open image-to-3D (TRELLIS / Hunyuan3D,
   rough, needs cleanup and a rig), or VRoid Studio (free anime-avatar maker, not open source: Sourabh's call).
2. Route 2 in parallel for faces: See-through on master-face-phase2 -> layers -> rig blink, breath, small turn, mouths.
3. Final look = 3D or 2D-rig motion + our existing camera moves, compositing, held poses (limited-animation timing).

Sources: Blender API grease_pencil.interpolate_sequence (docs.blender.org/api/4.4/bpy.ops.grease_pencil.html);
See-through github.com/shitagaki-lab/see-through, arXiv 2602.03749; StretchyStudio github.com/MangoLion/stretchystudio;
Inochi2D github.com/Inochi2D/inochi2d; CACANi www3.ntu.edu.sg/home/ashsseah/cacani.htm; Cascadeur 2025.1 cgchannel.com;
B-water Blender TV anime conference.blender.org/2024/presentations/1979/; Guilty Gear Xrd ggxrd.com/Motomura_Junya_GuiltyGearXrd.pdf;
limited animation en.wikipedia.org/wiki/Limited_animation. Earlier: head-turn-methods.md, animation/anime-stack.md.
