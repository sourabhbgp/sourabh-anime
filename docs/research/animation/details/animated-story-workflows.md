# Animated story reels: tools and pipelines (research, 2026-09-28)

Question: how can a solo creator, with Claude Code doing most of the work on an M5 16 GB Mac, make
30 to 45 s Hindi story reels where Mummy and Beta (painted 2D ChatGPT art, Chinku voice from
ElevenLabs) talk in sync, emote, gesture, walk, with camera moves? Top criterion (Sourabh):
**character consistency**, the same Mummy and Beta across 10 to 15 shots and across reels. Cost second.

Already rejected, not re-proposed: Ken Burns on stills; the HTML/GSAP cut-out puppet with rigid
limbs and drawn mouths; heavy local talking-head models (LivePortrait, SadTalker, MuseTalk).

Method: five parallel web research passes (creator tutorials, editors and rig tools with MCP,
lip-sync services, image-to-video services, local Mac models), about 150 sources. Limits: Reddit
and X blocked every fetch (403), so community evidence is mostly YouTube tutorials (metadata and
transcripts) and blogs, many with affiliate links. The search budget ran out in some passes; items
marked "unverified" were not confirmed on a primary page. **Nobody has published a test of these
tools on flat painted 2D faces with Hindi audio.** Every quality verdict below on our art style is
inferred until we run the test at the end.

## The short answer

1. The winning pattern in 2026 is **audio-first, image-driven**: keep the exact ChatGPT panel as the
   first frame and let a model animate it. For talking shots, an image-plus-audio lip-sync model
   (Hedra Character-3, Kling AI Avatar v2, InfiniteTalk) takes our panel and our Chinku mp3 and
   moves the face, head and shoulders. For action shots (walk, reach, turn), image-to-video from the
   same panel with a character reference (Kling 3.0 Elements, Vidu Q2 references), audio off, short
   clips. HyperFrames keeps doing assembly, stickers and the sound mix.
2. Consistency ranking of mechanisms, best first: (a) rigs that move the exact drawing (Live2D,
   Spine, Moho, After Effects Puppet) ; (b) image-plus-audio lip sync (frame 1 is our drawing,
   small drift after) ; (c) image-to-video from our start frame plus reference images ; (d) text or
   reference-only generation (Veo, Sora-style), which redraws the character every shot.
3. Video editors and their MCP servers (Premiere, Resolve, CapCut, Final Cut, Descript, Canva,
   FFmpeg) only cut and assemble. None of them animates a character. They do not solve our problem.
4. Hindi is the main unknown. Every lip-sync model follows the audio waveform, so Hindi should
   work, but only Hedra claims Hindi (vendor claim); Kling Avatar lists English, Chinese, Japanese,
   Korean. It must be tested.
5. Budget: about **$65 to $90 a month** for 8 reels on the recommended pipeline, about $25 on the
   cheapest one. Both first tests can run on free tiers (watermarked, fine for a test).

## 1. What creators actually use (2025 to 2026)

All anecdotal (YouTube tutorials, dates and views as of 2026-09-28).

**Hindi "cartoon video kaise banaye" channels: Google Flow is the default.** ChatGPT writes the
story and prompts, Nano Banana (in Flow) makes the images, Veo 3.1 Fast makes each clip with native
Hindi dialogue, CapCut/VN/Filmora joins them.
- Learn AI with Ritika, "Make FREE 3D Cartoon Animation Ai Videos, Dialogues + Lip Sync",
  2026-05-15, 242k views: https://www.youtube.com/watch?v=0S2LQP4d-i0
- Technical Mukut, "AI Se 2D Cartoon Animation Video Kaise Banaye? Full A to Z Course (2026)",
  2026-09-16: https://www.youtube.com/watch?v=1I8cx4Re32I
- Raj Pasi, "Google Flow Characters Tutorial, Consistent Character Kaise Banaye", 2026-07-08, 48k
  views: Flow's saved "Characters" (a multi-angle sheet saved under a name, picked in every scene):
  https://www.youtube.com/watch?v=4RAV9Rmv3aU
- Shivarth Raaz Shukla 2.0, "Long Ai Video kaise banaye || Full Course || 3D Cartoon", 2026-08-12,
  465k views: https://www.youtube.com/watch?v=EhAbLMLG-BA
- Weak points they admit: output is almost always 3D Pixar style; the character's **voice changes
  between clips** (Raj Pasi, 2026-05-01: https://www.youtube.com/watch?v=GbjJeNBCWIs); you do not
  choose the voice. For us, this chain would throw away Chinku.

**English "consistent cartoon with lip sync" chains.** ChatGPT or Nano Banana Pro character
sheet, then Grok Imagine or Kling 2.6/3.0 image-to-video with the dialogue in the prompt, CapCut.
- The AI Blueprint, 2025-12-25, 554k views (Grok Imagine): https://www.youtube.com/watch?v=stysNDEAqVA
- Dan Kieft, "How To Create Long AI Animation Videos With Consistent Characters - Kling 3.0",
  2026-03-31, 204k views: start/end frames, Omni multishot with up to 3 Elements (character sheet
  so clothes stay fixed). Admits every native-audio clip gives a different voice (fix: ElevenLabs
  voice changer on each clip) and that Kling 3.0 "tends to have issues with lip syncing" on heavy
  dialogue: https://www.youtube.com/watch?v=0CjArtUh_Wg

**Audio-first chain (closest to ours).** 2D Animation 101, "Your AI Lip Sync Looks Bad Because
You're Missing This", 2025-12-17: character sheets, one panel per spoken line, ElevenLabs v3
voices, an image-plus-audio animatic, **Hedra animates the talking shots from panel plus uploaded
audio**, Veo 3.1 for non-talking shots, upscale, edit. Reported $57 and 15 hours for a first short,
$27 and 10 hours on repeat: https://www.youtube.com/watch?v=P56YZHUKZnc

**Agent-driven 2D storytime.** Skai Generated, "How I Make Viral 2D Animation Videos with Claude
Code", 2026-07-14, 36k views: Claude Code plus the Higgsfield MCP writes the character sheet
(front, side, 3/4, negative prompt), scene images and motion prompts, then generates. Narrator only,
no lip sync. Asks for subtle motion "because fast motion is usually where AI animation starts
warping". 22.5 credits per 5 s 720p clip: https://www.youtube.com/watch?v=NZ596meuUK8

**Two speakers in one frame.** Emmanuel Crown, "How to Lip Sync Multiple ChatGPT Characters in One
Scene", 2025-05-24, 96k views (ChatGPT images, ElevenLabs, Kling/Runway/Dreamina):
https://www.youtube.com/watch?v=OtSayMzdAk4

**Rig chain.** Reallusion Magazine, 2025-07-03: ChatGPT script, AI images, ElevenLabs, Photoshop
layers, rigged in Cartoon Animator 5. The animator redrew mouths and eyes by hand because AI ones
"lacked the consistency and expressiveness needed for proper lip sync":
https://magazine.reallusion.com/2025/07/03/using-ai-tools-to-speed-up-cartoon-animator-workflow/

**Consistency practice that recurs everywhere** (Neolemon 2026-05-04,
https://www.neolemon.com/blog/kling-ai-grok-ai-character-consistency-tips/ ; Vidu blog; atlascloud):
- One locked multi-angle character sheet (front, 3/4, side, face close-ups, flat background), fed
  as a reference on every shot, plus a fixed start frame.
- References at 1024 px or more (low-res references are blamed for most Kling Elements failures).
- Clips of 3 to 8 s, one model and mode for the whole series, subtle motion.
- Never write "cinematic" or "detailed"; write "flat 2D, painted, no 3D shading". 3D drift is the
  default pull.
- Illustrated characters are the most fragile: a small change in eye shape or hair silhouette reads
  as a different person (Elser AI blog, 2026-08-05, vendor).

## 2. Editors and motion tools an agent can drive

Question per tool: does it help **character** animation, or only cutting?

| Tool | Agent route (checked 2026-09-28) | Character value | Mac, price | Notes |
|---|---|---|---|---|
| Live2D Cubism | Official WebSocket API; Cubism 5.4 alpha edit API with a small MCP (nana7chi/CubismExternalEditMCP, 29 stars, needs the alpha); motion3.json files are plain JSON; Web SDK renders in a browser | High, least stiff (mesh warps the painted art) | Native; FREE edition exports up to 1280x720 (portrait unclear), PRO about $100/yr (third party), 42-day trial | Volume-based lip sync from an audio file works in any language. Rigging is 1 to 3 days per character for a skilled human (estimate) |
| Spine 2D | CLI imports JSON, exports video; young MCPs (1 to 16 stars) | High on Professional (meshes, IK) | $379 one-time Pro; Essential $69 has no meshes | No audio lip sync; use Rhubarb cues |
| Rive | ODU33104/rive-mcp (16 stars, 2026-09-14): JSON to .riv with bones and mesh, one-call PNG auto-rig, headless WebM render | Medium-high, unproven | Free; export needs Cadet $9/mo | Most agent-native rig tool, but immature |
| Moho Pro 14 | Lua scripting; Kveto/MohoMCP (15 stars, GUI bridge) | High on paper | $399.99 (Debut $59.99) | Audio lip sync built in; Rhubarb exports Moho .dat |
| After Effects + Duik | ExtendScript, aerender CLI; after-effects-mcp (Dakkshin, 670 stars, slowing) | High (Puppet mesh on bitmaps, Duik IK and walks) | Rs 734/mo alone, Rs 1,199/mo CC Pro | No audio lip sync; Rhubarb via script |
| Adobe Character Animator | No API | Medium for a human, low for an agent | In CC Pro | Transcript lip sync is English-only per Adobe community replies |
| Cartoon Animator 5 | No known API | None for us | **Windows only**; Reallusion says no Mac version after CTA5 (https://kb.reallusion.com/Product/53088) | Ruled out |
| Toon Boom Harmony | JS/Python scripting, no MCP | Medium for a human | Expensive, steep | Not worth it here |
| Blender + COA Tools 2 | blender-mcp (29.5k stars, active), headless render | Medium-high, clunky 2D | Free | Only if everything else fails |
| Godot (Polygon2D + Skeleton2D) | godot-mcp (5.9k stars), .tscn text files, Movie Maker mode | Medium | Free | Mesh deformation, no rig comfort |
| DaVinci Resolve | samuelgursky/davinci-resolve-mcp (3.2k stars, active) | None (cutting) | Resolve 21.1 reportedly moved Python scripting to Studio, $299 (third party, 2026-09-08) | |
| Premiere, Final Cut, CapCut (VectCutAPI, pyCapCut), Descript (official MCP), Canva, OpenCut, Kdenlive, FFmpeg MCPs | Various MCPs exist | None (cutting, assembly) | | CapCut is banned in India. FFmpeg we already run directly |
| Remotion, Motion Canvas | Mature, React/TS | Low: same class as HyperFrames, would reproduce the stiff puppet | | Only useful as a host for a Live2D or Rive runtime |
| Cavalry | JS scripting, small MCP | Low (procedural motion graphics) | Free with Canva account | |

Honest read: rig tools give perfect consistency, and mesh deformation (Live2D, Spine Pro, Moho, AE
Puppet) is a different class from our rigid cut-out: the painted face and body bend instead of
rotating as flat pieces. But (a) splitting a flat ChatGPT picture into layers with the hidden parts
painted in is the weak link (See-through, shitagaki-lab/see-through, 4.2k stars, SIGGRAPH 2026,
splits one image into a 23-layer PSD, trained on anime art, untested on our style); (b) someone
still rigs each character by hand in a GUI; (c) Live2D-style rigs do a front or 3/4 view with head
turns up to about 30 degrees, not full walks or scene changes. A rig suits a recurring
"Mummy and Beta talking on the sofa" set, not varied action.

## 3. AI character services

### 3a. Talking shots: image plus our uploaded audio

All of these use our image as frame 1 and take an uploaded mp3 or wav. Free tiers are watermarked
and non-commercial almost everywhere; paid plans and API calls are commercial and clean (check each
plan's terms before posting).

| Service | Consistency (exact image?) | 2D cartoon evidence | Hindi | Motion | Max length | Price | Agent route |
|---|---|---|---|---|---|---|---|
| **Hedra Character-3** | Animates the supplied frame; best reputation for stylized faces | Reviews say it handles illustrated, anime and cartoon faces; one reviewer says it leans realistic (morphed.app) | Vendor claims 140+ languages incl. Hindi (https://www.hedra.com/models/video/hedra/character-3) | Head, shoulders, blinks, micro-expressions; little hand or body | Long (minutes) | Free 100 credits (watermark). Basic $15/1,500 cr, Creator $30/5,400 cr (API needs Creator). 6 cr/s at 720p (3 at 540p). API $0.05/s 720p | REST API; official MCP (hedra.com/mcp, 2026-08-31) listed other models, not Character-3; community MCPs expose it |
| Hedra Omnia (Feb 2026) | Same image-driven approach | Unknown | Same | Adds prompt control of gestures and camera | | 15 cr/s | Same |
| **Kling AI Avatar v2** | Start frame is our image; fal says it handles cartoons and stylized characters | Vendor and fal claims | Guide lists English, Chinese, Japanese, Korean only; Hindi untested | Prompt-directed expressions, gestures, some body | 5 min | Kling app 4 cr/s Standard (Standard plan $6.99 first month, 660 cr); fal $0.056/s Standard, $0.115/s Pro | Official API, fal (MCP), Replicate |
| **InfiniteTalk / InfiniteTalk Multi** (open source, Apache-2.0) | Keeps identity under 1 min; built on realistic-leaning Wan 2.1, may soften painted texture, realistic teeth | None found | Waveform-driven | Head, face, posture | 10 min, 480p/720p | WaveSpeed $0.03/s 480p, $0.06/s 720p; fal $0.20/s | WaveSpeed official MCP (github.com/wavespeedai/mcp-server) |
| OmniHuman 1.5 (ByteDance) | Good identity, best full-body gestures | BytePlus lists cartoons as a use case; tip: leave the mouth slightly open so it is found (ageofllms, 2025-04-09) | Waveform-driven | Full body, prompt camera and actions, multi-person | 60 s at 720p | BytePlus $0.12/s, fal $0.16/s | fal, Replicate. Dreamina/CapCut route not usable in India |
| Sync.so lipsync-2 | Changes only the mouth of an existing video | **Docs: "human-like faces only"; cartoon and anime generally not supported** | | None (mouth only) | | $0.04 to $0.13/s | API. Not for us |
| Runway Act-Two | Keeps the image very well | | | Copies Sourabh's own acted performance (needs a driving video of him) | 30 s | about $0.05/s (unverified) | API. High effort, but strong option if he is willing to act lines on his phone |
| Wan 2.2 S2V | Re-generates the scene, more drift | None | | Body and camera | | fal $0.10 to $0.20/s | fal |
| HeyGen Avatar IV, D-ID | Realistic bias; D-ID often fails to find cartoon faces | Weak | | Head | | HeyGen from $29/mo | Not for us |
| Veo 3.x | Does not take uploaded audio for lip sync | | English official | | | | Ruled out for talking shots with Chinku |

Two speakers in one frame: InfiniteTalk Multi (one image with two people, left and right audio) is
the only cheap route; OmniHuman 1.5 also routes separate audio to each character. Otherwise cut
between single-speaker close-ups, which is how most story shorts are edited anyway.

### 3b. Motion shots: image-to-video with character reference

Generate with **audio off** (cheaper; no model speaks Hindi officially) and lay our mix on top.

| Service | Consistency mechanism | 2D painted style | Length, 9:16 | Price per 5 s clip | Agent route |
|---|---|---|---|---|---|
| **Kling 3.0 / 3.0 Omni** | Elements (up to 4 angle images), Omni up to 7 refs, bind 3 Elements to a start frame or start+end frames, multishot up to 15 s keeps style within a scene | Trained mostly on photoreal; needs strong style words and 2 to 3x more rerolls on 2D (videoai.me, 2026); holds anime style better than Veo (elser.ai, Aug 2026, vendor) | 15 s, 720p/1080p, 9:16 | App: 30 cr at 720p (Standard $7 to $10/660 cr, first month discounted; Pro $37/3,000 cr); free 66 cr/day at 360 to 540p with watermark. fal $0.42 (Std) | Official API, fal and Replicate MCP, community MCPs |
| **Vidu Q2 reference-to-video** | Up to 7 refs and 3 subjects (Mummy + Beta + prop) | Marketed for anime and hand-drawn; no independent test | 1 to 10 s, 9:16 | WaveSpeed about $0.18 (540p) to $0.58 (1080p) | Official API, WaveSpeed MCP |
| Seedance 2.0 / 2.5 | Up to 9 (2.0) or 50 (2.5) references | Flat 2D shows "line boil and color crawl" (atlascloud) | 2.5: up to 30 s | $0.75 (BytePlus) to $2.36 (2.5 on fal) | fal, BytePlus. Dreamina blocked in India |
| MiniMax H3 (2026-07-31) / Hailuo 2.3 | H3: 9 image refs; MiniMax says identity not guaranteed | One blog: Hailuo keeps a flatter 2D feel than Kling (aimagicx, 2026) | 15 s | fal about $0.30 (H3) | Official API, fal |
| Veo 3.1 (Flow, Gemini) | Ingredients (3 refs), first and last frame; Flow saved Characters | Leans photoreal and 3D | 4 to 8 s, 9:16 | API Fast $0.50, Lite $0.25; Google AI Pro India Rs 1,950/mo (about 50 Fast clips) | Gemini API |
| Runway Gen-4.5 | 1 reference image | No painted-style evidence | | $0.60 | API |
| Grok Imagine 1.5 | References, 720p cap | No cartoon evidence | 15 s | $0.70 at 720p | API |
| Midjourney video | Start image only, no reference | Reported best at painterly motion but gentle only, weak for walks | 5 s (extend to 21 s) | about 8x an image job | No API |
| Sora 2 | | | | | **Reported shut down**: app closed 2026-04-26, API stopped 2026-09-24 (unifically, costgoat). ChatGPT Plus includes no video |
| Adobe Firefly, Luma Ray3, Pika, Wan 2.6/3.0 | Weak or no reference features for 2D | No evidence | | $0.25 to $0.60 | Pika Starter has no commercial rights |

**Aggregators.** Higgsfield bundles Kling, Seedance, Wan, Veo and several lip-sync models, with an
official MCP (https://mcp.higgsfield.ai/mcp, 2026-04-30). Plans: Starter $19 (270 credits), Plus $59
monthly (1,200); a 720p Kling 3.0 clip is about 10 credits. It takes our own image as an @character
reference. **Soul ID is trained on 20+ photos of a real person and locks only the face**; no evidence
it works for 2D cartoons (media.io). Credits do not roll over, and MCP/CLI use is never
"unlimited". Paying per second on fal (MCP `https://mcp.fal.ai/mcp`), Replicate
(mcp.replicate.com) or WaveSpeed is cheaper for the same models and easier for the agent. Krea, LTX
Studio, OpenArt, Freepik: pricing pages did not load or were not reached; unverified.

## 3c. Local models on the M5 16 GB

Acceptable for short clips if they keep the drawing. Findings (no measured time on a 16 GB Mac
exists; times are estimates from bigger Macs):
- The GPU gets about 10 to 12 GB of the 16. FP8 models fail on Metal. Base M5 is roughly 4x slower
  than an M5 Max.
- **Draw Things app with Wan 2.2 I2V** is the only route shown working on a 16 GB M5 device (a 5 s
  480p Wan A14B clip on an M5 iPad, Draw Things post 2025-11-10). It uses the M5 neural
  accelerators. Estimate: 20 to 60 min per 3 to 5 s clip at 480p with the 5B model; download about
  10 to 12 GB (5B) or 30 GB (A14B). Apache 2.0. Wan holds faces better than LTX (vast.ai, wan27.org).
- LTX-2.3 int4 (Draw Things or dgrauet/ltx-2-mlx): faster (estimate 8 to 12 min per clip) but drifts
  toward realism; LTX itself says keep 2D clips to 2 to 4 s.
- ToonCrafter (made for cartoons, fills frames between two keyframes we draw): best consistency on
  paper, but 512x320, about 2 s, broken on Mac in open issues, and the model card says "research
  purpose". Only worth trying if Wan drifts.
- Not viable on 16 GB: FramePack, Wan 2.2 Animate, Wan S2V, HunyuanVideo-I2V, full Wan 14B in
  ComfyUI (82 min for 2 s on an M1 Max 64 GB, lilting.ch, 2026-03).

Verdict: local is a free fallback for the few silent motion shots, at the cost of long waits and
weaker quality than Kling or Vidu. It is not a replacement for cloud lip sync.

## 4. Pipelines (cheapest first)

Hard rules still apply: AI video animates only the characters; every ChatGPT prompt and answer on
screen still comes from a real run and is rebuilt in HyperFrames, never generated by a video model.
New paid tools and sign-ups are Sourabh's call. Posting stays manual.

Assumed volume: 8 reels a month, each about 30 s of talking and 5 silent motion shots of about 5 s,
with 3 tries per usable shot. Talking: 90 s generated per reel, 720 s a month. Motion: 75 s per
reel, 600 s a month.

### Pipeline A: cheapest, fully API-driven (about $25 to $30 a month)
- Art: as now, ChatGPT panels from the character sheet, **one clean vertical panel per spoken line**,
  mouth slightly open, face frontal or 3/4, generated at full resolution (not cropped from a 2x2
  grid; the grid crops are only 464 px wide).
- Talking: InfiniteTalk (single) and InfiniteTalk Multi (two-shots) on WaveSpeed at 480p, $0.03/s:
  720 s = about $22. Upscale to 1080x1920 locally (ffmpeg lanczos).
- Motion: Draw Things Wan 2.2 I2V locally (free, slow), or skip motion shots and rely on talking
  shots with head and body motion plus HyperFrames camera moves on video, not stills.
- Assembly: HyperFrames (stickers, sound mix, safe zone), as today.
- Agent does: panels via ChatGPT in Chrome, splits the Chinku audio into per-shot files, calls the
  WaveSpeed MCP, queues Draw Things, assembles, renders, reviews. Human: approves spend, reviews MP4.
- Risk: InfiniteTalk is the most likely to soften painted texture and add realistic teeth; local Wan
  is slow and may drift.

### Pipeline B: recommended (about $65 to $90 a month)
- Talking solo close-ups: **Hedra Character-3** at 720p. Creator plan $30 (5,400 credits covers
  about 900 s at 6 cr/s) and gives the API key. Fallback if Hindi mouths fail: Kling AI Avatar v2 on
  fal ($0.056/s, about $40 for 720 s), which also moves hands and body more.
- Two-shots: InfiniteTalk Multi on WaveSpeed (a few dollars), or cut between close-ups.
- Motion shots: **Kling 3.0 image-to-video, our panel as the start frame plus Elements from the
  character sheet**, audio off, 3 to 5 s, "flat 2D painted storybook, no 3D shading". Kling Pro app
  $37 (3,000 credits, about 100 clips at 720p) driven through Chrome, or fal pay-as-you-go (about
  $50 for 600 s) driven through the fal MCP. Vidu Q2 references is the second choice for scenes with
  both characters.
- Assembly and sound: HyperFrames.
- Agent does: everything in A, plus Hedra API calls and fal MCP calls, frame-1 vs last-frame
  consistency checks (side-by-side contact sheets), shot logs with cost. Human: buys the plans,
  reviews the final MP4.

### Pipeline C: maximum consistency, rig-based (about $0 to $100 a year, plus rigging time)
- One Live2D Cubism rig per character from a layered PSD (See-through to pre-split, then a human
  rigs; or pay a Live2D rigger, cost unverified). The agent writes motion3.json files (head tilts,
  blinks, brows, gestures) and mouth motion from the Chinku audio volume or Rhubarb cues, rendered
  with the Web SDK inside HyperFrames.
- Rive via rive-mcp is the cheaper, more agent-native alternative, but immature.
- Strength: the characters never drift, every reel, forever. Weakness: limited to a few set views
  (sofa, kitchen), no real walking or big turns, and a GUI rigging job up front. Worth it only if AI
  lip sync fails the Hindi test or drifts too much, or as the "home set" for recurring dialogue while
  AI covers action shots.

## Sources (main)

Tutorials and creator reports: links inline in section 1.
- Hedra Character-3: https://www.hedra.com/models/video/hedra/character-3 ; pricing guide
  https://magichour.ai/blog/guide-to-hedra-ai ; Character-3 vs Omnia costs
  https://makefun.ai/hedra-character-omnia-avatar-video-cost-matrix/ ; MCP
  https://www.hedra.com/blog/mcp-cli
- Kling Avatar v2: https://fal.ai/models/fal-ai/kling-video/ai-avatar/v2/standard ;
  https://kling.ai/quickstart/kling-ai-avatar-2-user-guide ; review
  https://www.therundown.ai/tools/kling-avatar-2-0 (2026-08-29)
- Kling 3.0 Omni and Elements: https://kling.ai/quickstart/klingai-video-3-omni-model-user-guide ;
  https://www.atlascloud.ai/blog/guides/how-to-use-kling-3.0-for-character-consistency ; pricing
  https://www.eesel.ai/blog/kling-ai-pricing
- InfiniteTalk: https://github.com/MeiGen-AI/InfiniteTalk ;
  https://wavespeed.ai/models/wavespeed-ai/infinitetalk/multi
- OmniHuman 1.5: https://fal.ai/models/fal-ai/bytedance/omnihuman/v1.5 ;
  https://www.byteplus.com/en/product/OmniHuman ; tips
  https://ageofllms.com/ai-tools/ai-fun/dreamina-omnihuman-lipsync-tips
- Sync.so cartoon limits: https://sync.so/docs/models/lipsync ;
  https://support.sync.so/articles/4535262132-why-is-my-ai-avatar-generation-showing-poor-lip-sync-and-robotic-movement
- Vidu Q2 reference: https://wavespeed.ai/docs/docs-api/vidu/vidu-reference-to-video-q2
- Seedance 2D: https://www.atlascloud.ai/blog/tips/seedance-2.0-animation-2d ; India access
  https://www.mindstudio.ai/blog/seedance-2-global-release-platforms-restrictions
- Veo languages and pricing: https://ai.google.dev/gemini-api/docs/veo ;
  https://ai.google.dev/gemini-api/docs/pricing ; India plans
  https://gemini.google/in/subscriptions/?hl=en-IN
- Sora shutdown (reported): https://unifically.com/blogs/sora-api ; https://costgoat.com/pricing/sora
- Higgsfield: https://higgsfield.ai/blog/Generate-AI-Videos-From-Claude-with-Higgsfield-MCP ;
  https://www.krea.ai/blog/higgsfield-pricing-explained-2026-unlimited-credits-and-real-monthly-costs ;
  Soul ID https://www.media.io/video-tips/soul-id-character-consistency.html
- API price comparison: https://www.teamday.ai/blog/ai-api-pricing-comparison-2026 ; fal MCP
  https://fal.ai/docs/documentation/setting-up/mcp ; Replicate MCP https://mcp.replicate.com/ ;
  WaveSpeed MCP https://github.com/wavespeedai/mcp-server
- Rig tools: Live2D, Spine, Moho, Rive pages; https://github.com/ODU33104/rive-mcp ;
  https://github.com/shitagaki-lab/see-through ; https://github.com/rxlaboratory/Duik ;
  https://github.com/DanielSWolf/rhubarb-lip-sync ; Cartoon Animator Mac
  https://kb.reallusion.com/Product/53088 ; Resolve 21.1
  https://xere.my/journal/davinci-resolve-21-1-free-python-scripting-removed-lua-benchmark/ ;
  Character Animator non-English
  https://community.adobe.com/t5/character-animator-bugs/lip-sync-compute-for-non-english-language-tagalog-filipino/idi-p/15214284
- Local models: https://releases.drawthings.ai/p/metal-flashattention-v25-w-neural ;
  https://drawthings.ai/downloads/ ; https://lilting.ch/en/articles/ltx2-wan22-mac-local-video-gen ;
  https://github.com/dgrauet/ltx-2-mlx ; https://github.com/Doubiiu/ToonCrafter ;
  https://ltx.io/blog/how-to-generate-2d-animation-with-ai-video-models

## 5. Ranked recommendation (consistency first, cost second)

1. **Pipeline B with Hedra Character-3 for talking shots.** Animates our exact panel, best evidence
   on stylized faces, claims Hindi, Creator plan $30. Main risk: little body motion; Hindi untested.
2. **Kling (AI Avatar v2 for talking with gestures, 3.0 Elements for motion).** One vendor for both
   shot types, strongest reference locking of the image-to-video tools, cheap on fal, agent-drivable.
   Risks: Hindi not in its language list; 2D drifts toward realism on longer or faster motion.
3. InfiniteTalk (Pipeline A): cheapest and the only cheap two-shot option; weakest style evidence.
4. Live2D rig (Pipeline C): top consistency, but slow to set up and limited in motion; the fallback
   if 1 to 3 fail.
5. Not recommended: Google Flow / Veo native Hindi (redraws characters, loses Chinku, voice drifts),
   Seedance (line boil on flat 2D, expensive), Sync.so (no cartoon faces), Cartoon Animator 5
   (Windows only), editors and their MCPs for character work (they only cut), Viggle (motion
   transfer, weak mouths), Pika (now mostly an aggregator).
6. Considered but not researched in depth (search budget or pages failed): Neural Frames (music
   visualiser style, not character work), Meta AI animate / Vibes (terms unclear for brand use),
   Krea and LTX Studio (aggregators; pricing pages did not load), OpenArt, Freepik, Pollo.

## 6. Five-second test plan (top 2)

Same inputs for both, so they can be compared side by side.

**Inputs**
- Setup: `mkdir -p lab/animation-tests/ai-test`
- Image: `projects/everyday-ai-fridge-dinner-hi/media/art/s05.png` (Beta alone on the sofa, phone
  in hand, finger up, mouth open in a smile; 464x827). Upscale for the test:
  `ffmpeg -i s05.png -vf scale=1080:1920:flags=lanczos lab/animation-tests/ai-test/beta-s05-1080.png`
  (If a service rejects it or the face is too small, ask ChatGPT in the character-sheet chat for one
  fresh vertical 1024x1536 bust of Beta talking, mouth slightly open, same style, and use that for
  both tools.)
- Audio: `lab/animation-tests/voice/line.wav` (5.44 s, Beta: "Mummy ruko ruko! Forward mat karo..."),
  trimmed:
  `ffmpeg -i lab/animation-tests/voice/line.wav -t 5 -af "afade=t=out:st=4.8:d=0.2" lab/animation-tests/ai-test/beta-5s.wav`

**Test 1: Hedra Character-3** (free tier, 100 credits covers one 5 s 720p clip at 30 credits, with
watermark).
- Human: signs in to hedra.com with his Google account (a login, his action).
- Agent (Chrome): uploads the image and audio, Character-3, 9:16, 720p, prompt "subtle head nods,
  expressive brows, keeps flat painted 2D cartoon style", generates, downloads to
  `lab/animation-tests/ai-test/hedra-1.mp4`. One retry allowed.

**Test 2: Kling AI Avatar v2** (free daily credits: 66 a day, a 5 s Standard avatar is about 20).
- Human: signs in to klingai.com (his action).
- Agent (Chrome): Avatar mode, same image and audio, prompt "talks excitedly to his mother, raises
  his finger, small shoulder movement, flat painted 2D cartoon style, no 3D", Standard,
  downloads to `lab/animation-tests/ai-test/kling-1.mp4`. One retry allowed.
- Optional third, same inputs, about $0.15: InfiniteTalk on WaveSpeed (needs an API key, his call).

**Checks (agent first, then Sourabh watches both)**
- Consistency: agent extracts frames at 0, 2.5 and 5 s and puts them beside the source panel in a
  contact sheet. Pass: same face, hair, stubble, t-shirt, trackpants, line and paint style; no 3D
  shading, no realistic teeth.
- Lip sync: mouth closed on the "m" of "Mummy" and on "p" in "Pehle" and "pooch", open on the long
  "aa" and "o" vowels, still in the gap after "ruko ruko!". Agent measures it as a number: a fixed
  mouth box cropped from frame 0, per-frame pixel-difference energy inside it, correlated with the
  audio loudness envelope (the lab code puppet reached 0.68). This works for Hedra, where the head
  stays nearly still; Kling moves the body more, so the box can drift and the number is only a
  hint. Sourabh's eye decides.
- Motion: head and shoulders visibly move for the whole 5 s (no still frame).
- Log: credits used, time to generate, watermark, resolution, in `lab/animation-tests/README.md`.

Decision: if one passes all three, next test is a Kling 3.0 Elements motion shot (Beta stands up
from the sofa, 4 s, audio off) from the same panel plus the character sheet; if both fail on Hindi
mouths, test InfiniteTalk, then consider the Live2D route.
