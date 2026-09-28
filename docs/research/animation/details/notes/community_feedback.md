# Community feedback on free 2D cartoon animation and lip-sync tools (late 2024 to 2026)

Scope note: every community claim below is anecdotal (usually one GitHub issue, one HN comment or one blog post). Dates are the date of the post or issue as shown on the fetched page. Reddit could not be read by this researcher (both search and fetch return a block for reddit.com), and X/Twitter and YouTube comment threads did not surface in results except two X posts by the nijigenerate author. The evidence base is therefore GitHub issues, Hugging Face discussions, Hacker News (via the Algolia API), Synfig/Godot forums and a few practitioner blogs.

## 1. Rhubarb Lip Sync and alternative lip-sync data sources (non-English, AI voices)

### Takeaway
The one report most relevant to this brand: a user says Rhubarb (both PocketSphinx and phonetic recognizers) outputs only the rest shape "X" on AI-generated TTS audio while real recordings work (single report, Feb 2025, unresolved). No fetched source tests Rhubarb on Hindi; the maintainer only says the phonetic recognizer is "less precise" but language-independent. The community pattern that sidesteps both problems is taking timing from the TTS itself (ElevenLabs `/with-timestamps`, Kokoro/HeadTTS visemes) and mapping to a handful of mouth PNGs.

### Cited Findings
Praise
- Official README: the phonetic recognizer "recognizes individual sounds and syllables", results "usually less precise" than PocketSphinx, but it is language-independent and recommended for non-English recordings (README, undated, current) : [Rhubarb README](https://github.com/DanielSWolf/rhubarb-lip-sync/blob/master/README.adoc)
- Synfig forum user "woody" prefers Rhubarb over Papagayo because it works "straight from wave files" with no text entry; both emit TSV of timestamps plus mouth shapes (thread dated September, year not shown in fetch) : [Synfig Forums, Let's talk Lipsync](https://forums.synfig.org/t/lets-talk-lipsync/15382)
- Synfig user "Baaz" (29 May 2021, older than scope, context only) moved to Rhubarb because "papagayo is not a stable program and it has lots of bugs and problems"; praised Rhubarb's support in OpenToonz, Moho, After Effects : [Synfig Forums, Rhubarb support](https://forums.synfig.org/t/rhubarb-suport/12209)
- Integrations still being built in 2024 to 2026: Godot "Baked Lipsync" plugin uses Rhubarb and ships a 2D texture-swap example : [godot-baked-lipsync](https://github.com/fbcosentino/godot-baked-lipsync); a Rhubarb Godot add-on on itch.io : [AniMesuro](https://animesuro.itch.io/rhubarb-lip-sync-godot)

Criticism and failure modes
- Issue #165 "AI Voice Support?" (20 Feb 2025, user jdowni80): on AI-generated voices both PocketSphinx and phonetic recognizers returned only "0.00 X"; the same setup worked on human speech. User asked for a sensitivity setting or a new recognizer. Open, no maintainer reply seen. One report only : [Rhubarb issue #165](https://github.com/DanielSWolf/rhubarb-lip-sync/issues/165)
- Issue #5 "Languages" (opened Dec 2016) is still open; no language-specific results posted in the visible thread : [Rhubarb issue #5](https://github.com/DanielSWolf/rhubarb-lip-sync/issues/5)
- "Rhubarb Lip Sync 2" planning issue (#95, Apr 2021) and MVP issue (#121, Jan 2023) remain open, so the rewrite has not shipped as of the fetch : [Rhubarb issues](https://github.com/DanielSWolf/rhubarb-lip-sync/issues?q=is%3Aissue+phonetic)
- Issue #73 asks to feed words/timestamps directly to mouth shapes, bypassing PocketSphinx (closed Jan 2025) : [Rhubarb issues list](https://github.com/DanielSWolf/rhubarb-lip-sync/issues?q=is%3Aissue+phonetic)
- Quality objection to all auto lip sync: Synfig user "Svarov" calls automated lip-sync "a cheap and lazy way" producing "soulless work"; woody replies with a hybrid (auto track, manual override at key moments, edit the TSV by hand) (year not shown) : [Synfig Forums](https://forums.synfig.org/t/lets-talk-lipsync/15382)
- Synfig-specific: switch-layer lip sync reported as problematic on Windows, better on Linux (same thread) : [Synfig Forums](https://forums.synfig.org/t/lets-talk-lipsync/15382)
- HN (26 to 27 Jan 2026): two developers building real-time avatars note Rhubarb "would add a bit of latency"; one team uses "phoneme and amplitude-based approaches" instead and keeps Rhubarb "on our list" : [HN nitroedge](https://news.ycombinator.com/item?id=46762566), [HN summerlee9611](https://news.ycombinator.com/item?id=46774352)

"Use X instead"
- TTS-timestamp approach: `weceboy/phoneme` turns an ElevenLabs track into a 2D avatar video with no generative video: calls `/with-timestamps` for character start/end times, maps vowels to pre-drawn PNGs (A, I, O, U, neutral; "E" approximated as I), composites with FFmpeg. Stated limits: only four vowels plus neutral, mouth PNGs must share canvas size and position, H.264 yuv420p loses alpha (use WebM/VP9 or ProRes 4444 for compositing). Date of last commit not visible : [weceboy/phoneme](https://github.com/weceboy/phoneme)
- HeadTTS: free Kokoro TTS that returns phoneme timestamps and Oculus visemes, in browser or Node : [HeadTTS](https://github.com/met4citizen/HeadTTS); TalkingHead streams word/viseme data (3D avatars) : [TalkingHead](https://github.com/met4citizen/talkinghead)
- Allosaurus: pretrained universal phone recognizer for 2000+ languages (repo description; no community lip-sync use report found) : [Allosaurus](https://github.com/xinjli/allosaurus)
- Amplitude mouth flap: Godot forum archive thread (2018) describes reading dB each frame and opening the mouth past a threshold : [Godot Forum archive](https://forum.godotengine.org/t/real-time-lip-sync-in-godot/26679); a July 2025 Godot 4.4 user triggering mouth loops from dialogue text says it feels "mechanical" and wants letter-to-frame mapping : [Godot Forum, 16 Jul 2025](https://forum.godotengine.org/t/sync-mouth-to-dialogue-manager-example-and-question/116346)

### Inferences
- For an ElevenLabs Hindi voice, Rhubarb is doubly at risk (non-English plus TTS audio). ElevenLabs character timestamps come out of the voice step already; using them for Hindi needs a vowel map for Devanagari characters and matras (engineering inference, not a community report).
- Hybrid (automatic timing, then hand-fix a few key syllables) is the recurring quality tip.

### Gaps
- No first-hand report found of Rhubarb phonetic mode on Hindi, Spanish or Japanese audio.
- No community use reports found for Montreal Forced Aligner, Papagayo-NG or Allosaurus driving 2D mouths (only repo descriptions). Reddit, where such threads most likely live, was not reachable.

## 2. Code-based cutout/puppet animation (GSAP, PixiJS, SVG) and PNGtuber style: viewer acceptance

### Takeaway
No usable community evidence was retrievable on whether viewers accept JS puppet or PNGtuber-style reels. What exists is indirect: vtuber communities treat Live2D/Inochi2D rigs as a legitimate niche, and animators on Synfig forums call fully automatic mouth-flapping "soulless".

### Cited Findings
- HN (3 Mar 2023, context): "Live2D and Inochi2D occupy a specific niche... can't be solved with other solutions" : [HN ronsor](https://news.ycombinator.com/item?id=35014579)
- HN (28 Dec 2024): Animated Drawings style rigs vs ragdolls: "The quality of animations are very different than what you get from rigged rag-dolls" : [HN batchku](https://news.ycombinator.com/item?id=42536008)
- Synfig "soulless" critique of auto lip sync (year not shown) : [Synfig Forums](https://forums.synfig.org/t/lets-talk-lipsync/15382)
- A Godot developer calls looped mouth animations "mechanical" (16 Jul 2025) : [Godot Forum](https://forum.godotengine.org/t/sync-mouth-to-dialogue-manager-example-and-question/116346)
- PNGtuber tooling exists and is marketed as a "cost-effective" beginner format (seller pages, not viewer opinion) : [PNGTuber Pro](https://srt1ko.itch.io/pngtuber-pro)

### Inferences
- "Cheap" signals named across these sources: repetition (same loop every line), mouth motion not matching syllables, and a static body. These match the brand's own "everything moves" rule.

### Gaps
- No Reddit, YouTube comment or X evidence on viewer reactions to GSAP/PixiJS/SVG cutout or PNGtuber explainer reels. Reddit blocked; searches returned only Gumroad storefronts.

## 3. LivePortrait (+ JoyVASA) on cartoon faces and Apple Silicon

### Takeaway
LivePortrait's face detector often fails on stylized cartoon faces; a user got it working by giving the character a visible nose and a naturally placed mouth, and the maintainer suggested X-Pose for non-human faces. Mac support is fragile (several open Apple Silicon issues, one Feb 2026 report of wrong output after macOS/ComfyUI updates). JoyVASA (audio to LivePortrait motion) has an open report that animal mouths look strange and constraints on 1:1 input.

### Cited Findings
Praise
- HN (22 Oct 2024): "Amazing that a not-quite-as-good version is free and open source" : [HN xnx](https://news.ycombinator.com/item?id=41918139)
- HN (20 Mar 2025): user of FasterLivePortrait: "I can get a smooth 60fps which looks better", also mentions WarpTuber (GPU context not Mac) : [HN MrAssisted](https://news.ycombinator.com/item?id=43428432)

Failure modes and tips (cartoon)
- HF Space discussion #20 (20 to 21 Jul 2024, user SlayeR-FCSM): tool "doesn't recognize the face" of a stylized character; after testing 15+ characters, lowering the mouth to "natural height regarding to the proportions of the head" and adding a visible nose made detection work. Kling team member cleardusk suggested "X-Pose for better detection for non-real-human faces" : [HF LivePortrait discussion 20](https://huggingface.co/spaces/KwaiVGI/LivePortrait/discussions/20)
- Issue #259 "Not getting good results with animal" : [LivePortrait #259](https://github.com/KwaiVGI/LivePortrait/issues/259)
- ComfyUI wrapper: "No face detected in FIRST source image" (#131) and retargeting causing "No face detected" (#46) : [ComfyUI-LivePortraitKJ #131](https://github.com/kijai/ComfyUI-LivePortraitKJ/issues/131), [#46](https://github.com/kijai/ComfyUI-LivePortraitKJ/issues/46)

Mac
- Open issues: #558 "LivePortrait with MAC OS Update and ComfyUI Update generate wrong result" (15 Feb 2026); #513 "No matching distribution found for onnxruntime-silicon" (12 May 2025); #411 libx264 encoder error on Apple Silicon (4 Oct 2024); #410 Mac M1 connection/JSON error (4 Oct 2024) : [LivePortrait Mac issues](https://github.com/KwaiVGI/LivePortrait/issues?q=mps+OR+mac+OR+apple)
- HN (8 Nov 2024): real-time use "Requires RTX 4090... very limited scenario" : [HN red0point](https://news.ycombinator.com/item?id=42085975); HN (25 Apr 2025) on a live-portrait style demo: "Was very glitchy and low res on my side" : [HN mentalgear](https://news.ycombinator.com/item?id=43793653)

JoyVASA
- Issue #49 "动物嘴巴很奇怪" (animal mouth looks strange), 14 Apr 2025 : [JoyVASA issues](https://github.com/jdh-algo/JoyVASA/issues)
- Issue #52 asks whether input/output must be 1:1 (27 May 2025); #54 asks for 16:9 / half-body support (14 Jul 2025); #51 "audio length invalid" error (6 May 2025); #58 reports a "critical bug" in PositionalEncoding (3 Dec 2025) : [JoyVASA issues](https://github.com/jdh-algo/JoyVASA/issues)
- Paper claim (not community): trained on private Chinese plus public English data; extends to animal faces : [JoyVASA arXiv](https://arxiv.org/html/2411.09209v4)

### Inferences
- The brand's two characters would need a clear nose and a mouth at human-like height to be detected; heavily stylized mouths may fail.
- No evidence of anyone running JoyVASA on a Mac.

### Gaps
- No timed speed report for LivePortrait on an M-series Mac found (Reddit unreachable).
- No Hindi audio test of JoyVASA found.

## 4. MuseTalk, SadTalker, LatentSync, EchoMimic, Hallo on cartoon faces, Macs and Hindi

### Takeaway
All of these depend on photoreal face detectors, and each has an open "cartoon face not detected" style report; Mac installs are a recurring complaint (TensorFlow pin in MuseTalk, black-masked frames in LatentSync on M3 Pro). No fetched source reports Hindi results with any of them.

### Cited Findings
- LatentSync #115 "Cartoon video can't find the face" (5 Feb 2025), open, no workaround : [LatentSync #115](https://github.com/bytedance/LatentSync/issues/115)
- LatentSync #48 "Apple silicon M3 Pro inference wrong, output video are all with black masked frame" (closed 20 Mar 2025); #359 "Add Apple Silicon (MPS) support" still open (4 Mar 2026); #368 mac support PR closed/abandoned (19 Sep 2026) : [LatentSync issues](https://github.com/bytedance/LatentSync/issues?q=anime+OR+cartoon+OR+mac+OR+mps)
- Contradiction: a review site says LatentSync supports "both real-life and anime character video processing" (vendor-style review, not a user test) : [ReviewNexa](https://reviewnexa.com/latentsync-review/); contradicted in practice by issue #115 above.
- MuseTalk #267 "Mac compatibility is difficult" (17 Mar 2025, M4): requirements pin tensorflow==2.12.0, unavailable on macOS ARM64; no workaround posted : [MuseTalk #267](https://github.com/TMElyralab/MuseTalk/issues/267); #311 "mac mini m4能否运行" (12 Apr 2025) open; PR #394 claims a Dockerfile "working in MAC M3" (13 Nov 2025) : [MuseTalk issues](https://github.com/TMElyralab/MuseTalk/issues?q=mac+OR+mps+OR+cartoon+OR+anime)
- MuseTalk model card lists supported languages as "Chinese, English, and Japanese" (no Hindi claim) : [MuseTalk HF](https://huggingface.co/TMElyralab/MuseTalk)
- Practitioner comparison (22 May 2026): MuseTalk issue trackers show "out-of-sync output, mouth jitter, blurry or black mouth regions" and OpenMMLab/mmcv dependency friction; Wav2Lip complaints are "mouth patch artifacts" and aging dependencies; Hallo/EchoMimic are "useful for avatars, not the same as existing-video dubbing" : [Instavar comparison](https://instavar.com/research/ai-video/open-source-lip-sync-models)
- SadTalker #640 (15 Sep 2023, older, still open): anime characters "always prompts that calibration cannot be done"; manual head crops gave unsatisfying results : [SadTalker #640](https://github.com/OpenTalker/SadTalker/issues/640)
- LiveTalking (MuseTalk/Wav2Lip wrapper): "support mac gpu" PR merged 15 Mar 2025, but #508 (3 Aug 2025) says custom avatar generation does not support Mac M1 to M4 : [LiveTalking issues](https://github.com/lipku/LiveTalking/issues?q=mac)
- Hallo2/EchoMimic: no Mac/MPS user report found; EchoMimic V2 install tutorial claims Mac install (YouTube, undated in snippet) : [YouTube](https://www.youtube.com/watch?v=WL4QbGMKEiE)

### Inferences
- For drawn characters, these models are the wrong tool family: they inpaint a realistic mouth region and fail detection on cartoons.

### Gaps
- No community Hindi or other Indian-language lip-sync test for MuseTalk, LatentSync, EchoMimic or Hallo found.
- No Mac speed numbers found for any of them.

## 5. Meta Animated Drawings (walk cycles, Mac install)

### Takeaway
The repository was archived read-only on 3 Sep 2025. Mac issues centred on OSMesa for headless rendering on M1 (unresolved), Docker/TorchServe hangs and mmpose installs.

### Cited Findings
- Archived as of 3 Sep 2025 (shown on issue page) : [AnimatedDrawings #313](https://github.com/facebookresearch/AnimatedDrawings/issues/313)
- #313 "Any way to run headless on MacOS? I can't seem to find OSMesa for MacOS M1" (26 May 2025), closed with no answer; #314 PR "Fix OSMesa library loading on macOS" (27 May 2025) left open; #310 Docker TorchServe unresponsive (28 Apr 2025); #306 "Failed to get bounding box" on macOS (17 Mar 2025); #244 install error on M2 (Dec 2023); #210 mmpose Docker error on M1 (Aug 2023) : [AnimatedDrawings Mac issues](https://github.com/facebookresearch/AnimatedDrawings/issues?q=mac+OR+m1+OR+m2)
- README: tested on macOS Ventura 13.2.1; M1/M2 users must remove osx-64 from `~/.condarc` to avoid architecture errors : [README](https://raw.githubusercontent.com/facebookresearch/AnimatedDrawings/main/README.md)
- HN (28 Dec 2024): mask/rig prep "takes time upfront" but gives many variations; rig quality differs from ragdolls : [HN batchku](https://news.ycombinator.com/item?id=42536008); HN (11 May 2024) recommends the web demo for kids' demos : [HN nycdatasci](https://news.ycombinator.com/item?id=40327494)

### Inferences
- An archived project with unresolved Apple Silicon rendering issues is a poor base for a recurring pipeline.

### Gaps
- No user report on walk-cycle quality for non-child-drawing art (e.g. polished cartoon characters) in scope dates.

## 6. Small local video models on Macs (Wan 2.1 1.3B, Wan 2.2 5B, LTX-Video, FramePack, Draw Things)

### Takeaway
Reports from Macs are slow and quality-limited, and nearly all come from 32 GB to 128 GB machines. A Sept 2026 test of LTX-Video distilled on an M4 Pro 48 GB took about 3.5 minutes for 3.9 s and called the result "blurry and not usable"; a ComfyUI answer says 16 GB machines "heavily hit system swap". The only 16 GB data point found is an M1 16 GB taking about 15 minutes per LTX clip (Feb 2025).

### Cited Findings
- LTX-Video 0.9.8 distilled FP8 on M4 Pro 48 GB, ComfyUI, 768x512, 20 steps, 97 frames (3.9 s): "just over three and a half minutes"; verdict "blurry and not usable for anything", "local LTX-Video is not workable today" for production (27 Sep 2026) : [Stridenote](https://stridenote.net/ltx-video-comfyui-apple-silicon/)
- HF LTX-Video discussion #26: M1 16 GB about 15 minutes per video (Feb 2025); M3 about 5 minutes (Dec 2024); M4 48 GB gave "noisy/blurry" frames until torch downgraded to 2.4.1 ("torch 2.5 or above would give me noise"); noise beyond about 4 seconds : [HF LTX discussion 26](https://huggingface.co/Lightricks/LTX-Video/discussions/26)
- ComfyUI discussion #14093 (25 to 27 May 2026) on LTX 2.3: M3 "quite slow", "several minutes or tens of minutes"; needs 32 GB; 16 GB will "heavily hit system swap space"; generate at 768x512 and upscale; reserve 80 to 100 GB disk : [ComfyUI #14093](https://github.com/Comfy-Org/ComfyUI/discussions/14093)
- Wan 2.1 T2V 1.3B on M4 Max 128 GB: "32 frames at 480x832 resolution works reliably", 15 steps, about 100 GB RAM used, higher settings cause memory issues (20 May 2025) : [Kenny Cason](https://kennycason.com/posts/2025-05-20-wan2.1-on-macos.html)
- Search snippet (not verified by fetch): Wan 1.3B about 3 seconds at 480p on M2 Ultra; "mere minutes" at about 512 on an M3 Air 16 GB with quantized versions. Source among: [HF Wan MLX discussion](https://huggingface.co/Wan-AI/Wan2.1-I2V-14B-480P/discussions/2), [HF Wan MLX discussion 720P](https://huggingface.co/Wan-AI/Wan2.1-I2V-14B-720P/discussions/5)
- Draw Things wiki: Wan 2.2 5B is "quicker for lighter devices", trained at 24 fps vs 16 for 14B; 14B uses about 20 GB RAM at 1024x576x81 frames; no Mac timings given : [Draw Things Wan 2.2](https://wiki.drawthings.ai/wiki/Wan_2.2); wiki recommends 16 GB+ and 24 GB+ for video : [Draw Things video basics](https://wiki.drawthings.ai/wiki/Video_Generation_Basics)
- FramePack Mac fork: defaults to 416 resolution (480 may work); M1/M2 may need `--fp32`; no Mac timings (upstream: 1.5 to 2.5 s/frame on RTX 4090) : [brandon929/FramePack](https://github.com/brandon929/FramePack)

### Inferences
- On a 16 GB M5, local video generation is marginal: short (under 4 s), low resolution, minutes per clip, with character consistency and mouth sync not addressed. Draw Things with a quantized Wan 2.2 5B is the most plausible route, but no fetched source gives 16 GB timings for it.

### Gaps
- No verified 16 GB Wan 2.2 5B or FramePack timings; Draw Things Discord and r/drawthingsapp not reachable.
- No report of these models used for cartoon lip-synced dialogue.

## 7. Live2D Cubism Free, nijigenerate, Inochi2D, Synfig, Godot, Tahoma2D

### Takeaway
Live2D Free is enough for a basic talking head but files over the limits cannot be saved. Inochi2D has strong FOSS goodwill; nijigenerate forked it to stay on the 0.8 format, shipped v0.9.0 (May 2025) but offers only nightly builds. Synfig users do lip sync via Papagayo or Rhubarb TSV. No community verdicts found on Tahoma2D or Godot as YouTube/Instagram production tools.

### Cited Findings
- Live2D official: FREE vs PRO comparison; exceeding FREE limits means the file cannot be saved : [Live2D help](https://help.live2d.com/en/other/other_05/), [Live2D comparison](https://www.live2d.com/en/cubism/comparison/); a vtuber blog says a basic model with head, eyes, mouth and simple hair physics fits, but body motion or many expressions "hit the limits quickly" : [Kudos](https://kudos.tv/blogs/stream-blog/live2d)
- nijigenerate author on X (Jul/Aug 2024): forked "to keep compatibility with Inochi2D v0.8" because v0.9 "changes everything" : [X seagetch](https://x.com/seagetch/status/1818787548879262010); v0.9.0 announced as "one of the most feature-rich open source rigging tools" (May 2025) : [X seagetch](https://x.com/seagetch/status/1919279972377854004); no stable build, nightly and Flatpak only : [nijigenerate GitHub](https://github.com/nijigenerate/nijigenerate)
- HN: "There is also Inochi2D which looks rather professional" (24 Oct 2025) : [HN Clouudy](https://news.ycombinator.com/item?id=45689249); older critique (Mar 2023): written in D, new format, "only on some platforms" : [HN](https://news.ycombinator.com/item?id=35014537)
- Synfig: Papagayo download thread and Feb 2025 help thread on moving Papagayo lip-sync files on the timeline; community still asking for a Rhubarb-in-Synfig tutorial : [Synfig Papagayo timeline](https://forums.synfig.org/t/can-i-move-my-papagayo-lip-sync-file-on-my-timeline/16222), [Synfig Rhubarb how-to](https://forums.synfig.org/t/how-to-use-rhubarb-for-lip-sync-in-synfig/13125)
- Tahoma2D described as an OpenToonz fork with a friendlier UX (aggregator, not users) : [AlternativeTo](https://www.alternativeto.net/software/tahoma2d/)

### Inferences
- These are manual animation tools; they add rigging labour but do not solve lip sync on their own (Rhubarb or hand keys still needed).

### Gaps
- No creator verdicts found (Reddit/YouTube unreachable) on using Live2D, Inochi2D, Tahoma2D or Godot for non-streaming YouTube/Instagram episodes.

## 8. Indian creators making Hindi animated reels, and other recommended tools

### Takeaway
Hindi-language guides found describe hosted, mostly paid or credit-limited tools (ChatGPT/Gemini script, ElevenLabs voice, Leonardo/Midjourney art, Runway/Pika animation, HeyGen talking avatars, CapCut edit), not free local pipelines. Their named "biggest problem" is character inconsistency across scenes.

### Cited Findings
- AI Guidebook (Hindi, June 2026): 5 steps: script with ChatGPT/Gemini, voice with ElevenLabs, characters with Leonardo/Midjourney, motion with Runway Gen-3/Pika, edit in CapCut/Premiere; lip sync via Pika or HeyGen; character inconsistency called the "biggest problem", fixed with seeds and character reference : [aiguidebook.in](https://aiguidebook.in/ai-se-cartoon-video-kaise-banaye-hindi/)
- FreeLipSync Hindi guide (2026): hosted talking-photo tool, free tier about 133 characters of Hindi text (vendor post) : [FreeLipSync Hindi](https://freelipsync.com/hi/blog/free-ai-lip-sync-hindi-guide-2026)
- Other tools recommended in results that fit free/Mac: Rhubarb + Godot Baked Lipsync : [godot-baked-lipsync](https://github.com/fbcosentino/godot-baked-lipsync); ElevenLabs timestamp renderer : [weceboy/phoneme](https://github.com/weceboy/phoneme); HeadTTS : [HeadTTS](https://github.com/met4citizen/HeadTTS); Mac-native MLX video ports: [mlx-video-rs](https://github.com/bhubbard/mlx-video-rs), [ltx-video-mac](https://github.com/james-see/ltx-video-mac) (no user reports seen)

### Inferences
- Nothing found suggests Indian creators have a proven free local lip-sync route for Hindi cartoons; the brand's own deterministic approach would not be copying a known community workflow.

### Gaps
- No Indian creator's own first-hand workflow (YouTube video, Reddit post) retrieved; Hindi YouTube tutorials exist but their content and comments were not reachable.
