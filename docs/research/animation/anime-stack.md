# Anime stack: tools to test (Sourabh, 2026-10-09)

Goal: move toward AI filmmaking in a Japanese-anime direction (emotion through held drawings, slow camera over
layered art, light, small motion), not frame-by-frame animation. Test one tool at a time in `lab/`, each on the
same beat of a posted reel, and compare it with the posted version.

| Order | Tool | What to test | Status |
|---|---|---|---|
| 1 | **Blender** (free; plus `blender-mcp` for live control) | Multiplane camera: the panel cut into rigid layers (room, bed and character, front floor) at three depths, slow push, phone glow, dust, depth of field | **In progress**, `lab/blender-anime/` on branch `lab/blender-anime` |
| 2 | **Live2D Cubism** (free edition) or **Inochi2D** (open source) | Character motion on our own art: blinks, eye shimmer, brows, hair sway, breathing, small head turns, with our lip flap. Made for anime faces | Later |
| 3 | **Compositing pass**: Blender compositor or **Fusion** in DaVinci Resolve (free) | Anime look ("satsuei"): glow, light rays, soft focus, rim light, colour grade | Later |
| 4 | **DaVinci Resolve** (free; Python API, community MCPs) | Edit, grade and sound in one tool, or keep HyperFrames for assembly | Later, only if HyperFrames limits us |
| 5 | **OpenToonz** (open source; based on Toonz, which Ghibli used) | Hand-drawn effects: rain, sparkles, speed lines | Later, optional |
| 6 | **After Effects** (paid, 7-day trial) with **Duik** (free rigging) or **Character Animator** (auto lip sync from our audio) | Only if Blender and Live2D look stiff; needs his Adobe login and a money decision | Backup |
| 7 | AI image-to-video for 2 or 3 hero shots: **Kling, Veo, Seedance** (paid) or **ToonCrafter** (free, needs a big GPU) | Real motion only on the emotional peak of a reel | Later; his call on money. Local models on the M5 16 GB take 20 to 60 min per clip |

Rules any method must keep: same character and voice every reel, no part warps on still art (deformation only in
a real rig, step 2), emotional beats stay slow and quiet. Older animation research: `README.md` in this folder.
