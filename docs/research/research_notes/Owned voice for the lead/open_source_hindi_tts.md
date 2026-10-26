# Open-source Hindi TTS, voice design and voice cloning for an owned lead voice (as of 2026-10-24)

Scope: open-weight models that could give a 19-year-old male anime lead a unique, emotional Hindi/Hinglish voice, at a quality bar of ElevenLabs v3 with audio tags. Commercial use (monetized Instagram) is required. Hardware: Apple Silicon Mac plus Modal GPUs. Research done 2026-10-24 from Hugging Face model cards and licenses (read directly), GitHub, arXiv and web search. Hindi listening quality was NOT tested by me; no audio was generated.

## Which open models can DESIGN a new voice from a text description, and do they do Hindi?

### Takeaway
Only two text-to-voice designers have both Hindi and a commercial-friendly license: VoxCPM2 (Apache-2.0, Hindi listed, design + style-controlled cloning + LoRA) and Indic Parler-TTS (Apache-2.0, Hindi, caption-based design, but Hindi is not in its emotion-tested set and its own card now points to a newer gated model). Qwen3-TTS VoiceDesign has no Hindi; OmniVoice does Hindi but its weights are non-commercial; Fish Drama 3 does design-style direction with Hindi under a revenue-capped license.

### Cited Findings
- **VoxCPM2** (openbmb, created 2026-04-03, updated 2026-08-18): 2B params, 30 languages including Hindi, 48 kHz output, trained on 2M+ hours. Voice Design from a description in parentheses at the start of the text, e.g. "(A young woman, gentle and sweet voice)...", no reference audio needed. Apache-2.0, "free for commercial use". ~8 GB VRAM; install requires CUDA >= 12. Card warns that "Voice Design and Style Control results may vary between runs; generating 1 to 3 times is recommended" and "Performance varies across languages depending on training data availability." [VoxCPM2 card](https://huggingface.co/openbmb/VoxCPM2)
- **Indic Parler-TTS** (ai4bharat, 2024-10-28, updated 2026-10-06): Apache-2.0, 21 languages including Hindi, 69 voices; voice and delivery set by a natural-language caption (pitch, rate, expressivity, noise, reverb). Emotion prompts (Anger, Sad, Happy, Fear, Surprise, etc.) are officially supported in only 10 languages: Assamese, Bengali, Bodo, Dogri, Kannada, Malayalam, Marathi, Sanskrit, Nepali, Tamil; Hindi is not among them ("Emotion support for other languages exists but has not been extensively tested"). The card now says: "Indic-Speak is now available. It supports 22 Indian languages and has better text-to-speech capabilities compared to Indic Parler-TTS. We recommend using Indic-Speak." [Indic Parler-TTS card](https://huggingface.co/ai4bharat/indic-parler-tts)
- **Indic-Speak** (bodhan-ai): gated; I could not read the card or license. [Indic-Speak](https://huggingface.co/bodhan-ai/indic-speak)
- **Qwen3-TTS 1.7B VoiceDesign** (Qwen, 2026-01-21): Apache-2.0, but covers 10 languages: Chinese, English, Japanese, Korean, German, French, Russian, Portuguese, Spanish, Italian. No Hindi. [Qwen3-TTS VoiceDesign card](https://huggingface.co/Qwen/Qwen3-TTS-12Hz-1.7B-VoiceDesign)
- A community LoRA pack for Qwen3-TTS 0.6B covers 15 Indic languages from the AI4Bharat Rasa set, but Hindi is not in its adapter list. [aguken-ai Qwen3-TTS Indic LoRA](https://huggingface.co/aguken-ai/Qwen3-TTS-0.6B-LoRA-Finetuned-Indic-Multilingual)
- **OmniVoice** (k2-fsa, 2026-03-30): 600+ languages including hi, voice cloning and voice design by attributes (gender, age, pitch, accent, whisper), non-verbal symbols like [laughter], Apple Silicon install path documented. License: "code is released under the Apache 2.0 License. The pre-trained model is licensed under the CC-BY-NC due to constraints from its training data (e.g., Emilia)." Not usable for monetized reels. [OmniVoice card](https://huggingface.co/k2-fsa/OmniVoice)
- **Maya1** (maya-research, 2025-10-18, updated 2026-10-13): 3.3B Llama + SNAC, Apache-2.0, voice designed from a description plus inline tags (<laugh>, <sigh>, <whisper>, <cry>); all published demos are English and the card gives no language list. Hindi unverified. [Maya1 card](https://huggingface.co/maya-research/maya1)
- **Dramabox** (Resemble AI, 2026-05): prompt-driven voice and performance ("Her voice cracks", "He gulps nervously"), optional 10 s reference; English only, LTX-2 Community License, built on LTX-2.3 3.3B audio + Gemma 3 12B text embeddings. [Dramabox card](https://huggingface.co/ResembleAI/Dramabox)
- **Breeze-TTS-2** (2026-08-25) tags voice-design and voice-direction but lists only en, zh. [Breeze-TTS-2](https://huggingface.co/BreezeBlue/Breeze-TTS-2)
- **Fish Audio Drama 3** (2026-10-01) lists hi among ~83 languages and natural-language control; HF demo Space is tagged voice-design. License details under the cloning question. [Drama 3 card](https://huggingface.co/fishaudio/drama-3), [Drama 3 Space](https://huggingface.co/spaces/fishaudio/Drama-3)

### Inferences
- For "a voice nobody else has", a description-designed seed voice is the cleanest legal route (no real person cloned). VoxCPM2 is the only verified Apache-2.0 designer with Hindi in its language list, so it is the first one to test on Modal.
- A designed voice drifts between runs (VoxCPM2 says so). The practical pipeline is: design many candidates, pick one take, then lock it by using that take as the cloning reference or by LoRA fine-tuning on a few minutes of generated audio in whichever model renders the reels. Exception: Higgs TTS 3 outputs may not be used to train other models, so the design-and-lock step must happen outside Higgs.

### Gaps
- No Hindi listening samples or Hindi-specific scores for VoxCPM2 voice design were found; quality of a designed Hindi male teen voice is unknown.
- Indic-Speak's license, size and emotion support are unknown (gated).
- Whether Maya1 can speak Hindi at all is unverified.

## Which open models clone a voice in Hindi with emotion control?

### Takeaway
On license plus Hindi plus emotion control, the ranked shortlist to test is: (1) VoxCPM2, (2) Higgs TTS 3 (richest emotion tags incl. crying/sigh/sniff and Hindi in its best WER tier, but source-available with a mandatory visible credit), (3) Fish Drama 3 (strong tag-driven acting, Hindi listed, commercial allowed under USD 500k revenue, 35B MoE so cloud only), (4) Indic-Mio (Apache-2.0, Indic-native, Hinglish samples, runs on Mac via MLX), (5) Chatterbox Multilingual Hindi finetune (MIT, coarse exaggeration knob only). Svara-TTS and Veena are Hindi-native but weaker on control. Many famous names do not do Hindi or are non-commercial.

### Cited Findings

**Tier A: test first**
- **VoxCPM2** (2026-04-03): "Controllable Cloning: clone any voice from a short clip, with optional style guidance to steer emotion, pace, and expression while preserving timbre"; style is a parenthetical instruction, e.g. "(slightly faster, cheerful tone)". "Ultimate Cloning" uses reference audio + transcript. LoRA or full fine-tune "with as little as 5 to 10 minutes of audio". RTF ~0.3 on RTX 4090. Apache-2.0. [VoxCPM2 card](https://huggingface.co/openbmb/VoxCPM2)
- **Higgs TTS 3, 4B** (Boson AI, 2026-06-04): 102 languages with single-digit WER/CER; Hindi is in the "WER/CER under 5, production-quality" tier. Inline tags `<|category:value|>` usable mid-utterance: 21 emotions incl. sadness, shame, helplessness, anger, fear, bitterness, amusement, affection, relief; sfx incl. laughter, crying, screaming, sigh, sniff, humming; prosody incl. speed (0.65x to 1.4x), pitch_low/high, pause/long_pause, expressive_high/low. Zero-shot cloning. Multilingual clone benchmark table compares against Fish S2 Pro, Qwen3-TTS, VibeVoice-7B, IndexTTS-2, OmniVoice, Chatterbox, etc. (SeedTTS WER 1.11 for Higgs 3). [Higgs TTS 3 card](https://huggingface.co/bosonai/higgs-tts-3-4b)
- Higgs TTS 3 license (2026-07-08) is "a research and non-commercial source-available model license and is not an open source license", with a **Creator Use Grant**: creators may "publish, distribute, and monetize Creator Content" (videos, social posts, incl. ad-supported/sponsored channels) if they credit "Boson AI's Higgs Audio" in the audio or "in the accompanying text, displayed prominently... must not be hidden or buried". Excluded without a commercial license: hosting/API, redistributing, or "embedding... in a product, application, or service" (e.g., a future "AI Sourabh app"). Section IV(b)(i) bans using Higgs or its outputs to train or fine-tune any non-Boson speech model; fine-tuning Higgs itself is excluded from that ban "for permitted purposes". Cloning a real person needs explicit verifiable consent. [Higgs TTS 3 LICENSE](https://huggingface.co/bosonai/higgs-tts-3-4b/blob/main/LICENSE)
- **Fish Audio Drama 3** (2026-10-01, card updated 2026-10-17, tech report arXiv 2610.18010): 35B params, 3B active per token, FP8 MoE experts; up to 16 speakers in one text; voice cloning from a reference clip; point tags in text like "[sighs]" and "[laughs]"; editing a single word by continuation from previous takes. Serving numbers measured on NVIDIA H200 via SGLang-Omni or vLLM-Omni. [Drama 3 card](https://huggingface.co/fishaudio/drama-3)
- Drama 3 license: **Fish Audio Community License v1.0 (2026-10-13)**: free research/non-commercial use, and a commercial license "only while Your Annual Revenue is less than USD 500,000"; must notify Fish at the threshold. Generating speech for your own content (narration, characters) is explicitly not a "Hosted Service". [Drama 3 LICENSE](https://huggingface.co/fishaudio/drama-3/blob/main/LICENSE)
- Drama 3 third-party notes: Hindi appears among region-specific sample voices; launch post reports 93.2% on Artificial Analysis Pronunciation Robustness (no Hindi split); model is "in preview" and takes vary, so generate 2 to 3 takes. These are vendor-hosted pages, not independent tests. [Morphic Drama 3 guide](https://morphic.com/resources/how-to/fish-audio-drama-3-guide), [Morphic model page](https://morphic.com/resources/models/fish-audio-drama-3)
- Community quantized Drama 3 builds exist (int4 W4A16 from Fish, GGUF for audio.cpp, ComfyUI). [drama-3-int4](https://huggingface.co/fishaudio/drama-3-int4), [Drama-3-GGUF](https://huggingface.co/Jmica/Drama-3-GGUF), [Drama-3-ComfyUI](https://huggingface.co/PedroMarinhoDev/Drama-3-ComfyUI)
- **Indic-Mio** (SPRINGLab, 2026, updated 2026-05-27): fine-tune of MioTTS-0.6B; 22 scheduled Indian languages + English; 44 kHz, <0.1 RTF; zero-shot cloning "via speaker embeddings in the codec"; "works well for code-mixed sentences" (its first sample is a Hindi-English mixed sentence); emotion tags at sentence end for Indian languages: <happy>, <sad>, <angry>, <disgust>, <fear>, <surprise> (whisper and confused only for English); word stress with *asterisks*; trained on IndicTTS, Rasa, Syspin in <6 h on one A6000; LoRA fine-tune supported. Apache-2.0 (base MioTTS-0.6B is also Apache-2.0 on Qwen3-0.6B). [Indic-Mio card](https://huggingface.co/SPRINGLab/Indic-Mio), [MioTTS-0.6B card](https://huggingface.co/Aratako/MioTTS-0.6B)
- Indic-Mio Mac port: an MLX fp16 conversion exists. [Indic-Mio-MLX-fp16](https://huggingface.co/aufklarer/Indic-Mio-MLX-fp16)
- **Chatterbox Multilingual V3 + Hindi Single Language Pack** (Resemble AI, Hindi finetune 2026-06-10): 0.5B, MIT, 23 languages incl. Hindi, plus a dedicated Hindi finetune "optimized for Hindi". Emotion control is an `exaggeration` scalar (plus cfg), not tags; outputs are watermarked; ships a voice-conversion script. Card warns the reference clip should match the language or the accent leaks. [Chatterbox card](https://huggingface.co/ResembleAI/chatterbox), [Chatterbox-Multilingual-hi](https://huggingface.co/ResembleAI/Chatterbox-Multilingual-hi)

**Tier B: Hindi-native but limited control**
- **Svara-TTS v1** (Kenpath, 2025-10): Orpheus-style 3B, 19 languages (18 Indic + Indian English), ~50 speakers, 2000+ h (SYSPIN, RASA, IndicTTS, SPICOR); tags <happy>, <sad>, <anger>, <fear> at sentence end; "zero-shot adaptation paths"; GGUF; LoRA-friendly. Card admits "Emotion strength: varies by language" and code-mixing "common patterns work". Labeled Apache-2.0, but base model is `canopylabs/3b-hi-ft-research_release` (Canopy Labs' Orpheus multilingual Hindi finetune, i.e. "Orpheus multilingual" for Hindi), which is gated and I could not read its license; Svara's Apache tag depends on it. [Svara card](https://huggingface.co/kenpath/svara-tts-v1), [Svara blog](https://huggingface.co/blog/kenpath/svara-tts-open-multilingual-speech-for-india)
- **Veena** (Maya Research, 2025): 3B Llama + SNAC 24 kHz, Hindi + English with code-mixing, Apache-2.0, 4 fixed voices (kavya, agastya, maitri, vinaya); no cloning or design shown on the card; trained on proprietary data. [Veena card](https://huggingface.co/maya-research/Veena)
- **IndicF5** (AI4Bharat, 2025-03): 350M F5-TTS, 11 Indic languages incl. Hindi, MIT tag, gated (I could not read the card). Cloning by reference audio; trained on IndicVoices-R and Rasa. [IndicF5](https://huggingface.co/ai4bharat/IndicF5)
- **Dhee-Indic-F5** (dheeyantra, updated 2026-07-23): fine-tune of IndicF5 adding Indian English, steadier short-reference cloning and "cleaner handling of code-mixed input"; reference clip + exact transcript; "not intended for... heavy non-speech vocalizations"; no emotion control. License CC-BY-NC-4.0, and the card says it "inherits non-commercial terms from" its base, which conflicts with IndicF5's MIT tag; treat IndicF5's commercial status as unconfirmed. [Dhee-Indic-F5 card](https://huggingface.co/dheeyantra/dhee-indic-f5)

**Not usable or no Hindi (checked)**
- **Fish Audio S2 Pro** (2026-03-09): 4.5B, hi listed as "other supported", 15,000+ free-form tags; but Fish Audio Research License, gate checkbox "non-commercial use ONLY"; commercial needs a separate deal. Do not confuse with Drama 3's license. [S2 Pro card](https://huggingface.co/fishaudio/s2-pro)
- **IndexTTS-2**: languages en, zh only. [IndexTTS-2 card](https://huggingface.co/IndexTeam/IndexTTS-2)
- **Fun-CosyVoice3-0.5B** (2025-12): language tags zh, en, fr, es, ja, ko, it, ru, de; no Hindi. Apache-2.0. [CosyVoice3](https://huggingface.co/FunAudioLLM/Fun-CosyVoice3-0.5B-2512)
- **Qwen3-TTS** Base/CustomVoice: no Hindi (10 languages). [Qwen3-TTS](https://huggingface.co/Qwen/Qwen3-TTS-12Hz-1.7B-CustomVoice)
- **OmniVoice**: Hindi yes, weights CC-BY-NC. [OmniVoice](https://huggingface.co/k2-fsa/OmniVoice)
- **Ming-3.0 TTS** (inclusionAI, 2026-09): MIT, but languages zh, en, de, es, fr, ko, ja. [Ming-3.0-tts-0.5B](https://huggingface.co/inclusionAI/Ming-3.0-tts-0.5B)
- **Kokoro-82M**: tagged en only on the HF card. [Kokoro](https://huggingface.co/hexgrad/Kokoro-82M)
- **XTTS-v2**: Hindi among its 17 languages, but its LICENSE is the Coqui Public Model License 1.0.0: "allows only non-commercial use of a machine learning model and its outputs"; Coqui has shut down. [XTTS-v2 LICENSE](https://huggingface.co/coqui/XTTS-v2/blob/main/LICENSE.txt), [BentoML overview](https://www.bentoml.com/blog/exploring-the-world-of-open-source-text-to-speech-models)
- **Higgs Audio v2** (now renamed "Higgs TTS 2", 3B base): languages listed en, zh, de, ko only; license "other". Strong English emotion results (75.7% win rate vs gpt-4o-mini-tts on EmergentTTS-Eval Emotions) but no Hindi. Superseded by Higgs TTS 3. [Higgs TTS 2 card](https://huggingface.co/bosonai/higgs-audio-v2-generation-3B-base)
- **Sarvam Bulbul v3**: API product (11 languages, 30+ voices); no open weights found; Sarvam's HF org lists only text/translation/audio-LLM models. [YourStory on Bulbul v3](https://yourstory.com/ai-story/sarvam-ai-bulbul-v3), [Sarvam models page](https://sarvam.ai/models), [Sarvam HF org](https://huggingface.co/sarvamai)
- Trending HF TTS on 2026-10-24 also included Gradium phonon (en/fr/de/es/pt, mostly CC-BY-NC), KittenTTS 2, Supertonic-3; none with verified Hindi expressiveness. [HF trending TTS](https://huggingface.co/models?pipeline_tag=text-to-speech&sort=trending)

### Inferences
Ranked comparison (my synthesis of the cited facts; quality ranks are untested guesses where marked):

| Rank | Model | Hindi | Emotion control | Design / clone | License for monetized reels | Size / where it runs | Fine-tune |
|---|---|---|---|---|---|---|---|
| 1 | VoxCPM2 | Listed (1 of 30) | Free-text style in parentheses; context-inferred prosody | Both | Apache-2.0, clean | 2B, ~8 GB, CUDA (Modal) | LoRA, 5 to 10 min audio |
| 2 | Higgs TTS 3 | WER<5 tier | Richest tag set: 21 emotions, crying, sigh, sniff, laugh, pitch, pauses | Clone | Allowed with visible "Boson AI's Higgs Audio" credit; no app use; no using outputs to train other models | 4.6B, GPU (Modal) | My reading: private fine-tune of Higgs itself for own reels permitted, distributing it is not (not legal advice) |
| 3 | Fish Drama 3 | Listed, Hindi sample voices | Free-form [tags], word-level editing | Clone + direction | Allowed under USD 500k revenue | 35B MoE (3B active), H200-class; int4/GGUF exist | Not documented on card |
| 4 | Indic-Mio | Native, Hinglish samples | 6 end-of-sentence tags, *stress* | Clone | Apache-2.0 | 0.6B; Mac via a third-party MLX port (1 like, 58 downloads; unverified) | LoRA |
| 5 | Chatterbox ML Hindi | Dedicated finetune | Exaggeration scalar only | Clone + VC script | MIT (watermarked output) | 0.5B; card example uses CUDA, Mac support unverified | Community scripts (not verified) |
| 6 | Svara-TTS | Native | 4 end tags | Fixed voices, zero-shot path | Apache tag, base license unverified | 3B, GGUF/CPU | LoRA |
| 7 | Veena | Native + code-mix | Implicit | 4 fixed voices | Apache-2.0 | 3B, GPU/4-bit | Not shown |

- Open-weight is not open-source. VoxCPM2, Indic-Mio, Chatterbox and Veena carry OSI licenses (Apache-2.0 / MIT) and pass the project's "free and open-source only" rule as is. Higgs TTS 3 (its license says it "is not an open source license") and Fish Drama 3 (Community License with a revenue cap) are source-available; using them would need Sourabh's explicit exception, the same way ElevenLabs got one.
- Higgs 3's training ban is one-directional: Higgs outputs must not be used to train or LoRA any other speech model (VoxCPM2, Indic-Mio, Seed-VC fine-tunes). The other direction is fine: a VoxCPM2-designed voice can be the clone reference for Higgs. So if Higgs is in the pipeline, design and lock the voice outside Higgs first.
- Higgs 3's credit line fits the project's existing habit of a credit as the caption's last line, but it must be prominent, not buried, and it blocks reuse inside a future app without a paid license.
- Drama 3's revenue cap is not a problem today, but it is a real dependency if the brand grows past USD 500k.
- The Mac-only path is realistically Indic-Mio (MLX) or Chatterbox; the expressive leaders (Higgs 3, Drama 3, VoxCPM2) need Modal GPUs.

### Gaps
- No independent Hindi listening test or Hindi emotion sample was found for VoxCPM2, Higgs 3, Drama 3, Indic-Mio or Chatterbox Hindi. Searches for Reddit/LocalLLaMA Hindi reports on Higgs 3 and Drama 3 returned nothing. [search result: ComfyUI wiki on Higgs 3](https://comfyui-wiki.com/en/news/2026-06-04-higgs-tts-3-4b-boson)
- Whether Higgs 3 can be fine-tuned on a custom (designed) speaker for creator use is not stated plainly; the license excludes fine-tuning "for resale or distribution" and exempts "Higgs TTS 3 itself and Derivative Works thereof for permitted purposes" from the training ban, which reads as allowing a private fine-tune, but this is my reading, not legal confirmation.
- Not checked this session: VibeVoice, Zonos, Spark-TTS, MaskGCT, Dia, Kyutai, Fish S1-mini. Higgs 3's table includes VibeVoice-7B and IndexTTS-2 as baselines, but I did not verify their Hindi support.
- Whether Drama 3 int4/GGUF builds run on Apple Silicon, and at what quality loss, is unverified.
- Svara's real license depends on the gated Canopy base model.

## Can a voice-conversion layer give a unique timbre on top of any TTS or on top of the creator's own acting?

### Takeaway
Yes in principle: Seed-VC V2 (zero-shot, Mac supported, converts accent and emotion, fine-tunable on very little data) is the strongest verified option, and RVC (Applio, MIT, per-speaker trained) is the established alternative. This enables "Sourabh acts the line, VC turns it into the character", which sidesteps every TTS emotion gap. But Seed-VC is archived (no more updates) and GPL-3.0, and no Hindi-specific VC quality evidence was found.

### Cited Findings
- **Seed-VC**: GPL-3.0; repository archived by its owner on 2025-11-21 (read-only). Mac M-series support added 2025-03-03 with a requirements-mac file. V2 model (67M CFM + 90M AR) adds `--convert-style` "for accent & emotion conversion"; off gives timbre-only. V1 models range 25M (real-time) to 200M (singing). Fine-tuning works from as little as 1 utterance per speaker, ~100 steps (~2 min on a T4), clips 1 to 30 s. [Seed-VC GitHub](https://github.com/Plachtaa/seed-vc)
- Seed-VC paper reports higher speaker similarity than OpenVoice and CosyVoice (SECS 0.8676 vs 0.8440 CosyVoice vs 0.7547 OpenVoice), using Whisper as content encoder. [Seed-VC arXiv 2411.09943](https://arxiv.org/abs/2411.09943v1)
- An MLX port of Seed-VC v2 exists for Apple Silicon. [MLX-Seed-VC-v2](https://huggingface.co/Avdpro/MLX-Seed-VC-v2)
- **RVC via Applio**: "The source code and model weights in this repository are licensed under the permissive MIT license"; the project "will no longer receive frequent updates". [Applio GitHub](https://github.com/IAHispano/Applio)
- A third-party page claims zero-shot Seed-VC beat speaker-specific RVC models on similarity and intelligibility, while RVC can give higher fidelity for one trained speaker; not verified against a primary source. [Floyo Seed-VC workflow](https://www.floyo.ai/workflows/timbre-transfer-seedvc-for-voice-cha-9sa1u76q98ko)
- Chatterbox ships an "easy voice conversion script" (MIT). [Chatterbox card](https://huggingface.co/ResembleAI/chatterbox)

### Inferences
- VC keeps whatever the source performance has: Hindi pronunciation, Hinglish rhythm, real crying and laughter. If Sourabh (an adult male) acts the lines, the content encoder keeps his delivery and the target timbre comes from the character's reference. Since Seed-VC is zero-shot, the target timbre can itself be a designed voice from VoxCPM2, which keeps the voice original and owned.
- An adult-to-19-year-old shift is a small age gap; pitch is not the hard part, timbre and youthful brightness are. This should be easier than cross-gender conversion, but it is my inference, not a tested result.
- GPL-3.0 covers the code; generated audio is usually not considered a derivative work of the code, but I have no legal confirmation.

### Gaps
- No Hindi-specific Seed-VC or RVC quality report was found.
- OpenVoice (v2) license and Hindi quality were not checked this session.
- Newer 2026 VC models on HF (e.g., LAION's chatterbox-s3gen-vc variants) were seen in listings but not evaluated. [HF voice-conversion tag](https://huggingface.co/models?other=voice-conversion)

## Honest gap assessment: is any open model at or near ElevenLabs v3 for emotional Hindi?

### Takeaway
Unproven, and the only hard data says the open Indic baseline is far behind. In the one large independent Hindi/Indic human study (AI4Bharat, 120K+ comparisons, 1,900+ native raters), open IndicF5 ranked last (805.75) versus ElevenLabs v3 (1056.28) and Gemini 2.5 Pro TTS (1128.53). None of the 2026 open multilingual models (VoxCPM2, Higgs 3, Drama 3, Indic-Mio) were in that study, so their gap to ElevenLabs v3 in Hindi is unmeasured, not closed.

### Cited Findings
- AI4Bharat/IIT Madras/Josh Talks study (arXiv 2604.21481, April 2026, under review at Interspeech 2026): 5,357 sentences in 10 Indic languages incl. Hindi, with a code-mixed subset; 7 systems: Gemini 2.5 Pro TTS, GPT-4o-mini TTS, ElevenLabs v3, Sonic 3, Speech 2.8 HD, Bulbul v3 Beta, IndicF5. Bradley-Terry scores: Gemini 2.5 Pro TTS 1128.53, ElevenLabs v3 1056.28, Sonic 3 1050.83, IndicF5 805.75 (last, "a large gap relative to the other commercial systems"). Gemini ranked first in 9 of 10 languages. [Paper](https://huggingface.co/papers/2604.21481)
- Same study: expressiveness and intelligibility are the strongest predictors of listener preference; ElevenLabs v3, Sonic 3 and Bulbul v3 Beta "exhibit comparatively lower expressiveness and liveliness" than Gemini (note: no style conditioning was used, so ElevenLabs audio tags were not exercised). [Paper](https://huggingface.co/papers/2604.21481)
- A live blind Hindi arena (VoxClash by Deccan AI) exists; I did not fetch its standings. [Deccan AI methodology](https://www.deccan.ai/methodology)
- Model cards themselves list Hindi-relevant weaknesses: Svara "Emotion strength: varies by language", "Code-mixing: common patterns work; it is not a deterministic rules engine", proper nouns need hints [Svara card](https://huggingface.co/kenpath/svara-tts-v1); VoxCPM2 "Occasional instability may occur with very long or highly expressive inputs" [VoxCPM2 card](https://huggingface.co/openbmb/VoxCPM2); Indic Parler's emotion prompts are not tested for Hindi [Indic Parler-TTS card](https://huggingface.co/ai4bharat/indic-parler-tts); Indic-Mio's whisper tag exists only for English [Indic-Mio card](https://huggingface.co/SPRINGLab/Indic-Mio).
- Hindi schwa deletion is still an open research question for neural TTS (an NSUT dissertation benchmark is being built; G2P front end at 83% vs native judgement), a known source of Hindi mispronunciation. [indic-tts-bench](https://huggingface.co/Klewik/indic-tts-bench)
- Big multilingual models rank Hindi below their top tier: Fish S2 Pro lists Hindi outside Tier 1 and Tier 2 [S2 Pro card](https://huggingface.co/fishaudio/s2-pro); Higgs 3 puts Hindi in its WER<5 tier, but WER measures intelligibility, not acting [Higgs TTS 3 card](https://huggingface.co/bosonai/higgs-tts-3-4b).

### Inferences
- Likely failure points for open models in this project, from the evidence above: emotion intensity in Hindi (the Indic-native models were trained on small read-speech sets like Rasa/IndicTTS/Syspin with ~50 speakers); nonverbal events in Hindi context (laughter, crying, choked lines), where the tag-rich models (Higgs 3, Drama 3) are trained mostly on English/Chinese/Japanese; Hinglish code-mix (only Indic-Mio, Veena and Svara claim it explicitly); and schwa/pronunciation errors.
- The most credible route to ElevenLabs-v3-level acting without ElevenLabs is not pure TTS: it is a human performance (Sourabh acting the line) plus voice conversion to an owned, designed timbre, with TTS (Higgs 3 or Drama 3 tags) as the fallback for lines he cannot act.
- Practical next step: on Modal, run the same 6 to 8 emotional Hinglish lines (sad, angry, shy, laugh, sigh, choked) through VoxCPM2, Higgs 3, Drama 3 and Indic-Mio, plus one Seed-VC pass on a phone recording of Sourabh, and judge blind against the current ElevenLabs takes.

### Gaps
- No Hindi emotional benchmark exists for any 2026 open model in what I found; the AI4Bharat study did not include them and did not test emotion tags.
- VoxClash Hindi standings not retrieved.
- No community reports (Reddit r/LocalLLaMA, r/TextToSpeech, Indian AI blogs) on Hindi emotional quality of any open model were found in my searches.
