# Code-based 2D cutout puppet animation and automatic lip sync (as of 2026-09-28)

Scope: animating flat PNG cartoon characters (Mummy, Beta) entirely in code for 9:16 reels, rendered by the existing HTML + GSAP + HyperFrames pipeline. Repo activity dates below come from the GitHub API on 2026-09-28 (field `pushed_at`, the last push to any branch).

## 1. Automatic lip sync: Rhubarb and alternatives, and what works for Hindi

### Takeaway
Rhubarb Lip Sync (MIT, v1.14.0, April 2025) is the standard free tool and outputs JSON mouth cues (A to F plus optional G, H, X) that map directly to mouth sprites, but its only non-English mode is a "phonetic" recognizer that the author says is less precise, and nobody has published a Hindi quality report. Because the pipeline already generates the voice with ElevenLabs, the ElevenLabs `with-timestamps` endpoint (character-level timings) is a strong alternative source of timing that could drive a small Hindi vowel/consonant-to-mouth table, with no speech recognition at all.

### Cited Findings
**Rhubarb Lip Sync: version, license, status**
- Latest release is v1.14.0, published 2025-04-03, with assets `Rhubarb-Lip-Sync-1.14.0-macOS.zip`, `-Linux.zip`, `-Windows.zip`. Prior releases: v1.13.0 (2022-06-14), v1.12.0 (2022-03-12). Last push to the repo 2026-06-16; 2,631 stars; not archived: [GitHub releases](https://github.com/DanielSWolf/rhubarb-lip-sync/releases) (GitHub API). Note: one fetched summary of the releases page dated v1.14.0 to April 2024; the API says 2025-04-03 and the "Version 1.14.0" commit is dated 2025-03-29, so 2025 is correct: [commits](https://github.com/DanielSWolf/rhubarb-lip-sync/commits/master).
- License: MIT; all dependencies MIT/BSD or similar. "When you run Rhubarb Lip Sync on an audio file, the resulting lip sync data belongs to you alone": [LICENSE.md](https://github.com/DanielSWolf/rhubarb-lip-sync/blob/master/LICENSE.md).
- v1.14.0 changelog items for macOS concern the After Effects script only; v1.9.0 added "basic support for non-English recordings through phonetic recognition"; v1.12.0 added Spine skin support; v1.13.0 improved rules for the "F" sound: [releases](https://github.com/DanielSWolf/rhubarb-lip-sync/releases).
- Runs on Windows, macOS, Linux: [README](https://github.com/DanielSWolf/rhubarb-lip-sync).
- A "Rhubarb Lip Sync 2 MVP" issue has been open since 2023-01-09 (no evidence of a v2 release): [issue #121](https://github.com/DanielSWolf/rhubarb-lip-sync/issues/121).

**Apple Silicon**
- The project's only CI workflow builds macOS on the `macos-13` GitHub runner: [.github/workflows/ci.yml](https://github.com/DanielSWolf/rhubarb-lip-sync/blob/master/.github/workflows/ci.yml). (`macos-13` GitHub runners are Intel x86_64; this is general GitHub Actions knowledge, not stated in the repo.)
- Open issue: the Rhubarb-for-Spine GUI jar fails on arm Macs with "incompatible architecture (have 'x86_64', need ... 'arm64')" (JavaFX library): [issue #176, 2025-11-06](https://github.com/DanielSWolf/rhubarb-lip-sync/issues/176). Separate open issue "Rhubarb crashes on MacOs x86_64": [issue #140](https://github.com/DanielSWolf/rhubarb-lip-sync/issues/140).

**Recognizers and non-English**
- PocketSphinx (default) "generally gives good results" but only handles English. The phonetic recognizer "won't try to understand entire (English) words and phrases. Instead, it will recognize individual sounds and syllables"; it is language-independent and results are "usually less precise": [README](https://github.com/DanielSWolf/rhubarb-lip-sync/blob/master/README.adoc).
- The author framed phonetic recognition as a stopgap: "Rather than try to extract English words from non-English speech, this will extract phonemes", pending full multilingual support. The issue has no user quality reports: [issue #45](https://github.com/DanielSWolf/rhubarb-lip-sync/issues/45).
- Author (2019): out of the box there are only two recognition modes; to use TTS timing instead you would implement your own `Recognizer` in C++ fed with "a list of ARPAbet phones along with their timings": [issue #5 "Languages"](https://github.com/DanielSWolf/rhubarb-lip-sync/issues/5). Rhubarb cannot animate from text alone, it needs audio (same thread).
- A Japanese how-to recommends `--recognizer phonetic` because it only looks at sound changes and estimates mouth shapes from vowel/consonant shapes without a dictionary: [npaka note (Japanese)](https://note.com/npaka/n/nbd1afbede1bc?hl=en).

**Output formats and mouth shapes**
- Export formats: TSV (simplest), XML, JSON, DAT (for Moho and OpenToonz). Six basic shapes A to F plus optional extended shapes G, H, X controlled by `--extendedShapes`. `--dialogFile` supplies the transcript to improve accuracy: [README](https://github.com/DanielSWolf/rhubarb-lip-sync).
- JSON form: `{"metadata":{"soundFile":"hi.wav","duration":0.47},"mouthCues":[{"start":0.00,"end":0.05,"value":"X"},{"start":0.05,"end":0.27,"value":"D"}, ...]}`; at least shapes A to F are needed for good results: [README](https://github.com/DanielSWolf/rhubarb-lip-sync/blob/master/README.adoc).
- A WebAssembly port exists (MIT, 30 stars, last push 2025-09-03) exposing `result.mouthCues` in JS/TS: [danieloquelis/rhubarb-lip-sync-wasm](https://github.com/danieloquelis/rhubarb-lip-sync-wasm).

**ElevenLabs timing (the voice already used here)**
- `POST /v1/text-to-speech/{voice_id}/with-timestamps` returns audio plus `alignment` and `normalized_alignment`, each with `characters`, `character_start_times_seconds`, `character_end_times_seconds`: [ElevenLabs API reference](https://elevenlabs.io/docs/api-reference/text-to-speech/convert-with-timestamps); [ElevenLabs blog](https://elevenlabs.io/blog/new-text-to-speech-endpoints-with-timestamps). The reference page does not list which `model_id` values are accepted (default `eleven_multilingual_v2`; check `GET /v1/models`), so `eleven_v3` support is not confirmed there. A third-party host sells an "Eleven V3 Timing" API, suggesting v3 timing exists, but that is not first-party: [WaveSpeedAI](https://wavespeed.ai/models/elevenlabs/eleven-v3/timing).
- ElevenLabs Forced Alignment (audio + text in, word/phrase timestamps out) supports Hindi among 29 languages, billed at the Speech to Text rate: [ElevenLabs docs](https://elevenlabs.io/docs/overview/capabilities/forced-alignment).
- The repo's current voice script calls the plain TTS endpoint with `model_id` `eleven_v3` and `language_code` `hi`, not the `with-timestamps` endpoint: `scripts/eleven_take.py` lines 21 and 59 (local file).

**Other alternatives**
- wawa-lipsync: MIT JS library, real-time frequency analysis of an audio element into visemes, works with any TTS; last push 2025-11-07, 211 stars: [GitHub](https://github.com/wass08/wawa-lipsync/); [tutorial](https://wawasensei.dev/tuto/real-time-lipsync-web).
- lipsync-engine: MIT, zero-dependency, renderer-agnostic streaming lip-sync for browser 2D animation using AudioWorklet + Web Audio; last push 2026-02-07, 66 stars: [Amoner/lipsync-engine](https://github.com/Amoner/lipsync-engine).
- TalkingHead: MIT JS class for real-time lip sync of 3D avatars; last push 2026-09-25: [met4citizen/TalkingHead](https://github.com/met4citizen/TalkingHead).
- Allosaurus (universal phone recognizer): GPL-3.0, last push 2024-04-26 (stale): [xinjli/allosaurus](https://github.com/xinjli/allosaurus).
- Montreal Forced Aligner produces phone-level TextGrids via Kaldi GMM-HMM, with pretrained models for many languages and the ability to train new ones: [emergentmind overview](https://www.emergentmind.com/topics/montreal-forced-aligner); [MFA docs](https://montreal-forced-aligner.readthedocs.io/en/v1.0/pretrained_models.html).

### Inferences
- `--dialogFile` helps the PocketSphinx path; with Hindi you must use `--recognizer phonetic`, so the transcript probably adds little. Expect "mouth moves on syllables, roughly right shapes", not precise visemes.
- Given the macOS build runs on an Intel runner, the Mac binary is most likely x86_64 and would run on an M5 under Rosetta 2. Not verified by running it.
- Real-time analyzers (wawa-lipsync, lipsync-engine) read live Web Audio; in a deterministic frame-by-frame capture there is no live audio playback, so they would need to be run offline first to produce a cue list. Rhubarb or timestamps give that list directly.
- For a Hindi TTS voice, text timing is arguably better than recognition: Hindi spelling is close to phonetic, so Devanagari characters (vowel matras, labials प ब म, etc.) map to mouth shapes with a small table. A simple design: open/closed/wide/round mouths keyed from characters, with minimum hold of about 2 frames and closed mouth in pauses.
- Amplitude-only "mouth flap" (open when loud) is the fallback floor: trivially deterministic if the RMS envelope is precomputed per frame (e.g. with ffmpeg), and it is what PNGtuber tools do live.

### Gaps
- No published report of Rhubarb phonetic quality on Hindi (or any Indic language). Needs a local test on one Chinku MP3.
- Not verified whether the v1.14.0 macOS binary is x86_64 or universal (would need downloading the zip and running `file`).
- Not confirmed from first-party docs whether `with-timestamps` accepts `eleven_v3`; check `GET /v1/models` or try one call.
- Whisper/WhisperX word timing and wav2vec2 phoneme models for Hindi were not researched.
- No MFA Hindi pretrained acoustic model was confirmed.

## 2. Cutout rigging in the browser: which tool fits a headless frame-by-frame renderer

### Takeaway
GSAP on layered PNGs (nested groups, `transform-origin` pivots) is already in the render path and is documented as deterministic in HyperFrames, so it needs no new tool. Lottie renders deterministically (`goToAndStop`, HyperFrames lists a Lottie adapter) but needs an authoring tool. Rive's free plan cannot export runtime files, and Spine's runtime needs a paid license, so both fail the free-only rule. Motion Canvas is only alive as the Canvas Commons fork; Theatre.js public repo has been quiet since 2024.

### Cited Findings
**HyperFrames**
- Determinism contract: the frame adapter gets `seekFrame(frame)` and moves every animation, DOM change and canvas draw to that moment; GSAP timelines "are paused and seeked, never played"; no `requestAnimationFrame`, no unseeded `Math.random()`, no mid-render fetches, no wall clock: [HyperFrames determinism](https://hyperframes.heygen.com/concepts/determinism).
- Supported runtimes listed: GSAP, CSS, Anime.js, Lottie, Three.js, Web Animations (WAAPI), TypeGPU. A custom adapter must "support forward, backward, and random seeks; return the same state when the same frame is requested again": [HyperFrames frame adapters](https://hyperframes.heygen.com/concepts/frame-adapters).
- Conflict: a web search summary (exact source page not confirmed; candidates in that result set were [HeyGen research blog](https://www.heygen.com/research/html-to-video) and [HyperFrames for Developers](https://hyperframes.video/developers)) claimed HyperFrames "provides deterministic state machine ticks for Rive", but the fetched [frame adapters page](https://hyperframes.heygen.com/concepts/frame-adapters) does not list Rive. Unresolved.

**GSAP / DOM / SVG / PixiJS**
- PixiJS: MIT, 48k stars, pushed 2026-09-28 (very active): [pixijs/pixijs](https://github.com/pixijs/pixijs).
- DragonBonesJS runtime: MIT, pushed 2026-01-23, 849 stars: [DragonBones/DragonBonesJS](https://github.com/DragonBones/DragonBonesJS). DragonBones is described as a free open-source Spine alternative: [Slant](https://www.slant.co/options/15725/alternatives/~dragonbones-pro-alternatives).

**Lottie**
- lottie-web: MIT, 32k stars, latest tag v5.13.0, last default-branch commit 2024-11-19 (last push to any branch 2025-09-01), so slow/stale: [airbnb/lottie-web](https://github.com/airbnb/lottie-web).
- Headless renderers seek each frame with `goToAndStop(frame, true)` in Chromium and encode with FFmpeg: [lottie-render](https://github.com/steven-panxd/lottie-render); [puppeteer-lottie](https://github.com/transitive-bullshit/puppeteer-lottie). Remotion also seeks Lottie with `.goToAndStop()`: [@remotion/lottie](https://www.remotion.dev/docs/lottie/).

**Rive**
- Free plan: "3 collaborative files; State Machines, Data Binding, Scripting"; "Exports for runtime" only from the Cadet plan up: [Rive pricing docs](https://rive.app/docs/account-admin/pricing). Plans reported as Free $0, Cadet $9, Voyager $32, Enterprise $120; runtimes stay MIT and exported files keep working: [Rive community announcement](https://community.rive.app/c/announcements/rive-s-new-9-mo-plan); [spotsaas summary](https://www.spotsaas.com/product/rive/pricing). (An older 2023 pricing post lists different plans: [Rive blog](https://rive.app/blog/new-pricing).)
- Rive web runtime (rive-wasm): MIT, pushed 2026-09-28: [rive-app/rive-wasm](https://github.com/rive-app/rive-wasm). The low-level API lets you advance an instance by a custom time value: [Rive low-level API](https://rive.app/docs/runtimes/web/low-level-api-usage). Third-party headless renderers exist: [breakawaydata/rive-render](https://github.com/breakawaydata/rive-render), [rive-mcp](https://github.com/ODU33104/rive-mcp) (runs the official runtime in headless Chromium).

**Spine**
- Runtimes can be integrated free, but distributing software with them needs a Spine license; spine-pixi-v8 is the official PixiJS v8 runtime: [Spine runtimes README](https://github.com/EsotericSoftware/spine-runtimes/blob/4.2/spine-ts/README.md); [spine-pixi docs](https://en.esotericsoftware.com/spine-pixi); [Spine blog](https://en.esotericsoftware.com/blog/spine-pixi-v8-runtime-released).

**Motion Canvas / Theatre.js**
- Motion Canvas: original project described as no longer maintained, motioncanvas.io offline; @motion-canvas/core 3.17.2 last published about two years ago; Canvas Commons is the community fork: [npm](https://www.npmjs.com/package/@motion-canvas/core); [slama.dev](https://slama.dev/motion-canvas/introduction/). GitHub API: motion-canvas pushed 2026-07-02 (MIT); canvas-commons pushed 2026-09-27 (MIT, 247 stars): [motion-canvas](https://github.com/motion-canvas/motion-canvas), [canvas-commons](https://github.com/canvas-commons/canvas-commons).
- Theatre.js: Apache-2.0, public repo last pushed 2024-08-14; docs say 1.0 development moved to a private repo: [theatre-js/theatre](https://github.com/theatre-js/theatre); [Theatre.js docs](https://www.theatrejs.com/docs/latest); community worry thread: [issue #504](https://github.com/theatre-js/theatre/issues/504).

### Inferences
- Best fit: plain HTML/CSS layered PNGs (or inline SVG groups) animated by one paused GSAP timeline, seeked by HyperFrames. Mouth swaps become `tl.set(mouthEls, {autoAlpha})` calls at cue times built from the cue JSON, so seeking to any frame yields the right mouth. Zero new dependencies.
- PixiJS would add mesh deformation (e.g. `MeshRope`, `SimplePlane`) but is not in HyperFrames' adapter list; it would need a custom adapter that renders on seek, which is feasible under the documented contract but is extra work.
- Lottie's bottleneck is authoring, not rendering: without After Effects the JSON must be hand-built or made in a free editor (not researched).
- Rive would be the most capable (bones, meshes, state machines) but requires $9/month Cadet to export, so it is out under the current free-only rule unless Sourabh approves the spend.

### Gaps
- DragonBones Pro editor status and whether it runs on macOS arm64 not checked.
- No free Lottie authoring tool (e.g. Glaxnimate) was researched.
- Whether HyperFrames actually ships a Rive adapter is unresolved (conflict above).

## 3. Techniques: idle, blink, head bob, gestures, walk cycles, depth

### Takeaway
A side-view walk needs four key poses per step (contact, down, passing, high), stepping roughly every 12 frames at 24 fps, with a body bob; the rest (breathing, blinks, head motion tied to speech) is procedural and easy in GSAP, but I found no citable numeric guidance for blink or breathing timing. PNGtuber tools show the minimum viable look: separate PNG layers, voice-driven mouth, bounce on speech, random blinks.

### Cited Findings
- Walk cycles are built from four key poses: contact, low (down), passing, high; more detailed cycles use 8 or 12 poses. People walk "on 12s" (a step every 12 frames at 24 fps). Do not skip the passing pose or legs "sweep"; up/down head motion and rotation are easy to overdo; animate arms last: [SpotlightFX guide](https://spotlightfx.com/blog/walk-cycle-animation-beginners-guide-to-creating-realistic-movement); [AnimSchool tips](https://blog.animschool.edu/2024/03/14/walk-cycle-animation-tips/); [LinkedIn Learning course outline](https://www.linkedin.com/learning/2d-animation-walk-cycles-basics/the-poses-contact-down-passing-and-high-point).
- PNGtuber open-source tools: PNGTuber Remix (Godot, rigged models, PSD import; pushed 2026-09-07, 385 stars; license not detected by GitHub, no SPDX id): [MudkipWorld/PNGTuber-Remix](https://github.com/MudkipWorld/PNGTuber-Remix). OpenPNGStudio (GPL-3.0, layer management, voice activity detection, animations; pushed 2026-09-24, 8 stars): [OpenPNGStudio](https://github.com/OpenPNGStudio/OpenPNGStudio). PyNGtuber (Python + HTML): [Gemmstone/PyNGtuber](https://github.com/Gemmstone/PyNGtuber). UmiVR (Live2D + PNGTuber): [sammwyy/UmiVR](https://github.com/sammwyy/UmiVR). More at [GitHub topic pngtuber](https://github.com/topics/pngtuber).
- Rhubarb ships integrations for After Effects, Moho, OpenToonz and Spine, i.e. the cue list is designed to drive a mouth-swap layer in cutout rigs: [Rhubarb Spine extras](https://github.com/DanielSWolf/rhubarb-lip-sync/blob/master/extras/EsotericSoftwareSpine/README.adoc); [After Effects script](https://github.com/DanielSWolf/rhubarb-lip-sync/blob/master/extras/AdobeAfterEffects/Rhubarb%20Lip%20Sync.jsx).

### Inferences
- Parts needed per character for a rigid cutout from ChatGPT art: head, torso, upper/lower arm (or one-piece arm) each side, hands, legs (or one-piece legs for front view), 2 to 3 eye states (open, half, closed), 6 to 9 mouths (Rhubarb A to F plus X at minimum, drawn in the same style), optional eyebrows. Pivots at neck, shoulders, elbows, hips.
- Procedural idle in GSAP: slow sine scaleY on torso (breathing), small head rotation, blinks at seeded-random intervals (a seeded PRNG keeps HyperFrames determinism), extra head nod/bounce when the mouth cue is open.
- Walk in side view with rigid parts: 4 leg poses as swapped PNGs or leg rotation about the hip, body y-bob twice per cycle, background layers moving at different speeds for parallax.
- Mesh deformation (squash, bending limbs) needs PixiJS meshes or Rive/Spine; rigid parts are the realistic target for PNGs cut from generated images.

### Gaps
- No sourced numbers for blink interval, blink length in frames, or breathing period.
- No GitHub example found of a complete "2D PNG puppet + lip sync in plain JS/GSAP" rendered to video; the PNGtuber tools are live-streaming apps, not renderers.

## 4. Quality ceiling and effort per character

### Takeaway
Research here was thin. Indian Hindi "kahaniya" channels exist at scale (millions of subscribers), but I found no source on what tools they use or on per-character rig effort; South Park, Pencilmation and ChuChu TV production methods were not confirmed.

### Cited Findings
- Hindi cartoon story channels such as Cartoon Kahani, SSOFTOONS KAHANIYA and "cartoonanimationrhymes" (2.4M subscribers) publish family-drama and moral-story cartoons: [HypeAuditor India animation ranking](https://hypeauditor.com/top-youtube-animation-india/); [Cartoon Kahani](https://www.youtube.com/cartoonkahani); [SSOFTOONS KAHANIYA](https://www.youtube.com/@ssoftoonskahaniya).

### Inferences
- The realistic bar for this reel format is "PNGtuber plus": consistent art, mouth that closes on pauses and opens on syllables, blinks, idle sway, a few gestures. Full-body walking and hand acting are the parts that expose rigid cutouts most.
- Effort estimate (unsourced, from the part list in section 3): one-time per character is cutting and cleaning about 15 to 25 PNG parts and setting pivots; per scene is timeline code plus the cue JSON.

### Gaps
- No sourced description of South Park's or Pencilmation's production pipeline, or of tools used by Indian kahaniya channels (Cartoon Animator, Moho, etc.).
- No sourced hours-per-character figures for cutout rigs.
