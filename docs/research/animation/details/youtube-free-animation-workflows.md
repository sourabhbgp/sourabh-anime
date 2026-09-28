# Free cartoon story animation: what YouTube creators actually do (research, 2026-09-28)

Question: how do YouTube creators make animated cartoon story videos (consistent characters that
talk with lip sync, move, walk) with **free tools only**, and which free chain could make Mummy and
Beta (painted 2D ChatGPT art) talk with our own Chinku audio from ElevenLabs? Criteria in order:
character consistency, lip sync with **our uploaded audio**, body motion. Paid options are in
`animated-story-workflows.md` and are not repeated here.

Method: 24 yt-dlp searches (English, Hindi, Hinglish), about 400 results; 35 videos picked
(mostly 2025-12 to 2026-09, high views, plus a few narrow ones on "own voice" lip sync). Transcripts
were read in full for 33 of them (the YouTube caption endpoint was rate-limited from this IP, so the
transcripts were read from YouTube's own transcript panel in Chrome). Two had no transcript; their
tools come from the video description. Pricing was checked on primary pages where they loaded
(Google Flow help page, Wan pricing page, Grok plans page); everything else is creator-reported and
marked so. Web search budget ran out during this pass, so some claims stay unverified.

## The short answer

1. **Almost every "free consistent cartoon with lip sync" tutorial throws away the creator's own
   voice.** The standard 2026 chain is: ChatGPT writes story + image prompts + video prompts with the
   dialogue inside; Nano Banana (in Gemini, Whisk or Google Flow) makes character and scene images
   from a reference; **Grok Imagine or Google Flow (Veo 3.1 / Gemini Omni Flash) animates each image
   and invents the voice from the dialogue text in the prompt**; CapCut joins clips. For us that means
   losing Chinku. Flow's saved Characters cannot take an uploaded audio file at all (Tech Gyan GT,
   2026-06-02): voices come only from Google's library or a text description.
2. Free tools that **do** take our uploaded audio exist (Wan speech-to-video, DreamFace, Kling AI
   Avatar on free daily credits, a few one-off-credit sites), but **every one of them watermarks the
   free output**, and several cap length or count. The free tools with clean output (Qwen video,
   Meta AI animate, Flow at 360p/720p) do not take audio.
3. **Honest verdict: there is no fully free path that gives clean (no watermark), Chinku-voiced,
   consistent 2D output at posting cadence.** Free is enough to test which model keeps our painted
   style and follows Hindi mouths. For regular posting, the cheapest honest fix is a small paid tier
   of whichever free tool wins the test (Wan Pro is US$5 a month billed yearly, verified), which is
   Sourabh's call.
4. Every video studied is 3D Pixar style or realistic. **None tests a flat painted 2D face.** 3D drift
   is the default pull of these models; quality on our art style is unknown until we test.
5. Creator "hacks" seen repeatedly (temp-mail account cycling, VPN to reset limits, masking out
   watermarks in the editor) are terms-of-service evasion. They are reported below as observed, not
   recommended; a brand account should not be built on them. CapCut appears in most chains but is
   banned in India; we assemble in HyperFrames anyway.

## 1. Videos studied

Views and dates as of 2026-09-28. "Transcript" = read in full. Sponsored or affiliate-heavy videos
are marked (S); their tool picks are discounted in the counts.

| # | Title (shortened, English) | Channel | Date | Views | Link |
|---|---|---|---|---|---|
| 1 | Make a Full 3D Cartoon Animation with FREE AI (Consistent Characters + Lip Sync) | The AI Blueprint | 2025-12-25 | 554,481 | https://www.youtube.com/watch?v=stysNDEAqVA |
| 2 | Make A Full 3D Cartoon Animation with FREE AI (Perfect Character Consistency + Lip Sync) | The AI Blueprint | 2026-01-08 | 216,774 | https://www.youtube.com/watch?v=lfR64suiQmg |
| 3 | Animate Studio-Quality AI Cartoons for Free (Consistent Characters and Lip Sync) | The AI Blueprint | 2026-02-23 | 13,854 | https://www.youtube.com/watch?v=H7_Hk3uIzWA |
| 4 | Create Consistent 3D Talking Characters FREE (Perfect Lip Sync) | The AI Blueprint | 2025-12-17 | 33,169 | https://www.youtube.com/watch?v=6xgCjbuq5Xk |
| 5 | How to Create Long 3D Cartoon Animations Using FREE AI | zapiwala ai | 2026-01-02 | 111,425 | https://www.youtube.com/watch?v=q_1Km_u9R3A |
| 6 | How to Make Full Cartoon Animation Stories With FREE AI | Africa Amaze | 2026-02-01 | 751,309 | https://www.youtube.com/watch?v=T9dfP6bC2RY |
| 7 | How to Make Cartoon Videos with AI (Full Tutorial) (S, OpenArt) | Roboverse | 2025-11-05 | 988,972 | https://www.youtube.com/watch?v=BnquzIGVuKc |
| 8 | How to Create Full AI Animated Stories with Lip Sync (S, OpenArt) | Dan Kieft | 2025-08-17 | 79,202 | https://www.youtube.com/watch?v=X2JDKlhhPtU |
| 9 | How to Build a Kids Animation Channel with AI (S, Higgsfield) | Jack Vs. AI | 2026-06-28 | 232,268 | https://www.youtube.com/watch?v=NnvRMs_0UQ8 |
| 10 | Best Free AI Lip Sync Video Generator (Unlimited Use!) (S, Filmora) | Fayyaz Ahmed | 2025-03-18 | 94,834 | https://www.youtube.com/watch?v=59bzWDrjzdw |
| 11 | 5 FREE AI Lip Sync Tools (Unlimited and No Watermark Secret) | BigWiz Media | 2026-02-13 | 16,294 | https://www.youtube.com/watch?v=hEA4rqy6u9Q |
| 12 | Best AI Lip Sync Tools in 2026 (Most Natural) (S, affiliate links) | AI Simplified | 2025-10-27 | 76,651 | https://www.youtube.com/watch?v=4c4JmHyjcYk |
| 13 | I Tried Every FREE AI Video Generator in 2026 | Skai Generated | 2026-04-23 | 76,414 | https://www.youtube.com/watch?v=8RGrKD_HwrQ |
| 14 | FINALLY! Free and Unlimited AI Videos With Consistent Characters (S, Higgsfield) | Malva AI | 2026-05-21 | 29,939 | https://www.youtube.com/watch?v=GWeOuRgghVw |
| 15 | The 4 Best FREE AI Video Generators of 2026 (Unlimited, No Watermark) | Hoodie Mentor | 2026-01-05 | 75,540 | https://www.youtube.com/watch?v=e6PoFf_Xr7g |
| 16 | How I Make Long AI Animation Videos With Consistent Characters, 2D | Ai Edit Pro | 2026-04-10 | 98,705 | https://www.youtube.com/watch?v=VU7eOHW8x7Q |
| 17 | The Secret FREE AI Lip Sync Method: Make Any Character Talk With Your Voice | Free AI Hunter | 2026-06-05 | 6,751 | https://www.youtube.com/watch?v=xYef2XbiHxU |
| 18 | Make FREE AI Videos (Dialogues + Lip Sync), Full Workflow (Hindi; no transcript) | Learn AI with Ritika | 2026-05-10 | 558,212 | https://www.youtube.com/watch?v=F8MvAbu7Vm8 |
| 19 | Make FREE Cartoon Animation AI Videos on Phone (Hindi; no transcript) | Learn AI with Ritika | 2026-09-10 | 112,718 | https://www.youtube.com/watch?v=QPPtY1H4x2E |
| 20 | How to Make 2D Cartoon Story Videos (Hindi) | Tech Se Swag Tak | 2026-08-06 | 55,443 | https://www.youtube.com/watch?v=UtV4wxnxIlc |
| 21 | How to make a 3D cartoon story video like mine (Hindi) | Kahaniwala mannu | 2026-09-27 | 20,803 | https://www.youtube.com/watch?v=RYwYUTbR9Ts |
| 22 | How to make professional story videos with AI (Hindi) | Nitesh Nayak | 2026-06-01 | 205,366 | https://www.youtube.com/watch?v=KpI0r6ng2oI |
| 23 | Long AI Video Kaise Banaye, Full Course, 3D Cartoon (Hindi) | Tech Aakash Help | 2026-08-09 | 1,543,375 | https://www.youtube.com/watch?v=-0GaAugSXrQ |
| 24 | AI Movies with Consistent Characters (FREE), Google Flow Storyboard Studio (Hindi) | Hindi AI Gyaan | 2026-07-09 | 364,157 | https://www.youtube.com/watch?v=JOaR-v2oPJg |
| 25 | How to Create Long Animated Cartoon Videos with Free AI Tools (Hindi) | Hindi AI Gyaan | 2026-07-03 | 20,332 | https://www.youtube.com/watch?v=7KBplvBrIpE |
| 26 | Make Ultra Realistic Talking AI Avatars for FREE, Perfect Lip Sync (Hindi) | Hindi AI Gyaan | 2026-08-05 | 82,208 | https://www.youtube.com/watch?v=6qnCUZeXPjg |
| 27 | How to Create Viral 3D Cartoon Videos (Hindi) (S, Edimakor) | Tech Sahil | 2025-07-14 | 1,190,720 | https://www.youtube.com/watch?v=xmyXC56RNGA |
| 28 | 3 Best FREE AI Video Tools (Unlimited + No Watermark), August 2026 (Hindi) | Tech Rush | 2026-08-05 | 191,320 | https://www.youtube.com/watch?v=ZMEWkbRLpPo |
| 29 | 100% Free AI LipSync for Talking Avatar (Hindi/Urdu) | Mehak Ai Studio | 2025-10-03 | 137,274 | https://www.youtube.com/watch?v=gm1iioJTM7w |
| 30 | Add Your Real Voice to Grok AI Videos in DreamFace | AI Mastery Tutorial | 2025-12-22 | 35,240 | https://www.youtube.com/watch?v=up99cbKs4PY |
| 31 | Perfect Voice Setup + Character Lock in Google Flow (Nano Banana 2 and Omni Flash) (Hindi) | Tech Gyan GT | 2026-06-02 | 14,572 | https://www.youtube.com/watch?v=KdDbU54_htU |
| 32 | Google Omni AI Lip Sync Tutorial (Free, No Watermark) | Trouvaille Digital | 2026-07-06 | 2,843 | https://www.youtube.com/watch?v=xsiG6FlRALE |
| 33 | Infinite Talk Tutorial: Lip-Sync Image-to-Video (ComfyUI) | BlueSpork | 2025-08-26 | 11,273 | https://www.youtube.com/watch?v=9QQUCi7Wn5Q |
| 34 | AI Lip Sync 2.0: Make Anything Talk in Seconds (Hindi) | Yt Seva | 2025-12-02 | 38,154 | https://www.youtube.com/watch?v=dWC3kbft3Bw |
| 35 | Truly Free Unlimited AI Video and Animation + Lip-Sync (S, own product plug) | TutStick | 2025-09-21 | 22,867 | https://www.youtube.com/watch?v=6I7vxN1YiJ8 |

## 2. Tool chains found

**A. "Prompt voice" chain (English, most viewed).** Rows 1 to 5 (The AI Blueprint x4, zapiwala).
ChatGPT master prompt gives story, character descriptions, text-to-image prompts and image-to-video
prompts with the dialogue already inside. Images: Nano Banana Pro in Gemini (1, 5), Qwen (2), or
Whisk with the three characters dragged into "subject" boxes plus a fixed style text and locked
seed (3, 4). Animation and lip sync: **Grok Imagine**, upload scene image, paste prompt with the
line, it speaks and moves; "upscale video" in the three-dot menu to HD, no watermark (as of Dec
2025 to Feb 2026). Edit: CapCut. Tips: plan everything in ChatGPT first ("order of operations"),
name clips 01, 02, 03, transitions 0.3 to 0.5 s, music low under dialogue, YouTube Audio Library.
Own voice: none; Grok invents it.

**B. Google Flow chain (Hindi channels, most common in 2026).** Rows 20 to 26, 31, 18, 19.
ChatGPT long master prompt (theme, 10 titles, story, scene list, image and video prompts; 6 to 7
scenes per minute). Flow: Nano Banana / Nano Banana 2 / Nano Banana Pro images **at zero credits**
(22, 14: "no credit used, no limit, no watermark"), character images added with "+" as references
("ingredients") for every scene with that character (21, 22). Newer Flow (June 2026 on) has saved
**Characters** (image + multi-angle sheet + a voice from Google's library or a described voice) and
**Storyboard Studio** that auto-builds characters, locations, props and shots from a script (24, 25,
31). Video: Veo 3.1 Fast (20 credits) or **Gemini Omni Flash** (10 s for 15 credits) with Hindi
dialogue in the prompt. Admitted problems: the narrator voice flips male/female between clips, so
narration is regenerated separately (Google AI Studio TTS, 22; ElevenLabs "Brian", 21; Speechma,
20) and laid over muted clips in the editor; dialogue clips keep the model's own voice. Editors: VN,
InShot, CapCut, YT Create, or Flow's own timeline (25).

**C. "Free video generator" roundups.** Rows 13, 15, 28, 14. Qwen video (free, no watermark, about
7 to 8 videos a day, 5 s max, per 13), Meta AI animate / custom animate (free, fast, extend to 9 s;
watermark depends on country, per 14), Wan (wan.video: free with slow queue if "generate with
credits" is off, watermark on free; native lip sync from text), Google Vids (Veo / Omni in Vids,
limit reached "after a few clips", per 14), Grok. Skai Generated (13, April 2026) says **Grok "isn't
free anymore"**; 15 (Jan 2026) and 28's description (Aug 2026) still call it free. Unresolved.

**D. "Your own voice" chains (the ones that keep Chinku).** Rows 17, 26, 29, 30, 34, 35, 11, 10, 33.
- Mute and retime (17): generate the talking clip in Google Vids or Flow (Veo 3.1 Lite, 10
  credits) with the **exact same words** as the real recording in the prompt, mute the AI audio, lay
  the real voice, cut into short clips and adjust speed until mouths match. Tip: split the script
  into short balanced sections so speaking speed stays even; if the wording differs, sync breaks.
- Motion clip with the **mouth closed**, then an audio-driven lip-sync tool (26, 29, 30): Flow Omni
  Flash or Whisk animate (8 s) or Grok for the body, then **DreamFace** (web or Android app) "video
  lip sync" with the uploaded audio. Free: about 10 generations a day (29, Oct 2025), 30 s per
  generation (26, 30), DreamFace logo on free. Tip (26): a clip where the character already talks
  gets teeth and lip distortion when re-lipped, so generate it with the mouth shut.
- Image + audio direct: **Wan speech-to-video / avatar** (35, Sept 2025: image + audio file, free
  when credits are off), **lipsync.video** (34: 300 credits once at sign-up, "talking cartoon" and
  "talking photo" modes take uploaded audio), and in 11: Wav2Lip web (10 s free), Dupdub (10
  credits), Adobe Express animate characters (free, own audio, only Adobe's stock characters), HeyGen
  (3 videos a month, watermark).
- Local: InfiniteTalk in ComfyUI (33): about 26 GB of models, 1 minute per second of video on an
  RTX 3090. Not viable on a 16 GB Mac (see `reports/Free 2D character animation options.md`).

**E. Paid chains presented as "free" or sponsored.** Rows 7, 8 (OpenArt: characters, Kling 2.1 /
2.5, ElevenLabs, OpenArt lip sync; Kling 2.1 Pro 300 credits per 5 s), 9 and 14 (Higgsfield with
Nano Banana Pro, GPT Image 2, Seedance 2), 12 (Dzine, OmniHuman, Pixverse, Higgsfield, HeyGen at
about US$2 to 6 a minute), 27 (Edimakor).

**F. One outlier worth knowing.** Africa Amaze (6): ImageFX base image, then in LM Arena ask Nano
Banana for a **9-frame storyboard grid of the same characters** (close-ups, reverse, drone, with the
180-degree rule and a fixed aspect ratio), crop frames by hand, re-generate each crop for
resolution; Grok for most shots; Flow Veo 3.1 Fast (20 credits) only for start-and-end-frame shots;
Adobe Podcast to strip music from Grok's dialogue audio. Tip: keep each dialogue generation short,
put the same voice description in front of every line.

## 3. Frequency count (33 transcripts + 2 descriptions; sponsored videos counted separately)

Counted once per video where the tool is used in the workflow shown (not just named).

**Consistent characters**

| Tool or method | Videos (non-sponsored) | Sponsored | Free? |
|---|---|---|---|
| Nano Banana (any host: Gemini, Whisk, Flow, LM Arena) | 14 | 2 | Yes; 0 credits in Flow per creators |
| Google Flow as the image host | 11 | 1 | Yes (daily credits, images reported free) |
| Reference image as ingredient / subject / saved Character | 9 | 2 | Yes |
| Same text description only (no reference) | 5 | 0 | Yes, weakest |
| Whisk (subject boxes, seed lock) | 3 | 0 | Reference route reported gone by May 2026 (row 14) |
| Qwen image, ImageFX, LM Arena grid | 1 each | 0 | Yes |
| OpenArt Characters, Higgsfield | 0 | 4 | Paid |

**Lip sync**

| Method | Videos | Takes our audio? |
|---|---|---|
| Model speaks the prompt text (Grok, Flow Veo/Omni, Wan, Vids) | 19 | No |
| DreamFace re-lip of an existing clip | 3 | Yes (free: logo, about 30 s, about 10 a day) |
| Mute and retime by hand | 5 (1 for dialogue, 4 for narration only) | Yes, approximate |
| Image + audio web tools (Wan S2V, lipsync.video, Wav2Lip web, Dupdub, Adobe Express, HeyGen, filmora-linked site) | 5 | Yes, watermarked or one-off credits |
| Paid lip sync (OpenArt, Dzine, OmniHuman, Higgsfield, Pixverse) | 0 | 3 sponsored |
| InfiniteTalk local | 1 | Yes, NVIDIA only |

**Motion (image to video)**

| Tool | Videos | Free status (checked 2026-09-28) |
|---|---|---|
| Google Flow (Veo 3.1 Fast/Lite, Gemini Omni Flash) | 12 | **Verified: 50 credits a day free**, no rollover, video throttled 14:00 to 17:00 UTC |
| Grok Imagine | 8 | Contested; plans page lists only paid tiers; no uploaded audio |
| Wan (wan.video) | 4 | Verified free tier with watermark; daily check-in credits |
| Qwen video | 3 | Creator-reported: free, about 7 to 8 a day, 5 s, no watermark |
| Meta AI animate | 3 | Creator-reported: free, watermark by region, terms unclear for brand use |
| Google Vids | 3 | Creator-reported: small free limit |
| Kling, Seedance (via OpenArt, Higgsfield) | 0 | 3 sponsored, paid |

**Voice and editor** (for completeness): model voice 19; ElevenLabs 3 (1 non-sponsored); Google AI
Studio TTS 1; Speechma 1; Flow Characters voice library 3. CapCut 9, VN 1, InShot 2, Filmora 1, YT
Create 1, Flow timeline 1, Premiere 1.

## 4. Verified limits of the free tools that matter

| Tool | Free limit | Watermark | Takes our audio | Source |
|---|---|---|---|---|
| Google Flow | 50 credits a day, no rollover; peak-hour video throttling 14:00 to 17:00 UTC. Omni Flash 720p: 4 s = 7, 6 s = 10, 8 s = 12, 10 s = 15 credits; 360p: 4 s = 4 ... 10 s = 7; Veo 3.1 Lite 10, Fast 20, Quality 100. No 1080p upscale for non-subscribers | Creator-reported visible Google sparkle mark on free video (row 26); not confirmed on Google's page | **No** (Characters use library or described voices only, row 31) | https://support.google.com/labs/answer/16526234 (read 2026-09-28) |
| Wan (wan.video) | Free plan: 1 video at a time, daily check-in credits; watermark-free, 1080p and 10 to 30 s clips need Pro (US$5 a month billed yearly, US$10 monthly, 300 credits) | Yes on free | Speech-to-video / avatar with an audio file shown in row 35 (Sept 2025); not on the pricing page, must be confirmed | https://create.wan.video/pricing (read 2026-09-28) |
| Grok Imagine | Unclear; plans page shows SuperGrok tiers ("HD 720p, 30-second video") and a "Lite" tier; free allowance not stated | Reported none (Dec 2025) | No | https://grok.com/plans (read 2026-09-28) |
| DreamFace | Creator-reported: about 10 a day, 30 s per generation | Yes on free | Yes | Pricing page returned 404 |
| Kling AI Avatar | 66 credits a day free at low resolution (from `animated-story-workflows.md`, not re-checked today) | Yes on free | Yes | Earlier pass |
| Qwen video, Meta AI | Creator-reported only | Qwen none; Meta by region | No | Rows 13, 14, 15, 28 |
| lipsync.video, Hedra, Dupdub, Wav2Lip web | One-off sign-up credits (300, 100, 10, 10 s) | Yes | Yes | Rows 11, 34; not usable for regular posting |

Commercial use: none of the free tiers above was checked for commercial-use terms (pages did not
load or did not say). Free tiers commonly exclude it; check before any posted reel uses free output.

## 5. Ranked free pipelines to test

Shared inputs (the same as the paid tests in `animated-story-workflows.md`, so results compare):

```
mkdir -p lab/animation-tests/ai-test
ffmpeg -i projects/everyday-ai-fridge-dinner-hi/media/art/s05.png \
  -vf scale=1080:1920:flags=lanczos lab/animation-tests/ai-test/beta-s05-1080.png
ffmpeg -i lab/animation-tests/voice/line.wav -t 5 -af "afade=t=out:st=4.8:d=0.2" \
  lab/animation-tests/ai-test/beta-5s.wav
```

Line (romanized, `voice/line-roman.txt`): "Mummy ruko ruko! Forward mat karo. Pehle ChatGPT se pooch
lete hain..." (first 5 s). If a tool rejects the upscaled 464 px crop or cannot find the face, ask
ChatGPT in the character-sheet chat for one clean vertical bust of Beta, mouth slightly open, and use
it for all three tests. Each test: human signs in (his action), agent drives the site in Chrome.

### 1. Wan speech-to-video (avatar), free queue: best fit for all three criteria

- Why: the only free tool in this set that takes **our exact panel plus our audio file** and adds
  head and body motion in one step. Consistency should be good because frame 1 is our drawing.
- Daily limits: free plan, one job at a time, slow queue with credits off (creator-reported), daily
  check-in credits for faster jobs. Watermark on every free download. Free clips short (longer
  10 to 30 s is a Pro feature).
- 5 s test: wan.video, Generate, Avatar (or "speech to video"), upload `beta-s05-1080.png` and
  `beta-5s.wav`, prompt "flat painted 2D cartoon, keep the drawing exactly, small head nods, talks
  excitedly, raises his finger, no 3D shading", 9:16, credits off. Save to
  `lab/animation-tests/ai-test/wan-s2v-1.mp4`. First confirm the avatar mode still exists and still
  costs no credits (row 35 is a year old).
- Risk: Wan leans realistic; may soften painted texture or add realistic teeth.

### 2. Google Flow Omni Flash with the line in the prompt, then Chinku laid over: best motion, weak sync

- Why: the chain most Hindi creators use; best body motion and a saved Character keeps Beta
  recognizable; 50 free credits a day is verified and daily.
- Daily limits: 50 credits. At 720p: 7 clips of 4 s (7 credits) or 3 of 10 s (15 credits); at 360p:
  12 clips of 4 s. Peak-hour throttling. Reported watermark. No 1080p upscale on free.
- 5 s test: Flow, new project, Characters: upload `beta-s05-1080.png` as Beta (any library voice).
  Video, frames or ingredient = the panel, Gemini Omni Flash, 6 s, 720p (10 credits), prompt: "@Beta
  sitting on the sofa says in fast teasing Hindi: 'Mummy ruko ruko! Forward mat karo. Pehle ChatGPT
  se pooch lete hain.' Flat painted 2D storybook style, no 3D, subtle camera push-in." Download, then
  `ffmpeg -i flow-1.mp4 -i beta-5s.wav -map 0:v -map 1:a -t 5 -c:v copy -shortest flow-1-chinku.mp4`,
  and try small speed changes (`setpts`) until the mouth fits (row 17's method). Save both to
  `lab/animation-tests/ai-test/`.
- Risk: the mouth follows a different voice's rhythm, so sync is approximate at best; style likely
  drifts toward 3D. Useful anyway for silent motion shots (walks, reaches) with audio off.

### 3. Silent motion clip with mouth closed, then DreamFace with our audio: fallback

- Why: splits the job the way creators in rows 26, 29, 30 do: any free motion tool for the body,
  a free audio-driven tool for the mouth.
- Daily limits: DreamFace about 10 a day, 30 s each, logo on free (creator-reported). Motion from
  Flow (as above) or Qwen video (about 7 to 8 a day, 5 s, no watermark, creator-reported).
- 5 s test: Qwen, video generation, upload `beta-s05-1080.png`, prompt "Beta sits on the sofa, mouth
  closed, small nods and hand gesture, flat painted 2D cartoon, no 3D", 9:16. Then dreamfaceapp.com,
  Video Lip Sync, upload that clip and `beta-5s.wav`. Save `qwen-1.mp4` and `dreamface-1.mp4`.
- Risk: DreamFace is built for realistic faces; it may not find a cartoon face. Two generations
  means double drift.

Also worth one run if a login is acceptable: Kling AI Avatar on free daily credits (already planned
as Test 2 in `animated-story-workflows.md`): true own-audio lip sync, watermark on free.

**Checks for every test** (same as the paid plan): contact sheet of frames at 0, 2.5 and 5 s beside
the source panel (same face, hair, clothes, line and paint style, no 3D shading, no realistic teeth);
mouth closed on the "m" of "Mummy" and on "p" in "Pehle" and "pooch", open on long vowels, still in
the gap after "ruko ruko!"; visible motion for the whole 5 s; log credits, wait time, watermark,
resolution in `lab/animation-tests/README.md`. Sourabh watches the finished clips only.

**Decision rule:** if Wan S2V passes on style and mouths, the regular-posting path is Wan Pro
(US$5 a month yearly, removes the watermark), which is Sourabh's call. If only Flow passes, use it
for silent motion shots and keep talking shots on whichever audio-driven tool passes. If none keeps
the painted style, free AI video is not good enough for this brand and the paid tests in
`animated-story-workflows.md` are next.

## 6. Observed but not recommended

- Temp-mail or multiple Google accounts to reset limits (rows 10, 11, 16, 17, 23), VPN to reset
  Hugging Face ZeroGPU limits (13): terms-of-service evasion.
- Removing watermarks by masking with the clean source image in the editor, or erasing the Google
  sparkle (17, 26): the watermark is the tool's condition for free use.
- LM Arena "battle mode" as a video generator (23): an evaluation site, 2 to 4 clips per account
  with a 5 s logo tail. Not a production tool.
- One-off credit sites (lipsync.video, Hedra free, Dupdub, AnyGen-style agents with 1,500 sign-up
  credits): fine for a single test, not for regular posting.
- Grok Imagine as a free pipeline: free status contested since April 2026 and it cannot take our
  audio.

## Caveats

- Creator claims of "free, unlimited, no watermark" are often out of date within months (Whisk
  reference route gone, Grok status changed). Rows are dated; re-check before relying on any.
- All footage in these videos is 3D Pixar or realistic. Our painted 2D style is untested everywhere.
- Hindi: creators show Hindi dialogue generated by Flow's own voices, which works for them; no one
  shows Hindi lip sync from an uploaded ElevenLabs file on a cartoon.
- Sponsored and affiliate videos (rows 7 to 10, 12, 14, 27, 35) push paid aggregators; their "free"
  claims were discounted.
