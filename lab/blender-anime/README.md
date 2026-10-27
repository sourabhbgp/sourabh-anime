# Blender multiplane test (step 1 of `docs/research/animation/anime-stack.md`)

Question: can Blender make our held emotional panels feel alive and cinematic (anime style: slow camera through
layered art, light, depth) without bending any drawing?

Beat: reel four part 1, S6 shots 2 and 3 (her dark room, 4.0 s, scene time 2.40 to 6.40, real audio from
`projects/everyday-ai-mummy-birthday-hi/out/v8-s6.mp4`).

## Method

1. `make_layers.py <shot>` cuts the panel into three rigid layers: `bg` (room; the area behind the bed filled
   by OpenCV inpaint, only its edge ever shows), `mid` (bed and Mummy: traced polygon refined by GrabCut),
   `fg` (floor in front of the bed frame). Python env: `uv venv .venv && uv pip install --python .venv
   opencv-python-headless numpy pillow`.
2. `build.py` (headless Blender 5.2, installed globally in /Applications) puts each layer on a flat plane
   (depths 10, 7.5, 6 m), sized so frame 0 equals the panel at the reel's 1.03 start zoom. The camera dollies
   0.24 m and slides so her face stays put (a push anchored on her face); the layers part slightly (parallax).
   Unlit emission materials, Standard view transform (colours match the art). Phone glow fades in at 0.3 s,
   14 faint dust motes drift, depth of field f/1.0 focused on her. A guard asserts no layer edge enters the frame.
   ```
   /Applications/Blender.app/Contents/MacOS/Blender -b --factory-startup -P build.py -- bed-sad      # 2.2 s
   /Applications/Blender.app/Contents/MacOS/Blender -b --factory-startup -P build.py -- dark         # 1.8 s
   /Applications/Blender.app/Contents/MacOS/Blender -b --factory-startup -P build.py -- bed-sad 5    # 5 s hold
   ```
   About 1 s per frame at 1080x1920 on the M5.
3. Mux with ffmpeg (frames + the reel's audio slice) into `out/blender-s6.mp4`; `out/control-s6.mp4` is the posted
   version of the same 4 s; `out/side-by-side.mp4` shows both.

## Result

Pending Sourabh's view (2026-10-09).

## Live control (blender-mcp)

Installed: addon `~/.local/share/blender-mcp/addon.py` enabled in Blender (telemetry off), server `blender` in the
user Claude config (`uvx blender-mcp`, DISABLE_TELEMETRY=true). To use it: open Blender, sidebar (N) > "MCP for
Blender" > Connect, then start a new Claude session. Headless scripts stay the way to render; MCP is for building
and checking a scene live.
