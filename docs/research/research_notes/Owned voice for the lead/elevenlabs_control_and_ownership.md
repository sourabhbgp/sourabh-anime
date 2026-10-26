# ElevenLabs: designing and owning a unique lead voice (as of 2026-10-24)

Method note: primary sources were fetched on 2026-10-24 through a summarising fetch tool, so "quotes" below are as returned by that tool. Re-check the exact wording on the live page before relying on it legally. Both the Terms of Use and the Prohibited Use Policy show "Last Updated: 09 October 2026".

## Voice Design: models, controls, Hindi, emotion

### Takeaway
"v4" is real: Eleven v4 (and v4 Turbo) launched on 28 September 2026 and is now the flagship. Voice Design itself still runs on the design models `eleven_ttv_v3` / `eleven_multilingual_ttv_v2`, which produce 3 previews per prompt. You control it with a description, guidance scale, loudness, seed, quality, reference audio + prompt strength (ttv_v3 only), plus Remixing. A designed voice can speak with v4 or v3 and takes audio tags, but ElevenLabs itself says designed voices may be "less performative" on v4 than on earlier models. There is no independent evidence on Hindi quality.

### Cited Findings
- Models list: `eleven_v4` is the "Flagship", described as "Our most emotive, high quality speech synthesis model", with 90+ languages including Hindi and a 10,000-character limit. `eleven_v4_turbo` is the real-time version. `eleven_v3` is now "our previous generation speech synthesis model" (70+ languages, Hindi yes, 5,000 characters). `eleven_multilingual_v2` (29 languages), `eleven_flash_v2_5` (32). The voice-design models are `eleven_ttv_v3` (70+ languages) and `eleven_multilingual_ttv_v2`. Source: [ElevenLabs Models docs](https://elevenlabs.io/docs/models)
- v4 launch date: 28 September 2026 according to most coverage. OpenRouter lists 7 October 2026 (conflict, probably the date the API listing went up). Source: [VKTR](https://www.vktr.com/ai-platforms/elevenlabs-launches-eleven-v4-and-v4-turbo/); [ProPakistani 2026-09-29](https://propakistani.pk/2026/09/29/elevenlabs-unveils-its-fastest-most-expressive-voice-ai-models-yet/); [OpenRouter](https://openrouter.ai/models/elevenlabs/eleven-v4)
- On v4 the Style slider is gone and audio tags ([whispers], [sighs]) carry the direction. ElevenLabs says v4 follows tags "more reliably than v3". A Reddit user called it "too damn theatrical" for some uses. Source: [eesel.ai v4 review](https://www.eesel.ai/blog/eleven-v4) (secondary)
- Voice Design docs: "Voices created with Voice Design work with Eleven v4, our latest model, and with earlier models including Eleven v3." FAQ: designed voices "support audio tags. On Eleven v4 they may be less performative than on earlier models." Also: "Voice Design is still experimental.". Source: [Voice Design guide](https://elevenlabs.io/docs/product-guides/voices/voice-design)
- Previews and cost: "we'll generate three voice options for you". "The only charge for using voice design is the number of credits to generate your preview text." Saving one preview "will take up one of your voice slots." Auto-generated preview text "include[s] relevant audio tags". Source: [Voice Design guide](https://elevenlabs.io/docs/product-guides/voices/voice-design)
- UI controls: Loudness ("adjusts the volume of both the preview and the saved voice") and Guidance Scale ("Dictates how closely the Prompt is adhered to". High values are recommended "when accent or tone accuracy is of paramount importance" but "could result in poorer audio quality if the prompt is very niche"). Prompt tip: "always specify the language and regional variant in the first sentence to prevent drift". Source: [Voice Design guide](https://elevenlabs.io/docs/product-guides/voices/voice-design)
- API controls (`POST /v1/text-to-voice/design`): `voice_description` (required). `model_id` takes `eleven_multilingual_ttv_v2` (the default) or `eleven_ttv_v3`. `text` must be 100 to 1000 characters, or use `auto_generate_text`. `loudness` runs -1 to 1 (default 0.5; 0 is about -24 LUFS). `seed` means the "same seed with same inputs produces same voice". `guidance_scale` (default 5; higher values can sound "artificial or robotic"). `quality` (higher means better output and less variety). `should_enhance` (AI expands the prompt). `reference_audio_base64` and `prompt_strength` (0 to 1, balancing prompt against reference audio, **ttv_v3 only**). `remixing_session_id` / `remixing_session_iteration_id`. Output formats: 192 kbps MP3 needs Creator+, 44.1 kHz PCM needs Pro+. Source: [API reference: Design a voice](https://elevenlabs.io/docs/api-reference/text-to-voice/design)
- Description length is 20 to 1000 characters and optional preview text is 100 to 1000. Voice Remixing "transforms voices you own by adjusting gender, accent, speaking style, pacing, and audio quality through natural language prompts". It works on IVC, PVC or Voice Design voices but only on voices you own (so not on a library voice like "Chinku"). "Generated voices can't be shared publicly in the Voice Library." Default voices "will expire on December 31, 2026". Source: [Voices overview](https://elevenlabs.io/docs/capabilities/voices)
- Hindi: v4, v3, multilingual v2 and flash v2.5 all list Hindi. Source: [Models docs](https://elevenlabs.io/docs/models). ElevenLabs claims "160 different Indian accents" in its catalogue and an adjustable accent strength. This is vendor marketing. Source: [ElevenLabs Indian accent blog](https://elevenlabs.io/blog/indian-accent-text-to-speech); [Hindi TTS page](https://elevenlabs.io/hi/text-to-speech/hindi)

### Inferences
- The user is right that v4 exists. The key nuance is that design (`ttv_v3`) and speech (v4 or v3) are separate models. A voice designed today can be voiced by v3 (the tag behaviour already tuned in this project) or by v4, and the two will sound different. Each candidate voice should be A/B tested on v3 and v4 with real Hinglish lines carrying [sighs]/[laughs] before one is picked.
- To make a voice reproducible, log the exact description, `model_id`, `seed`, `guidance_scale`, `loudness`, `quality` and preview text for every keeper. Same seed + same inputs should regenerate the same preview, assuming the backend model is unchanged.
- `reference_audio_base64` + `prompt_strength` (ttv_v3) is the way to steer a design toward a recording he owns, for example a hired actor's line.

### Gaps
- No independent review of Voice Design quality in Hindi/Hinglish exists. Only vendor pages were found, so a listening test is required.
- The Voice Remixing doc URL returned "page does not exist". The exact remix controls and cost were not confirmed beyond the overview line.
- The docs do not state whether `seed` reproducibility survives a backend update of `ttv_v3`.

## Ownership: who owns the designed voice and the audio

### Takeaway
He owns his **Output** (the generated audio): "you retain all rights in and to your Output". Paid plans (Starter and up) may use it commercially. The terms do NOT say he owns the designed voice. They define "User Voice Models" only as voices "sounding like your voice" and grant ElevenLabs a **perpetual, irrevocable** licence over his Content (including use "to develop new services and products") unless he opts out of training. A designed voice is in practice private to his account, because designed voices cannot be published to the Voice Library, but no clause makes it legally exclusive. ElevenLabs only promises not to "commercialize your voice on a standalone basis without your permission".

### Cited Findings
- Output: "Except as expressly set forth herein, as between you and ElevenLabs, you retain all rights in and to your Output." Output "may be generated by, but does not include, ElevenLabs' foundational and other artificial intelligence voice models". Source: [Terms of Use, updated 09 Oct 2026](https://elevenlabs.io/terms-of-use)
- User Voice Models: "a voice model that can be used to generate Output in the form of synthetic audio sounding like your voice" (s.4(b)). "To the extent you own or acquire any intellectual property rights in or to any User Voice Models" you license them to ElevenLabs. The licence is "nonexclusive". You may request deletion through your account. Source: [Terms of Use](https://elevenlabs.io/terms-of-use)
- Licence to ElevenLabs over Content (Input + Output): "use, reproduce, modify, adapt, publish, translate…", "perpetual and irrevocable (which means this license cannot be withdrawn)", "to improve the Services, and to develop new services and products". "Notwithstanding the foregoing, we will not commercialize your voice on a standalone basis without your permission to do so.". Source: [Terms of Use](https://elevenlabs.io/terms-of-use)
- Training opt-out: "you may opt out of our use of your Content for training at any time" (Data use menu). After that, "Your Content will no longer be used to improve our Services (including the Models)". No plan restriction is stated. Source: [Terms of Use](https://elevenlabs.io/terms-of-use)
- Non-uniqueness: Output "may not be unique across users. Two different parties may receive the same or similar Output after submitting their respective Inputs.". Source: [Terms of Use s.10](https://elevenlabs.io/terms-of-use)
- Commercial rights: Free plan users "may only use the Services for non-commercial purposes". Paid users "may use the Services for commercial purposes". Source: [Terms of Use](https://elevenlabs.io/terms-of-use). The pricing page lists a commercial licence from Starter upward. Source: [Pricing](https://elevenlabs.io/pricing)
- Designed voices "can't be shared publicly in the Voice Library". Source: [Voices overview](https://elevenlabs.io/docs/capabilities/voices)
- Current "Chinku" risk: if a library voice's owner removes it, users who saved it keep it only for the owner's notice period. With no notice period, "anyone who has saved the voice will immediately lose access". The minimum notice period is stated as 30 days on newer help pages and 3 months on older ones (conflict). The maximum is 2 years. The API exposes `disable_at_unix`. Source: [Help: What is a notice period?](https://elevenlabs.io/docs/help-center/product/voices/voice-library/what-is-a-notice-period)

### Inferences
- A Voice Design voice fixes the two biggest present-day risks of Chinku. Nobody else can add it from the library, and no third party can pull it. It is still not legally "his" the way a recorded actor's voice is. The account holds a voice ID inside ElevenLabs' system, ElevenLabs keeps a broad licence, and a similar voice could in principle be generated by another user from a similar prompt (s.10 non-uniqueness).
- He should turn on the training opt-out (Data use) now. It narrows what ElevenLabs can do with his reel audio going forward.
- The protectable asset is the character (name, look, and the published audio he owns), not the ElevenLabs voice model.

### Gaps
- The full text of any "Supplemental Terms" for voice features was not retrieved.
- No clause was found that explicitly addresses who owns a Voice Design (non-cloned) voice. The terms are silent.

## Export and the "leave ElevenLabs later" plan

### Takeaway
He cannot download the voice itself: no model, weights or embedding are offered, and trying to get them is prohibited. He can download unlimited generated audio, and he owns it. **However, the Prohibited Use Policy (updated 09 Oct 2026, s.12) forbids using Output to train, fine-tune or improve any AI model, or putting Output in a training dataset.** Training his own open-source TTS on ElevenLabs-generated audio of the designed voice would breach the policy. The "leave later" plan only works if the voice's source of truth is a recording he owns, i.e. a real human voice actor.

### Cited Findings
- Prohibited Use Policy, last updated "09 October 2026", Section 12: "Using our Services or Output to develop, train, fine-tune, or improve any AI model or service", "including Output in a dataset used for any of those purposes, except as expressly permitted under the applicable terms". Also: "Using our Services or Output to research or develop products or services that compete with ours" and "Modifying, reverse engineering, decompiling, or creating derivative works from our Services", "attempting to access our source code or model weights". Source: [Prohibited Use Policy](https://elevenlabs.io/use-policy)
- Section 3: no "Cloning, synthesizing, or impersonating the voice, identity, or likeness of any living individual without their explicit and informed consent or other valid authorization". Source: [Prohibited Use Policy](https://elevenlabs.io/use-policy)
- Output is his, and the API returns audio files (MP3 up to 192 kbps on Creator+, PCM up to 48 kHz, with 44.1 kHz PCM on Pro+). Source: [API reference](https://elevenlabs.io/docs/api-reference/text-to-voice/design); [Pricing](https://elevenlabs.io/pricing)
- "You are responsible for exporting any Content you wish to retain before your access to a Service ends.". Source: [Terms of Use s.14](https://elevenlabs.io/terms-of-use)

### Inferences
- No export path for the voice model exists in the docs or the API. Every API returns audio, never weights or embeddings. Weights access is expressly prohibited.
- The clean route to a voice he can take anywhere: (1) hire a Hindi voice actor (about 19 years old) under a written contract that assigns him the recordings and the right to clone or train on them, then record 1 to 3 hours of acted, emotional Hinglish. (2) Use that audio now in ElevenLabs as an IVC, or as a PVC on the actor's own account shared to him, and later train an open-source model on the same human recordings. The human dataset is never ElevenLabs Output, so s.12 does not apply.
- The "except as expressly permitted" carve-out suggests some deals (enterprise) may allow training. Nothing found grants it on Starter, Creator or Pro.
- Even published reel audio he owns stays ElevenLabs Output, so it cannot become a training set for a successor model.

### Gaps
- No "expressly permitted" exceptions for training on Output were found.
- The tool fetched the policy in summarised form. The verbatim text of s.12 should be re-read on the live page.

## PVC vs IVC vs Voice Design

### Takeaway
Voice Design makes a new synthetic voice from text, needs no audio, works on every plan, and is the only way to get a unique voice without a human. IVC clones from under 2 minutes of audio (Starter+). PVC trains on 30 minutes to 3 hours, has the highest fidelity, needs Creator+, and **only allows cloning your own verified voice**. So a PVC of a hired actor has to be created on the actor's account and shared.

### Cited Findings
- IVC: "Quickly clone a voice from short audio samples" (under 2 minutes). It cannot be shared in the Voice Library. PVC: "A Creator plan or above is required to create Professional Voice Clones", with voice-captcha verification. Source: [Voices overview](https://elevenlabs.io/docs/capabilities/voices)
- PVC: "The bare minimum we recommend is 30 minutes of audio"; "closer to 2-3 hours" is optimal. "For now, we only allow you to clone your own voice." "Even with their consent, you cannot clone someone else's voice." Training takes 3 to 6 hours (FAQ) or 6 to 24 hours (status section, conflict). Free and Starter get 0 PVC slots, Creator and Pro get 1. Auto-trains on Flash v2.5, Turbo v2.5 and Multilingual v2. Languages: "all languages available in the Eleven v4 model family — 90+", while another FAQ line says Flash v2.5 / Multilingual v2 languages (conflict). Source: [PVC guide](https://elevenlabs.io/docs/product-guides/voices/voice-cloning/professional-voice-cloning)
- PVCs "are not fully optimized for Eleven v3". Source: [Voice Design guide FAQ](https://elevenlabs.io/docs/product-guides/voices/voice-design)
- v4: "supports high-fidelity voice cloning with reliable speaker preservation across long text generations". Source: [Models docs](https://elevenlabs.io/docs/models)
- IVC of another person is allowed only with "explicit and informed consent". Source: [Prohibited Use Policy s.3](https://elevenlabs.io/use-policy)

### Inferences
- For an anime 19-year-old, Voice Design is fastest and cheapest. An actor plus IVC (consented) gives the same consistency and is the only option with an exit path.
- Emotional range on a clone follows the emotion in the source recordings, so the actor dataset should include sad, angry, shy, laughing and choked takes.

### Gaps
- No head-to-head quality comparison of designed voices against clones for Hindi was found.

## Consistency over months, model pinning, retirement

### Takeaway
A designed voice is stable while the same speech model is used, and the API lets him pin `model_id`. The same voice sounds different across model generations: ElevenLabs says a v4 clone "may sound quite different from its Eleven v3 version". No retirement date exists for v3, but ElevenLabs does deprecate models (Turbo v2/v2.5) and default voices (expiring 31 Dec 2026).

### Cited Findings
- v3 is "previous generation". Turbo v2.5/v2 are deprecated in favour of Flash, with no retirement dates given. Source: [Models docs](https://elevenlabs.io/docs/models)
- The v4 FAQ, as reported: a v4 clone "may sound quite different from its Eleven v3 version". ElevenReader users reported narrators changing mid-book. Advice: keep the current model in production until both are compared. Source: [eesel.ai v4 review](https://www.eesel.ai/blog/eleven-v4) (secondary, citing ElevenLabs FAQ)
- Default voices "will expire on December 31, 2026". Source: [Voices overview](https://elevenlabs.io/docs/capabilities/voices)

### Inferences
- He should pick one speech model per voice (e.g. `eleven_v3` or `eleven_v4`), record it in `brand/voice/cast.json`, and always pass it explicitly. He should also keep a "golden" reference clip of the voice for ear checks after any model change.
- When v3 is eventually retired, the designed voice ID will probably still work on the newer model, but its timbre and acting may shift. That is a continuity risk for a recurring lead.

### Gaps
- No published retirement schedule for v3 or `ttv_v3` was found.

## Practical cost

### Takeaway
Starter ($6/month, 30,000 credits, about 30 minutes of TTS) covers a few reels a month if retakes are kept under control. Creator ($22/month, 121,000 credits) is the safer tier for heavy emotional retakes, and adds 192 kbps output and 1 PVC slot. Voice Design itself only costs the preview text credits.

### Cited Findings
- Plans: Free $0 / 10k credits. Starter $6 / 30k / 10 custom voice slots / commercial licence / IVC. Creator $22 / 121k / 30 slots / 1 PVC / 192 kbps. Pro $99 / 600k / 160 slots / 44.1 kHz PCM. The grid showed promo first-month prices ($1 Starter, $11 Creator). Rollover: "Unused credits roll over for up to two months — up to 2× your monthly quota", lost on downgrade or cancel. Source: [Pricing](https://elevenlabs.io/pricing)
- About 1 credit per character for TTS on plans. The v4 API list price is $0.08 per 1K characters (Turbo $0.04), with launch discounts that ended in October 2026. Source: [eesel.ai](https://www.eesel.ai/blog/eleven-v4)
- Downgrade or cancel: voices are not deleted, but those above the new plan's slot count become unusable until he upgrades. PVCs are kept but unusable below Creator. Unused credits are lost on downgrade. Cancelled subscriptions keep access to the end of the period, with no refund. Source: [Help: cloned voices on downgrade](https://elevenlabs.io/docs/help-center/account/general/what-happens-to-my-cloned-voices-when-i-downgrade-the-tier); [Terms of Use](https://elevenlabs.io/terms-of-use)

### Inferences
- Example: a 90-second reel has about 1,500 to 2,500 characters of dialogue. At 4 to 6 takes per line, that is about 6k to 15k credits per reel, so Starter fits about 2 to 4 reels a month and Creator fits about 8 to 15. This is an estimate, not a measured figure.
- Already-published audio is unaffected by cancelling, because the Output stays his. Only the ability to generate new lines in that voice is lost, which is why the exit path above matters.

### Gaps
- No exact per-model credit multipliers (v3 vs v4 on the web app) were confirmed on a primary page.
- INR pricing was not shown.
