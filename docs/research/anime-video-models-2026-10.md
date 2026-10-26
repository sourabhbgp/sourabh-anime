# Anime video: open models (research 2026-10-23)

Goal (Sourabh): Japanese 2D anime feel (Naruto, One Piece), not 3D. Examples he gave: angry close-up with a slow push-in,
eyes opening, hair and dust in the wind; a fast run with blurred buildings. No expensive closed models (Kling, Veo, Sora,
Seedance). Blender toon was tried earlier (lab/blender-anime) and did not give this look.

## Method
Keyframes drawn in ChatGPT (quality, locked look) -> open image-to-video model on Modal animates each shot (5 s clips)
-> limited-animation tricks for talking (lip flap, holds, speed lines) so only action shots need the video model.

## Candidates (verify each before use)
- **Index-AniSora** (bilibili, github.com/bilibili/index-anisora): built for anime. V3.2 (2025-09) on Wan 2.2, 8-step
  inference; first/last frame, keyframe interpolation, pose/line-art guidance, 360 turn from a front image. V2/V3
  Apache 2.0. No LoRA support stated. First pick for the anime look.
- **Wan 2.2** (Apache 2.0): newest Wan with open weights (2.5/2.6/2.7 are API only as far as found). First-last-frame
  workflow in ComfyUI, large LoRA ecosystem: a leadboy video LoRA can be trained from the 63-image set to hold his face
  through motion. Rough cost self-hosted: ~4 min (480p) to ~10-12 min (720p) per 5 s clip on an H100, ~$0.3-0.6 a clip.
- **LTX-2.3**: open, fast, pose/depth/edge IC-LoRA control; not anime-specific.
- **ToonCrafter / AnimeInterp**: in-betweening between two drawn frames; older, short clips.

## Budget
Modal free credit $30/month at ~$0.3-0.6 a 720p clip = roughly 50-100 clips a month.

Sources: github.com/bilibili/index-anisora; howaiworks.ai/blog/alibaba-wan-open-weights-stopped-at-2-2;
spheron.network/blog/ai-video-generation-gpu-guide; openart.ai/blog/best-ai-video-generators-for-anime;
thundercompute.com/blog/best-open-source-ai-video-generation-models; docs.comfy.org/tutorials/video/wan/wan2_2

## Test result (2026-10-23, lab page Step 9)
One shot (angry push-in, eyes opening, wind, dust), 5 s, 480x832, from two ChatGPT keyframes (start eyes shut, end
pushed in, eyes open). Scripts `lab/anime-video/{anisora,wan22}_i2v.py` (Modal H100, weights on Volume
`anime-video-weights`). Total spend ~$2.82 incl. downloads.
- **Start + end frame works; start frame only does not.** With only the start frame both models skip the push-in and
  turn both eyes brown. With the end frame, both land the push-in and keep the gold eye picture-left.
- Wan 2.2 FLF (diffusers `last_image`, A14B): best, $0.40, ~5 min. AniSora V3.2 FLF: crisp anime, $0.33, ~2.3 min after
  a 3.5 min load, but a dark smudge on the cheek mid-clip.
- Method: every animated shot = a ChatGPT start frame + end frame, the video model fills the motion.

## Cost options (discussion 2026-10-23)
- Today's price ~$0.33-0.40 a 480p clip (model load is most of it). Untested cuts: one load per batch, Wan 2.2
  Lightning (4 steps instead of 20), cheaper GPU (L40S, RunPod/Vast): estimate $0.05-0.10 a clip.
- 20-min episode in limited-anime style: ~20-25% of runtime animated = ~60 shots, ~120 clips with retakes.
  At today's price ~$48, optimised ~$6-12. Real bottleneck: ChatGPT keyframes (~150-250 images an episode at ~40/day)
  and ElevenLabs credits. Start with 3-5 min episodes.
- Without a video model (free): 4-pose walk cycle in one ChatGPT 2x2 grid, looped at ~8 drawings/s, waist-up, with a
  sliding parallax background; hair/cloth = 2-3 drawn variants cycled, RIFE (frame interpolation, not a video model)
  to smooth small moves; dust, speed lines, shake, push-ins as code in HyperFrames. Cannot do free-flowing full-body
  action; fights become key poses + holds + speed lines (as TV anime does). Puppets were rejected 2026-09-28;
  Live2D/Inochi2D are poor for walks.
- Blender: cloth/hair sims need a rigged 3D model and look 3D; possible later hybrid = grey dummy motion in Blender ->
  AniSora pose guidance redraws it as him.
- Buying a GPU (India, Oct 2026 listings, volatile): used RTX 3090 24 GB ~Rs 60-80k (~6-7 min a 480p clip); RTX 4090
  ~Rs 1.2-1.8 lakh (~2-3 min); RTX 5090 32 GB ~Rs 3.5-9 lakh now (inflated); full PC adds ~Rs 1-1.5 lakh. Break-even
  vs optimised renting ~25,000+ clips. Advice: do not buy before the workflow is proven; if weekly episodes later,
  a used 4090 PC.
