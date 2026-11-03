# Code-built animation: SVG, Three.js, GSAP (2026-11-03)

Question (Sourabh): instead of ChatGPT images, build characters, rooms and frames in code (SVG, Three.js) so we
control everything and motion becomes fluid. What can we build, and what will it cost?

## The short answer

Code gives a **rig**: the character and the room are built once, then posed and filmed for free, any number of
frames, always identical. That is exactly what ChatGPT stills lack. Code does not give **a good-looking drawing**.
Someone still has to design the character's shapes; code only moves them.

We already ran this bet twice in other tools (see `.claude/skills/anime-motion/`):
- `lab/draw-test`: Grease Pencil line art drawn by code from a model sheet. Got better, not at the bar.
- `lab/blender-walk`: 2D cutout rig walk. Got better, not at the bar.
- 2026-09-28: rigid paper-part puppets were rejected ("puppet" look).

A naive SVG-parts character is that same paper puppet. So the test must prove what is new here, not repeat it.

## What is new with Three.js + SVG in our stack

1. **It renders through the pipeline we already have.** HyperFrames has a `three` adapter: the scene renders the exact
   frame on each `hf-seek` event, so a Three.js scene becomes a deterministic MP4 with no new render tool.
   (`~/.claude/skills/hyperframes-animation/adapters/three.md`; root needs `data-duration`, never rAF as the clock.)
2. **Real camera inside a room.** A room split into layers at real depths (2.5D) gives true parallax, dolly, rack
   focus and light changes. This is the cheapest, safest win and directly serves "everything moves" and
   "slow push/pull on every shot".
3. **Deformation without redrawing.** Three.js SkinnedMesh on a flat textured plane (bones bend the image) and morph
   targets give blink, breath, brow, small head tilt, hair sway on OUR art, with the background pixel-stable
   (no-part-warps rule safe because the room is a separate layer).
4. **3D toon characters as an option.** VRM characters (anime 3D format) render in Three.js with the MToon toon
   shader via pixiv's `three-vrm` (MIT). Built-in mouth shapes (A, I, U, E, O) and expressions; Rhubarb Lip Sync
   (MIT) turns our ElevenLabs audio into mouth timing. Blender walk test (2026-10-24) already said 3D toon "feels
   like anime".

## Tools (licence checked 2026-11-03)

| Tool | Use | Licence / cost | Verdict |
|---|---|---|---|
| Three.js | Rooms in depth, camera, light, skinned planes, toon 3D | MIT | Core |
| HyperFrames `three` adapter | Frame-exact MP4 render | already in our pipeline | Core |
| GSAP + MorphSVG | Timelines, eased motion, SVG shape morphs (mouths, blinks, cloth) | Free incl. all plugins since 2025-04-30 (Webflow); commercial use OK | Core |
| SVG (hand-authored by code) | Flat props, UI, simple shapes, line overlays | open standard | Props yes; lead's face risky |
| three-vrm + MToon | 3D toon character in the browser | MIT | Test 4 only |
| VRoid Studio | Make the VRM anime character | Free, NOT open source; output usable commercially per VRoid guidelines | Needs Sourabh's OK (hard rule: open source only) |
| Rhubarb Lip Sync | Audio to mouth-shape timing | MIT | Yes |
| Rive | 2D rig editor + runtime | Runtime MIT, but export needs a paid plan (from Oct 2025) | No (paid) |
| Live2D Cubism | Pro 2D face rig | Not open source | No (hard rule) |
| Inochi2D / StretchyStudio | Open 2D mesh rigs | open source | Fallback for face acting |
| DragonBones | 2D skeletal | licence not confirmed | Skip unless needed |

## What looks wrong if we are careless (known failures)

- Paper puppet: rigid parts sliding at joints. Fix: rigid pieces only with hinge caps (`leg-spec.md`), or mesh
  bending for soft parts (cheeks, hair, cloth).
- Look clash: a clean vector/cel character in front of a painted ChatGPT room looks pasted. The painted vs clean-cel
  choice is open in the anime-motion skill and must be made before any full character is built.
- 3D look: toon 3D animated on ones looks like a game. Render on twos (12 fps poses), held poses, outlines.
- Head-only turns "look like a ghost": the upper body turns with the head.

## Sources

- HyperFrames three adapter: `~/.claude/skills/hyperframes-animation/adapters/three.md`
- GSAP free incl. plugins: https://gsap.com/community/standard-license/ ,
  https://tympanus.net/codrops/2025/05/14/from-splittext-to-morphsvg-5-creative-demos-using-free-gsap-plugins/
- Rive pricing change (runtimes MIT, export paid): https://rive.app/blog/rive-s-new-9-mo-plan , https://rive.app/docs/runtimes
- VRoid guidelines: https://vroid.com/en/studio/guidelines
- three-vrm (MIT): https://libraries.io/npm/@pixiv%2Ftypes-vrmc-vrm-animation-1.0 (pixiv/three-vrm)
- Earlier: `docs/research/fluidity-tools.md`, `.claude/skills/anime-motion/`

## Pretext and the dotted ad (Sourabh's question, 2026-11-04)

- **Pretext (github.com/chenglou/pretext)** is a TEXT LAYOUT library: it measures how text wraps without asking the
  browser (no DOM reflow), so text can re-flow every frame at 60 fps. Its viral demos (dragon in a text block, text
  around moving orbs, fluid smoke drawn in letters, typographic ASCII particles) are text reacting to shapes. It does
  not draw or animate a character. Use for us: sticker/caption text that flows around a moving character, or an
  ASCII/letter look. Not the character engine.
- **Why code animation is fluid (the real reason):** nothing is drawn per frame by hand or by an AI. A frame is
  numbers (bone angles, positions, morphs) computed instantly, so 60 fps costs nothing. That is true for any SVG,
  Canvas or Three.js rig, with or without Pretext.
- **The inboxloop ad (dotted boy):** labelled "AI content". The look is a halftone/dither filter over a 3D or AI-made
  character. Three.js has this built in (HalftonePass, dither shaders). The filter hides detail; the motion comes
  from whatever is underneath (3D rig or AI video). For us the filter is just a style, any of our rigs can go through
  it. Not our brand look (anime), so not a goal.
- Sources: github.com/chenglou/pretext ; somnai-dreams.github.io/pretext-demos ;
  venturebeat.com (Pretext launch article) ; denodell.com/blog/youre-looking-at-the-wrong-pretext-demo ;
  threejs.org/docs/pages/module-HalftoneShader.html ; github.com/niccolofanton/dithering-shader
