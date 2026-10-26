# The 3D route to anime-style walking: toon-shaded 3D character + ready-made motion or mocap

Scope: a 3D model of a 2D-looking character, rigged, driven by library walks or mocap, rendered with cel/toon shading. Researched 2026-10-24. Budget was about 15 web calls, so several points are marked as gaps or as my own inference. Local context: `lab/blender-anime` holds only a multiplane camera test (2D layers, `src/s6a-*.png`), not a 3D character, so this route has not been tried in the repo yet.

## 1. Making the 3D character (VRoid, Blender modelling, image-to-3D)

### Takeaway
VRoid Studio is the only free path that gives a rig-ready anime body in hours; its output is generic "VTuber anime" and matching our exact lead (ringer tee with mustard collar, flip-flops, gold/brown heterochromia) means custom textures and some Blender edits. Image-to-3D models (TRELLIS, Hunyuan3D, etc.) produce messy, dense meshes that need retopology before rigging, so they are a reference or prop source, not a character source.

### Cited Findings
- VRoid Studio is a free tool for making textured, animated anime avatars; you need the VRM importer add-on to bring them into Blender. [GameFromScratch](https://gamefromscratch.com/easy-anime-character-creation-with-vroid-studio-and-blender/)
- VRoid's license allows "Selling video games and other products featuring characters created with VRoid Studio". [GameFromScratch](https://gamefromscratch.com/easy-anime-character-creation-with-vroid-studio-and-blender/)
- Eye colour can reportedly be set independently for left and right eyes in VRoid ("allowing for easy reproduction of odd eyes"), and custom iris PNGs can be imported into the iris layer. This is a texture seller's product text, not VRoid docs. [BOOTH listing](https://booth.pm/en/items/3109148)
- Typical pipeline: VRoid VRM export, import into Blender with a VRM importer, rig cleanup (CATS was used in one guide, pinned to old versions Blender 2.91 / CATS 0.18 for compatibility), Mixamo for animation. [Medium, Connor](https://connorgamedev.medium.com/how-to-import-models-from-vroid-into-unity-along-with-mixamo-animations-919cef6a3581)
- Bone naming is the usual snag: renaming add-ons only handle VRoid's naming conventions, other armatures must be remapped to Mixamo names by hand. [BlenderArtists thread](https://blenderartists.org/t/first-time-actually-3d-modeling-a-character/1620773?page=2)
- TRELLIS.2 output topology is "often messy", and "you will still need to perform retopology to make the mesh usable for skeletal animation" (single reviewer). [AI Indigo review](https://aiindigo.com/blog/trellis-2-review-a-practical-look-at-microsoft-s-open-source-3d-engine)
- Reallusion's own Hunyuan3D tutorial says AI-generated mesh is "often dense, irregular, and not animation-friendly"; its fix is to use the AI model only as a design reference and rebuild on a clean base mesh (Character Creator, paid), with AccuRIG auto-rigging. [Reallusion Magazine](https://magazine.reallusion.com/post_tag/vr/page/15/)
- Research (SCA 2024, Stanford / Karen Liu group) generates the character in an A-pose from a single image specifically because A-pose reduces geometry artifacts and makes automatic rigging work. [Eurographics paper](https://diglib.eg.org/bitstream/handle/10.1111/cgf15177/v43i8_cgf15177.pdf)
- Tripo's free plan is stated by the vendor as 200 credits/month and includes auto-rigging and a retopology step; Meshy also offers browser auto-rig + preset motions (vendor claims, checked by a third party 2026-09-20, not reproduced). [Cinevva guide](https://app.cinevva.com/guides/free-character-animations-rigging)
- Blender MCP's `generate_3d` (available in this environment) makes "one new textured model from text or an image, 1-3 minutes, may cost the user a credit"; it is one object, not a rigged character. (Tool's own server instructions in this session.)

### Inferences
- For our lead, the realistic free build is: VRoid base body + VRoid hair editor for the black messy hair, then in Blender: model/adjust the ringer tee collar and sleeve bands (or paint them onto VRoid's tee texture), shorts, and simple flip-flop meshes (VRoid's footwear presets lean shoes/boots; flip-flops with visible toes likely need a hand-made foot and sandal). Heterochromia is the easiest part (two iris textures).
- Expect the VRoid face to read as "VRoid default" unless the face, eye shape and hair are pushed hard; the brand rule (an ORIGINAL iconic character) makes this a real risk.
- Image-to-3D (TRELLIS/Hunyuan3D/TripoSR/SF3D) from our ChatGPT lead art in A-pose could serve as a sculpt/turnaround reference, but expect a re-topo + re-rig day before it walks; flip-flop toes, collar and hair spikes are exactly the fine shapes these models smear.
- Pure Blender modelling from scratch of an anime character is the highest quality but is a multi-week learning project for a beginner (see section 4).

### Gaps
- Could not fetch the official VRoid Studio page (403): exact list of outfit/hair features, macOS support and current version not verified from primary source.
- No head-to-head test of TRELLIS vs Hunyuan3D 2.x vs TripoSR vs Stable Fast 3D on anime characters found; no source on running them on a 16 GB Apple Silicon Mac (most need CUDA; this is my expectation, unverified).

## 2. Rigging and motion (Mixamo, Rokoko, Cascadeur, Rigify/ARP, ActorCore, video mocap)

### Takeaway
Mixamo is still free in late 2026 but in maintenance mode with no official 2026 statement, so treat it as useful but fragile. Free mocap exists (Rokoko Vision free tier with tiny monthly seconds, FreeMoCap open source with webcams), but Cascadeur's free tier cannot export FBX and is non-commercial, so it fails our rules for a posted reel.

### Cited Findings
- Mixamo: free with an Adobe ID, no Creative Cloud needed; humanoid bipeds only; royalty-free in personal, commercial and nonprofit projects (guide updated September 2026; vendor sells competing tools). [Cinevva guide](https://app.cinevva.com/guides/free-character-animations-rigging)
- Adobe's 2022 FAQ: free "during a limited technology preview" for unlimited commercial or non-commercial use; the one forbidden research use is training ML models; an August 2026 forum question about whether it still holds got no official reply. [Adobe community FAQ](https://community.adobe.com/t5/mixamo-discussions/mixamo-faq-licensing-royalties-ownership-eula-and-tos/m-p/13234775)
- A third-party guide reports a multi-day outage in June 2025 and that Adobe support reportedly told some users it was no longer supported; no shutdown date announced. [Cinevva Mixamo to Blender 2026](https://app.cinevva.com/guides/mixamo-to-blender-2026)
- Free alternatives: Quaternius UAL (CC0 motion library for humanoid rigs, may need retargeting), Kenney (CC0), AccuRIG (Reallusion, free desktop auto-rig with FBX/USD export; ActorCore motions sold separately). [Cinevva guide](https://app.cinevva.com/guides/free-character-animations-rigging)
- Cascadeur official plans: Free = non-commercial only, export only to proprietary CASC (no FBX/DAE), 300 frames and 120 joints per scene. Indie = $19/mo or $96/yr, commercial if revenue under $100k, exports FBX/GLTF/USD. Pro $49/mo. [Cascadeur plans](https://cascadeur.com/plans)
- Rokoko Studio "Starter" is free forever and includes 30 seconds of Vision AI video-to-motion per month (English pricing page); the Korean page instead says free recordings under 15 s; dual-camera Vision is paid (Plus about $240/yr). Sources conflict. [Rokoko pricing](https://rokoko.com/pricing/); [Rokoko KO pricing](https://www.rokoko.com/ko/pricing); [Rokoko Vision blog](https://www.rokoko.com/insights/introducing-rokoko-vision-elevate-your-motion-capture-with-dual-camera-precision)
- FreeMoCap: open source (AGPL-3.0), markerless, ordinary webcams, `pip install freemocap`, Python 3.10-3.12, MediaPipe BlazePose 33 landmarks, runs on CPU, multi-camera more accurate than single; Blender integration exists. [Menon Lab guide](https://themenonlab.blog/blog/freemocap-open-source-motion-capture); [CG Channel 2021](https://www.cgchannel.com/2021/07/the-freemocap-project-markerless-mocap-for-under-100); [SourceForge mirror](https://sourceforge.net/projects/the-freemocap-project.mirror/)
- Studio Wrong (Japan, small indie anime team) animates in Blender with Auto-Rig Pro (paid add-on). [80.lv](https://80.lv/articles/this-japanese-studio-is-making-an-indie-3d-anime-with-blender/)
- Looping a Mixamo walk in Blender: repeat the action as NLA strips and keyframe the root forward along Y, smooth in Graph Editor. [Chaindesk summary of tutorial](https://chaindesk.ai/tools/youtube-summarizer/how-to-repeat-mixamo-walk-run-cycle-in-blender-lJB7jXPyxm8)

### Inferences
- Rule fit: Mixamo (free, Adobe ID login = a side effect Sourabh must approve), Rokoko Starter (login, tiny quota), FreeMoCap (fully open source, best rule fit), Blender Rigify (built-in, free). Cascadeur Free is out for posted reels (non-commercial, no FBX). Auto-Rig Pro, ActorCore, Move.ai paid tiers are out.
- A walk is the easiest motion of all: Mixamo has many walk variants (casual, sad, swagger), and Sourabh could act a specific walk to one webcam/phone video for FreeMoCap or Rokoko Vision. Single-camera mocap of feet is jittery (foot sliding), which matters for a "start on the feet" shot.
- Library walks are generic "game" walks; anime walks are usually more posed and exaggerated, so expect to hand-edit key poses anyway.

### Gaps
- Move.ai free tier, ActorCore free tier, VSeeFace/Warudo (VRM puppeteering, face only) not researched in depth for lack of calls.
- No current (2026) official FreeMoCap Blender add-on documentation retrieved.

## 3. The anime look (toon shading, lines, Guilty Gear Xrd technique, Goo Engine, reading as 2D)

### Takeaway
Blender Eevee can do convincing cel shading for free (Shader to RGB + constant Color Ramp, Line Art or inverted-hull outlines), but what makes 3D read as 2D is art direction: edited normals for clean face shadows, held key poses with stepped timing, no motion blur. Guilty Gear Xrd is the reference: "eliminate anything that reads as 3D" with hand fixes everywhere, which is labour-heavy.

### Cited Findings
- Xrd GDC 2015 talk "GuiltyGearXrd's Art Style: The X Factor Between 2D and 3D" by Junya Motomura (Arc System Works); goal was rebuilding a 2D fighter in full 3D. [GDC Vault](https://gdcvault.com/play/1022031/GuiltyGearXrd-s-Art-Style-The); [Arc System Works](https://www.arcsystemworks.com/guilty-gear-xrd-art-talk-at-game-developers-conference-2015/)
- Team "shunned mathematical accuracy to create perfectly consistent cel shading"; talk covers normals editing; vertex colours drive the shader so areas like under the chin stay shadowed consistently; limited animation means "a set of finely crafted poses which describe the action" (commenter summary); frame-hold timing is an artistic choice an algorithm can't easily replicate. Blender equivalents suggested: Normal Edit modifier + vertex groups, constant Color Ramp, Freestyle. [BlenderNation](https://www.blendernation.com/2015/07/26/junya-c-motomura-behind-the-scenes-of-guilty-gear-xrd/)
- Arc System Works has used inverted-hull outlines across its fighting games since Xrd; a Motomura lecture covers basics and special Xrd variants; some lines are drawn in textures. [ASW Academy slides](https://docswell.com/s/ASW_Academy/5LVY67-GG-Toonline-Eng); [Unity forum](https://discussions.unity.com/t/toon-outline-for-selected-edges-in-vr/858814)
- Free tutorial: anime face shading in Blender 4.0 by editing normals via Data Transfer modifiers, including fixing shading during animation. [BlenderNation Bazaar](https://bazaar.blendernation.com/listing/perfect-anime-toon-shading-in-blender-4-0/)
- Eevee toon: Shader to RGB node then Color Ramp set to Constant; Grease Pencil Line Art modifier for outlines (adjust thickness, enable material borders). Line Art computes from the camera view only. [VideoHighlight summary](https://videohighlight.com/v/UlXBPxUpS8g); [BlenderNation 2025](https://www.blendernation.com/2025/10/26/how-to-create-a-hand-painted-look-in-blender/); [BlenderNation 2018](https://www.blendernation.com/2018/11/15/eevee-toon-shader-and-grease-pencil-introduction/); [BlenderNation outline techniques](https://www.blendernation.com/2023/09/12/10-outline-techniques-i-wish-i-knew-sooner/)
- Goo Engine (DillonGoo Studios' Blender fork for anime, light groups, custom NPR nodes in Eevee): source free on GitHub and compilable; prebuilt binaries via Patreon (about £4.50/mo, may be dated). [CG Channel](https://www.cgchannel.com/2024/12/check-out-blenders-experimental-non-photorealistic-rendering-build/); [GameFromScratch](https://gamefromscratch.com/goo-engine-blender-for-anime/)
- Official Blender NPR project started July 2024 with DillonGoo; Blender's 2026 roadmap lists NPR among planned projects across 5.1-5.3; no confirmed shipped NPR feature list found. [Blender NPR design #120403](https://projects.blender.org/blender/blender/issues/120403); [CG Channel Feb 2026](https://www.cgchannel.com/?p=173834)
- Funny Legs (solo YouTube show, 3D made to look like old 2D cartoons in Blender): colour rigging, no lights in the scene, mixing 3D with Grease Pencil. [Blender Conference 2025](https://conference.blender.org/2025/presentations/4020/)

### Inferences
- "Make 3D read as 2D" checklist (synthesised from the above, partly my own): Constant interpolation or a Stepped F-curve modifier so motion lands on 2s/3s at 24 fps; hold key poses; no motion blur; flat/unlit or 1-2 tone ramp; normals transferred from a sphere onto the face so the nose/cheek shadows don't flicker; outlines (inverted hull is cheaper and more controllable than Line Art per frame); avoid smooth orbiting cameras at 24 fps on 1s.
- MToon (the VRM shader) imports with VRoid models and already looks anime; reshading in Blender is optional for a first test.
- Matching our 2D ChatGPT art exactly (line weight, painted shading, background style) is unlikely; a 3D walk shot will look like a different show unless the whole reel moves to 3D.

### Gaps
- Could not open Motomura's Xrd PDF (connection refused), so exact numbers (frames held, poly counts) are missing.

## 4. Time, skill and render cost for a beginner-to-intermediate solo creator (5 s walk, feet-to-face tilt)

### Takeaway
No source gives a measured hour count. Order of magnitude (my inference): first VRoid-based character matched to our design 1-3 days; rig + Mixamo walk + toon shade + camera + render of the first 5 s shot another 1-2 days including learning; render itself is minutes in Eevee. A one-person 3D-made-to-look-2D show (Funny Legs) ships about 1 minute every 2-3 weeks.

### Cited Findings
- Funny Legs: one person, modelling to render, ~1 minute episode every 2-3 weeks. [Blender Conference 2025](https://conference.blender.org/2025/presentations/4020/)
- Motomura himself found adding "holes" (held frames) to each animation "really time consuming". [BlenderNation](https://www.blendernation.com/2015/07/26/junya-c-motomura-behind-the-scenes-of-guilty-gear-xrd/)
- Eevee on Apple Silicon: an M1 MacBook Air rendered a 4K creature frame in ~1.85 s (second run); heavy scenes on a 16 GB M1 Mac mini took ~2-3 min per 4K frame; Cycles 1080p on M1 about 45 min per image. [BlenderArtists Eevee vs Cycles](https://blenderartists.org/t/eevee-vs-cycles-cpu-rendering-comparison-on-a-mac/1275653); [BlenderArtists M3 thread](https://blenderartists.org/t/mac-m3-hardware-accelerated-rt-part-1/1264658?page=482)

### Inferences
- 5 s at 24 fps = 120 frames (60 unique if on twos). At 1080x1920 Eevee toon with one character and a simple set, expect roughly 1-5 s per frame on a 16 GB M-series Mac, i.e. 2-10 minutes for the shot (estimate scaled from the 4K numbers; must be tested). Line Art adds cost per frame.
- The camera move (start on flip-flops, tilt up to face) is trivial in 3D: one camera, two keyframes, and a tracking constraint; this is where 3D beats drawing most.
- Hard parts for a beginner: VRM-to-Mixamo bone mapping, foot sliding when looping walks, hair/cloth physics (VRoid spring bones don't run in Blender by default), and the face shading clean-up.

### Gaps
- No measured end-to-end time for this exact task from any source; no Apple Silicon Eevee benchmark for a toon character at 1080p vertical.

## 5. Examples and reception (does it look cheap?)

### Takeaway
Small teams and solo creators do ship 3D-anime looks from Blender (Studio Wrong, CGDASH, Funny Legs, DillonGoo's own series), but no source was found measuring audience reception of VRoid-based anime shorts; the "looks cheap/VTuber" critique is plausible but unsourced.

### Cited Findings
- Studio Wrong (Japanese indie team) making a 3D anime in Blender with Auto-Rig Pro; WIP demos only. [80.lv](https://80.lv/articles/this-japanese-studio-is-making-an-indie-3d-anime-with-blender/)
- CGDASH (Virendra Kumar, Indian creator) makes anime-style cel-shaded 3D sequences in stock Blender without plugins and posts tutorials. [80.lv](https://80.lv/articles/anime-style-non-photorealistic-3d-renders-set-up-with-blender/)
- Goo Engine was built for DillonGoo Studios' own online anime series. [CG Channel](https://www.cgchannel.com/2024/12/check-out-blenders-experimental-non-photorealistic-rendering-build/)
- A commenter notes it is hard to find anime-look tutorials "because everyone seems focused on photo-realism". [CG Cookie comment](https://cgcookie.com/comments/296363/replies/new)

### Inferences
- The "cheap" read usually comes from: default VRoid faces, 3D walks on 1s with floaty interpolation, and Mixamo walks that look like games. Animating on twos with posed keys and hand-fixed face shadows is what separates Xrd-like results from VTuber-like ones.

### Gaps
- No Reddit/YouTube reception data found (searches returned tutorials only). No Instagram reel examples of VRoid-based Hindi or Indian story channels found.

## 6. Reuse: new actions and new camera angles vs drawing

### Takeaway
Reuse is the main reason to take the 3D route: once a character is rigged, a new walk/run/sit/turn from a library or mocap is minutes to hours, and any camera angle is free, whereas every new angle in 2D (or every ChatGPT panel) is a new drawing with drift risk.

### Cited Findings
- Mixamo's library covers humanoid bipeds and applies to any auto-rigged humanoid; Quaternius UAL is a CC0 library for existing humanoid rigs. [Cinevva guide](https://app.cinevva.com/guides/free-character-animations-rigging)
- Xrd's approach: the computer does the 3D, artists keep control of style ("get the computer to do what its good at (3D), and give the artists all the control over the style", commenter summary). [BlenderNation](https://www.blendernation.com/2015/07/26/junya-c-motomura-behind-the-scenes-of-guilty-gear-xrd/)

### Inferences
- Per new action after the first build: download/retarget a library motion ~15-60 min, plus pose clean-up and stepping 1-3 h for a hero shot. New camera angle: minutes. Expressions and lip flap need shape keys (VRoid ships some face blendshapes; my belief, not verified this session).
- Continuity (same outfit, same face every shot) is guaranteed in 3D, which directly addresses this project's recurring problem of costume and hand drift in generated panels (see memory notes on hands and continuity).
- Main trade-off: the 3D lead will not look identical to the ChatGPT-drawn lead; mixing the two in one reel will show a style jump.

### Gaps
- No sourced timing comparison between 3D reuse and 2D drawing per shot.
