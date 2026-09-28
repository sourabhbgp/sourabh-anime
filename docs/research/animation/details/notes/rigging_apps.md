# Free / open-source 2D character rigging and animation apps (state as of Sept 2026)

Scope: desktop apps that could turn flat PNG-layer cartoon art (ChatGPT image, Indian family style) into short clips for reels: lip sync to a Hindi voice file, blinks, idle, gestures, simple walk. Focus on scriptability (can an AI agent drive it without a human dragging keys) and how output reaches MP4 or an HTML/GSAP pipeline. Mac Apple M5, 16 GB, no Blender.

## Q1. Which apps exist, and what is their license, cost and maintenance status?

### Takeaway
The live, free, mesh-deform (Live2D-style) options are the Inochi2D family (Inochi Creator stalled at 0.8.6 since Sept 2024; its fork nijigenerate is more active and ships a CLI and an MCP server for AI agents). For frame/cutout animation with built-in auto lip sync, Tahoma2D 1.6.x (2026, Apple Silicon builds) is the most active. Synfig is maintained but slow (stable 1.4.5 from 2024; dev 1.5.5 in March 2026). DragonBones Pro is dead. Spine, Moho, Cartoon Animator and Live2D PRO are paid.

### Cited Findings
**Inochi2D / Inochi Creator (open source)**
- Latest Inochi Creator release is 0.8.6 (Sep 18, 2024); 0.8.5 May 2024; 0.8.0 (May 2023) added the animation editor and video export - [Inochi Creator releases](https://github.com/Inochi2D/inochi-creator/releases)
- The 0.9 milestone was last updated Aug 2026 and is only ~7% complete; timeline to 1.0 is described as one to two years; app is in Early Access on Steam - [Milestone 0.9](https://github.com/Inochi2D/inochi-creator/milestone/2); [Steam](https://store.steampowered.com/app/2108550/Inochi_Creator/); [itch.io](https://kitsunebi-games.itch.io/inochi-creator)
- Inochi2D 0.9 is planned to change "everything" (file format, meshgroup) versus 0.8 - [seagetch on X](https://x.com/seagetch/status/1818787548879262010)

**nijigenerate (open-source fork of Inochi Creator 0.8)**
- Forked to keep Inochi2D v0.8 compatibility while Inochi2D 0.9 changes the format - [seagetch on X](https://x.com/seagetch/status/1818787548879262010); [GitHub](https://github.com/nijigenerate/nijigenerate)
- Releases: v0.9.0 (May 5, 2024: batch automesh, welding, PathDeformer with auto physics, deformation symmetry), v0.9.2 (Jul 9, 2024), v1.0.0-alpha1 (Jan 5, 2025), v1.0.0-beta1 (May 24, 2025: rendering overhaul, GridDeformer, "API for external programs and AI agents", `njc` CLI tool, MCP server), v1.0.0-beta2 (Jun 4, 2025). macOS arm64 builds listed for all. 1.0 alpha/beta labelled experimental - [nijigenerate releases](https://github.com/nijigenerate/nijigenerate/releases)
- Maintainer describes it as "one of the most feature-rich open source rigging tools out there" - [seagetch on X](https://x.com/seagetch/status/1919279972377854004)

**inochi-agent-tools (new third-party, 2026)**
- A "headless authoring toolkit for Inochi2D puppets" with "one semantic authoring core with CLI, MCP, and TypeScript SDK adapters"; can create a genuine `.inp`, import textures, create/reparent nodes, create and bind parameters with keypoints; pinned to Inochi2D v0.8.7 and verified round-trip against Inochi Creator v0.8.6. 34 commits, zero stars or forks - [GitHub](https://github.com/MohamedXIV/inochi-agent-tools); [M2 compatibility issue](https://github.com/MohamedXIV/inochi-agent-tools/issues/8)

**Live2D Cubism (proprietary, freemium)**
- FREE version limits: 1 texture (max 2048 px), 100 ArtMeshes, 30 parameters (incl. blend shapes), 3 blend shape params, 50 deformers, 30 parts; video export max 1280x720 on FREE. PRO-only: form animation for all objects, CSV import/export, image sequence track, "gather files" - [Live2D FREE vs PRO](https://www.live2d.com/en/cubism/comparison/)
- FREE may be used commercially only by General Users / Small-Scale Enterprises (annual sales under 10 million yen, about USD 67k), measured for the whole company - [Live2D comparison](https://www.live2d.com/en/cubism/comparison/); [Live2D help](https://help.live2d.com/en/license/license_24/)
- SDK release license: individuals and small-scale enterprises are exempt from the publication license and payment (except "Expandable Application") - [SDK Release License](https://www.live2d.com/en/sdk/license/)

**DragonBones**
- DragonBones Pro (editor) is effectively discontinued: developer unresponsive for years, download link does not load - [GitHub issue #26 "Did you guys discontinue?"](https://github.com/DragonBones/dragonbones.github.io/issues/26)
- Runtimes (JS/TS, C#, C++, AS) still on GitHub; search snippet claims C# runtime updated May 2026 and Unity June 2026 (not verified on the page) - [DragonBones GitHub](https://github.com/DragonBones); [DragonBonesJS](https://github.com/DragonBones/DragonBonesJS)

**Spine (proprietary, paid, perpetual)**
- Essential USD 69, Professional USD 369; Essential lacks meshes and other advanced features; updates free - [Spine purchase](https://esotericsoftware.com/spine-purchase); [Techjockey](https://www.techjockey.com/detail/spine)
- No free edition found on the purchase page - [Spine purchase](https://esotericsoftware.com/spine-purchase)

**Synfig Studio (GPL, free)**
- Stable 1.4.5 (May 19, 2024); development 1.5.4 (Jan 18, 2026) and 1.5.5 (Mar 2026) add angle converter, keyframe lock hotkeys, Alpha Intersection blend, SVG text and Lottie text layers; no new lip-sync feature - [Synfig 1.5.4](https://www.synfig.org/2026/01/18/synfig-studio-1-5-4-released/); [Synfig 1.5.5](https://www.synfig.org/2026/03/22/synfig-studio-1-5-5-released/); [VideoHelp](https://www.videohelp.com/software/Synfig-Studio)

**Tahoma2D (fork of OpenToonz, BSD, free)**
- 1.6 released Mar 1, 2026; 1.6.1 May 1, 2026; 1.6.2 ships macOS 15 ARM (Apple Silicon) and Intel builds; 1.6.3 bug-fix also out - [Tahoma2D releases](https://github.com/tahoma2d/tahoma2d/releases); [1.6.2](https://github.com/tahoma2d/tahoma2d/releases/tag/v1.6.2); [1.6.3](https://github.com/tahoma2d/tahoma2d/releases/tag/v1.6.3); [What's new](https://tahoma2d.readthedocs.io/en/latest/whats_new.html)

**OpenToonz (free, open source)**
- Latest version 1.7.1, released May 9, 2023 (no newer release found; Tahoma2D is where active development went) - [Wikipedia: Toonz](https://en.wikipedia.org/wiki/Toonz); [OpenToonz 1.7.1 docs](https://opentoonz.readthedocs.io/en/latest/whats_new.html); [MacUpdater](https://www.macupdater.org/app_updates/appinfo/io.github.opentoonz.OpenToonz/index.html)

**Krita (GPL, free)**
- Frame-by-frame raster animation; since 5.2 it bundles part of FFmpeg (WebM, Matroska, OGG) and can render frames, GIF, AVI, MP4 with an external FFmpeg; video renders cannot keep transparency (rendered black). Manual is at 5.3 - [Krita Render Animation 5.3](https://docs.krita.org/en/reference_manual/render_animation.html); [5.2 manual](https://docs.krita.org/en/reference_manual/render_animation.html?highlight=ffmpeg)

**Papagayo-NG (free, GPL; manual lip-sync timing tool)**
- Latest GitHub release v1.4.0 (date shown only as "January 16"; year not rendered) - [Papagayo-NG releases](https://github.com/morevnaproject-org/papagayo-ng/releases); workflow: type the spoken words, drag them onto the waveform - [repo](https://github.com/morevnaproject-org/papagayo-ng)

**Rhubarb Lip Sync (open source, CLI)**
- Command-line tool that generates 2D mouth animation from audio; macOS/Windows/Linux builds; 2.6k stars - [Rhubarb GitHub](https://github.com/DanielSWolf/rhubarb-lip-sync)
- Latest release 1.14.0 (Apr 3, 2024); before that 1.13.0 (Jun 14, 2023), 1.12.0 (Mar 12, 2023). 1.14 added Spine and After Effects demo projects and macOS fixes. Release notes do not say whether the macOS build is arm64 or Intel (Rosetta) - [Rhubarb releases](https://github.com/DanielSWolf/rhubarb-lip-sync/releases)

**Paid references**
- Cartoon Animator 5: USD 149 - [SelectHub](https://www.selecthub.com/animation-software/moho-vs-cartoon-animator/)
- Moho 14: Debut USD 59.99, Pro USD 399.99, upgrade to Pro 14 USD 119 - [Moho buy](https://moho.lostmarble.com/pages/buy); [animationandvideo.com](https://www.animationandvideo.com/2023/09/moho-14-released-still-best-2d.html)

### Inferences
- Of the Live2D-style free tools, nijigenerate is the only one with recent (2025) releases and first-class agent hooks. Neither Inochi Creator nor nijigenerate showed a 2026 release in what I fetched, so both look slow or stalled; treat nijigenerate 1.0 beta as experimental.
- Live2D FREE fits a one-person creator under the revenue threshold, but the 1280x720 video export cap means a 1080x1920 reel cannot be exported from the editor at full resolution on FREE. The workaround is to render the model in a browser with the Web SDK.

### Gaps
- Inochi Creator and nijigenerate licenses were not confirmed on the fetched pages (Inochi2D is BSD-2 per my prior knowledge; unverified here).
- Live2D Cubism PRO price and trial length: not on the comparison page.
- Krita: bone/mesh deformation and the Python API's animation coverage were not confirmed in fetched docs (the render page covers raster frame animation only).
- Spine trial terms (whether a trial can export) were not checked.
- OpenToonz Apple Silicon native build: not confirmed.
- Papagayo-NG v1.4.0 release year not visible; the 1.4.x line dates from 2017 posts, so the project looks largely stale.
- Cartoon Animator: whether a version 6 exists in 2026 was not checked.

## Q2. Bone/mesh deformation and lip-sync support per app

### Takeaway
Mesh-deform "breathing" motion (Live2D look) comes from Live2D, Inochi2D and nijigenerate. Bones for cutout/walks come from Spine, Synfig (skeleton layer), Godot Skeleton2D, Moho and Cartoon Animator. For audio-driven lip sync, Rhubarb is the key free engine: it is bundled in Tahoma2D, and its output imports into Moho, Spine, OpenToonz and After Effects. Its "phonetic" recognizer is language-independent, which matters for Hindi. Live2D has built-in audio lip sync in the editor and a MotionSync (viseme) plugin in the Web SDK.

### Cited Findings
- Rhubarb offers PocketSphinx (English) and a language-independent phonetic recognizer for other languages; 6 basic mouth shapes A-F plus optional G, H, X; outputs TSV, XML, JSON, DAT; integrations with After Effects, Spine, Vegas, Moho, OpenToonz - [Rhubarb GitHub](https://github.com/DanielSWolf/rhubarb-lip-sync)
- Tahoma2D bundles Rhubarb since 1.2: it analyzes audio and auto-exposes phoneme drawings on frames - [Tahoma2D audio and lip sync docs](https://tahoma2d.readthedocs.io/en/latest/audio_and_lip_synching.html); tutorial [YouTube](https://www.youtube.com/watch?v=itib-Vt9nkI)
- Synfig lip sync goes through Papagayo: the list (.lst) importer takes Papagayo output with PNG phoneme images; "transparent integration" with Papagayo since 2016 - [Synfig Papagayo integration](https://www.synfig.org/2016/02/29/integration-papagayo-lipsync-software/); [Morevna tutorial](https://morevnaproject.org/2016/03/07/creating-lipsync-with-synfig-studio-and-papagayo/); [Synfig wiki Lipsync](https://wiki.synfig.org/Doc:Lipsync)
- Live2D Cubism Editor: Animation menu > Track > "Apply Lip-sync from the Audio File"; needs the model set up under "Settings for Eye Blinking and Lip-sync" - [Live2D editor manual](https://docs.live2d.com/en/cubism-editor-manual/generating-scene-from-audio-file/)
- Live2D Web SDK: volume-based lip sync from WAV; MotionSync plugin converts audio to a viseme time series and blends user-defined mouth shapes; uses CRI LipSync, royalty-free with no CRIWARE logo needed - [Lip-sync from WAV (Web)](https://docs.live2d.com/en/cubism-sdk-tutorials/native-lipsync-from-wav-web/); [MotionSync for Web](https://docs.live2d.com/en/cubism-sdk-manual/cubism-sdk-motionsync-plugin-for-web/); [CRI blog](https://blog.criware.com/index.php/2023/11/17/cri-lipsync-in-live2d-cubism-5-0/)
- nijigenerate adds PathDeformer + Auto Physics (automatic pendulum motion, e.g. hair or dupatta), GridDeformer, welding, depth bones - [nijigenerate releases](https://github.com/nijigenerate/nijigenerate/releases)
- Spine Essential has no meshes; meshes need Professional (USD 369) - [Spine purchase](https://esotericsoftware.com/spine-purchase)
- Godot 4 supports 2D skeletons (Skeleton2D) on cutout sprites with IK - [Godot cutout animation docs](https://docs.godotengine.org/en/stable/tutorials/animation/cutout_animation.html); [Setting up 2D skeletons in Godot 4](https://corymogk.itch.io/crush-crush-flower/devlog/669954/setting-up-2d-skeletons-in-godot-4)

### Inferences
- For Hindi, Rhubarb's phonetic recognizer is the realistic free auto-lip-sync path. Its A-H/X mouth set maps to a small set of mouth PNGs per character, which ChatGPT image grids can produce. Rhubarb JSON is also easy to consume directly in GSAP (swap mouth sprites at cue times), with no rigging app at all.
- Live2D's audio lip sync is volume-based or viseme-based (MotionSync) and is language-agnostic in principle. MotionSync quality on Hindi is untested.

### Gaps
- No source found on Rhubarb phonetic-recognizer accuracy for Hindi specifically.
- Inochi2D/nijigenerate: no built-in audio-to-mouth feature confirmed; their lip sync is normally driven live by face tracking (Inochi Session). Audio-file lip sync would need parameter keyframes generated from Rhubarb output (inference, unverified).

## Q3. Scriptability, CLI render, and export to MP4 or an HTML/GSAP pipeline

### Takeaway
The most agent-friendly paths are: (a) Synfig (XML .sif files an agent can write, plus a `synfig` CLI that renders to PNG or ffmpeg); (b) Godot (text .tscn scenes and AnimationPlayer, `--write-movie` with `--fixed-fps` renders deterministically, though it needs a window/GPU); (c) nijigenerate's `njc` CLI and MCP server, or inochi-agent-tools (CLI/MCP/TS SDK) for Inochi2D rigs; (d) Live2D models rendered in the browser via the Web SDK, which drops straight into an HTML/GSAP pipeline. Spine has a CLI, but it is paid and image/video export needs a windowing system and OpenGL. Tahoma2D/OpenToonz and Papagayo are GUI-first.

### Cited Findings
- Synfig CLI syntax: `synfig [options] file.sif -t <target> -o <out>`, with `--fps`, `--begin-time`, `--end-time`, `--extract-alpha`; example `synfig myanimation.sifz -t ffmpeg -vc mpeg4 -vb 1000 -o myanimation.ogg`; or render PNG sequence and assemble externally - [Synfig CLI syntax](https://wiki.synfig.org/Doc:Synfig_CLI_Syntax); [Render options](https://wiki.synfig.org/Render_options)
- Godot Movie Maker CLI: `godot --path <project> --write-movie output.avi --fixed-fps 30 --resolution 1280x720`; formats OGV (Theora/Vorbis), AVI (MJPEG + PCM, 4 GB cap) and PNG sequence + WAV; convert with `ffmpeg -i input.avi -crf 15 output.mp4` or `ffmpeg -r 60 -i input%08d.png -i input.wav -crf 15 output.mp4`. Docs do not describe headless use; it records the viewport, so a window/GPU is assumed. Audio is written to the file but not heard during capture - [Godot Creating movies](https://docs.godotengine.org/en/stable/tutorials/animation/creating_movies.html)
- nijigenerate v1.0.0-beta1: "API for external programs and AI agents", MCP server interface and `njc` command-line client; video export supported (ffmpeg fixes) - [nijigenerate releases](https://github.com/nijigenerate/nijigenerate/releases)
- inochi-agent-tools: CLI `inochi-agent`, MCP server, TypeScript SDK; semantic paths instead of GUIDs; atomic transactions - [GitHub](https://github.com/MohamedXIV/inochi-agent-tools)
- Inochi Creator 0.8.0 added video export in the animation editor - [Inochi Creator releases](https://github.com/Inochi2D/inochi-creator/releases)
- Spine CLI can export, import and pack atlases; "most CLI parameters can be used headless", but "to export images or video an OS windowing system and OpenGL are required" - [Spine CLI](https://en.esotericsoftware.com/spine-command-line-interface)
- Live2D Web SDK (CubismWebFramework) renders models in the browser; lip sync from WAV and MotionSync plugin exist for Web - [CubismWebFramework](https://github.com/Live2D/CubismWebFramework); [Live2D lip-sync SDK manual](https://docs.live2d.com/en/cubism-sdk-manual/lipsync/)
- Live2D editor video export on FREE is capped at 1280x720; PRO up to 9.4 MP (macOS up to 4096x2304) - [Live2D comparison](https://www.live2d.com/en/cubism/comparison/)
- DragonBonesJS runtime exists for web playback, but the editor needed to author new rigs is unavailable - [DragonBonesJS](https://github.com/DragonBones/DragonBonesJS); [issue #26](https://github.com/DragonBones/dragonbones.github.io/issues/26)
- Rhubarb is itself a CLI (audio in, JSON/TSV out) - [Rhubarb GitHub](https://github.com/DanielSWolf/rhubarb-lip-sync)
- Krita renders animation to frames or video via bundled/external FFmpeg, but no transparency in video - [Krita Render Animation](https://docs.krita.org/en/reference_manual/render_animation.html)

### Inferences
- HTML/GSAP fit, best to worst: (1) Rhubarb JSON + layered PNGs animated directly in GSAP (no rigging app; blinks, idle bob, head tilt and gestures as transforms; walking limited to cutout-style swings). (2) Live2D model in the browser via the Web SDK, with parameters driven by a timeline (FREE editor limits of 100 meshes and 30 params are enough for a simple family character). (3) Inochi2D has a web runtime only if a JS/WebGL port exists (not verified). (4) Godot/Synfig render MP4 or PNG sequences that could be layered as video in HyperFrames.
- Synfig is the most transparent to an agent: the .sif format is plain XML, and bones/skeleton layers and waypoints can be written as text, then rendered by the CLI. The quality ceiling for vector-traced art is modest, and imported PNG layers deform only via the skeleton deformation layer.
- Godot is fully text-driven (.tscn/.tres) and deterministic with `--fixed-fps`, so an agent can author an AnimationPlayer track from Rhubarb cues. It needs a GUI session on the Mac (fine locally).
- Agent hooks in nijigenerate and inochi-agent-tools are new and thinly used (0 stars on inochi-agent-tools), so expect breakage. Rigging a mesh puppet well still needs artistic judgment (mesh density, deformer ranges) that an agent may do poorly.

### Gaps
- Could not confirm whether Godot 4.x added true headless (`--headless`) Movie Maker support; docs imply not.
- Synfig 1.5 Python plugin API details (plugins run on the .sif file, e.g. the Lottie exporter) were not fetched this session.
- Tahoma2D/OpenToonz scripting: OpenToonz has a JS-like script console and a command-line renderer (tcomposer), per prior knowledge; not verified here.
- Whether Live2D's editor can batch-export via CLI: not found.

## Q4. Apple Silicon, learning curve, quality ceiling and risks

### Takeaway
Apple Silicon is confirmed for Tahoma2D 1.6.2 and nijigenerate (arm64). Godot and Synfig ship macOS builds (arm64 status not re-checked). Inochi Creator's macOS arm64 build was not confirmed. The highest quality ceiling per unit of effort for "Indian family cartoon" talking heads is a Live2D-style mesh rig (Live2D FREE or nijigenerate), but rigging costs roughly hours to days per character and is hard to automate. The cheapest, most automatable path is layered PNG cutout plus Rhubarb mouth swaps, done in GSAP or Godot.

### Cited Findings
- Tahoma2D 1.6.2: macOS 15 ARM and Intel builds - [Tahoma2D 1.6.2](https://github.com/tahoma2d/tahoma2d/releases/tag/v1.6.2)
- nijigenerate: macOS arm64 builds for v0.9.x and v1.0 alpha/beta - [nijigenerate releases](https://github.com/nijigenerate/nijigenerate/releases)
- Inochi Creator release page did not document an Apple Silicon build - [Inochi Creator releases](https://github.com/Inochi2D/inochi-creator/releases)
- Rhubarb risk: last release Apr 2024, so it is slow-moving; it still works as a standalone CLI, and the phonetic recognizer is the only path for Hindi - [Rhubarb releases](https://github.com/DanielSWolf/rhubarb-lip-sync/releases)
- Inochi2D ecosystem risk: 0.9 will break the file format; nijigenerate forked specifically to stay on 0.8 - [seagetch on X](https://x.com/seagetch/status/1818787548879262010)
- DragonBones risk: editor abandoned - [issue #26](https://github.com/DragonBones/dragonbones.github.io/issues/26)
- Live2D risk: commercial use on FREE only below 10 million yen annual revenue for the whole business; FREE video export 720p - [Live2D comparison](https://www.live2d.com/en/cubism/comparison/); [Live2D help](https://help.live2d.com/en/license/license_24/)
- Spine CLI image/video export needs a windowing system and OpenGL - [Spine CLI](https://en.esotericsoftware.com/spine-command-line-interface)
- Godot Movie Maker needs the project to run and record the viewport (no documented headless mode) - [Godot Creating movies](https://docs.godotengine.org/en/stable/tutorials/animation/creating_movies.html)

### Inferences (summary table; ratings are my judgment from the findings above)

| App | Cost | Last activity | Deform | Lip sync | Agent/CLI | Output | Fit here |
|---|---|---|---|---|---|---|---|
| Rhubarb (helper) | Free OSS | 1.14.0 Apr 2024 (slow but working) | n/a | auto, phonetic for Hindi | CLI | JSON/TSV | High (feeds any path) |
| GSAP/HyperFrames + PNG layers (no app) | Free | n/a | transforms only | via Rhubarb JSON | full | MP4 via existing pipeline | High, lowest risk |
| nijigenerate | Free OSS | v1.0 beta2 Jun 2025 | mesh, path, grid, physics | none built in (inferred) | njc CLI + MCP | video export | Medium, experimental |
| Inochi Creator + inochi-agent-tools | Free OSS | 0.8.6 Sep 2024; tools 2026 | mesh | none built in | CLI/MCP/TS (third-party) | video export | Medium-low, stalled core |
| Live2D Cubism FREE | Free under revenue cap | active | mesh, best-in-class | audio lip sync in editor; MotionSync on web | Web SDK (JS) | 720p video on FREE; browser render | Medium-high for quality; proprietary |
| Godot 4 | Free OSS (MIT) | active | Skeleton2D bones, Polygon2D | via Rhubarb data | text scenes + `--write-movie` | AVI/OGV/PNG seq, then ffmpeg | Medium-high |
| Synfig | Free GPL | 1.5.5 dev Mar 2026 | skeleton layer, bones | Papagayo .lst import | XML + `synfig` CLI | PNG/ffmpeg | Medium |
| Tahoma2D / OpenToonz | Free OSS | Tahoma 1.6.3 2026; OpenToonz 1.7.1 May 2023 | limited (cutout, plastic tool) | Rhubarb bundled | GUI-first | video | Low-medium for agents |
| Krita | Free GPL | manual at 5.3 | none found (frame-by-frame) | none | Python API (scope unverified) | frames/MP4 via FFmpeg | Low (no rig) |
| Papagayo-NG | Free | stale | n/a | manual word alignment | GUI | .dat/.lst | Low (Rhubarb supersedes) |
| DragonBones | Free | editor dead | bones, mesh | none | runtime only | JS runtime | Avoid |
| Spine | USD 69 / 369 | active | bones; mesh on Pro | Rhubarb import | CLI (needs GL) | web runtimes, video | Reference only |
| Moho | USD 60 / 400 | v14 | smart bones | Papagayo/Rhubarb import | Lua scripting | video | Reference only |
| Cartoon Animator 5 | USD 149 | - | bones, auto lip sync | built-in | GUI | video | Reference only |

- Per-character effort: PNG cutout with mouth set and blink frames is the cheapest (art is the main cost). A Live2D/Inochi mesh rig takes hours to days even for skilled riggers (general community knowledge; no source fetched). This matters because each new ChatGPT art pose may need new layers.
- Main art risk: ChatGPT-image art comes flattened. Any rig needs separate layers (head, eyes open/closed, mouths A-H, arms), which have to be generated or cut out consistently across generations.

### Gaps
- No 2026 YouTube review comparing these tools head to head was fetched.
- Synfig, Godot and Inochi Creator Apple Silicon native builds were not re-verified this session.
- Moho version in 2026 (whether 15 exists) and its Lua scripting depth were not checked; Moho listed at 14.
