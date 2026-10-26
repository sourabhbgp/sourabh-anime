# Making a moving 3D Blender character read as 2D Japanese TV anime (full body, walking)

Researched 2026-10-24. Local machine: Apple M5, 16 GB, Blender 5.2.2 LTS (checked with `Blender --version` and `sysctl`).
YouTube titles, channels, lengths, upload dates and view counts below were read with yt-dlp / YouTube oEmbed on 2026-10-24
(exact strings, copied). Source separators follow the deep-research template. "Blender version" for a video is the version named in its title or seen on screen in earlier
local notes; otherwise it is inferred from the upload date and marked "(inferred)".

## 1. Toon shading in Blender 5.x Eevee (materials, face shadows, rim light, free packs, Goo Engine, NPR project)

### Takeaway
The core recipe is unchanged and free: Diffuse BSDF -> Shader to RGB -> Color Ramp (Constant, or a very short Linear
band) -> base / shadow colour mix, lit by ONE sun per shot, with light/shadow linking (in EEVEE since 4.3) to keep
stray shadows off the face. The hard part is the face: plain normals give blotchy anime faces, so the face needs either
normal transfer from a simple proxy (sphere) / normal editing, or a hand-drawn texture shadow map (SDF-style). Goo
Engine is still a paid-binary fork stuck on Blender 4.4; the official Blender NPR engine is still "planned", but 5.1
added a Raycast shader node usable for NPR outlines and fake shadows.

### Cited Findings
- Basic cel recipe: Diffuse BSDF -> Shader to RGB -> Color Ramp set to Constant; the ramp stop position sets where light turns to shadow — [Yarsa DevBlog](https://blog.yarsalabs.com/basic-toon-shader-in-blender/); two stops = two-tone, three = adds a mid-tone — [StraySpark](https://www.strayspark.studio/blog/how-to-get-anime-toon-look-blender).
- Shader to RGB is EEVEE-only; Cycles needs the Toon BSDF instead — [StraySpark](https://www.strayspark.studio/blog/how-to-get-anime-toon-look-blender); [YelzKizi](https://yelzkizi.org/render-anime-style-art-in-blender/).
- Noggi's Naruto-mobile-CG recreation (video "I Recreated the "Arcane" of 3D Anime", Ek-qN1joTZM, 2026-04-09, Blender 4.2+ Eevee): skin = Diffuse -> Shader to RGB -> ColorRamp Linear, black stop ~0.0, white stop 0.443 (a short soft terminator, not hard Constant); one Sun; "permanent shadows" as extra material slots painted on face selections (crotch, back of knee) that no light touches; drop shadows judged optional (the reference anime often has none); Eevee drop shadows looked blocky; rim lights and second shadow done in compositing from a Normal pass; HAIR: lit 3D anime hair looked "too detailed", fix = remove all lighting from hair (flat colour) and draw hair shadow shapes per shot in comp; final switched to Cycles Toon BSDF (Size 0.824, Smooth 0) for smoother shadows; Resolve comp uses a TimeStretcher for on-2s/3s — local frame-by-frame notes `~/Desktop/blender-experiments/learning/face-shading/notes_Ek-qN1joTZM.md`, from [YouTube Ek-qN1joTZM](https://www.youtube.com/watch?v=Ek-qN1joTZM).
- Pierrick Picaut (Western-anime trailer with Atypique Studio): textures painted as flat solid colours with only a very slight top-to-bottom gradient, fold lines painted INTO the texture; shader = base colour multiplied by a white Diffuse -> Shader to RGB shadow pass (with the baked high-poly normal map); one sun lamp per shot, re-aimed shot by shot — transcript of [5 Pro Tips to Achieve the Perfect 2D Animed Look in 3D using Blender!](https://www.youtube.com/watch?v=66AA1HBFMt0).
- "Why Your Anime Shaders Look Flat" (Mix 3D, 2026-03-13): beyond Shader to RGB + ramp, use Separate Color HSV/HSL on the Shader-to-RGB output and step the Value with a Float Curve / RGB Curves for multi-band light; Fresnel for rim; Toon BSDF can be read through Shader to RGB in Eevee (the author calls it a bug that works); pack is Patreon-paid — transcript of [YouTube tLKZQcMYA9M](https://www.youtube.com/watch?v=tLKZQcMYA9M).
- Light and shadow linking reached EEVEE in Blender 4.3 with "feature parity with Cycles": light linking limits which objects a light affects, shadow linking chooses which objects block a light — [Blender 4.3 EEVEE release notes](https://developer.blender.org/docs/release_notes/4.3/eevee/); the NPR prototype thread also notes it was merged into 4.3 — [devtalk EEVEE NPR Prototype feedback](https://devtalk.blender.org/t/eevee-npr-prototype-feedback/37098).
- Blender 5.1 (released 2026-03-17) added a Raycast shader node, listed uses: fake custom SSS, NPR outlines, fake shadows, blending objects; in EEVEE it is screen-space, in Cycles world-space; EEVEE also got separate direct/indirect light intensity — [Blender 5.1 release notes](https://developer.blender.org/docs/release_notes/5.1/); [CG Channel](https://www.cgchannel.com/2026/03/discover-5-key-features-in-blender-5-1/).
- Face normals: copy normals from a simpler hidden object (e.g. a sphere) onto the detailed face (Data Transfer), so a complex face shades like a simple shape — [Polycount thread](https://polycount.com/discussion/comment/2666647); Abnormal add-on (free, GitHub BlenderNPR/Abnormal) spherizes normals and its guide recommends separate head and body meshes — [BNPR gitbook](https://bnpr.gitbook.io/bnpr/shaders/toon-shading-nbpr-abnormal-normal-sphering); normal editing works well on clothing but alone "falls flat" on complex faces — [Polycount](https://polycount.com/discussion/comment/2666816).
- Texture shadow map alternative: 2AM's "Get *PERFECT* Anime Face Shadows (Easier Way)" uses a hand-drawn shadow map (7 shadow images blended by a tool) instead of real shadows; the author says it is easier than editing normals but less flexible in angles and export — [video description, x-K6bCAl6Qs](https://www.youtube.com/watch?v=x-K6bCAl6Qs). SDF shadow map = a gradient texture made from N fixed shadow shapes, encoding the transition from front light to back light (Genshin-style) — [Notion SDF note](https://destiny-fine-0ac.notion.site/SDF-Shadowmap-9527f23116aa42dc89e3c9e17a54ddf3). Noggi's 2026 video description links a separate "How to create custom SDF textures" video — [kU9paK3H374 description](https://www.youtube.com/watch?v=kU9paK3H374).
- Free assets: Noggi offers a free "3D Anime Toolbox" starter kit (Gumroad) and a paid "EZ Normals" add-on — [kU9paK3H374 description](https://www.youtube.com/watch?v=kU9paK3H374). VRM Add-on (saturday06) on Blender Extensions sets MToon shaders and has an "Anime Style Material" feature — [extensions.blender.org/add-ons/vrm](https://extensions.blender.org/add-ons/vrm); Malloc's VRoid Blender Tools (free, Booth) requires Blender 5.0+ and the VRM add-on — [Booth](https://booth.pm/en/items/8828972); "Ultimate ToonShader Generator" on BlenderKit claims Blender 5 compatibility — [BlenderKit](https://www.blenderkit.com/addons/4573ad1e-77a2-4c52-9cc2-baa44f4a6dbb).
- Goo Engine: DillonGoo Studios' NPR fork of Blender, public since 2022; binaries via Patreon (an older article listed £4.50/month), source free to compile — [RenderU](https://renderu.com/en/news/post/24471). GitHub repo dillongoostudios/goo-engine: last push 2026-09-15, zero GitHub releases, newest release branch `goo-engine-v4.4-release` (checked with `gh api` 2026-10-24) — [GitHub](https://github.com/dillongoostudios/goo-engine). DillonGoo's 2026 Goo Physics add-on lists support for "Blender 4.1-5.2 or Goo Engine 4.1-4.4", consistent with Goo Engine not yet on Blender 5 — [Superhive Goo Physics](https://superhivemarket.com/products/goo-physics); [DillonGoo X FAQ](https://x.com/dillongoostudio/status/2044917670605471984).
- Official NPR project: started July 2024 with Dillon Goo Studio; prototype released Dec 2024; redesign moves to "multi-stage compositing" reusing compositor nodes at object/material level — [code.blender.org](https://code.blender.org/?p=12670); [CG Channel Dec 2024](https://www.cgchannel.com/2024/12/check-out-blenders-experimental-non-photorealistic-rendering-build/). EEVEE module wiki lists "NPR engine design" as Planned (undated page) — [Blender wiki](https://projects.blender.org/blender/blender/wiki/Module: EEVEE & Viewport).
- Guilty Gear Xrd (Arc System Works, GDC 2015, Junya C. Motomura): the team stored shading data in vertex attributes (vertex normals, vertex colours, UVs) because vertex data holds up in close-ups better than textures; cel shading uses hard binary thresholds, so any surface noise becomes distracting — [Motomura handout PDF](https://www.ggxrd.com/Motomura_Junya_GuiltyGearXrd.pdf) (summarised via search; the PDF itself refused connection when fetched). Vertex colours forced areas like under the chin to stay shadowed (secondary account) — [BlenderNation](https://www.blendernation.com/2015/07/26/junya-c-motomura-behind-the-scenes-of-guilty-gear-xrd/). Talk page — [GDC Vault 1022031](https://gdcvault.com/play/1022031/GuiltyGearXrd-s-Art-Style-The); ASW's own toon line slides — [docswell ASW Academy](https://docswell.com/s/ASW_Academy/5LVY67-GG-Toonline-Eng).

### Inferences
- For our lead (2D-designed, flat anime colours), start with the flat branch: flat base colours, one Constant/short-Linear ramp band, ONE sun per shot, shadow linking so hair/arms do not throw shadows on the face, and permanent painted shadow shapes (under chin, under fringe) as material slots or vertex colour. Lit, multi-band "3D" shading is what makes it read as 3D.
- Face: normal transfer from a sphere/ellipsoid proxy (free, Data Transfer modifier) is the most robust free route for a turning head in a walk; the hand-drawn shadow map is easier but tied to fixed angles. For a walk mostly seen side-on or 3/4, either works.
- Hair: follow Noggi's finding: flat-colour hair (no lighting) plus drawn or fixed shadow shapes; lit hair spikes break the 2D read.
- Goo Engine is not worth it now: paid binaries, Blender 4.4 base, and our pipeline runs 5.2.

### Gaps
- No primary source for Goo Engine's 2026 Patreon price (only an older £4.50/month figure).
- The Motomura PDF could not be fetched (connection refused); details beyond the search summary (e.g. inner "Motomura lines", outline width via vertex colour) are not cited here.
- No confirmed status of the VRM add-on on Blender 5.2.
- Version caveat for face normals: Blender 4.1 removed the mesh "Auto Smooth" checkbox (replaced by a Smooth by Angle
  modifier); custom normals still work, but pre-2024 normal-editing videos (2AM 2022, Nhij Quang 2021) show steps that
  need translating on 5.2. Abnormal add-on is maintained: last merge 2025-11-15, PR #45 "Update to support blender
  4.5+, Vulkan" — [GitHub BlenderNPR/Abnormal PR 45](https://github.com/BlenderNPR/Abnormal/pull/45). Not tested on
  5.2 here.

## 2. Outlines: Line Art (Grease Pencil v3), inverted hull, Freestyle

### Takeaway
For a walking character, Line Art (GP v3, built in) gives the most drawn-looking lines and works in Blender 5.x, but it
costs render time and needs thickness set in Screen Space; inverted hull is the cheapest and previews live in the
viewport (Arc System Works' choice). Freestyle is the legacy option and is slow on big scenes. A common pro mix is
inverted hull (or Line Art) for the silhouette plus lines painted in the texture for fixed creases.

### Cited Findings
- Line Art tips: set stroke thickness to Screen Space (Properties > Data > Strokes) so lines stay the same width regardless of distance; use Occlusion Level to control hidden lines; bake + multi-frame edit to fix bad frames by hand — [Noggi substack](https://noggi.substack.com/p/tips-to-supercharge-your-3d-anime).
- Pierrick Picaut: part of the line work painted in the texture, rest from the Line Art modifier targeting the character collection; if thickness changes with distance to camera "it might look 3D", so use weights for a thickness falloff by camera distance, plus a custom profile for slight random thickness — [transcript, 66AA1HBFMt0](https://www.youtube.com/watch?v=66AA1HBFMt0).
- Inverted hull is light enough to preview during playback (vendor claim); Freestyle/Line Art add render time — [Blender Market inverted hull product](https://blendermarket.com/products/inverted-hull-line-art-modifier-with-adjustable-line-thickness-anti-clipping-and-distance-compensation); [BlenderNation 7 ways to make lineart](https://www.blendernation.com/2023/12/21/7-ways-to-make-lineart-in-blender-4-0/).
- Arc System Works has used the inverse (inverted) hull method since Guilty Gear Xrd; a reason given is that post-process lines cannot be previewed in the modelling tool — [ASW toon line slides](https://docswell.com/s/ASW_Academy/5LVY67-GG-Toonline-Eng); [Noggi notion on inverted hull](https://noggi3d.notion.site/Line-Art-36a2ccea40b18002a370ca9655169cd0).
- Freestyle "is not equipped to handle massive scenes or high-detail objects"; render it on a separate layer from the background — [Panther Dynamics blog](https://pantherdynamics.yolasite.com/panther-dynamics-blog/2d-animation-in-3d-software).
- Line Art does not generate enclosed shapes; users report trouble getting clean lines on subdivided models — [devtalk Line Art proposal](https://devtalk.blender.org/t/new-line-art-proposal-2023-feedback/28078).
- Blender 5.1: Line Art fixes (collection intersection flags, priority inheritance #156431; vertex weight transfer #156118 fixed in point releases); 5.1 Raycast node lists "NPR outlines" as a use — [Blender 5.1 release notes](https://developer.blender.org/docs/release_notes/5.1/).
- Measured locally (Blender 5.2.2, M5 16 GB): adding a Line Art GP object over a ~48k-face proxy figure raised Eevee render time from ~1.65 s to ~3.0 s per 1080x1920 frame at 16 samples (see section 6).

### Inferences
- Recommended for us: Line Art (Screen Space thickness, ~2-3 px at 1080 wide, camera-distance falloff off or very gentle) for the silhouette and occlusion lines, plus a few drawn creases in the texture. Fall back to inverted hull if Line Art flickers on the walking legs or costs too much.
- Line Art renders roughly double the frame time but on a 15-30 s reel that is minutes, not hours, so quality wins.

### Gaps
- No independent benchmark comparing Line Art vs inverted hull on an animated rigged character; the local test used a primitive proxy.
- No source on Line Art flicker frequency on walking limbs (a known community complaint, not cited).

## 3. Motion style: on 2s/3s, held poses, smears, limited animation, frame rate

### Takeaway
Render at 24 fps but hold every pose for 2 (or 3) frames, either with the Stepped Interpolation F-modifier added on the
NLA strip (non-destructive) or with Constant keys every 2nd frame. Lock the camera (pans and zooms done in 2D on the
render) because camera travel through 3D space is the main giveaway. Pose to camera (forced perspective), use smears to
bridge fast moves, and use limited animation (only moving parts move).

### Cited Findings
- Stepped Interpolation modifier is the simplest route; do not add it per channel in the Graph Editor; instead push the action down to an NLA strip and add Stepped Interpolation in the strip's Modifiers tab (N panel), editable later — [Noggi substack](https://noggi.substack.com/p/tips-to-supercharge-your-3d-anime). Video: Trevor Carlee, "How to animate on 2s in Blender ... NON-DESTRUCTIVELY!" (1:41, 2023-06-07) — [nLj6Y5OTnjI](https://www.youtube.com/watch?v=nLj6Y5OTnjI).
- Alternative: key every 2nd frame with Constant interpolation; Frame Step in render settings skips frames when rendering rather than holding them, so it is not a substitute — [BlenderArtists 2s and 3s](https://blenderartists.org/t/is-there-a-way-to-animate-on-2s-and-3s-with-blender/640611).
- Most 2D animation is on twos; usual approach is a 24 fps render with every other frame animated — [BlenderArtists 12fps anime](https://blenderartists.org/t/rendering-12fps-for-anime-style/1469615).
- Picaut: anime is generally 24 fps but with a new drawing every 2, 3, 4 frames or more; animate on ones only for very fast motion; avoid interpolation; static camera (camera shakes and reframes done in compositing on flat renders) because "as soon as I start changing the location of the camera it feels like 3D"; zoom = scale the 2D image; pose the character to the camera with forced perspective (enlarge a near fist, shrink far feet); smears to connect fast features between frames; a static camera lets you retime the animation freely like 2D; rigged with Rigify — [transcript, 66AA1HBFMt0](https://www.youtube.com/watch?v=66AA1HBFMt0).
- Funny Legs (Yana Zavialova, BCON 2025): limited animation (animate only some body parts, leave others still) "would look weird normally in 3D" but works once the look is not 3D; she animates at 24 fps — [talk transcript, FLb-ow21gB0](https://www.youtube.com/watch?v=FLb-ow21gB0).
- Noggi's Naruto-look comp applies on-2s/3s in compositing (Resolve TimeStretcher) — local notes from [Ek-qN1joTZM](https://www.youtube.com/watch?v=Ek-qN1joTZM).
- Guilty Gear Xrd is described as a 3D fighter that "mimics a hand-drawn 2D fighter" built on Unreal Engine 3 — [Arc System Works](https://www.arcsystemworks.com/guilty-gear-xrd-art-talk-at-game-developers-conference-2015/).

### Inferences
- For a TV-anime walk: 24 fps timeline, walk keyed with clear contact/passing poses, then Stepped Interpolation on 2s on the NLA strip (on 3s for slow calm walks). Keep the camera still or do pans/zooms on the rendered PNG layer (our HyperFrames/ffmpeg stage can do this, which fits the existing pipeline).
- Separate step rates: body on 2s, hair/cloth secondary on 2s or 3s, and any camera move on 1s if one is used (stepped camera moves look jittery; Picaut avoids camera moves instead).
- A classic TV-anime cost trick that suits us: many walks are shot from the waist up or as a background pan behind a walk-in-place cycle; full-body walking is the hardest shot to sell.

### Gaps
- No source measured how audiences rate on-2s vs on-1s 3D anime.
- Smear frame methods in Blender (shape keys, lattice, mesh duplicates) were not researched in detail here.

## 4. Examples: anime-style Blender work by solo creators/small teams, and pro references

### Takeaway
Solo creators reach a convincing "3D anime / anime game CG" look (Noggi, Dillon Goo, AsaToshi), and
it gets big views on YouTube when the character work is strong. A fully "drawn TV anime" read in motion is rarer; the
best results come from flat colours + Line Art + stepped motion + locked camera + 2D painted backgrounds. Funny Legs is
a solo Blender success but is 1950s American cartoon style, not anime, and its audience is small.

### Cited Findings
- Funny Legs (Yana Zavialova): one person, modelling to render; 1-min episodes in 2-3 weeks (one in 9 days); five episodes in five months; no light objects at all, white world, 99% of objects use an Emission shader (flat colour) plus a dark outline, Grease Pencil legs/hair/mouth mixed with 3D bodies, colour rigged through drivers; rendered in Eevee "in a matter of minutes" with Ctrl+F12, no compositing — [BCON 2025 talk transcript, FLb-ow21gB0](https://www.youtube.com/watch?v=FLb-ow21gB0); [conference page](https://conference.blender.org/2025/presentations/4020/). Reception (yt-dlp counts 2026-10-24): episodes ~1,000-2,000 views each (e.g. "Insomnia Has Paws" 2,055; "Find Me If You Can" 1,497), talk 8,972 views — [Insomnia Has Paws](https://www.youtube.com/watch?v=fPS5Wmb8PMs); [Find Me If You Can](https://www.youtube.com/watch?v=wPiCL--gp7Y); [First Anniversary video, 3,756 views](https://www.youtube.com/watch?v=eQQy_Q_lhVE).
- Noggi, "I created a Deadpool Anime... in Blender" (12:55, 2024-09-25): 882,991 views, 43,945 likes — [0v3fXERTktI](https://www.youtube.com/watch?v=0v3fXERTktI).
- Dillon Goo, "I made an ORIGINAL animation for my Blender Animation Course // "CyberKatsu: Recoded"" (5:15, 2020-11-27): 2,959,228 views — [RHL7B3CEaWE](https://www.youtube.com/watch?v=RHL7B3CEaWE); "SOUL MART - OFFICIAL TRAILER" (1:29, 2025-07-04): 574,918 views — [5bHh-Xhbl2A](https://www.youtube.com/watch?v=5bHh-Xhbl2A); BCON 2023 talk "Goo Engine and the Future of 3D Anime" — [EuMlj9XLR6E](https://www.youtube.com/watch?v=EuMlj9XLR6E).
- AsaToshi_2nd, "【Girls Fight】Raichi vs Anne【Blender】" (0:38, 2023-09-30): 2,494,571 views — [G6amQUnOPss](https://www.youtube.com/watch?v=G6amQUnOPss).
- TadayoshiCG, "Anime Scenes made in Blender (Garden of Words by Makoto Shinkai) - Recreation" (0:48): 227,410 views — [41MJ6NtYSJ8](https://www.youtube.com/watch?v=41MJ6NtYSJ8).
- Pierrick Picaut's Western-anime trailer (with Atypique Studio), breakdown in [66AA1HBFMt0](https://www.youtube.com/watch?v=66AA1HBFMt0) and [80.lv](https://80.lv/articles/tutorial-how-to-achieve-perfect-2d-look-in-3d-with-blender); 2D+3D mixing breakdown — [BlenderNation 2025-09-22](https://www.blendernation.com/2025/09/22/how-i-mix-2d-and-3d-animation-in-blender/).
- Gamatora (Johanes Chendra, 2015): solo anime-style short, Freestyle lines, ~8 months alone — [BlenderNation](https://www.blendernation.com/2015/11/27/short-film-gamatora/).
- "The Sun" by Sumineko BeBe (2025): solo 3D artist's sad anime-style short made in Blender; no reception data published — [80.lv](https://80.lv/articles/see-how-animations-for-sad-anime-story-were-created-in-blender).
- "Samurai Blue: Afterimage" anime short (Winterstellar Studios, studio not solo, Blender fork) — [BlenderArtists](https://blenderartists.org/t/samurai-blue-afterimage-anime-short-film/1549188).
- Pro reference: Guilty Gear Xrd GDC 2015 talk (Motomura), recording also on YouTube id yhGjCzxJV3E (via [videohighlight](https://videohighlight.com/v/yhGjCzxJV3E)) — see section 1.

### Inferences
- Big views for solo 3D anime come from strong character appeal and action, not from perfect 2D fidelity; audiences accept "3D anime" (game-CG look) readily. For our story reels the bar is "same character as the 2D art", not "indistinguishable from hand drawing".
- Funny Legs proves a one-person Blender show is sustainable only by cutting scope hard (no lights, no sets, flat emission). That lesson transfers even though the style does not.

### Gaps
- No found example of a solo creator achieving a truly indistinguishable 2D TV-anime full-body walk in Blender; Goo/Noggi work reads as high-end 3D anime.
- Twitter/X examples not searched (needs login).
- Studio Orange (Beastars, Land of the Lustrous) uses 3ds Max/other tools, not Blender; not researched further here.

## 5. Free YouTube tutorials (ranked)

### Takeaway
A short ranked watch list; all free on YouTube. Lengths and dates from yt-dlp 2026-10-24.

### Cited Findings
Anime toon shading, full character
1. Noggi, "Smooth 3D Anime Shading For Impatient People", 22:38, 2026-08-26, Blender 5.x (inferred) — [kU9paK3H374](https://www.youtube.com/watch?v=kU9paK3H374). Newest; links free toolbox and SDF video.
2. Noggi, "I Recreated the "Arcane" of 3D Anime", 22:39, 2026-04-09, Blender 4.2+ Eevee (on screen) — [Ek-qN1joTZM](https://www.youtube.com/watch?v=Ek-qN1joTZM).
3. Mix 3D – 『アブド 』, "Why Your Anime Shaders Look Flat (And How to Fix It)", 24:31, 2026-03-13 — [tLKZQcMYA9M](https://www.youtube.com/watch?v=tLKZQcMYA9M) (shader pack is Patreon; techniques shown free).
4. Comfee Mug, "New Anime Cel/Toon Shader for Blender 4.2 and Beyond [EEVEE] - PART 1 Comfee Tutorial", 5:02, 2024-09-07, Blender 4.2 — [uCplB3zvQks](https://www.youtube.com/watch?v=uCplB3zvQks).
5. SilverWilliam, "Blender anime toon shader and dynamic outline Basic and Advanced", 20:42, 2024-11-22 — [FWNznTiisFI](https://www.youtube.com/watch?v=FWNznTiisFI).
6. Ibrahim 3D, "The most basic toon anime shader - Blender NPR", 2:31 — [yjJWEsjR79Q](https://www.youtube.com/watch?v=yjJWEsjR79Q).
7. Professor Goo, "How to make the Perfect Toon Shader in Blender (Goo Engine) - The Shader Info Node", 19:08, 2022-11-10 (Goo Engine only; for theory) — [iSPU-RaLxrU](https://www.youtube.com/watch?v=iSPU-RaLxrU).

Face shadow control
1. 2AM, "Clean Anime Shading EASY! Edit Normals in *1 MINUTE* in Blender", 8:48, 2022-12-22, Blender 3.x (inferred) — [oKfFi1MpO9c](https://www.youtube.com/watch?v=oKfFi1MpO9c).
2. 2AM, "Get *PERFECT* Anime Face Shadows (Easier Way) in Blender", 17:51, 2022-12-02 (hand-drawn shadow map) — [x-K6bCAl6Qs](https://www.youtube.com/watch?v=x-K6bCAl6Qs).
3. Nhij Quang, "Blender Anime Face Texture Shadow ENG SUB | Nhij Quang", 25:53, 2021-08-08 (node explanation) — [VcaRAhif9ec](https://www.youtube.com/watch?v=VcaRAhif9ec).
4. AnimeXD channel, "Shader facial anime Genshin Impact in blender" — [D3nEolOME50](https://www.youtube.com/watch?v=D3nEolOME50).
5. Royal Skies, "Abnormal Installation & Explanation (In 3 Minutes!!)", 3:32 — [cCEDmxFjQ3k](https://www.youtube.com/watch?v=cCEDmxFjQ3k).
6. Facepalme Dev, "Good Shading WITHOUT Normal Editing in Blender 3D!", 21:12 — [C70nBuCVIYA](https://www.youtube.com/watch?v=C70nBuCVIYA).

Outlines
1. Comfee Mug, "Top 3 Anime Outline Techniques in Blender [EEVEE] - Comfee Tutorial", 6:12, 2024-06-01 — [PX_yRZOdb7M](https://www.youtube.com/watch?v=PX_yRZOdb7M).
2. cockpitsandboobytraps, "Outlines in Blender (Basics of Freestyle, Line Art Modifier and Inverted Hull)", 4:54 — [cO4BDrdUHc0](https://www.youtube.com/watch?v=cO4BDrdUHc0).
3. Ryan King Art, "How to Make a Toon Style Outline in Blender (3 Methods)", 6:21 — [51t6TPvsa5s](https://www.youtube.com/watch?v=51t6TPvsa5s).
4. Vertex Arcade, "Easy Dynamic Outlines in Blender! (Line Weight Variation)", 2:44 — [9yhfjM0d45s](https://www.youtube.com/watch?v=9yhfjM0d45s).
5. SouthernShotty, "EASY Real Time Toon Shader Outlines with new Blender 2.93 Line Art Feature", 13:00, Blender 2.93 (GP v2 UI, older) — [-6eo703C1A8](https://www.youtube.com/watch?v=-6eo703C1A8).

Making 3D look 2D (motion, camera, comp)
1. Pierrick Picaut, "5 Pro Tips to Achieve the Perfect 2D Animed Look in 3D using Blender!", 8:21, 2024-11-20 — [66AA1HBFMt0](https://www.youtube.com/watch?v=66AA1HBFMt0). Best single video for the motion/camera side.
2. Trevor Carlee, "How to animate on 2s in Blender ... NON-DESTRUCTIVELY!", 1:41, 2023-06-07 — [nLj6Y5OTnjI](https://www.youtube.com/watch?v=nLj6Y5OTnjI).
3. PIXXO 3D, "Make 3D Look 2D | Tutorial For Beginners | Blender 4.3", 10:40, 2025-01-04, Blender 4.3 — [Elx4CWDpZcQ](https://www.youtube.com/watch?v=Elx4CWDpZcQ).
4. Isaac, "Right way to get the 2D look in 3D Blender!", 6:36, 2024-05-18 — [rjWToAEEcdI](https://www.youtube.com/watch?v=rjWToAEEcdI).
5. Yana Zavialova, "Funny Legs: a 2D show by a 3D animator — Blender Conference 2025", 20:24, 2025-09-17 — [FLb-ow21gB0](https://www.youtube.com/watch?v=FLb-ow21gB0).
6. Dillon Gu, "Goo Engine and the Future of 3D Anime" (BCON 2023), 22:49, 2023-10-27 — [EuMlj9XLR6E](https://www.youtube.com/watch?v=EuMlj9XLR6E).
7. Press Up Studios, "HOW TO DO CHOPPY ANIMATION IN BLENDER", 4:37 — [hfUbh6igfpA](https://www.youtube.com/watch?v=hfUbh6igfpA).

Backgrounds
1. PolyPaint, "The ABSOLUTE BEST Way to Create 3D Anime Backgrounds in Blender", 7:44, 2024-10-10 — [hM_uhazFOl0](https://www.youtube.com/watch?v=hM_uhazFOl0).
2. PolyPaint, "Mastering 90s Anime aesthetics in Blender with Grease Pencil", 12:58, 2025-01-13 — [_V6-hyMu0mk](https://www.youtube.com/watch?v=_V6-hyMu0mk).
3. Stay Tooned, "My 2D + 3D Blender Animation Workflow (Overview)", 4:51 — [iB-176j7ONs](https://www.youtube.com/watch?v=iB-176j7ONs).

### Inferences
- Watch order for us: Picaut 5 tips -> Noggi 2026 shading -> 2AM normals (face) -> Comfee outlines -> Trevor Carlee 2s. About 70 minutes total.

### Gaps
- Blender versions for most videos are not stated on screen; only dates are verified. GP v3 (4.3+) changed the Line Art UI, so pre-2024 outline videos need translation.
- Video content for items not transcribed (most of the list) was not checked beyond title, length and date.

## 6. Render time per frame, 1080x1920 Eevee cel character + background, 16 GB Apple Silicon

### Takeaway
Measured locally (not estimated): on this Mac (Apple M5, 16 GB, Blender 5.2.2 LTS), a cel-shaded proxy figure
(~48k faces, Shader to RGB + Constant ramp + Emission, one sun) in front of a 2160x3840 image-plane background
renders at ~1.65 s/frame (16 samples) without Line Art and ~3.0 s/frame with Line Art; ~2.2 s and ~3.7 s at 64
samples. A real rigged character (more faces, armature deform, hair) is likely 3-8 s/frame with Line Art (ESTIMATE).
A 30 s reel at 24 fps on 2s = 360 unique poses but 720 frames -> roughly 0.5-1.5 h (ESTIMATE).

### Cited Findings
- Local test, script `celtest.py` (scratchpad), 6 frames each, headless `-b --factory-startup`: no Line Art, 16 samples: 1.92, 1.64, 1.63, 1.76, 1.64, 1.63 s; Line Art, 16 samples: 2.21, 3.17, 3.03, 3.02, 3.01, 2.99 s; Line Art, 64 samples: 2.56-3.85 s; no Line Art, 64 samples: 2.17-2.40 s. Output frame checked visually (lines present). Proxy = six subdivided UV spheres, not a real character.
- Older public baseline: MacBook Air M1, Eevee 4K, a "creature" render 12.4 s first frame and 1.85 s second (shader compile on first frame) — [BlenderArtists Mac thread](https://blenderartists.org/t/mac-m3-hardware-accelerated-rt-part-1/1264658?page=421).
- Funny Legs (flat emission, no lights, Eevee): whole episode renders "in a matter of minutes" — [FLb-ow21gB0](https://www.youtube.com/watch?v=FLb-ow21gB0).
- Blender 5.1 made EEVEE shader compilation faster — [Blender 5.1 release notes](https://developer.blender.org/docs/release_notes/5.1/).

### Inferences
- Since frames on 2s repeat, render only odd frames (frame_step 2) and duplicate them in ffmpeg; halves render time. Line Art cost scales with geometry, so exclude the background (it is an image plane anyway) from Line Art.
- Samples: a flat cel look needs few samples (16 is enough for anti-aliasing of hard edges at this size).

### Gaps
- Not measured on the real lead model (none rigged yet); the 3-8 s figure is an estimate.

## 7. Backgrounds: painted / AI 2D background behind a 3D cel character, matching light

### Takeaway
Standard anime practice is a flat painted background that is panned/scaled in 2D, with the 3D cel character composited
on top. In Blender: background as an emission image plane (or a separate render layer / plain PNG composited later),
character on its own view layer with transparent film, one sun aimed to match the painting's light direction, and the
character's shadow colour picked from the painting's shadow tones. Shared grading/grain at the end binds them.

### Cited Findings
- Picaut: flat backgrounds, animated by position/scale to match framing; 80s anime backgrounds were one painting or a few at different speeds for fake parallax; he built a 3D base and painted over it in Photoshop for a hand-painted look; final comp adds slight blur, grain and chromatic aberration to fake an older series look — [transcript, 66AA1HBFMt0](https://www.youtube.com/watch?v=66AA1HBFMt0).
- Layered approach: character/foreground, midground and background as separate render layers, the background "just an image on a plane"; each layer colour-graded in the compositor, dust between layers, final softening/sharpening/grain — [BlenderNation Sun Bleached](https://www.blendernation.com/2023/03/27/behind-the-scenes-sun-bleached/).
- Keep Freestyle off the background layer; use the same light sources on a separate layer to keep shadows consistent — [Panther Dynamics](https://pantherdynamics.yolasite.com/panther-dynamics-blog/2d-animation-in-3d-software).
- Z Combine node can merge 2D images with depth — [BlenderArtists](https://blenderartists.org/t/image-as-planes-or-image-node-for-roto-character/1528448).
- Noggi's look: character lighting redone in comp from Normal / Diffuse Color passes; painterly backdrop — local notes on [Ek-qN1joTZM](https://www.youtube.com/watch?v=Ek-qN1joTZM).
- Funny Legs uses almost no sets: a background appears only if it helps tell the story — [FLb-ow21gB0](https://www.youtube.com/watch?v=FLb-ow21gB0).

### Inferences
- For our pipeline: render the character with transparent film as a PNG sequence and composite over the ChatGPT-painted background in HyperFrames/ffmpeg (already our stack), which also lets pans/zooms happen in 2D as Picaut recommends. A contact shadow (soft dark ellipse under feet, drawn or a shadow-catcher plane) keeps the walker grounded.
- Light match: read the light direction and the shadow hue from the painting; set the sun to that direction and the ramp's shadow colour to a darker, slightly cooler/saturated version of the base, sampled against the painting's shadows.
- Walking full body across a static painting needs the background to scroll (walk-in-place cycle + background pan) or the character to cross a locked frame; the first is the classic TV-anime way and is cheaper.

### Gaps
- No source specifically on matching AI-generated backgrounds to a 3D cel character; the advice above is assembled from general compositing sources.
- How close it can get: no blind audience test found; the judgment "reads as high-end 3D anime, not indistinguishable from hand drawing" is inference from the examples in section 4.
