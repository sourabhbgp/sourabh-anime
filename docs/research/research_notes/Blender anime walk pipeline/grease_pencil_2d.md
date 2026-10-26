# 2D anime walk inside Blender: Grease Pencil (frame-by-frame, rigged cut-out, hybrid 3D-to-2D)

Researched 2026-10-24. Current Blender manual is "Blender 5.2 LTS" ([Blender manual, Time Offset page title](https://docs.blender.org/manual/en/latest/grease_pencil/modifiers/edit/time_offset.html)); Python API docs also show 5.2 ([API: GreasePencilDrawing](https://docs.blender.org/api/current/bpy.types.GreasePencilDrawing.html)).

## Frame-by-frame walk cycles in Grease Pencil (onion skinning, twos, drawings per cycle, AI image as reference)

### Takeaway
Frame-by-frame is the only Grease Pencil method that reliably avoids a "puppet" look, and Blender supports it well (onion skinning, loop via Time Offset). But every drawing is made by hand: on twos a walk needs about half as many unique drawings as frames, and none of the free tutorials found target Blender 4.3+/5.x. It needs a person who can draw consistently; it is not something a script or Claude can do with taste.

### Cited Findings
- Free walk tutorial: "How to Create a 2D Character Walking | Blender Grease Pencil Tutorial" (Envato Tuts+, youtube.com/watch?v=2sxYOJ2kzqQ), beginner, about 40 min; syllabus: import reference image, draw settings, head and body, arms and legs, onion skinning, floor, slowing the animation; loops with a moving background — [Class Central listing](https://www.classcentral.com/course/youtube-how-to-create-a-2d-character-walking-blender-grease-pencil-tutorial-190425); title/channel verified by YouTube oEmbed.
- "How To Walk Cycle In Blender Grease Pencil" (channel 2dToolbox, youtube.com/watch?v=dl129eW90yY): frame-by-frame walk drawn **on threes**, rough to clean-up to colour to loop, plus moving the walk across the stage — [YouTube](https://www.youtube.com/watch?v=dl129eW90yY) (search snippet; channel via oEmbed).
- Other free walk/run videos found (titles and channels verified via YouTube oEmbed; contents only from search snippets, versions mostly 2.8 to 3.x): "Walk Cycle in Blender 3 Grease Pencil" (armsandether, [H-iJxDdJG6o](https://www.youtube.com/watch?v=H-iJxDdJG6o)); "Animating a Walk Cycle in Grease Pencil | Blender 2.91" (Team Miracles, [1t3mZ8v_bMA](https://www.youtube.com/watch?v=1t3mZ8v_bMA), mixes hand-drawn and puppeted parts); "Blender 2D Animation Walk Cycle Tutorial" (Devon Roberts, [-oh9v36pEFs](https://m.youtube.com/watch?v=-oh9v36pEFs), "rudimentary"); "How to Create a 2D Running Character" (Envato, [yxL8N3ikuVo](https://www.youtube.com/watch?v=yxL8N3ikuVo)); "How to Animate a Run Cycle with Grease Pencil in Blender" (TipTut, [pnA4V1drvgc](https://www.youtube.com/watch?v=pnA4V1drvgc)); "Animate with Savvy - Run Cycle Lesson 6 A" (ERSMUSIC ART STUDIO, [JkyftsjnBF8](https://www.youtube.com/watch?v=JkyftsjnBF8)) — [search results](https://www.youtube.com/watch?v=dl129eW90yY).
- None of the walk-cycle tutorials found could be confirmed as made in Blender 4.3+; video ages range roughly 1 to 8 years — search result summaries above.
- Twos at 24 fps = 12 unique drawings per second; 24 frames of motion = 24 drawings on ones, 12 on twos — [iD Tech](https://www.idtech.com/blog/what-does-animating-on-ones-twos-and-threes-mean). Anime often uses threes (8 drawings per second) — same source.
- Anime-style tip: traditional anime is animated every second frame; in Blender use Stepped Interpolation (NLA) to step 3D motion — [Noggi substack "tips to supercharge your 3d anime"](https://noggi.substack.com/p/tips-to-supercharge-your-3d-anime).
- Looping: the Time Offset modifier can loop a drawn sequence with a custom frame range ("Keep Loop"), and Repeat / Ping-Pong modes — [Blender community RCS post](https://blender.community/c/rightclickselect/pbcbbc/); [Blender Artists thread](https://blenderartists.org/t/a-quick-walk-cycle-to-explore-techniques-in-grease-pencil/1579177).
- A recent Blender Artists walk (2D hand-drawn body, hair, cloth plus 3D props like sword and shield, animated shadow and highlight layers, all in Blender); no time or drawing count given — [Blender Artists](https://blenderartists.org/t/a-quick-walk-cycle-to-explore-techniques-in-grease-pencil/1579177).
- Blender 5.0 added to the interpolation tool support for Bezier and Catmull-Rom curve types (GP Interpolate creates in-betweens between two drawings with matching strokes) — [5.0 release notes](https://developer.blender.org/docs/release_notes/5.0/grease_pencil/).

### Inferences
- A walk cycle on twos at 24 fps with a typical 1 s cycle (two steps) is about 12 unique full-body drawings; on threes about 8. A clean, coloured anime character at that count is roughly a day or more of drawing for a skilled 2D animator (estimate, not sourced). Sourabh is not a 2D animator, so this path means either learning to draw or hiring.
- An AI-generated character image can be loaded as a reference (image empty or reference image) and traced, but that gives only one pose; the other 7 to 12 poses still have to be drawn. Tracing per frame only works if there is per-frame reference, which leads to the hybrid (3D proxy) route below.
- Interpolate can fill in-betweens only when the two keys have matching stroke structure, which hand-drawn keys usually do not; it is a timesaver for limbs drawn as separate strokes, not a replacement for drawing.

### Gaps
- No free, current (4.3+ / 5.x) full walk-cycle tutorial for Grease Pencil was found; video lengths other than Envato's (~40 min) were not confirmed.
- No sourced number for hours per walk cycle for a solo creator.

## Cut-out / bone-rigged Grease Pencil characters (armature, layer-per-part, Time Offset swaps); productions; do rigged walks look like puppets?

### Takeaway
Yes, rigged GP is possible (armature + vertex-group weights, IK legs, Rigify, Time Offset modifier to swap drawings like mouths and hands), but practitioners themselves describe it as cut-out-like, and Blender has no dedicated cut-out system. For a walk, where legs foreshorten and the body turns, a rig of flat parts reads as a puppet unless many drawings are swapped in, which brings back hand-drawing. Given Sourabh already rejected puppet-looking walks, rigged GP alone is a poor bet for the walk (it is fine for mouths, blinks and small gestures).

### Cited Findings
- Mumu Mundo's "Piggy" course: drawing, rigging, animating a GP character; FK arms, IK legs, head moves separately; armature + bone parenting + IK + vertex-group weights; $19 on Superhive, a free Gumroad version listed; 2022-2023 — [BlenderNation free course part 03](https://www.blendernation.com/2023/09/29/free-grease-pencil-course-part-03-create-connect-armature/); [Superhive](https://superhivemarket.com/products/piggy-blender-grease-pencil-drawing-rigging-animation-course-for-beginners); [Gumroad](https://mumumundo.gumroad.com/l/Piggy-Blender-Grease-Pencil-Course).
- Mumu Mundo: full 360 degree body-turn rig controlled by one bone, with GP modifiers and drivers — [BlenderNation](https://www.blendernation.com/2023/01/14/full-body-turn-rig-tutorial-with-blender-grease-pencil/); a 2D rig with front and back and reusable Rigify armature — [BlenderNation](https://www.blendernation.com/2023/01/15/powerful-2d-rig-with-front-and-back-and-reusable-rigify-armature/).
- CG Cookie "Create rigged Grease Pencil animations" (Wayne Dixon, Melvin, Blender 2.8 beta era; two-bone arm, looping wave) — [CG Cookie](https://Cgcookie.com/courses/create-rigged-grease-pencil-animations-in-blender).
- Practitioner quotes: rigged GP is "almost like cut out animation but it's not really"; a studio said "Blender currently doesn't have a simple cut out animation system, but using several time offset modifiers in combination with a 3D rig it is achievable"; GP lacks shape keys, cast shadows and shading nodes, and one developer switched to mesh + Line Art for that reason — [search summary of CG Cookie / BlenderArtists / 80.lv sources](https://blenderartists.org/t/making-2d-cut-out-animations-with-blenders-grease-pencil/1419126); [CG Cookie lesson](https://cgcookie.com/lesson/rough-character-sketch-with-grease-pencil).
- Time Offset modifier "works similarly to shape keys", suited to facial animation and expression sheets (example: facial anime rig by Asamiya Kobo); rigging GP resembles 2D puppet animation but the process is closer to 3D rigging; Rigify can be used — [80.lv, Amber Rutherford, 2025-05-29](https://80.lv/articles/tips-for-rigging-grease-pencil-animations-in-blender).
- GP face rigs: [BlenderNation face rig attempt 3](https://www.blendernation.com/2020/02/23/grease-pencil-face-rig-attempt-3/); Mumu Mundo 2D Mouth Rig (Blender 2.92) — [Gumroad](https://mumumundo.gumroad.com/l/GPMouth).
- "Hero" (Blender Studio open movie, 2018, ~3 min, director Daniel Martinez Lara, team in Barcelona from Pepe-School-Land, with GP devs Antonio Vazquez, Matias Mendiola, Joshua Leung), the first short made with Blender 2.8, a GP showcase — [Blender Studio blog](https://studio.blender.org/blog/hero-presenting-hero-blender-grease-pencil-showcase); [Blender Studio film page](https://studio.blender.org/films/hero/). The pages fetched do not say whether it was frame-by-frame or rigged.
- Les Fées Spéciales (French studio, GP since 2018): Blender Conference 2022 talk on GP production tools (palette add-ons, mapping strokes on a 2D deformable grid, triangulating strokes into meshes); a "rigify-pantins" (puppets) project on their GitHub moved to GitLab — [Blender Conference 2022](https://conference.blender.org/2022/presentations/1417/); [GitHub](https://github.com/LesFeesSpeciales). No source confirms a specific rigged-walk workflow there.
- "Spring" (Blender Studio) is 3D, not GP (as the brief suspected); "The Boy and the Beast" is a Studio Chizu feature, no source found linking it to Grease Pencil (not researched further).
- COA Tools is a separate cut-out add-on (like Spine/Spriter), not Grease Pencil — [GitHub coa_tools](https://github.com/linuxtopia/coa_tools).

### Inferences
- Honest answer on "puppet look": a rigged GP walk where limbs are rotated flat shapes looks like cut-out (South Park / Peppa-level), the look Sourabh rejected. It gets better only by swapping drawn poses per leg phase (Time Offset), which is a hybrid of rig and frame-by-frame and still needs drawn poses.
- Rigged GP is a good fit for this channel's existing needs (lip flap via Time Offset mouth swaps, blinks, head turns, small arm gestures), which match the already-approved lip-flap style.
- Hand shapes and mouths: one GP layer (or object) per part, all variants drawn on frames 1..N, Time Offset in Fixed Frame mode keyed per shot to choose which variant shows (mode names per memory of the manual; manual text not retrieved, see Gaps).

### Gaps
- Could not retrieve the Time Offset manual body text (page too long for fetch); exact 5.x mode names unverified.
- No source with a finished, high-quality rigged GP walk to judge; no Reddit thread found.
- How Hero's walks/action were made (drawn vs rigged) not confirmed.

## Hybrid: 3D proxy walking (Rigify / Mixamo), rendered as 2D (Line Art + flat fills) or used as a tracing base

### Takeaway
Two hybrid routes exist. (A) Fully 3D toon: a 3D model walks (Mixamo/Rigify), Line Art modifier draws the outlines, flat toon shading fills, stepped to twos; zero drawing per frame, consistent identity, but needs a 3D model of the lead and often looks "3D-anime" rather than hand-drawn. (B) 3D proxy as a rotoscope base: draw GP over each stepped 3D frame; this is close to what anime studios do (3D layout, artists trace), keeps a 2D look, but is still per-frame drawing. For a solo non-drawer with a Python-driven Blender, (A) is the only route that can be automated end to end.

### Cited Findings
- Line Art modifier generates GP lines from 3D geometry; tutorial by Cartoon Cocktail covering each edge type — [BlenderNation 2023](https://www.blendernation.com/2023/08/09/add-2d-lines-to-your-3d-models-with-the-blender-grease-pencil-line-art-modifier/). Known issue: lines behind objects showing through; workaround apply modifiers and erase — [CG Cookie blog, Line Art 4.2 issue](https://blog.cgcookie.com/?p=18372). Lines are geometry-based (like Freestyle); alternative screen-space line add-on aVersion_Lines works from render passes in the Compositor — [80.lv](https://80.lv/articles/create-line-art-from-rendered-images-in-blender-s-compositor-with-this-tool/).
- Eevee outline alternatives: inverted-hull outline add-ons (Ultimate Outline Generator, Inkline) — [BlenderKit](https://www.blenderkit.com/addons/e6b21427-bd81-4bfd-a646-aa3647c805f1); [Superhive Inkline](https://superhivemarket.com/products/inkline).
- 3D anime tips: animate on twos with Stepped Interpolation in the NLA — [Noggi substack](https://noggi.substack.com/p/tips-to-supercharge-your-3d-anime).
- Rotoscope over 3D in GP: SpitfireStoryboards 6-part free series, part 6 covers importing Mixamo FBX animations and setting up GP to trace them (for storyboards/previs) — [BlenderNation 2020](https://www.blendernation.com/2020/11/18/blender-grease-pencil-for-2d-3d-hybrid-storyboards-and-animatics-6-part-tutorial/). Mixamo animations are free for personal and commercial use — same source.
- "Blender Grease Pencil Rotoscope walk cycle PART 2" (blendedplanet, [vIrPiTEhFNg](https://www.youtube.com/watch?v=vIrPiTEhFNg)); "Blender 2D Character Animation In 3D Environment | Grease Pencil Tutorial" (Exnioc, [VrDG6z8ze5c](https://www.youtube.com/watch?v=VrDG6z8ze5c), 2D/3D walk) — titles verified via YouTube oEmbed.
- Anime industry: Toei's SIGGRAPH Asia 2021 course lists pipeline Storyboard, Layout, Key animation, In-betweens, Clean-up, Compositing — [SIGGRAPH history PDF](https://history.siggraph.org/wp-content/uploads/2025/09/2021-SA_Courses_Japanese-Animation-in-2021-To-CG-or-not-CG.pdf). A forum user (not a studio source) says Ufotable and others make 3DCG layouts/rough animation that 2D animators trace — [MyAnimeList forum](https://myanimelist.net/forum/message/67718625?goto=topic). Indie team ACREATION shows a 2D anime sequence vs its 3D reference: Blender for 3D templates, Clip Studio Paint for 2D — [80.lv](https://80.lv/articles/check-out-this-2d-anime-sequence-compared-to-its-3d-reference).
- Dedouze (well-known GP artist, 2D/3D hybrid style): free 2-part YouTube course "Blender 2D/3D for beginners, drawing and animating with greasepencil (blender 2.8)", May 2020 — [80.lv guide](https://80.lv/articles/grease-pencil-guide-by-dedouze); [Blender Conference 2022 talk](https://conference.blender.org/2022/presentations/1428/); [Digital Production](https://digitalproduction.com/2020/05/11/einfuehrung-grease-pencil-in-blender/).

### Inferences
- Route A (3D toon + Line Art) directly fixes the past AI-frame failure (flicker, identity drift) because the same model renders every frame. Its risk is the opposite: it can look like a 3D game character, not hand-drawn anime, and Line Art on a slim character at phone resolution can be noisy (needs tuning of crease angle, thickness, and probably stepping to twos).
- Route B (trace over 3D) gives the best 2D look but per-frame drawing remains; Claude driving bpy cannot "trace with taste". A middle option: render route A, then use it as the per-frame pose/control input for an image model (pose/lineart conditioning), which is outside Blender and outside this note.
- The lead would need a 3D model matching the locked look (slim, navy ringer tee, black shorts, flip-flops). That model is a new asset to build or generate; a generated mesh will need rigging (Mixamo auto-rig accepts humanoid meshes).

### Gaps
- No source found measuring how "hand-drawn" a Line Art toon walk reads vs real 2D; quality judgement needs a test render.
- Lengths and Blender versions for the rotoscope videos not confirmed.

## Blender 4.3+ / 5.x Grease Pencil v3 changes that break older tutorials

### Takeaway
Grease Pencil was rewritten in 4.3 (v3). UI is mostly familiar (draw mode, onion skin, modifiers), but names, modes, modifiers and the whole Python API changed, so 2.8x to 4.2 tutorials are fine for concepts but scripts and some menu steps will not match.

### Cited Findings
- Object type GPENCIL to GREASEPENCIL; data type GreasePencil to GreasePencilv3; modes *_GPENCIL to *_GREASE_PENCIL; EDIT_GPENCIL to EDIT; curve edit mode removed — [4.3 migration notes](https://developer.blender.org/docs/release_notes/4.3/grease_pencil_migration/).
- Modifiers: object.grease_pencil_modifiers to object.modifiers; GP_* types to GREASE_PENCIL_*; GP_LINEART to LINEART; bpy.ops.gpencil.* to bpy.ops.grease_pencil.* (draw() to brush_stroke(), etc.) — same source.
- Removed: Screen Space stroke thickness (Geometry Nodes workaround), pixel factor became a thickness modifier, stroke thickness folded into point radius — same source.
- Add-ons written for the pre-4.3 API "are expected to break" — [search summary of 4.3 notes / devtalk](https://devtalk.blender.org/t/blender-4-3-grease-pencil-v3-feedback/32115?page=3).
- Blender 5.0 GP additions: Pen tool, Curve Data panel, interpolation supports Bezier and Catmull-Rom, Join Strokes default, GP motion blur in render — [5.0 release notes](https://developer.blender.org/docs/release_notes/5.0/grease_pencil/).
- Blender Studio's "Grease Pencil Fundamentals" (Matias Mendiola, 11 parts) targets Blender 2.8 and sits behind Blender Studio membership (~EUR 11.50/month), so not free — [Blender Studio training](https://studio.blender.org/training/grease-pencil-fundamentals); [BlenderNation 2019](https://www.blendernation.com/2019/01/30/blender-cloud-master-grease-pencil-fundamentals-with-matias-mendiola/). CG Cookie "DRAW! An Introduction to Blender's Grease Pencil" is listed free — [CG Cookie](https://cgcookie.com/courses/grease-pencil-basics-an-introduction-to-blender-s-grease-pencil). Grant Abbitt has Blender 4.4 GP beginner videos (drawing basics, bouncing ball, not walks) — [Blender Bazaar](https://bazaar.blendernation.com/listing/grease-pencil-easy-animation-for-beginners-blender-4-4/).

### Inferences
- Follow old walk tutorials for animation principles only; follow 4.4+ beginner videos (e.g. Grant Abbitt) for current UI.

### Gaps
- No full list of 5.1/5.2 GP changes was retrieved.

## Free tutorial ranking (for this project)

### Takeaway
Ranked by fit for "anime walk, solo, Blender 4.3+": (1) Envato "How to Create a 2D Character Walking" for frame-by-frame basics; (2) 2dToolbox "How To Walk Cycle In Blender Grease Pencil" (on threes, anime-like timing); (3) SpitfireStoryboards part 6 / blendedplanet rotoscope walk for tracing over Mixamo 3D; (4) Cartoon Cocktail Line Art modifier tutorial for the 3D-to-2D route; (5) Mumu Mundo free Piggy / 2D rig videos for rigging mouths/arms (not the walk); (6) Dedouze 2.8 beginner course and Grant Abbitt 4.4 basics for UI. All sources as cited above; versions mostly pre-4.3.

### Cited Findings
- See the cited links in sections above (Envato [2sxYOJ2kzqQ](https://www.youtube.com/watch?v=2sxYOJ2kzqQ), 2dToolbox [dl129eW90yY](https://www.youtube.com/watch?v=dl129eW90yY), SpitfireStoryboards [BlenderNation](https://www.blendernation.com/2020/11/18/blender-grease-pencil-for-2d-3d-hybrid-storyboards-and-animatics-6-part-tutorial/), blendedplanet [vIrPiTEhFNg](https://www.youtube.com/watch?v=vIrPiTEhFNg), Line Art [BlenderNation](https://www.blendernation.com/2023/08/09/add-2d-lines-to-your-3d-models-with-the-blender-grease-pencil-line-art-modifier/), Mumu Mundo [BlenderNation](https://www.blendernation.com/2023/09/29/free-grease-pencil-course-part-03-create-connect-armature/), Dedouze [80.lv](https://80.lv/articles/grease-pencil-guide-by-dedouze)).

### Inferences
- Ranking is my judgement from titles, descriptions and fit; I did not watch the videos.

### Gaps
- Exact lengths and Blender versions of most videos not confirmed (YouTube pages not readable by fetch; only titles/channels via oEmbed).

## Can it be scripted (bpy GP v3 API) via the Blender MCP addon?

### Takeaway
Yes, the data side is fully scriptable: create layers and keyframes, add strokes with point positions, radius, opacity, materials (fills), and add modifiers (Line Art, Time Offset, Armature). What cannot be scripted is the artistry of drawing 8 to 12 consistent anime walk poses; scripting helps with route A (3D model + Line Art, render stepped frames) and with converting vector art into GP, not with inventing drawings.

### Cited Findings
- GP v3 data: strokes and points are attributes on each frame's drawing (CURVE and POINT domains); drawing.strokes is a slower compatibility layer; stroke/point helper references go invalid after editing the drawing; frame number lives on the layer, move with frames.move(old, new) — [4.3 migration notes](https://developer.blender.org/docs/release_notes/4.3/grease_pencil_migration/).
- Renamed fields: point.co to point.position; pressure to radius; strength to opacity; stroke.use_cyclic to cyclic; strokes.new() to drawing.add_strokes(sizes); layer.active_frame to layer.current_frame() — same source.
- API 5.2 GreasePencilDrawing: add_strokes(sizes), remove_strokes(indices=...), resize_strokes(sizes, indices=...), reorder_strokes(new_indices), set_types(type='CATMULL_ROM', indices=...); properties attributes, color_attributes, curve_offsets, type ('DRAWING' or 'REFERENCE'), user_count, strokes; "use attributes for performance-critical work" — [API docs 5.2](https://docs.blender.org/api/current/bpy.types.GreasePencilDrawing.html).
- Early 4.3 dev threads warned the high-level Python API was still changing — [devtalk 4.3 GPv3 feedback](https://devtalk.blender.org/t/blender-4-3-grease-pencil-v3-feedback/32115?page=4); [GPv3 Python API issue #116043](https://projects.blender.org/blender/blender/issues/116043).

### Inferences
- The project's existing helper that draws filled GP strokes is the right base; per frame: layer.frames.new(frame_number), then drawing.add_strokes([...]) and set positions/radii, then material with fill. Keyframes held 2 frames give "on twos".
- Practical scripted pipeline to test: (1) 3D lead model rigged (Mixamo/Rigify), walk from Mixamo; (2) stepped to twos; (3) Line Art modifier (type LINEART) on a GP object for outlines + flat toon material (Eevee) for fills; (4) render frames; optional: bake Line Art into GP keyframes for hand-cleanup. This is reproducible and identity-stable, the two things the AI-frame attempt lacked.
- Honest risk for the brand: route A will look like 3D cel-shading, not like the ChatGPT-drawn 2D art used in other shots, so mixing both in one reel may clash; test one walk shot before committing.

### Gaps
- Did not verify LINEART modifier property names in 5.2 API, nor run any code in the live Blender.
