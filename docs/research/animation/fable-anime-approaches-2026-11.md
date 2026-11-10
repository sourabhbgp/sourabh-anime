# Anime character animation without video models: what is missing, and the route to bet on (2026-11-10)

Independent research for Sourabh. Scope rule from him: **no AI video models of any kind** (Wan, AniSora, Kling, ToonCrafter,
first-last-frame and the rest). That family is excluded and not ranked here.

How to read this: every web claim has a link. Links I opened and read on 2026-11-10 are plain. Links I only saw in a search
result are marked "search summary" or "not opened". I cannot watch video, so quality claims about other people's clips are
"as described by the source", never my own eyes. Things I could not check are marked **(unverified)**.
I did look at your own renders (`lab/blender-walk/render/side_v7_strip.png`, `hero3d/shots/walk-review-q34.png`) and notes.

## 1. The short answer

1. **You are not missing a tool. You are missing the second half of every method.** Several methods got many rounds
   (cutout walk v1 to v7, hero judge rounds r3 to r6 and w1 to w6), but the rounds polished model parts. None reached all
   three at once: a dressed on-model character, pose-to-pose anime timing, and a composited finish over a painted plate.
   Two of them (the code-built 3D hero and the "GIF approach C" redraw) are each half of a pipeline and were never joined.
2. **The route to bet on: the 3D hero as layout and motion guide, with a drawn finish on top.** Render the hero's pose on
   twos, then redraw each rendered frame as a drawn cel (ChatGPT/Codex or klein, images only), paste cels over one fixed
   painted plate. This is your GIF approach with the weak part (a tiny, drifting GIF) replaced by a perfect on-model guide.
   Be clear about what this is: it **reopens per-frame redraw, which you closed on 2026-10-24**, and I found no outside
   precedent for it. That is why the test starts with a one-hour kill check.
3. **Second-best: a 2D mesh rig for close-up acting only** (breath, hair, head tilt, blink over See-through layers). It
   fixes "held frames" in dialogue shots, which are most of every reel. It will never walk.
4. **HyperFrames verdict:** your doubt is right. Keep it as camera, compositor and assembler. It is not a character animator.

## 2. Where I push back on past calls

- **"Blender toon dropped" was a verdict on a stand-in.** The cloak test had a faceless sphere head, stick arms and blob fists
  (your own `lab/cloak-walk/NOTES.md` on branch `lab/cloak-walk` says identity "is the first thing a viewer sees"). It also
  tested the hardest thing first: simulated cloth. Arc System Works used no cloth simulation on Guilty Gear Xrd because "it
  just doesn't look 2D" (GDC 2015 talk, cited in your own `docs/research/reports/Blender anime walk pipeline.md`; not
  reopened by me). The test proved that sim cloth on a mannequin looks odd. It did not test 3D toon.
- **The 3D hero's 5/10 is a motion and finish score, not a model score.** Your ratings: face "much better", code-keyed hands
  3/10, walk 5, mocap arms 6 to 6.5. The model is the best on-model full body you own (I looked at the 3/4 walk strip: face,
  hair, tee and slippers all read as him). The walk notes list the faults: knee bent 18 to 21 degrees at heel strike where
  the spec says 0 to 5, motion low-passed and reduced in strength, head fully stabilised, one oval shadow, no cloth lag, a
  plain beige floor, and no twos render of the walk (`hero3d/notes/walk.md`, items 1 to 9; twos renders do exist for the arm
  and head clips). Two lessons: an agent keying motion by code scored lowest, and captured motion scored highest. So the
  motion must come from a performance or a proven cycle, then be reduced to keys, not invented in code.
- **The one thing you said "felt like anime walking" was never finished.** The Rigify stand-in walk on twos
  (`~/Desktop/blender-experiments/scenes/04-walk-test/`) got the motion verdict you want, then was dressed only with a
  faceless cloak figure. That is an unfinished thread, not a failed one.
- **You ask each method to do every shot. Anime does not.** TV anime mixes: drawn close-ups for acting, 3DCG for things that
  must move through space. A 2016 production explainer lists 3DCG use for mecha, vehicles, fights, camera pans and group
  dance, and says the hard part is applying 3D to limited-animation timing
  ([KAORI Nusantara](https://www.kaorinusantara.or.id/english/866/debunking-anime-production-myths-part-4-3d-vs-2d)).
  Your drawn stills with lip flap are already good for close-ups. The gap is only transit and action shots.
- **Where you were right:** RIFE on line art, per-frame AI walks built from photo poses, paper-doll cutouts, and
  "Live2D is poor for walks". Keep those closed.

## 3. Why the attempts looked "bald" or off

What I see in the files, matched to what the industry does:

| Symptom | Cause in your tests | What anime does |
|---|---|---|
| "Faceless, bald, odd" | Placeholder body and head in the cloak test | Nothing is judged before the character is on model |
| "Soft, unnatural" motion | Mocap smoothed and scaled down; code-keyed arms drifting between poses | Pose to pose: strong keys, held, few in-betweens favouring one key. 3D teams without limited-animation sense fail on "movement, timing, and sense of weight"; the fix was a 2D director setting the timing ([KAORI Nusantara](https://www.kaorinusantara.or.id/english/866/debunking-anime-production-myths-part-4-3d-vs-2d)) |
| "Flat motion graphics" | Rigid cutout parts: no drawing ever changes, no foreshortening, no torso twist (the v7 side walk is on model but every limb is one sprite) | The drawing changes every pose |
| Looks 3D | Character alone on a plain plate, pure black even lines, no grade | Photography pass: cel over painted background, shadow colour picked from the plate, contact shadows, diffusion, grain |
| Cloak test twos stepped the whole picture | Whole frame held on twos, camera and set too (the cloak notes say so) | Character on twos, camera and background on ones |
| Face reads 3D | Mesh face lit by the light | Studios cheat the face per camera. On Land of the Lustrous, Orange used "Camera-O-Matic" to keep flat 2D expressions at any angle, plus "countless hand-drawn corrections" ([Sakuga Blog](https://blog.sakugabooru.com/2019/12/04/beastars-traditionally-excellent-modernity/)) |
| Hair dead or jelly | Rigid clumps or sim | Hand-keyed bones, one drawing late (overlap), no sim |

The pattern: every test stopped before the two steps that create the anime read, which are **timing by keys** and
**the finish (drawn line plus compositing)**.

## 4. What others are actually doing (non-video routes only)

Honest finding: in about 25 searches I found **no solo creator publishing anime-grade character animation made with image AI
and no video model**. The creator guides I found all use video models. The non-video work that exists falls in five groups.

- **3D made to look 2D.** Studio Orange: on Land of the Lustrous, 2D previs drawn by veteran animators and followed closely,
  plus hand-drawn corrections; on Beastars, separate motion capture for body and face, with some elements drawn in 2D
  ([Sakuga Blog](https://blog.sakugabooru.com/2019/12/04/beastars-traditionally-excellent-modernity/);
  [80.lv](https://80.lv/articles/how-anime-studio-behind-beastars-trigun-stampede-makes-3d-animation-look-2d)). Solo: Noggi,
  AsaToshi, Dillon Goo (Goo Engine, a Blender fork for anime:
  [GameFromScratch](https://gamefromscratch.com/goo-engine-blender-for-anime/), not opened). Technique sources already in
  your Blender report, not reopened by me: Arc System Works
  [GDC 2015 talk](https://www.youtube.com/watch?v=yhGjCzxJV3E) and
  [toon line slides](https://docswell.com/s/ASW_Academy/5LVY67-GG-Toonline-Eng),
  [Noggi's tips](https://noggi.substack.com/p/tips-to-supercharge-your-3d-anime),
  [Pierrick Picaut](https://www.youtube.com/watch?v=66AA1HBFMt0), and a
  [2D sequence beside its 3D reference](https://80.lv/articles/check-out-this-2d-anime-sequence-compared-to-its-3d-reference).
  That report concluded: expect "good 3D anime", not "hand drawn".
- **3D or video frames redrawn one image at a time (your bet 1 family).** No anime-grade example found in three targeted
  searches. What the sources say, all search summaries, not opened: per-frame diffusion flickers by nature and control
  images do not cure it ([The Neural Base](https://theneuralbase.com/controlnet/learn/intermediate/temporal-consistency-challenge/));
  a production R&D paper on style transfer for 3D animation fights the same noise by feeding earlier output frames back in
  as style examples ([review](https://www.themoonlight.io/en/review/a-practical-style-transfer-pipeline-for-3d-animation-insights-from-production-rd));
  game makers report that general image models "wobble" and drift in palette across a walk sprite sheet
  ([vendor blog](https://sorceress.games/blog/ai-sprite-generator-pixel-walk-cycles-idles-and-vfx)). None tested a
  3D render of the same character as the input, which is the one thing you have that they did not.
- **Layer split plus mesh rig (VTuber pipeline, now partly automatic).** See-through (SIGGRAPH 2026, Apache 2.0) splits one
  anime image into up to 23 inpainted layers; it says plainly it is not image-to-Live2D
  ([GitHub](https://github.com/shitagaki-lab/see-through)). Your cutout walk layers (`L_front_hair.png`, `hero_side.psd`) look
  like its output (inferred from file names). On top of it:
  StretchyStudio (MIT, browser, DWPose auto-rig, mesh warp, shape keys, exports Spine 4.0 JSON, about 527 stars, no CLI:
  [GitHub](https://github.com/MangoLion/stretchystudio); author calls it early with bugs:
  [Reddit snapshot](https://reddit.sentinel-team.org/posts/1sjj7ta/snapshots/2026-04-13T16%3A49%3A44.836172Z)).
  Research: Bunraku (July 2026) predicts Live2D meshes and keyposes from one image, says large turns are under-shot, no code
  release seen, and prices a hand-made full-body Live2D model at "four to eight weeks and about $1,000"
  ([alphaXiv](https://www.alphaxiv.org/abs/2607.27348)).
- **Code-drawn cartoons with Claude.** Covered in section 6. Mascots and explainer figures, not anime.
- **Line-art in-betweening research.** The 2026 work has moved to video models (for example a SIGGRAPH 2026 talk from Kyoto
  University, [lab page](https://www.image.media.kyoto-u.ac.jp/en/publication/conf-intl/202607-siggraph_talk/)), so it is
  out under your rule. The non-video options are older: AnimeInbet (ICCV 2023, vectorised line art only, research code:
  [paper](https://openaccess.thecvf.com/content/ICCV2023/html/Siyao_Deep_Geometrized_Cartoon_Line_Inbetweening_ICCV_2023_paper.html),
  search summary, not opened)
  and CACANi (commercial vector in-betweening and auto-paint, needs clean vector keys:
  [AlternativeTo](https://alternativeto.net/software/cacani/about), listing only). Neither beats your ChatGPT in-between
  sheets for coloured art. **No non-video in-betweener is worth a test today.**

## 5. The families, scored on your four constraints

Face = holds the locked face. Body = full-body motion, not a bust. Agent = Claude Code can drive it by script on the Mac or
Modal. Cost = fits free tools plus about $30.

| Route | Anime ceiling | Face | Body | Agent | Cost | Learning curve | Verdict |
|---|---|---|---|---|---|---|---|
| **3D hero as guide + drawn redraw per frame** (new, c) | High if boil is controlled; it is a drawn frame | Good: guide is already him; face pasted from locked art | Yes, any angle | Yes: Three.js render, Codex/klein edits, your cel compositor | Free; about 10 to 14 images per walk cycle | Low: every piece already exists in your repo | **Bet 1**, unproven, reopens a closed route |
| **Anime-grade 3D, finished** (b) | "Good 3D anime" | Same boy every frame; face reads 3D up close | Yes | Yes (Three.js now; Blender headless) | Free | Medium: timing and compositing craft | Fallback finish for wide shots; produced by the same test |
| **2D mesh rig on See-through layers** (a) | High for busts, about 30 degrees of head turn at most ([Siliconera](https://www.siliconera.com/live2d-euclid-gives-2d-anime-a-3d-body-to-swivel-in/), old figure, search summary only) | Perfect: it is the drawing | No | Live2D editor: GUI, external API only ([docs](https://docs.live2d.com/en/cubism-editor-manual/external-application-integration-api/), search summary). Spine: JSON is documented with gaps ([format page](https://en.esotericsoftware.com/spine-json-format)); runtime licence terms **(unverified)**. Inochi2D: mid-rewrite, no headless mode found ([GitHub](https://github.com/Inochi2D/inochi2d), search summary). Simplest: our own WebGL mesh warp in HyperFrames | Free | Low for our own warp; high for Live2D by hand | **Bet 2**, close-ups only |
| VRoid / VRM cast | Generic "VRoid face" | Weak for the lead | Yes, with visemes and blink shapes built in | VRoid Studio is GUI only; Blender VRM add-on has a Python API, version 4.10.4 dated 2026-11-04, lists Blender 4.2 LTS and marks 5.3+ unsupported ([Blender Extensions](https://extensions.blender.org/add-ons/vrm/)): check against your 5.2.2 | Free; VRoid's own assets are commercially usable per its guidelines (search summary; page blocked my fetch) | Low, but a person must click through VRoid | Only as a fast guide body for Mummy and Papa later |
| Image-to-3D for anime (StdGEN, CVPR 2025: body, clothes, hair as separate meshes from one image, [project page](https://stdgen.github.io), search summary) | Unknown **(unverified)** | Unknown | Needs rigging | Modal GPU | Small | High: research code, then rigging | Not now; you already have a better hand-built hero |
| Code 2D (SVG, canvas, Rive, Lottie, HyperFrames) (f) | Mascot or explainer | No (your own SVG plan made face match gate 1) | Puppet | Excellent | Free | Low | Compositor only |
| Moho, Cartoon Animator, After Effects + Duik | Good cutout TV look in skilled hands | Yes | Puppet walks | GUI first; weak for an agent **(from memory, unverified)** | Paid | High: full animation apps | Skip: same puppet look you rejected, less scriptable |
| OpenToonz, Krita, Grease Pencil frame by frame | Real anime, for someone who draws | n/a | Yes | An agent cannot draw there | Free | Very high: drawing skill | Skip |
| EbSynth (example-based style propagation, not a generative model) | Smears on big moves, like RIFE **(my expectation; its FAQ page returned 404)** | - | - | Unclear | - | Low | Skip unless bet 1 boils badly |
| AI video models (e) | Excluded by your rule | | | | | | |

## 6. The HyperFrames claim, specifically

HyperFrames is a renderer: an agent writes HTML, it seeks the page frame by frame and encodes MP4. HeyGen's own page lists
GSAP, SVG "animated illustrations", canvas and WebGL, and its example categories are promos, explainers, data charts,
simulations and generative art. Characters and rigs are not mentioned
([HeyGen docs](https://developers.heygen.com/motion-graphics); a third-party review adds Lottie and Three.js adapters:
[The Menon Lab](https://themenonlab.blog/blog/hyperframes-claude-code-writes-renders-videos)).

The "Claude made a 2D animation" projects I could trace are all **characters drawn by maths**:

- ClaudeAnimationBase: p5.js plus p5.brush, the Clawd mascot with 31 emotions, brush and boiling-line look, about 2.8k stars
  ([GitHub](https://github.com/JohnHeibel/ClaudeAnimationBase)).
- claude-animation-skill: Node canvas, a procedural jointed ant rig, big-head "chibi" and "bean-bodied" people
  ([GitHub](https://github.com/buildwithhanif/claude-animation-skill)).
- animdsl: Rust, bezier-curve characters with spring hair; its author says the output "still looks like what it is"
  ([HN Showcase](https://hnshowcase.com/post/47108065/a-2d-animation-dsl-every-line-written-by-claude-zero-human-c)).
- A Russian "Claude plugin makes 2D videos" tutorial: code-drawn simple figures synced to a voiceover
  ([transcript](https://sozai.app/transcript/claude-plugin-create-2d-videos/index.md)).
- A list of about 180 Claude video skills: the character entries are a mascot kit, paper-cut and stick-figure explainers; no
  Live2D, Spine or anime entry in the part I read ([GitHub](https://github.com/zhuyansen/awesome-claude-video-skills)).

None shows a human anime character with volume, a head turn or overlapping limbs. I could not find one specific viral
HyperFrames character clip to dissect **(unverified which post you saw)**. Ceiling: charming mascot or explainer cartoon. Your
Three.js hero is already past anything in this group. Rive and Lottie are playback formats for vector rigs made by a
designer; they add nothing here.

## 7. The bet: 3D guide, drawn finish

Why this one:

- It joins your two best partial results. GIF approach C "moves more naturally" than hand-picked keys and kept a rock-still
  room; its faults were the guide (tiny, drifting, 5 frames a cycle) and hand boil (`lab/gif-test/REPORT.md`). The 3D hero
  gives a guide with exact spacing, planted feet (0.00 cm slide measured), any angle and any frame count.
- It changes the one thing that sank the per-frame AI walk. That chain invented the boy from a photo pose each frame. Here
  the input frame is already him in his colours, so the edit only has to turn a render into a drawing.
- **The evidence against it, stated plainly.** Your walk-test README concluded "a fix pass cannot cure per-frame drift".
  Your two nearest data points both drifted: `swap_id.py` (identity flicker every drawing) and GIF test C (hand length and
  finger shape boiled, and the hand moved about 40 px off the plate's hand). Outside sources say the same about per-frame
  redraws (section 4). My bet is that a same-character 3D guide shrinks the drift enough; nobody has shown that.
- It is the industry's own hybrid: 3D layout, drawn on top.
- A walk cycle is a one-time asset: about 9 to 14 drawings, looped in every reel.

Main risk: line and shape boil between redraws. Controls: several poses per sheet (your in-between sheet trick), snap colours
to the fixed hero palette, paste the face from locked art per angle, hold on twos or threes where slight boil reads as
hand-drawn.

### The 1 to 2 day test (reuse the shot that failed: the side or 3/4 walk)

0. **One-hour kill check first, before any motion work.** Take about 12 frames that already exist
   (`hero3d/shots/walk-frames`, 3/4 view), redraw them as cels, flip them on twos. If the face, colours or proportions
   flicker even after palette snap and a pasted locked face, stop here: bet 1 is dead and nothing else was spent.
1. **Fix the guide motion (half a day).** Do not key it by code; that scored 3/10. Take the motion from the Rigify walk you
   said felt like anime (`~/Desktop/blender-experiments/scenes/04-walk-test/`), or from the captured walk, and reduce it to
   four poses per step (contact, down, passing, up) with stepped holds and no smoothing. Corrections on top are small and
   measurable: straight front knee at contact, more hip bob, head allowed to lag, tee hem and hair one drawing late.
2. **Render three finishes of the same 4 to 6 seconds over one painted plate** (`lab/blender-walk/src/bg_side.png`):
   - A: the 3D hero, character on twos, plate and camera on ones, with a photography pass (shadow colour from the plate, a
     contact shadow per foot, soft diffusion, grain, lines dark brown not black).
   - B: each unique pose from A redrawn as a cel (Codex or klein, guide frame plus master sheet as references), then your
     existing register, palette snap and cel paste.
   - C: the existing cutout walk v7 as baseline.
3. **Add one cut** from the walk to an existing drawn close-up with lip flap, to test the mixed grammar.

**Good looks like:** at phone size B reads as one boy walking in a drawn show, feet planted, no face or colour flicker, boil
no worse than GIF test C; the cut to the close-up does not feel like two boys. Sourabh rates B at 7 or more, or A at 7 or
more for wide shots.
**Kill:** B flickers identity after two rounds of controls and A still reads "3D, soft". Then full-body motion stays as key
poses, holds and smears, and effort goes to bet 2.

## 8. Second route: mesh rig for close-ups

See-through layers of an approved close-up, a small WebGL mesh warp inside HyperFrames (no new app): breathing, hair clumps
with delay, head tilt and a turn of 10 to 15 degrees by layer parallax, blink, your lip flap on top. One day. Good: a
dialogue shot that is alive for 5 seconds with no visible warp of the face. This respects "no part warps" because the
deformation runs on rig layers, as your anime-stack note allowed.

## 9. Not verified

- I watched no video. Other people's quality is as their pages describe.
- Spine runtime licence and prices, Moho and Cartoon Animator scripting, CACANi platform: from memory, not checked.
- VRoid guidelines and Live2D API pages: search summaries only (fetch blocked).
- ASW, Noggi and Picaut points come from your own Blender report's citations, not reopened.
- All sources on per-frame redraw flicker (section 4) are search summaries.
- Whether See-through made your cutout layers is inferred from file names.
- Whether the Rigify walk file still exists and can drive the Three.js hero: the folder exists, the transfer is untested.
- Whether any tool newer than these exists that my searches missed.
