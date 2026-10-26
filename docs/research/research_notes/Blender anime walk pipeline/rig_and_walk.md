# Rigging and walk-cycle animation in Blender for a stylized anime lead (research notes, 2026-10-24)

Context: slim 19-year-old anime boy (tee, shorts, flip-flops), built by bpy scripts in ~/Desktop/blender-experiments (face rig work exists in learning/face-rig: shape keys, blink, visemes, jaw bone; no body armature or walk exists yet there). Blender 5.2, 16 GB Apple Silicon, driven live through the Blender MCP addon. Free tools only.

Note on sourcing: 15+ searches/fetches. Several primary pages (docs.blender.org Rigify "latest", extensions.blender.org, classcentral) returned 404/403, so some points rest on secondary pages or on general Blender knowledge. Anything not backed by a fetched source is placed under Inferences and labelled as such.

## 1. Rigging options and which is fastest for a script-driven solo creator

### Takeaway
Rigify (bundled, free) is the right default: a human metarig is fitted to the body, Generate builds an IK/FK rig with foot-roll controls, and both steps plus automatic weights can be driven from bpy. Mixamo still works (free, Adobe ID) and is the fastest way to get a walk without animating, but its rig is game-style (no foot roll, no IK) and its Blender add-ons lag behind Blender 5.x, so it is better used as a motion source retargeted onto Rigify.

### Cited Findings
- Rigify is still bundled with Blender: it was removed during the 4.2 extensions migration and then restored as a core add-on before 4.2 shipped; the current manual says "This add-on is bundled with Blender." — [Blender manual PR #104852](https://projects.blender.org/blender/blender-manual/pulls/104852); [Blender manual, Rigify](https://docs.blender.org/manual/en/latest/addons/rigging/rigify)
- The 4.3+ manual refers to an "Enable Extension" checkbox for Rigify (UI wording changed after 4.2). — [Blender manual 4.3 Rigify](https://docs.blender.org/manual/en/4.3/addons/rigging/rigify/index.html)
- Rigify's generate operator is `pose.rigify_generate`; its poll requires the active object to be a metarig armature, so a script must make the metarig active first. — [Blender dev commit](https://developer.blender.org/rBA3423174b37a0784dc12035ff3f2fb536835099e1)
- Without a set name the output armature is "rig" plus a `rig_ui.py` text; regenerating overwrites the rig "retaining all your modifiers and constraints", but both rig and metarig must be visible when regenerating. Rigify can also run a post-generation text-block script with the generated rig active. — [Blender manual, Rigify basics (3.0)](https://docs.blender.org/manual/ja/3.0/addons/rigging/rigify/basics.html)
- Rigify foot controls: a Blender Artists user recommended Rigify's foot controls as easy to work with for walk cycles. — [BlenderArtists: easiest walkcycle](https://blenderartists.org/t/easiest-way-to-make-a-walkcycle-in-blender/510809)
- Classic Rigify workflow (generate rig, parent mesh with automatic weights, key in Dope Sheet) is documented in a Tuts+ walk-cycle tutorial. — [Tuts+ Rigify walk cycle](https://design.tutsplus.com/tutorials/create-an-animation-walk-cycle-in-blender-using-rigify--cg-17812)
- Mixamo in 2026: still free with an Adobe ID, no Creative Cloud subscription needed; not available to Enterprise/Federated IDs or China country-code accounts; Adobe treats it as a legacy service with no announced shutdown (guide updated September 2026, quoting Adobe's FAQ last updated 2021). — [Cinevva: Mixamo to Blender 2026](https://app.cinevva.com/guides/mixamo-to-blender-2026)
- Mixamo is in maintenance mode, no feature update in years (vendor blogs, i.e. competitors, so treat framing with caution). — [Sorceress blog](https://sorceress.games/blog/mixamo-alternative-auto-rig-3d-characters-in-the-browser); [Cinevva alternatives guide](https://app.cinevva.com/guides/free-character-animations-rigging)
- Mixamo licence: free "for unlimited commercial or non commercial use", no royalties (2022 Adobe community FAQ; current terms not re-verified). — [Adobe community Mixamo FAQ](https://community.adobe.com/t5/mixamo-discussions/mixamo-faq-licensing-royalties-ownership-eula-and-tos/m-p/13234775)
- Blender add-on compatibility: Adobe's own Mixamo add-on was built for Blender 3.6 and broke on 4.0 bone collections; the community "Mixamo Rig" extension (v1.2.2, April 2026) lists 4.2 LTS and marks 5.5+ unsupported; "Import Mixamo - Root Motion" marks 5.1+ unsupported; plain FBX import works on every version and 5.0 made the C++ FBX importer default. — [Cinevva: Mixamo to Blender 2026](https://app.cinevva.com/guides/mixamo-to-blender-2026)
- Auto-Rig Pro (paid, note only): Remap retargeting is in the Full edition, about $50. — [Cinevva: Mixamo to Blender 2026](https://app.cinevva.com/guides/mixamo-to-blender-2026)
- Blender 5.0 rigging changes: new Geometry Attribute constraint; bone Custom Shape options "Affect Gizmo" and "Use As Pivot"; bone hide and select state moved to pose bones (Python API break, select/hide now on `object.pose.bones`); Copy Global Transform is now built in (its properties moved to `scene.tool_settings`); drivers created via Python get two keyframes instead of an F-curve modifier; shape-key list multi-select and "Make Basis". — [Blender 5.0 release notes, animation & rigging](https://developer.blender.org/docs/release_notes/5.0/animation_rigging/); API break detail — [Cinevva Blender 5 for game artists](https://app.cinevva.com/guides/blender-5-for-game-artists)
- Blender 5.1: action evaluation more than 2x faster in some cases, shape-key evaluation 300%+ faster on complex meshes; new operator to replace actions across multiple objects; Gaussian Smooth F-curve modifier (non-destructive smoothing); improved weight-paint selection; shape key "Apply to Basis". — [Linuxiac 5.1](https://linuxiac.com/blender-5-1-3d-creation-software-released/); [Digital Production 5.1 beta](https://digitalproduction.com/2026/02/10/blender-5-1-beta-improves-performance-workflow-and-compositing/)
- Royal Skies released two free IK/FK rigs (Blenda and Blendo) with a rigging course including corrective-shape drivers. — [dartanbeck.com Royal Skies](https://www.dartanbeck.com/blender-zone/royal-skies-llc)

### Inferences
- (General Blender knowledge, not re-verified on a 5.2 page) The full Rigify path is scriptable: `bpy.ops.object.armature_human_metarig_add()` adds the human metarig; bone heads/tails can be set in edit mode from landmark coordinates of our scripted mesh (ankle, knee, hip, shoulder, wrist, neck, head); `bpy.ops.pose.rigify_generate()` builds the rig; `bpy.ops.object.parent_set(type='ARMATURE_AUTO')` with mesh then rig selected does automatic (bone heat) weights. Our own scripted proportions make landmark placement deterministic, which is a big advantage over hand-fitting.
- Automatic weights are usually fine for a slim body but need hand fixes at armpits, crotch, and where tee sleeves and shorts sit; bone-heat can fail ("failed to find solution") on non-manifold or overlapping meshes, so clothes and body should be either joined clean or weighted separately by Data Transfer from the body. Flip-flops are best parented rigidly to the foot/toe deform bones.
- Existing face rig: the jaw bone and shape keys can be kept by making the face jaw bone a child of Rigify's head (DEF/ORG head) after generation, or by adding it to the metarig as a "basic.super_copy" bone so regeneration keeps it. Rigify's own face (super_face / new face rig) is not needed since the face rig exists.
- Blender 5.0's pose-bone select/hide API break means any rig-UI or selection scripts copied from 4.x tutorials must be updated; Rigify itself ships updated with Blender.
- Fastest overall for this project: Rigify metarig fitted by script (about 1 to 2 h of scripting the first time, minutes after) beats uploading to Mixamo every time the mesh changes, and gives foot roll and IK needed for planted feet.

### Gaps
- Could not fetch the current (5.x) Rigify manual page or a Blender 5.2 release-notes page; no confirmation of Rigify changes in 5.1/5.2.
- No source found confirming that `parent_set(type='ARMATURE_AUTO')` and `rigify_generate` run without issue through an MCP/live-session context in 5.2 (they should; test needed).
- Mixamo's current licence text was not re-read on an Adobe page dated 2026.

## 2. Walk cycle in Blender (keys, cycling, in place vs moving, foot sliding, NLA, variations) and tutorials

### Takeaway
Pose the classic four key poses per step (contact, down, passing, up) on IK feet and the torso, mirror for the second step, make the action cyclic, and move the character forward by animating the torso/root at a constant rate equal to stride length per step so IK feet stay planted. Store each walk (normal, sad, happy) as its own action and reuse it through NLA strips. Free tutorials exist from Joey Carlino, SouthernShotty, PIXXO 3D and others; Blender Studio's classic walk lesson is behind the membership.

### Cited Findings
- Blender Studio "09. Walk in the Park" (Pablo Vazquez, Character Animation DVD 2008), 16 min, CC-BY but requires Blender Studio membership (EUR 11.50/month). Comments: one user reports Rigify right-foot IK not rotating and foot roll failing; another advises animating the torso bone to move the body forward because IK feet stay in place while the torso moves. — [Blender Studio](https://studio.blender.org/training/character-animation/57486c3ac379cf184a2c8b1d)
- Joey Carlino, "Easy Walk Cycle, Character Animation with Blender", free on YouTube, about 41 to 42 min: key poses, Graph Editor, looping, and making the character actually move forward; Carlino's write-up says it covers keeping feet from slipping. — [BlenderNation Bazaar listing](https://bazaar.blendernation.com/listing/easy-walk-cycle-character-animation-with-blender/); [BlenderNation post](https://www.blendernation.com/2021/11/24/how-to-create-an-easy-walk-cycle/); [Class Central](https://www.classcentral.com/course/youtube-easy-walk-cycle-character-animation-with-blender-133446)
- SouthernShotty, "Simple Character Walk Cycle - Blender 3D Character Course", free, about 13 min, with free starter project files. — [Class Central](https://www.classcentral.com/course/youtube-simple-character-walk-cycle-blender-3d-character-course-222957)
- PIXXO 3D, "Creating Your First Walk Cycle in Blender - A Beginner's Guide", about 14 min, uses a free rigged character. — [Class Central](https://www.classcentral.com/course/youtube-blender-your-first-walk-cycle-beginners-378749)
- "Blender Walk Cycle Tutorial for Beginners (Complete Step-by-Step Animation Guide)", final episode of a "Blender Beginner Course 2025" series. — [YouTube eVkU32PsxyI](https://www.youtube.com/watch?v=eVkU32PsxyI)
- "Blender Walk Cycle Tutorial" for Blender 5.1 (about 190 days old in the search index, i.e. spring 2026), links a free rigged character. — [YouTube ZdBfhMA7tyA](https://www.youtube.com/watch?v=ZdBfhMA7tyA)
- "How To Create Walk Cycles in Blender - The Fastest Method": uses the mirror-pose tool (copy pose, paste flipped), promises a cycle in about 5 min. — [YouTube e_COc0ZVHr0](https://www.youtube.com/watch?v=e_COc0ZVHr0)
- "How to make Walk/Run Cycle with any Rig - by using only two tools" (pose-cycle approach). — [YouTube vKrpKwKhVhI](https://www.youtube.com/watch?v=vKrpKwKhVhI)
- Older Rigify-specific: "Walk Cycle Tutorial for Blender 2.8 Rigify" (three-part series, concepts still valid, menus dated). — [YouTube oZ14vidzSs4](https://www.youtube.com/watch?v=oZ14vidzSs4); "Beginners Blender 3D: Tutorial 27 - Animating a Walk Cycle with Rigify" — [YouTube h1FBVsbJHMs](https://www.youtube.com/watch?v=h1FBVsbJHMs)
- Other free/short: "Animate a walk cycle in 2 minutes" (2.9, demo files) — [YouTube b26y2n9oYOI](https://www.youtube.com/watch?v=b26y2n9oYOI); "How to Animate a Walk Cycle! [BEGINNER FRIENDLY]" — [YouTube _DLSWiZ6NHo](https://www.youtube.com/watch?v=_DLSWiZ6NHo); "Walk Cycle Animation in Blender (Tutorial)" — [YouTube siNABirUDMQ](https://www.youtube.com/watch?v=siNABirUDMQ)
- Walk-variation helpers (paid/unverified, note only): "Free Walk for Rigify" add-on generates drunk/normal/rotated/zombie walks for Rigify 0.6.6+ — [Superhive](https://superhivemarket.com/products/free-walk-for-rigify); "Foot-Work" add-on edits walk cycles, IK-animated rigs only — [Gumroad](https://boyleo.gumroad.com/l/footwork)
- Reference for walk timing/variations: anticz.com/Walks.htm recommended on BlenderArtists. — [BlenderArtists](https://blenderartists.org/t/easiest-way-to-make-a-walkcycle-in-blender/510809)
- Blender 5.1 added a Gaussian Smooth F-curve modifier for non-destructive smoothing of keys (useful for cleaning mocap or scripted walks). — [Linuxiac 5.1](https://linuxiac.com/blender-5-1-3d-creation-software-released/)
- A planned layered-animation system is in development (2026 roadmap), not confirmed for a release. — [CG Channel roadmap tag](https://www.cgchannel.com/tag/timescale/)

### Ranked tutorial list (my ranking, for this project)
1. Joey Carlino, Easy Walk Cycle (about 42 min): covers the exact problem (forward motion, no foot slip, looping, graph editor). Best single watch.
2. SouthernShotty, Simple Character Walk Cycle (about 13 min): stylized-character friendly, short, project files.
3. "The Fastest Method" mirror-pose video (e_COc0ZVHr0): the copy/paste-flipped trick halves keying work; also easy to script.
4. Blender 5.1 walk tutorial (ZdBfhMA7tyA): newest UI.
5. PIXXO 3D (about 14 min): extra beginner pass.
6. Rigify 2.8 series (oZ14vidzSs4): Rigify specifics (IK feet, torso, foot roll) despite old UI.
Blender Studio "Walk in the Park" is good but paywalled. I found no confirmed free walk-cycle video from Royal Skies, CG Cookie, Pierrick Picaut or Sebastian Lague in search results (gap, not proof they do not exist).

### Inferences
- (General animation knowledge) Key layout for a side walk at 24 fps: a full cycle (two steps) of 24 to 32 frames; frame 1 left contact, ~4 down, ~7 passing, ~10 up, 13 right contact, mirror to 25 = 1. Hips lowest on "down", highest on "up"; arms counter-swing; head bob follows hips with 1 to 2 frame delay. Slower cycle (32+ frames, head down, low arm swing, short stride) reads as sad; faster with more bounce and arm swing reads as happy.
- Cycling: add a Cycles F-modifier to all F-curves (Graph Editor > Channel > Extrapolation Mode > Make Cyclic does this) so the action loops without copying keys. Moving forward: either "in place" plus animating root/torso forward linearly at stride-length per step (feet then need their own forward offset per cycle, usually done with Cycles "Repeat with Offset" on the IK foot Y location), or walk keyed in world space. "Repeat with Offset" on foot and torso forward channels is the standard trick to get a moving, foot-planted walk from one cycle.
- Foot sliding check: the planted IK foot's world location must stay constant from contact to toe-off; set stride so torso speed = stride length / frames per step; fix with linear interpolation on the torso forward channel and constant keys (or Copy Global Transform/World-space locks, now built in since 5.0) on the planted foot.
- NLA: push each walk action down to an NLA strip; reuse with Repeat count, blend in/out between walk and idle strips, and use action slots (4.4+ slotted actions) so one action can be assigned to the rig. Keep separate actions: walk_normal, walk_sad, walk_happy.
- Because the character is built by script, the walk itself can be generated procedurally (keys inserted by bpy from a pose table) and then tuned in the Graph Editor; this suits the MCP workflow and makes variations parameters (stride, bounce, arm swing, head tilt).

### Gaps
- Could not open YouTube pages to confirm exact upload dates, lengths and uploader names for the IDs listed above (search snippets only; Class Central pages returned 403 on fetch).
- No source fetched on Blender 5.x NLA or slotted-action changes beyond 5.0's slot selector display.

## 3. Mixamo/mocap onto Rigify or a custom rig: retargeting tools, quality, foot locking

### Takeaway
Three free routes onto Rigify: Mixaify (new, Blender 5+ only, Feb 2026), the Rokoko Blender add-on (free, needs a free Rokoko login), and Expy Kit (free, older, batch retarget). Blender has no built-in one-click retargeter; constraints plus Bake Action works but is tedious. Foot locking is not handled well by any free tool found; expect cleanup.

### Cited Findings
- Mixaify: free, open-source (GitHub; optional pay on Gumroad), Blender 5+ only, retargets Mixamo onto Rigify (import FBX, scale Mixamo rig, pick source/target, Retarget, then Bake); 9 Feb 2026 update added finger tracking; panel is in the Item sidebar. No mention of foot/root handling. — [BlenderArtists Mixaify thread](https://blenderartists.org/t/addon-mixaify-mixamo-to-rigify/1630129)
- Rokoko Blender add-on retargets clips onto Rigify or custom rigs for free; a free Rokoko login is required. Feet sinking after retarget: try turning Auto Scale off or switching Use Pose to Current. — [BlenderNation: simplest retarget to Rigify](https://www.blendernation.com/2023/01/14/the-simplest-way-to-retarget-mocap-to-a-rigify-rig-free-and-easy); [Cinevva 2026 guide](https://app.cinevva.com/guides/mixamo-to-blender-2026)
- Expy Kit: free bridge between Rigify, Mixamo, game engines, DAZ; has a batch operator to retarget many Mixamo actions in one go; code on GitHub pKrime/Expy-Kit; Gumroad offers free v0.6.1 plus a paid premium build. Coverage from 2022, Blender 5.x compatibility unconfirmed. — [BlenderNation Expy Kit](https://www.blendernation.com/2022/06/04/blender-expy-kit-addon-easy-mixamo-to-rigify-retargeting/); [BlenderArtists Expy Kit](https://blenderartists.org/t/expy-kit-character-conversion-for-mixamo-rigify-unreal/1321351)
- No-addon route: constraints plus Bake Action (tedious). Root motion: download from Mixamo with "In Place" unticked, move hip horizontal motion to a root bone and bake (Copy Location constraint on newer Blender). — [Cinevva 2026 guide](https://app.cinevva.com/guides/mixamo-to-blender-2026)
- Free CC0 clip source needing retargeting: Quaternius Universal Animation Library. — [Cinevva 2026 guide](https://app.cinevva.com/guides/mixamo-to-blender-2026)
- Older free retargeting add-on by Blender Secrets (2020). — [BlenderNation](https://www.blendernation.com/2020/07/22/blender-secrets-free-retargeting-add-on/)

### Inferences
- For a side-view, foot-planted hero shot, a Mixamo walk retargeted to Rigify will look "game-generic" and anime styling (posture, arm pose, flip-flop shuffle) will need hand edits anyway; a hand-keyed or scripted walk on Rigify is likely the better hero walk, with Mixamo/mocap as reference or for background extras.
- Foot locking after retarget: bake to Rigify IK feet (not FK), then key the IK foot flat during contact frames; Gaussian Smooth (5.1) to remove jitter.

### Gaps
- No 2026 test or review comparing retarget quality between Mixaify, Rokoko and Expy Kit; no source on Rokoko add-on support for Blender 5.2.

## 4. Free mocap from phone/webcam for custom acting

### Takeaway
Rokoko Vision (browser, single camera) is free with unlimited use but 15 s per recording, FBX export; good enough for acting beats. FreeMoCap is fully open source but expects two or more webcams and setup; BlendArMocap (MediaPipe) is unmaintained and likely broken on current MediaPipe.

### Cited Findings
- Rokoko Vision: free single-camera tier, unlimited usage, recordings up to 15 s; no monthly quota; dual-camera capture needs Rokoko Plus at $240/year (14-day trial); needs a clear view of the body. Export: Rokoko lists FBX and BVH; a third-party says BVH is paid (conflict). — [Rokoko Vision product page](https://www.rokoko.com/products/video); [Rokoko Vision announcement](https://www.rokoko.com/insights/introducing-rokoko-vision-elevate-your-motion-capture-with-dual-camera-precision); conflict: [Viggle blog](https://viggle.ai/blog/pinoc-vs-rokoko-vision)
- Single-camera depth is estimated; occlusion, poor lighting and fast motion degrade results. — [Viggle blog](https://viggle.ai/blog/pinoc-vs-rokoko-vision)
- Rokoko Studio free tier: mocap recording, clean-up filters, FBX export, retargeting; excludes face capture, BVH, custom character import, livestreaming. — [Rokoko support: plans explained](https://support.rokoko.com/hc/en-us/articles/15712580191761-Rokoko-Studio-Subscriptions-plans-explained)
- FreeMoCap: free, open-source (AGPL-3.0), markerless, full-body skeleton from two USB webcams, Blender integration; `pip install freemocap`; Python 3.10 to 3.12 per a third-party guide; repo mirror updated May 2026. — [CG Channel](https://www.cgchannel.com/2021/07/the-freemocap-project-markerless-mocap-for-under-100); [Menon Lab blog](https://themenonlab.blog/blog/freemocap-open-source-motion-capture); [Gitee mirror](https://gitee.com/martbox/freemocap)
- BlendArMocap: author says he cannot actively maintain it anymore; officially supported transfer to generated Rigify rigs. — [GitHub cgtinker/BlendArMocap](https://github-redirect.dependabot.com/cgtinker/BlendArMocap)
- The older MediaPipe interface used by earlier add-ons was removed upstream (per the changelog of paid MoCap AI, which supports Blender 4.2 to 5.1). — [Superhive MoCap AI](https://superhivemarket.com/products/mocap-ai)

### Inferences
- Rokoko Vision's 15 s cap fits our 6 s shots well; Sourabh could act a sad walk or a gesture on a phone, export FBX, retarget to the Rigify lead, then clean feet. This counts as free (account login is a side effect to ask about per project rules).
- A walk in place on a webcam is hard (room size); mocap is better for upper-body acting than for the side walk.

### Gaps
- No 2026 confirmation that FreeMoCap's Blender add-on works on 5.x; FreeMoCap on Apple Silicon not verified.

## 5. Camera: 6 s shot from walking feet tilting/booming up to the face while tracking

### Takeaway
Parent (or Child Of) the camera rig to an empty that moves with the character's root/torso forward channel, aim the camera with Track To/Damped Track at a second empty, and keyframe that target empty (and the camera height) from foot level to face level over 6 s with ease in/out. This keeps tracking automatic and the tilt fully keyable.

### Cited Findings
- Animate a target empty and give the camera a Track To or Damped Track constraint to it; the tilt comes from animating the empty. Track To must sit above Follow Path in the stack, and clear the empty's rotation first. — [BlenderArtists: camera following path](https://blenderartists.org/t/camera-sort-of-following-path/673474); [BlenderArtists: camera move during path follow](https://blenderartists.org/t/camera-move-during-path-follow/401040)
- Child Of constraint on the camera to a moving empty lets you switch following on/off during the shot. — [BlenderArtists: need help for short movie](https://blenderartists.org/t/need-help-for-short-movie/604820)
- Clamp To keeps a camera on a curve but offsets along the curve cannot be keyed. — [BlenderArtists: interior walkthrough](https://blenderartists.org/t/interior-walkthrough/1167184)
- Constraint overview. — [BlenderNation: constraints quick tips](https://www.blendernation.com/2021/01/02/how-to-use-constraints-in-blender-quick-tips/)

### Inferences
- Concrete setup: `CamRoot` empty with Copy Location (X only, or Y depending on walk axis) from the rig's torso/root bone (subtarget) so it follows the walk without the bob; camera child of `CamRoot`, offset to the side; `CamAim` empty also child of `CamRoot`, keyed Z from ankle height (frame 1) to eye height (frame 144 at 24 fps), Bezier ease; camera Damped Track to `CamAim`. Add a camera Z boom (e.g. 0.2 m to 1.4 m) keyed in parallel so it is a boom plus tilt, not only a tilt, which avoids a steep up-angle at the end. Optional slight lead (camera ahead of the walker) reads better in a side tracking shot.
- Vertical 9:16 reel: set resolution 1080x1920 and use a longer lens (50 to 85 mm) for the face end to avoid distortion; the feet start can be lower and wider.
- Render timing (Apple Silicon 16 GB): EEVEE with toon shading should render a 144-frame 1080x1920 shot in minutes, not hours; Cycles would be far slower. Not measured here.

### Gaps
- No tutorial found for this exact feet-to-face tracking shot; no measured EEVEE/Cycles render times on an M-series 16 GB Mac for a comparable scene.

## 6. Typical time: rig a body, polish a side walk, reuse

### Takeaway
No reliable source gives hard numbers. Estimates below are inferences, scaled to a scripted workflow.

### Cited Findings
- The "Fastest Method" mirror-pose video claims a basic walk cycle in about 5 minutes (a rough block, not polish). — [YouTube e_COc0ZVHr0](https://www.youtube.com/watch?v=e_COc0ZVHr0)
- Tutorial lengths give a lower bound on first-time effort: Joey Carlino walk about 42 min, SouthernShotty about 13 min, Blender Studio lesson 16 min. — [Class Central](https://www.classcentral.com/course/youtube-easy-walk-cycle-character-animation-with-blender-133446); [Class Central](https://www.classcentral.com/course/youtube-simple-character-walk-cycle-blender-3d-character-course-222957); [Blender Studio](https://studio.blender.org/training/character-animation/57486c3ac379cf184a2c8b1d)

### Inferences
- Rig (Rigify, first time, scripted metarig fit + generate + auto weights + fixing armpits/shorts/tee + attaching the existing face rig and flip-flops): about 3 to 6 hours; repeat on a changed mesh: under 30 minutes if scripted.
- Polished side walk (blocking, splining, foot-slip check, overlap on hair/tee sleeves, flip-flop slap): about 3 to 8 hours first time; variations (sad/happy) about 1 to 2 hours each from the base action.
- Reuse: once the walk is an action on the Rigify rig, any shot reuses it via NLA in minutes; the camera rig can be saved as a scripted function.
- Mixamo shortcut: rig plus walk in under 1 hour, but quality and anime styling are lower and Blender 5.x add-on support is shaky.

### Gaps
- No primary source with measured hours for rigging or a polished walk; all time figures above are estimates.
