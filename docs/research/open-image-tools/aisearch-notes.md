# theAIsearch: image and video tools (Jul to Oct 2026)

Source: YouTube channel @theAIsearch, English auto-captions pulled with yt-dlp on 2026-10-15.
Window: videos dated 2026-07-10 to 2026-10-11. Captions are machine text, so many tool names are
misheard; the table gives the name as heard, plus a "likely" guess where one is obvious (the guess
is ours, not the video's). Sponsor reads (Higgsfield, Luma, Chat LLM, HubSpot, Second Brain) were
ignored as evidence.

## What was read

- **Read in full (6):** "New BEST AI image generator is here" (GPT Image 2.5, 2026-09-10);
  "The BEST local AI video generator is here! Minimax H3 tutorial" (2026-08-05); "The BEST local AI
  video generator just got BETTER!" (Minimax H3 advanced, 2026-08-12); "The FASTEST local AI video
  generator" (LTX 2.5, 2026-08-18); "New BEST AI video generator is here! Seedance 2.5 vs Minimax H3"
  (2026-08-03); AI NEWS 2026-07-19.
- **Read as keyword extracts, image/video parts only (6 news videos):** 2026-08-02, 08-09, 08-16,
  08-23, 08-30, 09-06.
- **Skimmed by grep only (4, LLM or music videos):** 2026-08-15 (music), 08-17 (open LLM),
  09-03 (Claude Fable 5.1), 09-07 (GPT 6 Astra). Nothing on image or video tools beyond sponsor reads.
- **Not fetched, YouTube rate limit (HTTP 429) (15):** see the list at the end. The most relevant
  missing one is "Finally! New best local AI image editor is here" (BaE6UBfNdQk, 2026-09-22).

## Main table

Legend: OS = open weights. Local = the video showed or said it runs on your own GPU. All install
tutorials in these videos use ComfyUI on Windows with an Nvidia card.

| Tool (as heard; likely) | What it does | Open? Licence | Runs where, VRAM | What the video showed: good / bad | Video, date |
|---|---|---|---|---|---|
| **Minimax H3** (open release of Hailuo) | Text, image, and reference (images + video + audio) to video, with built-in sound | OS, Minimax Community Licence: commercial use OK under USD 20M yearly revenue; EU, UK, Korea and US excluded unless you apply by a form | Local, ComfyUI. Full 66 GB; INT8 34 GB; FP8/INT8 21 GB "works on 12 GB VRAM" per users; via "1 to GP" (likely Wan2GP) 480p on 5 GB; Kijai W4A8 about 12 GB "maybe 8 GB"; Unsloth GGUF Q2 6.7 GB. About 1 minute per second of video on his card | Good: huge world knowledge, cartoons, clay, anime styles, combined three anime characters into one consistent video, multimodal refs, music videos synced to audio, text. Can also make audio only, and a 1-frame "image" mode (he would not use it for images). Bad: slow; failed to follow a 3D fight reference (noise, artifacts); poor violin test | Tutorial 2026-08-05; advanced 2026-08-12; vs Seedance 2026-08-03 |
| Minimax H3 add-ons | Speed and control: Sage Attention, EasyCache, Spectrum node, Turbo LoRAs (Light X2V, Kijai, Larry VRH, Joy Fox) cut 20 steps to 4 to 8; preview node; "ComfyUI Minimax H3 Easy" one-node workflow; FastVideo (up to 14x on big GPUs, "instructions for Apple Silicon"); Video DeltaNet (about Turbo LoRA speed, higher quality) | OS | Local | LoRA training already supported by a toolkit heard as "Ostrich AI" (likely Ostris AI Toolkit). "Realism people" LoRA shown. He personally does not like Turbo LoRA quality | 2026-08-05, 08-12, 08-30, 09-06 |
| **LTX 2.5** (Lightricks) | Text, image, first+last frame to video, with sound; multi-shot in one generation; up to 4K, 50 fps, 20 s | OS (licence not stated) | Local, ComfyUI. Official minimum 16 GB VRAM; INT8 22 GB, FP4 19 GB; GGUF Q3 12.6 GB fits about 12 GB. About 20 s per 5 s clip on his card | Good: fastest open video model, 2 to 3x faster than Minimax H3; camera moves (won the orbit test); works with old LTX 2 LoRAs incl. a 90s retro anime LoRA (trigger word e.g. "Akira"); LTX Director node to stitch clips. Bad: fights fell apart; **in an anime two-character test it changed the characters' faces** while Minimax kept them | 2026-08-18; news 2026-08-16 |
| Seedance 2.5 (ByteDance) | Text/image/video/audio to video, up to 30 s, extendable, up to 50 refs | Closed, cloud (Dreamina, BytePlus Lumina) | Cloud. 720p only. About USD 4.6 to 5.7 per 10 s clip. Not available in the US at the time | Good: best at fights, physics, keeping characters, turning rough 3D or sketch animation into finished video, follows long prompts. Bad: weaker at music videos; price | Seedance vs Minimax 2026-08-03; news 2026-08-02 |
| **GPT Image 2.5** (OpenAI) | Image generation and editing in ChatGPT; versions Flare (fast) and Sunburst (quality) | Closed | ChatGPT incl. free plan with a usage cap; API about USD 0.005 to 0.21 per 1024 image, about 0.40 per 4K | Good: very consistent multi-step editing (rotated a cube 150 frames; people made stop-motion by iterating frames), keeps reference product text exact, transparent layers and PSD, sprite sheets (best of three for a 5x5 run-and-slash sheet). Top of arena for text-to-image and editing. Bad: "100 anime posters" grid had distorted faces (GPT Image 2 was better); adds unrequested detail; a hand error; dense text still fails | 2026-09-10 |
| Manga page test (GPT Image 2.5, GPT Image 2, Nano Banana 2) | B/W manga fight page from two reference characters | Closed | Cloud | **All three failed.** 2.5 too detailed for manga; 2 more cohesive panels but yellow tint and a weird hand; Nano Banana 2 disjointed (a character shrank). He said stating each panel's content and text boxes would likely do better | 2026-09-10 |
| **Wan Animate 2** (heard "One-Animate Two"; Alibaba) | Animate a character photo from a reference video: body, hands, fingers, face expressions; several characters at once; non-human and odd proportions; camera angle | OS | Local. Full about 33 GB; INT8 about half; ComfyUI support | Presenter: much more detailed and consistent than Dream Actor, quality similar to "Scale 2" (likely Kling 2) | News 2026-08-09 |
| Viggle Animate | Replace the character in a video from one edited first frame; works with different drawing styles and proportions | OS (fine-tune of Minimax H3) | Local. Full model about 66 GB, or a 2.5 GB LoRA on Minimax H3 | No pose estimation, segmentation or face tracking needed | News 2026-09-06 |
| Wan Dancer (heard "One Dancer") | Character image + music to a long dance video, character stays consistent; keyframes optional | OS | Local, but 85 GB total ("really high-end GPU") | Long consistency where other dance tools last seconds | News 2026-07-19 |
| Mobile Wan | Wan 2.2 5B style text-to-video on a phone, 5 s 480p 16 fps in about 20 s | OS | Phone, 9.9 GB | Proof of what runs on device | News 2026-07-19 |
| "Leap Talk" (spelling unsure) | Image + speech audio to lip-synced talking head, near real time | OS (code released) | Local; 200 fps claimed on H200 | Thousands of times faster than "Hello 3" (likely Hallo 3) and EchoMimic | News 2026-08-09 |
| "Wada Image" (name unclear) | 6B image generator and editor: change a character's expression or pose, replace elements, change text, colourise | OS (licence not stated) | Local; base (50 steps) and Turbo (4 steps), BF16 and FP8 | Presenter called it "extremely flexible"; no tests shown | News 2026-09-06 |
| SenseNova U 1.5 HP | Image generator and editor, native 4K in pixel space (no VAE) | OS, Apache 2 | Local, about 50 GB ("high-performance GPU") | Edits posters by natural language | News 2026-08-23 |
| Fibo 1.5 (Bria AI) | Image generator and editor, JSON or plain prompts, step-by-step edits | OS | Local | Presenter: "not the best image quality"; his favourite is a model heard as "Creality 2 / Creater 2" (unclear, likely Krea 2) | News 2026-08-30 |
| Intern Lumina U2 | Image generator and editor that is also a vision language model | OS, weights not yet on Hugging Face at the time | Local | Many art styles, edits parts of an image | News 2026-09-06 |
| Qwen Video Edit (heard "Kwen") | Edits video frame by frame with Qwen Image Edit on Wan | OS | Local, 41 GB | Presenter saw no point since Minimax H3 already edits video | News 2026-08-23 |
| Joy AI Video Edit | Text-prompt video editing (outfits, remove people), near real time, 720p 30 fps | OS, Apache 2 | Local, 32.5 GB | Quality said to match Bernini and Kling 3 Omni, faster | News 2026-08-16 |
| Bernini 2 (ByteDance) | Omni-modal video editor | OS | Very large; presenter: "good luck running this locally" | Expected little community uptake | News 2026-08-23 |
| IDVTV (Netflix, name as heard) | Restyle a whole video from one edited keyframe, keeping face, expression, motion | OS | Local, about 80 GB, 720p | | News 2026-08-02 |
| Redesign (name as heard) | Flat image to editable layers (uses Qwen Image Layered, SAM 2, PaddleOCR) | OS | Local | Said to beat Qwen Image Layered | News 2026-08-02 |
| Lucida (background remover) | Background removal incl. hair, glass, text vs shadow | OS, MIT | Local, under 900 MB; **free Hugging Face demo** (about 6 s) | Beat Ideogram on hard cases | News 2026-07-19 |
| Ideogram Object Remover | Brush an object, it is removed | Closed | Online, **free daily credits** | Lowest error vs Nano Banana 2 and GPT Image 2 in their test | News 2026-08-02 |
| Nvidia PID 1.5 upscaler | Fast image upscaler, 512 to 2K in seconds | OS | Local, consumer GPU | Works with Flux, Z Image and others | News 2026-07-19 |
| Google GNM | Slider-controlled 3D head and face (identity, expression, eyes, tongue) | OS, Apache 2 | Local | Pitched for making unique faces | News 2026-07-19 |
| Comfy MCP | Lets an AI agent drive your ComfyUI (run Minimax workflows by chat) | OS | Local | | News 2026-08-23 |
| Gemini Omni 1.1 Flash (video) | Video continue (uses 10 s of prior footage), first+last frame, cheap 360p drafts | Closed | Google AI Studio, Flow (paid) | Better character continuity when extending | News 2026-08-30 |
| Mixamo, Nvidia text-to-motion | Free ready 3D character animations as a pose reference for video models | Free | Web | Used to drive Seedance fight scenes | 2026-08-03 |

## Presenter's "best" picks (his words, by category)

- **Character consistency:** in video, Seedance 2.5 (closed) "no video model can match" it for
  characters and fights; among open models, Minimax H3 kept anime faces where LTX 2.5 changed them.
  For images, GPT Image 2.5 (closed) has "very consistent multi-step editing" and keeps reference
  details. Wan Dancer and Wan Animate 2 were praised for long character consistency in animation.
  No open image model was tested by him for same-face consistency in these videos.
- **Anime style:** Minimax H3 does anime well ("looks like a real anime scene"); LTX 2.5 with the 90s
  retro anime LoRA. For still anime images, none of the three closed models did a clean 100-poster
  grid; GPT Image 2 was best there.
- **Editing:** GPT Image 2.5 Sunburst tops the image-editing arena. Open: "Wada Image" edits
  expression and pose (listed, not tested). Video editing: Minimax H3 already edits video.
- **Image-to-video:** best open = Minimax H3 ("definitely the best option available"); fastest open =
  LTX 2.5; best overall = Seedance 2.5 (closed, costly).
- **Manga pages:** no winner; all three closed models failed his test.

## Mac (Apple Silicon) and free hosted

- Only one explicit Apple Silicon mention in 16 videos: FastVideo (speed-up for Minimax H3) "also has
  instructions for Apple Silicon" (2026-08-30). Every install walkthrough used Windows, an Nvidia
  card and CUDA (Sage Attention needs CUDA). The videos say nothing about running Minimax H3 or
  LTX 2.5 on a Mac.
- Free hosted: Lucida background remover demo on Hugging Face; Ideogram Object Remover (free daily
  credits); GPT Image 2.5 inside ChatGPT free plan (capped). Minimax and Seedance have paid online
  platforms (credits, about USD 10 per 1000).

## Gap

These 3 months were mostly video models. Nothing in the read videos tested an open image model for
same face across many images, anime character sheets, or expression and pose edits of an existing
character. Older on-topic titles, not read (outside the window, worth a later pass):
OA4gchz1Zcs "New BEST local AI image generator is here!", A_nAU8h9YOY "New BEST local AI image
generator is here!", DlvhlQOBHBw "The BEST AI for 4K images. Free & fast", TLFPbMUtErM "New AI image
generator BEATS EVERYTHING", quxnhOeRz7I news with "new local image model".

## Our opinions (not from the videos)

- For this channel, the open path the videos point to is ComfyUI + Minimax H3 or LTX 2.5 for motion,
  and an open image editor for poses and faces. All of it assumes a big Nvidia GPU; on a Mac it is
  unproven here and likely slow, so a rented GPU or free hosted space would need checking.
- Minimax H3's licence excludes some countries; India was not named in the video, but read the
  licence before relying on it.
- Character LoRAs (training a small add-on on our own Papa, Mummy, Beta sheets) are the usual open
  route to the same face every time; the videos only mention LoRA training for Minimax H3 and LTX.

## Not fetched (rate limited)

A last retry of BaE6UBfNdQk after 13 minutes got YouTube's "Sign in to confirm you're not a bot".
Getting past that needs browser cookies (his login), so it was not done.

BaE6UBfNdQk (2026-09-22, local image editor), nX0fgBL3sIM (09-27 news), lHmZoRHMZyM (10-04 news),
X0_GDOkLKzQ (10-11 news), hygMRgnDD7w (09-20 news), nZYJdwM-_nI (09-13 news), fMaPaK4gcNE (07-26
news, mentions Flux 3), Ti1V7OI2Rro (07-12 news, mentions Seedream 5.0), h5zkzon0gM4 (10-06),
gX0L0aFA2xg (09-24 Opus 5.5), MImgH4KMtj8 (09-18 Deepseek), 9RtywbN--QE (09-15 music),
RCsBJz4W4bA (07-27 Opus 5), bEnE5pbpe_Q (07-17 Kimi K3), SettwwX2cCI (07-10 GPT 5.6).
