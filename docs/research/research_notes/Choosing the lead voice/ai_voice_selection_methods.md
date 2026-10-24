# How creators choose an AI voice for a recurring character, and a low-cost way to decide

Researched 2026-10-24. Evidence base is thin on the creator side: I found no named AI-animated channel (Indian or otherwise), AI VTuber or audio-drama producer publicly describing a voice-selection *method*. Most creator-side material is vendor marketing (ElevenLabs, CAMB.AI, invideo) or SEO/affiliate blogs. The listening-test side (MOS, MUSHRA, listener counts) is well sourced in speech-research papers. Flagged throughout.

## 1. How AI-animated channels, VTubers, indie games and audio drama pick and lock a character voice (2024-2026), criteria and reported mistakes

### Takeaway
Nobody publishes a rigorous method; the common practice is: describe the character (age, gender, tone, accent), generate several samples, test on a real script excerpt, then lock the voice profile and settings early and check for drift across episodes. The reported failures are (a) a stock voice that many channels share, (b) flat "soulless" delivery that audiences tag as AI, and (c) drift between batches/episodes.

### Cited Findings
- Common Voice Design workflow: describe age, tone, gender in detail, generate, save; to get the acting you want, record the line yourself and run it through Voice Changer with the designed voice — [GoTranscript tutorial transcript](https://gotranscript.com/public/how-to-design-the-perfect-ai-film-voice-in-elevenlabs)
- A university video team (Duke DDMC, 2026-03) found lowering stability to ~35-40% kept the voice from sounding generic, and low style exaggeration avoided erratic inflections; a Voice Design creation cost 350 credits (single user's report) — [Duke DDMC](https://sites.duke.edu/ddmc/2026/03/03/elevenlabs-voice-generation/)
- ElevenLabs' own game-dev guidance: start from a base voice matching the character profile, then tune pitch, speed and emotional tone "ensuring the voice aligns with your character's personality"; no testing procedure given — [ElevenLabs blog](https://elevenlabs.io/blog/ai-generated-character-voices-for-games)
- Athos (Brazilian animated YouTube creator): 100% of productions use ElevenLabs voices; each character "maintains their original sonic identity" across 22 languages; moved from clip-by-clip TTS to Dubbing Studio as it scaled. Vendor case study, self-reported — [ElevenLabs: Athos](https://elevenlabs.io/blog/athos)
- invideo FAQ (updated July 2026) recommends generating several samples per character before choosing, and a saved episode-consistent profile; names no verifiable production (weak evidence) — [invideo](https://invideo.io/faq/elevenlabs-vs-built-in-ai-video-voices-which-is-better/)
- Consistency practice: never share one voice model across characters; batch generation per character on locked settings to catch drift early; lower stability drifts fastest across a batch — [HackerNoon](https://hackernoon.com/how-to-keep-an-ai-voice-consistent-across-every-video-clip)
- Consistency practice (vendor): lock the voice before season one, store profile with notes and the source episode, lock profile-to-character assignment, use a pronunciation dictionary for names, and compare the same character at episodes 1, 5 and 10 to catch drift — [CAMB.AI](https://www.camb.ai/de/blog-post/how-to-keep-character-voice-consistency-ai)
- Overuse mistake: ElevenLabs "Adam" was the default narration voice at launch and became ubiquitous across faceless channels (Reddit stories, true crime, finance, motivation); "many creators feel Adam is overused". Sources are SEO/affiliate blogs, not a study; no data on whether viewers consciously notice — [Mivicai](https://mivicai.com/best-elevenlabs-voices-for-faceless-youtube-channels/), [Focus Future Magazine](https://focusfuturemagazine.com/ai-adam-voice/), [NerdyNav](https://nerdynav.com/elevenlabs-review/)
- Games: Embark's Arc Raiders voices were called "soulless" by Western players and Eurogamer cited AI voice acting as a major flaw in a two-star review; The Finals (2023) used TTS "always based on real voices" and still drew 7.5M beta players — [search summary of Game Developer / press](https://www.gamedeveloper.com/business/the-finals-beta-the-state-of-ai-voices)
- Reverse risk: indie game Luminary (2026) got a negative Steam review for an "AI voice" that was actually the developer's wife — audiences now suspect AI from flatness alone — [Dexerto](https://www.dexerto.com/gaming/indie-dev-accused-of-using-ai-voice-acting-in-steam-game-reveals-it-was-actually-his-wife-3410085/)
- Castle of Secrets (2025): backlash when a studio planned to swap cast actors for AI voices — [VGC](https://www.videogameschronicle.com/news/angry-voice-actors-accuse-indie-studio-of-trying-to-replace-their-work-with-ai-voices)
- AI VTuber Neuro-sama: voice is TTS (anime-style) on a free Live2D model; her appeal is attributed to personality and unpredictable lines rather than the voice — [Moegirl wiki](https://mzh.moegirl.org.cn/en/Neuro-sama), [Genbeta](https://www.genbeta.com/actualidad/ia-streamer-cosecho-exito-twitch-a-pocas-semanas-ha-sido-baneada-racista-asi-era-neuro-sama)
- Audio-drama casting criteria: clarity/diction first; voices must be distinct from each other because voice is the only trait that keeps characters apart; more characters raise the risk of two sounding alike — [SFWA](https://sfwa.org/2022/09/29/tips-tricks-writing-audio-drama/)
- Audiobook/voice-casting practice: one fixed audition script drawn from the real manuscript, judged against stated qualities; test top choices on an excerpt reflecting the target tone; loop in other people for opinions — [ProAudioVoices](https://proaudiovoices.com/?p=2335), [WellSaid help](https://help.wellsaidlabs.com/auditioning-voice-avatars), [Voices.com](https://www.voices.com/?p=2568)

### Inferences
- Criteria creators actually use, in practice: fits age/personality, distinct from the rest of the cast, intelligible, not a stock library voice, holds up across emotions, reproducible (same settings give the same voice).
- For this channel, a Voice Design voice (generated, private to the account) avoids the "same voice as other channels" trap that stock library voices have; picking a popular library voice for the lead would be the worst option for a brand.
- "Sounds AI" complaints attach to flat delivery more than timbre; the audience punishes monotone acting. So the test lines must stress emotion, not neutral sentences.

### Gaps
- No named Indian/Hindi AI-animated creator interview on voice choice found (searched; only vendor pages and a toolify article).
- No Reddit threads surfaced from r/NewTubers, r/VirtualYoutubers, r/ElevenLabs, r/audiodrama with a voice-selection method (searches returned blogs, not Reddit). Unverified whether such threads exist.
- No audio-drama or indie-game postmortem with a documented AI-voice selection process found.

## 2. Low-budget alternatives to a voice actor

### Takeaway
Three routes: (1) text-to-voice design (ElevenLabs Voice Design; open VoxCPM2), (2) speech-to-speech conversion of the creator's own acted take into the character voice (keeps human timing and emotion), (3) amateur/student actors. Route 2 is the one tutorials recommend when TTS acting is flat.

### Cited Findings
- ElevenLabs Voice Changer (speech-to-speech) keeps "the original timing, inflection, and emotional delivery" while swapping the voice; documented segment limit ~5 minutes; output is a dialogue stem that still needs editing; confirm rights to source performance — [Jack Righteous guide](https://jackrighteous.com/blogs/ai-creator-tools/elevenlabs-voice-changer-human-performance-workflow), [Unifically](https://unifically.com/es/models/elevenlabs-voice-changer)
- AI-film course lesson teaches controlling emotion via speech-to-speech — [Futurepedia](https://www.futurepedia.io/courses/creating-movies-with-ai-complete-course/lessons/controlling-emotion-with-speech-to-speech)
- VoxCPM2 (OpenBMB, March 2026): 2B params, 48 kHz, Voice Design from a text description with no reference audio, Hindi in its 30 languages, Apache-2.0 (commercial use free). No Hindi quality evidence found — [VoxCPM docs](https://voxcpm.readthedocs.io/en/latest/models/voxcpm2.html), [HF model card](https://huggingface.co/openbmb/VoxCPM2/blob/main/README.md)

### Inferences
- A hybrid is likely best: choose the timbre by Voice Design, then for emotional key lines record Sourabh's own Hindi performance and convert it. This also solves Hindi prosody, where TTS is weakest. Caveat: a 30-ish adult male source converted to a 19-year-old voice may carry adult rhythm; test it.
- Whatever is chosen, the lead must be reproducible a year from now: a saved voice ID plus fixed settings (ElevenLabs) or a fixed seed/prompt/reference clip (VoxCPM2). A designed voice whose prompt cannot reproduce it is a risk if the account or model changes; an open model you can run locally is the safer long-term owner.

### Gaps
- No source on revenue-share student actors in India found (did not search deeply). RVC (open voice conversion) not covered by results.

## 3. Methods to decide between candidates

### Takeaway
Speech research says absolute 1-5 MOS is poor at separating similar voices; side-by-side comparison (MUSHRA-style, or pairwise preference/CMOS) separates them better. Reliable rankings need roughly 20-30 listeners and many sentences; with fewer, use pairwise forced choice and treat results as directional. Control loudness, randomize order, hide labels.

### Cited Findings
- In >60% of Interspeech 2014 TTS papers conclusions rested on <20 listeners; 40% used 1-10 — [Wester et al. 2015, "Are we using enough listeners? No!"](https://www.isca-archive.org/interspeech_2015/wester15c_interspeech.pdf)
- Re-analysis of Blizzard 2013: for naturalness, 30 paid listeners gave >0.98 rank correlation with the full result; gains flatten after that; a large variety of sentences is also essential because quality varies sentence to sentence; listener type changes results (experts had strong clear opinions) — [Wester et al. 2015](https://www.isca-archive.org/interspeech_2015/wester15c_interspeech.pdf)
- Checklist from the same paper: choose test type to fit the question (MOS, MUSHRA, preference, ABX); consider listener type (native vs non-native, expert vs naive); consider "listener boredom, fatigue, and memory constraints" — [Wester et al. 2015](https://www.isca-archive.org/interspeech_2015/wester15c_interspeech.pdf)
- "Rethinking MUSHRA" (IIT Madras/AI4Bharat, Hindi and Tamil, 492 listeners): MOS rates each system alone and misses subtle differences between similar systems; MUSHRA compares several side by side. Found reference-matching bias (listeners score whatever sounds like the reference higher: 55% preferred the system closer to the reference) and judgement ambiguity (raters weigh prosody, voice quality, artifacts differently) — [arXiv 2411.12719v3](https://arxiv.org/html/2411.12719v3)
- Same paper: a detailed scoresheet (mark pronunciation errors, pauses, artifacts, skips; rate liveliness, voice quality, rhythm) cut score spread 43% (Hindi) and 53% (Tamil) but takes ~2x the time; ≥20 listeners gave >0.90 correlation with the full test, >30 listeners and 30 utterances >0.95; adding listeners helped more than adding utterances; 7 systems at once did not overload raters; avoid a high-quality "anchor"; PESQ/STOI objective metrics align weakly in Indian languages — [arXiv 2411.12719v3](https://arxiv.org/html/2411.12719v3)
- MOS reporting is often sloppy (no listener counts, demographics, stimuli) — [SSW 2023 "Stuck in the MOS pit"](https://www.speech.kth.se/connected/papers/2023_SSW_Stuck%20in%20the%20MOS%20pit%20A%20critical%20analysis%20of%20MOS%20test%20methodology%20in%20TTS%20evaluation.pdf)
- Order effects: ACR tests use several presentation orders / independent randomization per panel because order carries over — [3GPP via iTecSpec](https://itecspec.com/3gpp/26.997/s/7.2.1.4), [NTIA](https://its.ntia.gov/research/qoe/audio-quality-research/archive/listening-experiments)
- Loudness: CHiME-7 normalized every sample to -30 LUFS integrated before its listening test; a vendor guide says control loudness in the file and at the ear (calibrate at session start) — [CHiME-7 UDASE, arXiv 2402.01413](https://arxiv.org/pdf/2402.01413), [Podonos](https://podonos.com/docs/reliability/bias-minimization)
- P.800 ACR covers listening level and listener selection in its Annex B (only TOC verified) — [ITU-T P.800 TOC](https://www.itu.int/dms_pubrec/itu-t/rec/p/T-REC-P.800-199608-I!!TOC-HTM-E.htm)
- First impressions of a voice form in ~300-500 ms of a single "hello"; 320 listeners agreed strongly on traits; main dimensions are trustworthiness and dominance — [University of Glasgow (McAleer, Todorov, Belin 2014)](https://www.gla.ac.uk/news/archiveofnews/2014/march/headline_312691_en.html), [NPR](https://www.npr.org/sections/health-shots/2014/05/05/308349318/you-had-me-at-hello-the-science-behind-first-impressions)
- Instagram Trial Reels show a reel to non-followers first; Mosseri: trials get less reach "almost always", so "compare trial reels to other trials"; sources differ on the decision window (24 h vs 72 h) — [Meta announcement](https://about.fb.com/news/2024/12/trial-reels-try-content-non-followers-first-see-what-perfoms-best), [Inro](https://www.inro.social/blog/what-is-a-reel-trial-and-how-does-it-work)

### Inferences (a practical method; my synthesis, not from one source)
- **Stage A, shortlist alone (Sourabh + Claude, free):** generate 6-10 candidates, cut to 3-4 by a pass/fail sheet modelled on MUSHRA-DG: Hindi pronunciation errors, sounds 19-20, distinct from Papa/Mummy/narrator/Neha voices in cast.json, holds emotion without breaking, not a library voice. Kill anything that fails one item.
- **Stage B, test material:** 8-12 lines per candidate (research shows sentence variety matters as much as listener count): a greeting/intro line (first-impression test), the catchphrase, angry fast line, sad hesitant line, a laugh line, a whisper/quiet line, a shout, a long explanatory line (fatigue), a numbers-in-English Hinglish line, and one exchange with Mummy's real voice. Same text for every candidate.
- **Stage C, in context:** put each finalist into the same 15-25 s finished mini-scene (same art, lip flap, music, mix) so judges hear it as the character, not as a voice demo. Render each at identical loudness (e.g., normalize to the same LUFS) because the louder clip tends to win.
- **Stage D, blind pairwise test with people:** label clips A/B/C/D, randomize order per person, ask one question ("Which one sounds like him?" / "Which would you want to hear every day?"). Pairwise forced choice is more sensitive than 1-5 ratings for similar voices. Binomial check (computed here, one-sided p<0.05): with 10 listeners the winner needs 9/10; 15 needs 12/15; 20 needs 15/20; 30 needs 20/30. So below ~20 people only a lopsided result means anything; otherwise treat it as a tie and decide on reproducibility and range.
- **Listeners:** target audience (Hindi-speaking, female-leaning 18-34 per the channel's analytics) on phone speakers, not producers on headphones. An Instagram Close Friends story with a 2-option poll or a 4-option quiz sticker, or a WhatsApp group, gets 20-50 votes free. Keep it under ~5 minutes to avoid fatigue.
- **Stage E (optional), live check:** one trial reel per finalist with identical visuals, compared trial-vs-trial. Weak signal: reach is driven by many factors, one post per voice is n=1.
- **How many at once:** 3-4 finalists in the blind test (MUSHRA found 7 systems did not overload raters, but non-expert phone listeners are not trained raters).
- **Bias controls:** blind labels, randomized order, equal loudness, same text, same scene, phone speaker playback, judge once fresh (not after hours of listening), and do not tell listeners which one you like. Beware reference-matching bias: if you play an "ideal" reference first, listeners pick whatever sounds like it.

### Gaps
- No published study on how many people are enough for a creator's casual audience poll; the binomial thresholds above are my computation, not a cited norm.
- No data on whether Instagram poll voters behave like viewers who watch the reel.

## 4. Signs a voice will age well over hundreds of episodes vs grow annoying

### Takeaway
I found no research on which acoustic traits (pitch, nasality, etc.) make a character voice grow annoying over time. What exists is fan/production commentary: drift and inconsistency are noticed, and annoyance is often blamed on writing rather than the voice.

### Cited Findings
- Fans notice voice changes between seasons and replacement voices that "capture the character's tone but never quite match"; decline in timbre is noticed less than decline in acting quality — [TV Tropes: Vocal Decay](https://www.tvtropes.org/pmwiki/pmwiki.php/Main/VocalDecay), [Cal Poly news page (fan-media list, low quality)](https://grandavehousing.calpoly.edu/news/voice-actor-swaps-the-worst)
- Characters that become "increasingly annoying" are often attributed to lazy writing or fads, not the voice — [WhatCulture](https://whatculture.com/tv/5-tv-characters-that-became-increasingly-annoying)
- Drift is a real AI-voice risk; checkpoint the same character across episodes 1, 5, 10 — [CAMB.AI](https://www.camb.ai/de/blog-post/how-to-keep-character-voice-consistency-ai)

### Inferences
- Practical proxies (unverified, reasoning only): (1) listen to a 2-3 minute supercut of the candidate's lines back to back; whatever grates by minute three will grate by episode thirty; (2) prefer a voice with a moderate, natural pitch range over a gimmicky high/exaggerated one, because the gimmick is the first thing to tire; (3) range matters more than a single great line: a voice that can do calm, sad and angry stays useful for hundreds of stories; (4) reproducibility: regenerate the same line on different days; if the voice wobbles, it will not survive episode 50; (5) distinctness from other channels: avoid stock library voices.

### Gaps
- No acoustic or psychological study on long-term listener fatigue with a specific character voice found.
