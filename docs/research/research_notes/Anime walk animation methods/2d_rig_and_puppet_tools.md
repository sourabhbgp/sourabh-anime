# 2D cut-out, puppet and mesh-deformation tools: how each makes a character walk

Context: one-person anime channel, 2D anime Indian boy lead, AI images (ChatGPT) available, no AI video models, 16 GB Apple Silicon Mac. Researched 2026-10-24. Budget was about 17 tool calls, so several tools are covered only partly; check the Gaps under each question.

## 1. Cost, licence and macOS Apple Silicon support (2026)

### Takeaway
The free options that run on a Mac are OpenToonz, Synfig, Krita, Blender Grease Pencil, DUIK Angela (needs paid After Effects) and Meta's Animated Drawings (archived). Paid ones: Moho Debut $59.99 / Pro $399.99 one-time (Apple Silicon confirmed), Spine Essential $69 / Pro $369 one-time, Toon Boom Harmony $30 / $77 / $139 per month, Adobe CC Pro $69.99/mo (Character Animator has a free Starter tier). **Cartoon Animator 5 is Windows-only**, so it is out for this Mac.

### Cited Findings
- Toon Boom Harmony official shop, monthly billing: Essentials $30/mo, Advanced $77/mo, Premium $139/mo; annual billing works out to about $21 / $49 / $94 per month (Essentials $252/yr, Premium $1,128/yr). Aggregator sites list lower, older figures ($25/$63/$115-125) - [Toon Boom shop](https://shop.toonboom.com/en/products/harmony); [Toon Boom Advanced](https://shop.toonboom.com/en/subscriptions/harmony-advanced); older figures at [ZoftwareHub](https://zoftwarehub.com/products/harmony/pricing), [BityClips](https://bityclips.com/tool/toonboom/pricing)
- Moho Pro 14: $399.99 one-time; Moho Debut 14: $59.99 one-time; Debut to Pro upgrade $339.99; Windows and macOS; 30-day free trial of Pro - [Moho Debut 14](https://moho.lostmarble.com/products/moho-debut-14); [Moho upgrade](https://moho.lostmarble.com/upgrade); [Moho trial](https://moho.lostmarble.com/pages/try)
- Moho requirements page: "fully compatible with Apple silicon chips (M1) (M2) (M3)"; current installer is Moho 14.4 (Nov 2025) - [Moho requirements](https://moho.lostmarble.com/es/pages/requirements)
- Spine: Essential $69, Professional $369 (localized purchase page; was $99/$439 earlier); one-time purchase with free lifetime updates; Essential has **no meshes** (no mesh deformation), Professional has all features; Enterprise licence needed at $500k+ annual revenue; developers say they never discount - [Spine purchase page](https://hr.esotericsoftware.com/spine-purchase); [Spine forum on licensing](https://esotericsoftware.com/forum/d/29824-spine-43--2d-animation-buy-form); [Spine forum on discounts](https://esotericsoftware.com/forum/d/27755-when-will-spine2d-software-have-a-discount-event-)
- Live2D Cubism: no perpetual licence since Cubism 3; monthly, annual or three-year plans. One Japanese source (April 2026) gives about 15,000 yen; a 20% PRO sale ran July 17 to 27, 2026. A free tier exists in general knowledge but was not confirmed in this research - [imitsu Live2D price](https://imitsu.jp/cost/movie/live2d-price); [koubo.jp sale](https://koubo.jp/article/99033)
- Adobe Character Animator: free "Starter" tier with basic features; full version only in Creative Cloud Pro, US$69.99/mo (annual plan billed monthly), checked Aug 2026; no Character-Animator-only plan on Adobe's US page - [josephnilo.com](https://josephnilo.com/blog/adobe-character-animator-price/); [Adobe Character Animator page](https://www.adobe.com/in/products/character-animator.html)
- DUIK Angela (Duik v17) is a free After Effects rigging toolkit with automation for walk and run cycles; Limber is a paid aescripts add-on (IK for shape layers), price not found - [ToolFarm on DUIK Angela](https://www.toolfarm.com/news/duik-angela/); [Skillshare DUIK course](https://www.skillshare.com/en/classes/complete-beginners-guide-on-duik-angela-rigging/1473176362)
- Cartoon Animator 5: Reallusion's own knowledge base: "we will no longer be providing the Cartoon Animator Mac version after the Cartoon Animator 5 launch" and "there will be no further upgrades on the Cartoon Animator Mac version." CA4 Mac owners can upgrade to the Windows CA5 - [Reallusion KB](https://kb.reallusion.com/Product/53088/Why-is-Cartoon-Animator-5-only-available-for-Windows-OS-and-not-for-Mac-OS); [Reallusion forum](https://forum.reallusion.com/Topic295588.aspx)
- CA5 price: only a forum user's "$99"; no official price found - [Reallusion forum](https://forum.reallusion.com/Topic295588.aspx)
- Synfig Studio is free and open source; bone system since 1.0; Skeleton Tool since 1.5.0 with Skeleton Layer and Skeleton Deformation Layer - [Synfig Skeleton Tool docs](https://synfig.readthedocs.io/en/latest/tools/skeleton.html); [LWN](https://lwn.net/Articles/580234)
- Meta Animated Drawings: MIT licence (code, weights, Amateur Drawings dataset); tested on macOS Ventura; Apple Silicon users may need an osx-arm64 conda setting; uses TorchServe via Docker Desktop or a local macOS script; Docker suggests 16 GB RAM; **repo archived Sep 3, 2025, read-only, unmaintained** - [GitHub AnimatedDrawings](https://github.com/facebookresearch/AnimatedDrawings)
- DragonBones: no current official download status found; only Flash-era and runtime references (Defold supports DragonBones Pro 5.5 runtime) - [kaliko.com](https://kaliko.com/blog/2d-skeletal-animation-tools/); [Defold](https://defold.com/authors/a9dacc35f6115f2be87eae7838a930b4)

### Inferences
- For this Mac, the realistic shortlist is: Blender Grease Pencil (free, already in the stack via the `blender` lab), OpenToonz (free), Synfig (free), Moho Debut/Pro (cheap one-time), Spine Pro (one-time, but game-oriented), Live2D (subscription). Harmony is the industry standard but costs $252+/yr even for Essentials, and Essentials likely lacks the cut-out deformer tools (see Gaps).
- After Effects + DUIK means paying for CC Pro ($69.99/mo); that breaks the "free tools" rule unless Sourabh approves it.

### Gaps
- Harmony macOS Apple Silicon native support, and which tier includes deformers and cut-out rigging tools (Advanced/Premium in my memory, not verified here).
- Spine, OpenToonz, Krita, DragonBones Apple Silicon status not verified with a source in this pass (Spine and Krita have macOS builds per general knowledge; OpenToonz macOS builds exist but are known for rough edges; DragonBones Pro is effectively abandoned per general knowledge). Treat as unverified.
- Live2D exact 2026 USD price per month and the free tier limits: not confirmed on the official site.
- Limber price not found.

## 2. How a walk cycle is made in each tool; side vs 3/4 vs front

### Takeaway
Almost every cut-out tool makes a walk the same way: a bone rig on separated limbs, keyframed through contact / down / passing / up poses, then looped and slid across the background. Automation exists in DUIK (walk-cycle generator), Character Animator (Walk behavior) and Cartoon Animator (walk motions in its library). **Side views are the easy case; 3/4 and front walks need a separate drawn view (or sprite switching) per angle**, and every source that addresses it says front walks are weak in puppet tools.

### Cited Findings
- Standard walk pose sequence for a side-view rig: contact, down, passing, up, contact - [CLIP STUDIO tips](https://tips.clip-studio.com/en-us/articles/2654)
- Adobe Character Animator Walk behavior: community moderators say it does not do front walking, only side views; it accepts one or three views; 3/4 views were ignored until tagged as profile views; in 3/4 the arms are not over the legs and "run into problems"; a file holding all three views made the walk "look awful" (confused by hidden layers); frontal foreshortening is handled poorly; the usual workaround is to hand-draw frontal, left quarter and left profile views and switch between them. (User forum posts, mostly 2017 to 2022) - [Adobe forum: multi-pose failures](https://community.adobe.com/questions-571/multi-pose-walkcycle-failures-251764); [Adobe forum: morphing with multiple views](https://community.adobe.com/t5/character-animator-discussions/walk-cycle-issue-weird-morphing-when-multiple-views-are-in-the-file/td-p/12177717); [Adobe forum: walk direction](https://community.adobe.com/t5/character-animator/make-character-walk-into-a-different-direction/m-p/10069091); [Adobe forum: assign view](https://community.adobe.com/t5/character-animator-discussions/assign-view-for-walk-direction-walk-behavior/m-p/13010807)
- DUIK Angela: rig is built in After Effects on separate layers, with automation for "walk and run cycles" - [ToolFarm](https://www.toolfarm.com/news/duik-angela/); tutorials on walk cycles in AE: [aescripts walk-cycle tag](https://aescripts.com/learn/tag/Walk-Cycle/), [Lester Banks](https://lesterbanks.com/2021/03/how-to-create-walk-cycles-in-ae-using-basic-animation-principles/)
- OpenToonz Plastic tool: builds a mesh from a drawing's outline, then a skeleton of connected vertices, each with position, angle bounds, rigidity and stacking order; works as a cut-out complement or to bring a single drawing to life - [OpenToonz manual: Plastic tool](https://opentoonz.readthedocs.io/en/latest/create_animations_using_plastic_tool.html); [Lester Banks bones tutorial](https://lesterbanks.com/2016/04/opentoonz-bones-animation-tutorial/); [BlenderNation on Plastic](https://www.blendernation.com/2016/11/03/opentoonz-plastictool-bones-animation/)
- Blender Grease Pencil: Mumu Mundo's free course covers armature creation, bone parenting, symmetry, IK, vertex-group weights, then a walk cycle with keyframes, interpolation and the Graph Editor; the paid "Piggy" course uses FK arms + IK legs. Courses date from 2023 (pre Grease Pencil v3, which arrived in Blender 4.3), so the UI differs - [BlenderNation part 3](https://www.blendernation.com/2023/09/29/free-grease-pencil-course-part-03-create-connect-armature/); [BlenderNation part 5](https://www.blendernation.com/2023/10/12/blender-2d-rigging-graph-editor-part-5/); [Superhive Piggy](https://superhivemarket.com/products/piggy-blender-grease-pencil-drawing-rigging-animation-course-for-beginners)
- Blender Grease Pencil frame-by-frame walk (no armature) is also taught: poses, onion skinning - [Class Central listing](https://www.classcentral.com/course/youtube-how-to-create-a-2d-character-walking-blender-grease-pencil-tutorial-190425)
- Synfig: Morevna Project's free lessons cover building a skeleton, attaching the character and making it walk - [Morevna Synfig school](https://morevnaproject.org/school/synfig/v4/2); [Synfig Skeleton Tool](https://synfig.readthedocs.io/en/latest/tools/skeleton.html)
- Cartoon Animator: Reallusion's "Cartoon Moves" pack includes walk, run and jump in various moods (applies to their G3 character rigs); G3 360 characters get a "Smooth 360 Head Turn" in CTA4 and CTA5 - [Reallusion forum](https://forum.reallusion.com/Topic295588.aspx); [Reallusion comparison table on CrazyTalk page](https://reallusion.com/crazytalk7/trial.aspx)
- Live2D: no official walk-cycle or full-body side-view tutorial found; the official tutorial index lists basic courses and a parameter-controller tutorial that allows IK operation; a forum thread asks whether a full 360 body turn is possible - [Live2D tutorials](https://docs.live2d.com/en/cubism-editor-tutorials/top); [Live2D forum](https://community.live2d.com/discussion/677/is-it-possible-to-do-a-full-360-body-turn)
- Live2D full-body rigs from commission riggers: a "Premium" tier "recommended for Full Body Characters" with body turning (angle XY) and body physics, from $640+; one template's full-body option gives only "minimal" side-to-side and up-down body movement - [shiralive2d pricing](https://shiralive2d.com/live2d-pricing/)

### Inferences
- Side-view walk: every tool here can do it with one rig. A 3/4 walk (the angle anime uses most for walks toward camera) needs either a second rig drawn at 3/4 or mesh deformation that cheats the turn (Moho smart bones, Live2D, Spine meshes, Harmony deformers). A front walk toward camera is the hardest in all of them because legs foreshorten; most productions cut around it (waist-up shot with a bob, or a cut to feet).
- Live2D is built for in-place parameter motion (head turns, breathing, faces) on a front or 3/4 illustration. A side-view walk with real leg swing is not its strength; it would need a separate side-view model.
- In practice "one rig per angle" plus a short hand-drawn or AI-drawn turn between them is the standard cut-out answer.

### Gaps
- Moho: I found no source this pass for how smart bones handle a walk or a 3/4 turn (general knowledge: smart bones drive shape corrections and switch layers for angle changes; Moho ships no auto-walk). Not verified.
- Toon Boom Harmony deformer/master-controller walk workflow: no source fetched this pass.
- Spine walk workflow and Krita (frame-by-frame only, no bones per general knowledge): not sourced this pass.
- Time to rig a character and make one walk cycle: no source gave hours for any tool. Rough experience-based guesses (unsourced): a simple side-view cut-out rig is a day for a learner, a walk cycle a few hours once rigged; a full-body Live2D rig is days to weeks (commission prices of $640+ suggest heavy labour).

## 3. Artwork the rig needs; can an AI image be split or auto-rigged?

### Takeaway
All rig tools need the character split into parts on separate layers (head, torso, upper/lower arm, hands, upper/lower leg, feet, often hair and face parts), with hidden overlap painted in at joints, and one set per view angle. AI images can supply the art, but the split and inpainting of hidden areas is manual work. Single-image auto-riggers exist (Meta Animated Drawings, OpenToonz Plastic on a single drawing, Cartoon Animator's one-sprite method), but they deform one flat front drawing and give a puppet look, not anime.

### Cited Findings
- Cartoon Animator: easiest method is aligning bones along an image; multi-bone rigs with pins; a Mask Editor splits complex humanoid sprites into layers; spring bones in CA5. No AI single-image auto-rig was found. A third-party paid project helps auto-generate G3 face sprites - [Reallusion 2D character creation](https://www.reallusion.com/cartoon-animator/2D-character-creation.html); [etourist Gumroad bundle](https://etourist.gumroad.com/l/uumsp); [Creative Boom on CA5](https://www.creativeboom.com/tools/how-cartoon-animator-5-makes-it-easy-for-illustrators-to-become-2d-animators/)
- OpenToonz Plastic "can also bring a single drawing to life": mesh from the outline, bones inside, weights/rigidity - [OpenToonz manual](https://opentoonz.readthedocs.io/en/latest/create_animations_using_plastic_tool.html)
- Meta Animated Drawings: takes one drawing, segments a mask, detects a human-like joint skeleton (two arms, two legs), lets you fix wrong masks in an image editor and wrong joints with `fix_annotations.py`, then retargets BVH motion capture onto it; other skeletons need manual config; Rokoko exports must use the Mixamo skeleton preset. The README does not discuss side-view walks or name a walk clip - [GitHub AnimatedDrawings](https://github.com/facebookresearch/AnimatedDrawings)
- Live2D as a technique: "separating an image into parts and animating each part" while keeping the original illustration (2.5D). Other tools for the same method: Inochi2D (open source) and E-mote - [Wikipedia: Live2D](https://en.wikipedia.org/wiki/Live2D)

### Inferences
- Animated Drawings is designed for children's front-facing drawings. It warps one flat image, so a walk looks like a paper doll swinging limbs, with no foot turn and no 3/4 body; occluded parts (the far arm and leg) do not exist in the drawing. For an anime lead this would look cheap. It is free, MIT, runs on a Mac, but is archived. Worth a 1-hour test only as a curiosity.
- The workable AI path for any cut-out tool: ask ChatGPT for the lead in a neutral A-pose (or T-pose) on a flat background, plus separate images of each limb and hand pose and a side-view sheet; then cut layers in Krita/GIMP/Photopea and paint joint overlaps. Expect the joints (shoulders, hips, knees) to need hand cleanup every time.
- Inochi2D is the free, open-source Live2D-style option and should be checked if the parameter-puppet route is chosen.

### Gaps
- Adobe Character Animator Puppet Maker and Live2D's AI features (Cubism 5.1 added AI auto-generation of physics sway per [automaton-media](https://automaton-media.com/articles/newsjp/20240730-303793/), not of the rig itself): no source on auto-splitting a single AI image into parts was found.
- No source found on quality of Animated Drawings side-view walks; inference above is from how the method works.

## 4. Does it look like Japanese TV anime or like a Flash puppet? Examples

### Takeaway
Cut-out rigs read as "Flash cartoon / puppet" unless the art is drawn per pose and the motion is timed on twos/threes with held poses. The strongest anime-style case is Live2D: a full TV anime, "Tono to Inu" (Oct 2024, TOKYO MX), was made almost entirely in Live2D, and the short "Beyond Creation" too. No anime series made with cut-out bones for full walks was confirmed in this research.

### Cited Findings
- "Tono to Inu" (Sengoku corgi anime), produced by Live2D Creative Studio with OLM, broadcast from Oct 10, 2024 on TOKYO MX and others; described as the first commercial TV anime made almost entirely in Live2D; the article does not say whether characters walk full body - [Automaton](https://automaton-media.com/articles/newsjp/tonotoinu-20241010-313931/)
- "Beyond Creation" anime short made primarily in Live2D - [Otaku USA](https://otakuusamagazine.com/?p=230214); [Wikipedia: Live2D](https://en.wikipedia.org/wiki/Live2D)
- E-mote (Live2D-style tool) was used in the opening of "Tokyo School Life" - [Wikipedia: Live2D](https://en.wikipedia.org/wiki/Live2D)
- Live2D keeps "the original illustration" while moving it in 2.5D - [Wikipedia: Live2D](https://en.wikipedia.org/wiki/Live2D)

### Inferences
- The look problem is not the tool but the motion: puppet rigs give smooth, every-frame, rubbery interpolation; TV anime uses limited animation (3 to 4 drawings per walk step, held frames, camera pans on a background). Setting keyframes to "stepped" / constant interpolation and animating on twos or threes in any of these tools gets much closer to anime timing.
- For anime walks, TV studios often show a waist-up walk (body bob, background pan) and only occasionally full legs. A rigged waist-up walk with a pan background is the cheapest anime-looking walk any of these tools can make.
- OpenToonz is a fork of Toonz Harlequin, which Studio Ghibli customised (Ghibli's version); Ghibli used it for ink, paint and compositing of hand-drawn frames, not for cut-out walks. This is general knowledge, not sourced in this pass.

### Gaps
- No source found for Flash-era Japanese cut-out anime (e.g. DLE's "Eagle Talon", "Takagi-san"-style shorts); the search did not return them.
- No source found for YouTube anime channels made with Moho/Harmony cut-out walks.
- No source confirmed that Studio Ghibli or Digital Video used OpenToonz's Plastic tool.
