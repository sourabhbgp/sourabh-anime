# Owned voice for the lead: migration path from ElevenLabs to a self-run open model

Researched 2026-10-24. Scope: how to own the lead's (19-year-old male, Hindi/Hinglish, strong emotional acting) synthetic voice and later run it without ElevenLabs, on Apple Silicon + Modal GPUs. About 17 tool calls; several sub-questions came back thin and are flagged in Gaps.

## Headline finding (read first)

ElevenLabs' Prohibited Use Policy (last updated 09 Oct 2026), Section 12 "Commercial and Technical Restrictions", forbids: "Using our Services or Output to develop, train, fine-tune, or improve any AI model or service, or including Output in a dataset used for any of those purposes, except as expressly permitted under the applicable terms" and "Using our Services or Output to research or develop products or services that compete with ours" — [ElevenLabs Use Policy](https://elevenlabs.io/use-policy). So **Route 1 as planned (generate hours of ElevenLabs output, fine-tune an open model on it) breaks the terms.** The Terms of Use say you "retain all rights in and to your Output" (4(c)(ii)) and "your Input" (4(c)(i)), but that ownership does not lift the use-policy restriction — [ElevenLabs Terms of Use](https://elevenlabs.io/terms-of-use). Any plan must make the *owned seed* something other than ElevenLabs output.

---

## Route 1: ElevenLabs-generated dataset, then fine-tune an open TTS

### Takeaway
Technically the easiest route (a consistent, clean, single-speaker corpus on demand), but it is explicitly prohibited by ElevenLabs' Use Policy §12 unless ElevenLabs gives express permission. The open-model side is viable: IndicF5 (MIT) and Svara (Apache-2.0, Orpheus-based, Hindi, emotion tags) are the best-licensed Hindi bases; 30 min to a few hours of one speaker is the practical fine-tune range.

### Cited Findings
**Terms**
- Use Policy §12 bans using Output to "develop, train, fine-tune, or improve any AI model or service" or including it in such a dataset, "except as expressly permitted under the applicable terms"; last updated 09 Oct 2026 — [ElevenLabs Use Policy](https://elevenlabs.io/use-policy)
- Terms of Use (last updated 09 Oct 2026): user retains rights in Input and Output; §5(b) prohibits "any use of the Services other than as specifically authorized herein" without prior written permission; no Voice Design-specific ownership clause found in the Terms page — [ElevenLabs Terms of Use](https://elevenlabs.io/terms-of-use)
- ElevenLabs Agents/Conversational AI terms separately bar building competing models and "model extraction or stealing attacks" — [ElevenLabs Agents terms](https://elevenlabs.io/fr/agents-terms) (via search summary)
- A third-party summary (March 2026) also lists "No using output as training data for competing AI models" but does not cite the clause — [terms.law](https://terms.law/ai-output-rights/elevenlabs/)
- ElevenLabs' own guide describes Voice Design voices as randomly sampled synthetic voices that don't belong to any specific individual — [ElevenLabs voice guide](https://elevenlabs.io/elevenlabs-voices-a-comprehensive-guide)

**Open Hindi-capable models**
- **IndicF5** (AI4Bharat): MIT license; 11 Indian languages incl. Hindi; trained on 1,417 h (Rasa, IndicTTS, LIMMITS, IndicVoices-R); zero-shot from a reference clip + its transcript; 20 community fine-tunes on the hub; card now recommends the newer **Indic-Speak** (22 languages) over IndicF5 — [HF ai4bharat/IndicF5](https://huggingface.co/ai4bharat/IndicF5)
- Community IndicF5 fine-tune "Orato TTS Hindi v1": ~194 h Hindi/Hinglish, 3 epochs, lr 1e-5, **fp32 because bf16 gave NaNs** — [HF tryorato/orato-tts-hindi-v1](https://huggingface.co/tryorato/orato-tts-hindi-v1)
- Dhee-Indic-F5 adds Indian-accented English to IndicF5 (relevant for Hinglish), same inference API — [HF dheeyantra/dhee-indic-f5](https://huggingface.co/dheeyantra/dhee-indic-f5)
- F5-TTS Hindi fine-tune (SPRINGLab base): lr 1e-5, 10 epochs, batch 200 frames/GPU — [HF SwarajSolanke-turtle/f5-tts-hindhi](https://huggingface.co/SwarajSolanke-turtle/f5-tts-hindhi)
- **Svara TTS v1** (Kenpath): tagged Apache-2.0, 3B, model tree lists meta-llama/Llama-3.2-3B-Instruct as base, fine-tuned from Orpheus 3B + Canopy's Hindi research release; 19 languages incl. Hindi and Indian English; ~2,000 h, ~50 speakers; emotion tags `<happy> <sad> <anger> <fear>` (+ `<clear>`) at sentence end; "LoRA-friendly" for speaker specialization; no fine-tune data guidance; blog dated 27 Oct 2025 — [HF kenpath/svara-tts-v1](https://huggingface.co/kenpath/svara-tts-v1), [Svara blog](https://huggingface.co/blog/kenpath/svara-tts-open-multilingual-speech-for-india)
- Orpheus 3B pretrained (Svara's parent) is also tagged Apache-2.0 with no "Built with Llama" notice on the card, yet it derives from Llama 3.2 3B — [HF canopylabs/orpheus-3b-0.1-pretrained](https://huggingface.co/canopylabs/orpheus-3b-0.1-pretrained). Whether the Llama 3.2 Community License (attribution, acceptable-use policy, 700M-MAU cap) still binds derivatives is UNCERTAIN; for a small creator it would mean attribution plus AUP, not a blocker.
- Svara voiceclone-beta uses a different tag set (`<laugh> <yawn> <angry>`) — check which tags a checkpoint knows — [HF kenpath/svara-tts-voiceclone-beta](https://huggingface.co/kenpath/svara-tts-voiceclone-beta)
- Unsloth TTS fine-tuning (Orpheus 3B, Sesame CSM 1B, Spark 0.5B, Llasa 1B, Oute 1B): LoRA 16-bit default, full FT possible; non-verbal tags (`<laugh> <sigh> <gasp>`...) learned as special tokens if annotated in transcripts; example single-voice set "Elise" ≈ 3 h / ~1,200 clips; "on a Colab T4 GPU, a few epochs on 3h of data may take 1-2 hours"; resample to 24 kHz for Orpheus — [Unsloth TTS docs](https://unsloth.ai/docs/basics/text-to-speech-tts-fine-tuning)
- **IndexTTS2**: emotion disentangled from timbre via emotion vectors, ~5 s cloning, but languages are English/Chinese; weights reportedly under a Bilibili model license (secondhand) — [tts.ai IndexTTS2](https://tts.ai/voices/indextts2/?lang=hi). No Hindi fine-tune recipe found.
- **Fish Speech / OpenAudio S1**: code Apache, weights **CC-BY-NC-SA-4.0** (non-commercial); Hindi not in S1's 13 listed languages — [Docker Hub fishaudio](https://hub.docker.com/r/fishaudio/fish-speech), [OpenRouter S1](https://openrouter.ai/fish-audio/s1)
- Parler-TTS was fine-tuned for Hindi and Indian-English accents with emotion embeddings (batch 32, 2 epochs) — [arXiv 2506.16310](https://arxiv.org/abs/2506.16310v1)

**Data volume**
- Single-speaker F5-TTS fine-tune for Kurdish Sorani: ~10 h, 4,800+ clips, CER 4.3% — [UHD journal](https://journals.uhd.edu.iq/index.php/uhdjst/article/view/1609)
- Vietnamese F5 repo: ~100 h "generally sufficient" for a new *language* with specific voices — [GitHub F5-TTS-Vietnamese](https://github.com/nguyenthienhy/F5-TTS-Vietnamese)
- Speaker adaptation study: fine-tuning a pretrained single-speaker model on ~30 min can match a from-scratch model on 27+ h — [arXiv 2110.05798](https://arxiv.org/pdf/2110.05798.pdf); see also [AudioLabs 2025 FT vs zero-shot](https://audiolabs-erlangen.com/resources/2025-ESJ-FTZSTTS)

### Inferences
- Because the base (IndicF5 / Svara) already speaks Hindi, the job is *speaker* adaptation, not language learning: plan **1-3 h** of the lead, segmented into 2-15 s clips, with **at least 15-20 min per emotion** you want reliably (anger, hurt, choked, laugh, whisper, excited). Below ~30 min expect identity drift on emotional lines.
- GPU cost estimate (inference from Unsloth's "1-2 h on T4 for 3 h data"): a LoRA on Orpheus/Svara 3B for 1-3 h of audio is roughly 1-3 GPU-hours on an A10G/L4 class card on Modal, i.e. single-digit USD per run; well inside Modal's free $30/month. Full FT of F5/IndicF5 on 1-3 h: estimate several hours on one A100. Not verified against Modal price sheets today.
- Apple Silicon is fine for inference (F5 has MLX ports) and data prep; training belongs on Modal (CUDA).
- Best fit for this project: **Svara (Apache-2.0 tag but Llama 3.2 lineage, see above; Hindi, emotion tags, LoRA)** first, **IndicF5 (MIT)** as second; skip Fish/OpenAudio (NC + no Hindi) and F5 base weights (believed CC-BY-NC, unverified).
- **Compliant variants of Route 1:** (a) ask ElevenLabs for express written permission (the clause carves out "except as expressly permitted"); (b) use ElevenLabs only as a *performance/scratch* tool and never as training data; (c) make the training seed owned (Route 2, 3 or 4) and, if wanted, clone *that owned recording* into ElevenLabs (Input stays yours under 4(c)(i)) so EL and the open model share one owned source.

### Gaps
- No primary-source fine-tune recipe (data minutes, steps) for single-speaker Svara or IndicF5; numbers above are from adjacent models.
- F5-TTS base weight license and XTTS-v2 license (believed Coqui Public Model License, non-commercial; Coqui shut down early 2024) not verified in this session.
- CosyVoice 3, Indic-Speak license/Hindi emotion quality, StyleTTS2 Hindi: no results retrieved.
- Whether ElevenLabs grants training permission on request: no evidence found.

---

## Route 2: human voice actor records an owned dataset under a buyout

### Takeaway
The cleanest legal route and the one the industry is moving to: a session (or several) with an Indian actor under a contract that separately grants training, synthesis, territory, duration and exclusivity. Session costs are low in India (hundreds to low thousands of INR per hour on gig markets; AI-data gigs pay ~USD 60-150 per finished hour), but no published Indian rate card or model buyout clause was found.

### Cited Findings
- Payscale India 2026: voice-over talent hourly pay median ≈ ₹300, average ≈ ₹976, 25-75th pct ≈ ₹300-1k (salary data, not a studio session rate) — [Payscale](https://www.payscale.com/research/IN/Job=Voice-Over_Talent/Hourly_Rate/acb8c9ff/Performer)
- Freelancer listing: bids average ₹377/h for a 30-min Hindi dub — [Freelancer](https://www.freelancer.com.au/projects/voice-over/energetic-hindi-voice-over-needed)
- AI-training Hindi voice-actor gigs: Mercor $150 per finished hour (ranges $30-150/h listed); Babel Audio ≈ USD 60 per recorded hour — [Mercor](https://work.mercor.com/jobs/list_AAABnMCrtsSIatLMMLND8KTc/hindi-professional-voice-actor)
- India: ~20,000 freelance dubbing/voice artists, informal sector, "no laws to stop" AI replacement; Delhi HC (Nov 2022) held Amitabh Bachchan's voice can't be used without permission; Association of Voice Artists (AVA) issuing circulars on fair wages — [Hollywood Reporter India](https://www.hollywoodreporterindia.com/features/insight/artificial-intelligence-is-replacing-voice-artists-in-india-and-there-are-no-laws-to-stop-it)
- Consent agreements should name project, platform, territory, language, content type, duration, and carry a separate training-data clause — [Respeecher, 13 Aug 2026](https://www.respeecher.com/blog/actor-consent-for-ai-voice-film-production)
- One paid session can become a reusable asset unless training, cloning, deployment and renewal are separate terms; some contracts promise no deployment without consent while keeping training rights — [Implicator](https://www.implicator.ai/ai-dubbing-is-not-translation-it-is-a-rights-transfer-in-disguise.md)
- SAG-AFTRA 2023 deal: performer consent and pay for digital replicas — [VSI](https://www.vsi.tv/news/news-detail/navigating-the-future-of-ai-in-voice-acting)

### Inferences
- Budget sketch (inference): 3-4 h of finished, edited audio usually needs ~2-3x studio time. At gig-market rates plus a buyout premium, a realistic India total is perhaps ₹25k-1.5 lakh incl. a home-studio or rented booth; the buyout premium, not the hourly, is the real cost. Treat as an estimate to confirm with 2-3 quotes.
- Contract must include: explicit consent to record for AI training and to synthesize new lines he never said; perpetual, worldwide, all media incl. future tech; right to sublicense to tool vendors (ElevenLabs PVC, Modal); exclusivity on this character voice (he may not license a sound-alike or the same character voice elsewhere) for a term; no moral-right/approval veto over each line, but a content-limits schedule (no politics, adult, hate) to make consent informed; credit terms; one buyout fee (no royalties) or fee + small renewal; warranty that he is not under conflicting contracts; a written ID + recorded on-mic consent statement (ElevenLabs PVC and most vendors require voice verification anyway). Have an Indian lawyer review under the Indian Contract Act and recent personality-rights rulings.
- Mismatch risk: the lead is an *original anime* character; a real actor's voice is a real person's identity. Pairing Route 2 with Route 3/4 (blend or convert to a unique timbre) reduces sound-alike claims and the "it's that guy" problem.

### Gaps
- No Indian rate card (AVA or agencies) for dataset/buyout sessions; no public sample buyout clause found.
- No Indian statute specific to AI voice; enforceability of perpetual buyouts under Indian law not researched.

---

## Route 3: voice conversion (RVC / Seed-VC) on top of a TTS or own acting

### Takeaway
VC is the robust way to keep one timbre while the *performance* comes from elsewhere (Sourabh's own acted takes, a hired actor, or any TTS). Emotion and timing come from the input, so emotional range is as good as the source performance. RVC needs ~10-40 min of clean target audio; Seed-VC is zero-shot and fine-tunes in minutes, but its repo was archived Nov 2025 and is GPL-3.0.

### Cited Findings
- Seed-VC: zero-shot from a 1-30 s reference; fine-tuning needs "minimum 1 utterance per speaker", files 1-30 s, "minimum 100 steps, 2 min on T4" (sample uses 1,000 steps); GPL-3.0; repo **archived 21 Nov 2025 (read-only)**; real-time variant ~300 ms algorithm delay; singing variant 44.1 kHz — [GitHub Plachtaa/seed-vc](https://github.com/Plachtaa/seed-vc)
- RVC: 10-30 min of clean isolated audio recommended, 40+ min of varied audio improves naturalness; ~300 "computer minutes" e.g. ~15 epochs for 20 min of audio — [voicechanger.live RVC guide, updated 2026-05-28](https://voicechanger.live/hub/how-to-train-rvc-model)
- RVC preserves the source's words, timing, emotion and intonation and swaps identity — [voicechanger.live](https://voicechanger.live/hub/how-to-train-rvc-model)
- VTuber community already runs custom RVC voices in local setups — [HF forum](https://discuss.huggingface.co/t/ai-vtuber-for-beginners-non-programmers-easy-to-setup/177151); vendor pitch: one performer voices several characters via conversion — [Respeecher blog](https://www.respeecher.com/blog/ways-voice-synthesis-software-helps-youtubers-scale-content-creation)

### Inferences
- **Licensing of training data is the whole question**: the RVC target set must be owned (Route 2 recordings, or Route 4 open-model output whose license allows it). Training RVC on ElevenLabs output hits the same §12 ban as Route 1.
- Good pipeline for this channel: Sourabh (or an actor) performs the line in Hindi with full emotion → RVC/Seed-VC converts to the lead's timbre. Fixes the "emotion" weakness of TTS and fits "Fixed character and voice". Risk: an adult male source converting to a 19-year-old timbre needs pitch shift (+2 to +4 semitones, estimate) and RVC artifacts show on shouts, laughs, whispers and breathy choked lines; test those first.
- Seed-VC being archived means no fixes; pin the commit and weights now. GPL-3.0 applies to the code (not the audio produced), fine for private use.

### Gaps
- No primary data on RVC/Seed-VC quality on Hindi emotional speech specifically; newer VC models after Seed-VC (2026) not surveyed.

---

## Route 4: a brand-new synthetic timbre with no real person

### Takeaway
Possible in two ways: ElevenLabs Voice Design (random synthetic voice, not a person, but outputs can't be used to train) or open-model voice design (description-conditioned TTS like Parler-style, or blending speaker embeddings/latents in an open zero-shot model). The open path yields an identity whose outputs you are free to train on, subject to that model's license.

### Cited Findings
- ElevenLabs Voice Design voices are "randomly sampled" voice characteristics, "not tied to any real person" — [ElevenLabs voice guide](https://elevenlabs.io/elevenlabs-voices-a-comprehensive-guide). But training on them is barred by Use Policy §12 — [ElevenLabs Use Policy](https://elevenlabs.io/use-policy)
- Parler-TTS-style models condition on text descriptions and have been adapted to Hindi/Indian English with emotion embeddings — [arXiv 2506.16310](https://arxiv.org/abs/2506.16310v1)
- IndexTTS2 separates timbre and emotion (emotion vectors), the kind of control that makes a designed timbre reusable across emotions — [tts.ai IndexTTS2](https://tts.ai/voices/indextts2/?lang=hi)
- Svara (Apache-2.0) is a multi-speaker Hindi base with LoRA support — [HF kenpath/svara-tts-v1](https://huggingface.co/kenpath/svara-tts-v1)

### Inferences
- Practical recipe (inference): generate many candidate voices in an Apache/MIT open model (Svara speakers, IndicF5 zero-shot from CC-licensed or owned prompts, or mixing two speaker embeddings/reference latents), pick one, then *freeze* it by synthesizing a seed set, curating the best 30-60 min, and training an RVC/LoRA on it. That frozen set becomes the owned identity.
- Caveat: zero-shot prompts from public datasets (IndicTTS, Rasa) are real people. A blend of two or more is safer than one; check each dataset's license (many Indic corpora are CC-BY-4.0; not verified per dataset here).
- Hybrid that keeps ElevenLabs today: design the voice in an open model now, then clone that owned seed into ElevenLabs (Input you own) for daily v3 emotional work. ElevenLabs is then a renderer, not the owner. Caveat: Professional Voice Clone needs the Creator plan or above and a voice-captcha read by the voice owner (manual verification as fallback), so on Starter this would be an Instant Voice Clone, and a synthetic voice may not pass the PVC captcha — [ElevenLabs PVC docs](https://elevenlabs.io/docs/eleven-api/guides/how-to/voices/professional-voice-cloning).

### Gaps
- No primary documentation found for speaker-embedding blending in Svara/IndicF5; quality of designed Hindi voices on emotional lines untested.

---

## Case studies: how studios and creators own AI character voices (2025-2026)

### Takeaway
Thin evidence. The visible pattern is consent contracts with separate training clauses (studios), licensed-marketplace voices, and VTubers using RVC on their own recordings. No well-documented case of an animated channel migrating a designed ElevenLabs voice to an open model was found.

### Cited Findings
- Studio practice: consent agreements specifying use, territory, duration and a training clause — [Respeecher Aug 2026](https://www.respeecher.com/blog/actor-consent-for-ai-voice-film-production); localisation vendors often can't add AI clauses without end-client sign-off — [VSI](https://www.vsi.tv/news/news-detail/navigating-the-future-of-ai-in-voice-acting)
- Cautionary case: a 2022 fan tool cloned Hololive VTuber Sakura Miko's voice without consent — [Gigazine](https://gigazine.net/gsc_news/en/20220501-bouyomikochi); hololive-style Bert-VITS2 models circulate publicly — [Replicate](https://replicate.com/zsxkib/hololive-style-bert-vits2/readme)
- Neuro-sama (AI VTuber by Vedal, debut 19 Dec 2022) uses an LLM plus a TTS voice; Wikipedia does not name the provider — [Wikipedia](https://en.wikipedia.org/wiki/Neuro-sama)

### Inferences
- General risk (inference): a character voice built on a rented vendor voice stays tied to that vendor. The same applies to an ElevenLabs Voice Design voice.

### Gaps
- No 2025-2026 case study of a creator moving a character voice off ElevenLabs; no Indian animated channel case found.
- Community lore says Neuro-sama's voice is a pitched Azure stock voice ("Ashley"); no source found confirming it.

---

## What to archive NOW so the voice can be rebuilt later

### Takeaway
Archive the *recipe and the reference*, not just finished reels: owned source audio (if any), the design settings, a fixed phonetically balanced Hindi/Hinglish script rendered per emotion, and every tool/version. Note: archiving ElevenLabs output as a *reference to match by ear* is fine; feeding it into training is what §12 bars.

### Cited Findings
- F5/IndicF5-family cloning needs a reference clip **plus its exact transcript** — [HF ai4bharat/IndicF5](https://huggingface.co/ai4bharat/IndicF5)
- Seed-VC/F5 accept 1-30 s clips; datasets are cut into short clips with transcripts — [GitHub seed-vc](https://github.com/Plachtaa/seed-vc), [UHD journal](https://journals.uhd.edu.iq/index.php/uhdjst/article/view/1609)
- Orpheus/Svara learn non-verbals only if transcripts are tagged (`<laugh>`, `<sigh>`); 24 kHz consistent — [Unsloth docs](https://unsloth.ai/docs/basics/text-to-speech-tts-fine-tuning)
- ElevenLabs retains a perpetual license to user voice models it hosts (Terms 4(e)) and may use content for training unless you opt out (4(i)) — [ElevenLabs Terms](https://elevenlabs.io/terms-of-use)

### Inferences (archive checklist)
1. **Identity card**: voice ID, Voice Design prompt text, seed/preview chosen, model (v3), stability/similarity/style/speed per mood, date, plan tier. Screenshot the settings page.
2. **Golden reference set**: 10-20 clips (5-15 s each, WAV 44.1/48 kHz, plus exact Devanagari + romanized transcripts) covering neutral, happy, angry fast, hurt, choked, laugh, whisper, shout, Hinglish code-switch. Same script every time so any future model can be A/B'd against it.
3. **Phonetically balanced Hindi/Hinglish script** (~300-600 sentences): all Hindi consonants incl. aspirates (kh, gh, chh, jh, th, dh, ph, bh), retroflex vs dental (ṭ/t, ḍ/d), ṛ, nasalisation (ँ), schwa deletion cases, English loanwords and numbers spoken in English (house rule), names, short and long sentences, questions/exclamations. Kept as text so it can be re-recorded by an actor (Route 2) or re-synthesised in an open model.
4. **Per-emotion takes plan**: the same 30-50 lines in each of 6-8 moods, with non-verbal tags marked.
5. **All shipped lines**: final WAV + transcript + mood tag per reel (useful as a listening target; not training data if it is ElevenLabs output).
6. **Owned seed (the part that actually transfers ownership)**: whichever of Route 2/3/4 is chosen, its raw takes, contract, consent recording, licenses of base models, exact commit hashes and weights of Svara/IndicF5/Seed-VC/RVC (Seed-VC is archived; mirror it).
7. **Opt out** of ElevenLabs training on your content (Terms 4(i)) to keep the voice from leaking into their models.

### Gaps
- No standard published "phonetically balanced Hindi script for TTS" retrieved in this session (IndicTTS/LIMMITS prompt lists are the likely source; unverified).
