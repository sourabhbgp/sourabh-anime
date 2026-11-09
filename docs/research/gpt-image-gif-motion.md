# GPT Image 2.6 GIFs for reel motion (research, 2026-11-08)

## 1. What was released

- **Name and vendor:** "ChatGPT Images 2.6" from **OpenAI**, not Google. Released **4 November 2026**. The API models are `gpt-image-2.6-flare` (fast) and `gpt-image-2.6-sunburst` (higher quality, better edit consistency).
- **Where:** ChatGPT (web, desktop, mobile) and Codex, all paid and free tiers, per OpenAI. GIF creation is rolling out gradually, so some accounts do not have it yet.
- **Other features:** saved reference images (a character kept on file and reused), markup-guided edits, SVG output, and a `complexity` setting (low, medium, high).
- **Cost:** in ChatGPT and Codex it is part of the plan, with no published GIF quota. API image output costs $30 per million tokens. One 512x512, 10-frame Sunburst GIF cost about $0.056 and took 18 s.
- **Caveat:** OpenAI's announcement page returned 403 to us. The facts above come from OpenAI's API docs plus consistent press coverage.

Sources: [The Decoder](https://the-decoder.com/chatgpt-can-now-turn-text-prompts-and-photos-into-animated-gifs-with-openais-images-2-6-model/), [Neowin](https://www.neowin.net/news/openais-chatgpt-images-26-is-50-faster-and-can-now-create-animated-gifs/), [TestingCatalog](https://www.testingcatalog.com/openai-launches-images-2-6-with-gifs-and-image-reference/), [Fello AI](https://felloai.com/chatgpt-images-2-6/), [OpenAI announcement (blocked to us)](https://openai.com/index/introducing-images-2-6/)

## 2. How the GIF feature works

- **Not a video model.** All frames are drawn together on **one image sheet**, which is then cut into frames and played in order. The proof is an API error: "No supported sheet fits 9 GIF frames at size '1024x1024'". This works like our own in-between method (ChatGPT draws about 8 in-betweens in one image), except the cutting and timing are done for us.
- **API parameters** (official guide): `output_format: "gif"`, `frame_count` 2 to 16 (default 9), `frame_duration_ms` 20 to 2000 (default 200 ms, about 5 fps), `size` = one frame, in multiples of 16, or `auto`. GIF does not support streaming, partial images or compression settings.
- **Size limits:** the whole sheet must fit the model's limits: longest edge at most 3840 px, at most 8.3 MP, aspect ratio between 1:3 and 3:1. In tests, 1024x1024 frames failed even with 2 frames, and 512x512 frames worked for 4, 9 and 16 frames. **Expect frames of roughly 400 to 600 px.** ChatGPT web returned a 358x358 GIF when 512 was asked for.
- **Reference image:** the official guide says to "send still reference images to the image edit endpoint" with `output_format: "gif"`. Some third-party write-ups say the edit endpoint refuses GIF, so the docs may have changed. In ChatGPT you can upload a photo and animate it.
- **Loop:** loops forever by default. Testers saw a visible jump from the last frame back to the first.
- **Frames:** in ChatGPT you can view frames one by one, redo a single frame and change the speed. Any GIF also splits into PNGs with ffmpeg.
- **Transparency:** not documented for GIF. GIF has at most 256 colours and 1-bit transparency, so soft shading bands or dithers.

Sources: [OpenAI image generation guide](https://developers.openai.com/api/docs/guides/image-generation), [OpenAI image prompting guide](https://developers.openai.com/api/docs/guides/image-prompting), [ofox: sheet errors](https://ofox.ai/blog/gpt-image-2-6-gif-svg-errors-new-parameters-2026/), [DEV explainer](https://dev.to/czmilo/gpt-image-26-explained-how-an-image-model-creates-gifs-39in), [Apiyi limits](https://help.apiyi.com/en/gpt-image-2-6-api-hidden-limits-gif-svg-markup-en.html), [WebUtility](https://webutility.io/tool-news/chatgpt-images-2-6-gif-creation-frame-editing)

## 3. What people get from it

- Most tests are memes and loops: dancing cats, a pet photo animated, a chef, a badge. We found no serious walk-cycle or anime-character test yet, and no Reddit or X thread with careful frame checks.
- **Consistency:** the character usually stays recognisable from frame to frame (The Decoder, TechRadar). But "not frame-perfect": an extra tail flashing for two frames, background textures and rocks changing between frames, small objects appearing and vanishing. One review says the look is right but "the motion sequence often stumbles". Motion steps are uneven, and an unrequested mark appeared in two separate tests.
- No test checked hands. No test used a fixed character reference across GIFs. One review says identity from a shared reference is **untested**.

Sources: [Kingy hands-on](https://kingy.ai/blog/chatgpt-gifs-images-2-6-vs-2-5-hands-on-test/), [TechRadar cat test](https://www.techradar.com/ai-platforms-assistants/chatgpt/chatgpt-images-2-6-is-here-and-it-can-turn-your-photos-into-animated-gifs-so-i-tried-it-on-my-cat), [Analytics Vidhya review](https://www.analyticsvidhya.com/blog/2026/11/gpt-image-2-6-review/), [MindStudio review](https://www.mindstudio.ai/blog/chatgpt-images-2-6-review)

## 4. Fit with our pipeline

- **Size:** our plates are 941x1672 and the final is 1080x1920. A 9:16 GIF frame will come out near 432x768 to 576x1024, so it needs a 2x upscale. Faces and hair are where upscaling shows.
- **Frame rate:** 16 frames at most. On twos at 30 fps (15 drawings a second), that covers about 1 s of motion. A 2 s walk needs two GIFs or held frames. That is enough for a pat, a head turn or a hair sway, but tight for a walk.
- **The background problem:** the model redraws the whole frame each time, so the room drifts and shimmers. Our rules say the background must stay still. The way round it: use the GIF only for the moving part (hand, head, hair). Upscale it, mask that region and composite it over our full-resolution still plate. That is the same patch approach that ghosted on earlier reels, so masks need care.
- **Colour:** the 256-colour palette will show next to our full-colour plate. Ask for a plain backdrop and fix the colour after.
- **Splitting:** easy. `ffmpeg -i in.gif f%02d.png` gives every frame for compositing in HyperFrames.

## 5. Codex CLI

- Codex CLI added GIF support (openai/codex PR #59073, merged 2026-11-03) behind the flag `features.image_generation_animation`. It is in `rust-v0.168.0-alpha.7` and `rust-v0.169.0-alpha.2`, **not in 0.167.0**. It calls `codex/images/generations` and `codex/images/edits` with `gif: {frame_count, frame_duration_ms}`. This comes from a single third-party GitHub issue, so it is not yet confirmed in OpenAI's release notes.
- **Our Mac runs codex-cli 0.167.0** and lists no animation feature, so `scripts/codex_image.py` cannot make GIFs today. It needs an alpha build plus the flag. Whether that path works on ChatGPT login (no API key) is not stated anywhere.
- The ChatGPT app in his Chrome is the sure path today, if GIFs have reached his account.

Source: [oh-my-pi issue #18426](https://github.com/can1357/oh-my-pi/issues/18426)

## 6. Recommendation

**Worth one small test, not a pipeline change.** It is an image model drawing a sheet of frames, not a video model. We can see, redo and replace every frame, so it is close to our approved in-between method. Whether it counts under the no-video-model rule is Sourabh's call. Our view: it is drawn frames we control, but the model decides the in-between poses. The real risks are low resolution, a redrawn background and drift on faces and hair, and no public test has proven it on a fixed character.

**Test (one session, ChatGPT app, his account):**
1. Take one reel eight keyframe with Mummy's hand above the bed.
2. Prompt: "Animate only her right hand patting the bed twice, 8 frames, camera locked, face, hair, bed and room unchanged, loop back to the first pose." Run it twice.
3. Split with ffmpeg. Check at full size: hand and fingers on every frame, face and hair drift, background shimmer, colour banding, frame size.
4. Composite the hand region onto the original plate at 2x upscale, at 30 fps on twos. Compare it side by side with the same pat made by our in-between method.
5. Pass if a viewer cannot see drift or the patch at phone size. If it passes, repeat with a head turn (the hardest case for us), then try the Codex alpha build for parallel runs.
