# Character voices: pitch targets and how to get them

Research, 2026-09-29. For casting PAPA, MUMMY, BETA and a deep NARRATOR in the Hindi family
reels. Read on demand. Sources at the bottom, numbered [n].

## TARGETS

Median F0 is measured the way we measure our takes: `librosa.pyin`, fmin 60, fmax 400, median of
voiced frames over a line or a whole take. "st" = semitones; 3 st is about a 19% pitch step.

| Role | Median F0 target | Accept | Pace | Texture words | ElevenLabs Voice Design description |
|---|---|---|---|---|---|
| NARRATOR | 85 to 100 Hz | 80 to 110, and at least 3 st below Papa | Slow, about 120 to 140 wpm, long pauses | Deep, dark, chest resonance, smooth, steady, a touch of gravel at phrase ends | `Native Hindi. Male, late 50s. Studio quality. Persona: wise village storyteller. Emotion: calm, warm, amused. A very deep, low-pitched bass voice with rich chest resonance and a slight gravel. Speaks slowly with deliberate, measured pacing and long pauses, like a grandfather telling a story at night.` |
| PAPA (50 to 55) | 120 to 140 Hz | 110 to 150 | Medium, clipped, firm; a little slower than Beta | Firm, slightly rough or husky, a bit of rasp, authoritative, dry humor | `Native Hindi, North Indian accent. Male, early 50s. Studio quality. Persona: strict but funny Indian father. Emotion: stubborn, confident, grumpy. A low, firm middle-aged voice with a slight husky rasp. Normal cadence, short clipped sentences, speaks as if he is always right.` |
| MUMMY (45 to 50) | 195 to 220 Hz | 180 to 230 | Brisk, practical, quick comebacks | Warm, full, slightly husky, lower-mid, not girlish | `Native Hindi, North Indian accent. Female, late 40s. Studio quality. Persona: sharp, practical Indian mother. Emotion: warm, witty, a little exasperated. A mature, full, medium-low voice with a slight huskiness, not young or breathy. Brisk conversational pacing with quick comebacks.` |
| BETA (28 to 30) | 150 to 180 Hz | 145 to 195, and at least 3 st above Papa | Fast, casual, Hinglish rhythm | Bright, clean, light, energetic, youthful | `Native Hindi, speaks casual Hinglish. Male, late 20s. Studio quality. Persona: tech-savvy son in a middle-class home. Emotion: playful, confident, patient. A clear, bright, light young voice with no rasp. Fast, relaxed conversational pacing.` |

Contrast rule (ours, a working rule, not from a paper): the three male voices sit at least 3 st
apart in median F0, ordered NARRATOR < PAPA < BETA. Pitch alone is not enough; also contrast pace
(Narrator slowest, Beta fastest) and texture (Narrator smooth-deep, Papa rough, Beta clean) [11][12].

Why these numbers:
- Hindi speakers run higher than the Western norms most papers report. North Indian native Hindi
  adults aged 18 to 25: mean F0 156 Hz men, 262 Hz women [3]. Western young adults: men 102 to
  112 Hz, women 200 to 212 Hz [1][2]. So the targets are shifted up from Western tables.
- Men: F0 falls from 20 to about 40, is flat, then rises from about 55 to 60 onward [4][2]. A
  50 to 55 Papa is at or near his lowest, so Papa at or below Beta's pitch is realistic; an older
  man 70+ is 119 to 126 Hz in Western data, only slightly above young men [1].
- Women: F0 is stable until menopause, then drops. Women aged 40 to 60 measure about 34 to 38 Hz
  below women aged 20 to 30 (Western 165 to 178 Hz) [1][2][5]. Applied to the Hindi norm of
  262 Hz, a 45 to 50 Mummy lands near 220 to 230, and lower (about 200) sounds clearly mature.
- Deep narrator: lower-pitched voices are heard as more dominant, higher status and leader-like,
  for both sexes [9][10]. The "voice of God" narration style is deep, resonant, slow and
  controlled [13]. Trailer depth is partly production (bass boost near 95 Hz) [14]; we get it
  from the voice itself, not EQ.

## What else makes a voice sound older (besides pitch)

- **Slower speech and longer vowels.** The most consistent age effect in Eichhorn et al. was
  longer vowel duration in both sexes [2]. Listeners judge the same speaker older when speech is
  slowed and younger when sped up; rate matters more as speakers get older [6].
- **Roughness, breathiness, strain, instability.** Older voices are rated higher on all four [7];
  jitter and shimmer (cycle-to-cycle pitch and loudness wobble) tend to rise, most clearly after
  70 [7][8]. For a 50 to 55 Papa use a light rasp or huskiness, not a shaky old-man voice.
- **Creak (vocal fry)** at phrase ends and a lower, heavier "chest" placement read as older and
  weightier; voice actors add gravel for age [11].
- **Formants.** Earlier studies claimed formants drop with age, but Eichhorn et al. found no
  consistent lowering of F1/F2 [2]. So "sounds big" comes from chest resonance and a dark
  timbre more than from age itself. Ask for "rich chest resonance, dark timbre" for the narrator.
- **Mummy stays energetic.** A 45 to 50 woman is not elderly: lower pitch and a fuller, slightly
  husky tone read as mature; a shaky or thin voice reads as grandmother.

## Distinguishing family members in dialogue

Voice acting guidance for character voices: set the base pitch first, then pace, then texture
(breathy vs clear, chest vs head voice, gravel) [11]. Pace shows age, authority and temperament
as much as pitch does [11][12]. Practical checklist per reel:
1. Pitch ladder: NARRATOR < PAPA < BETA with at least 3 st steps; Mummy lives in her own register.
2. Pace ladder: NARRATOR slowest, PAPA measured and clipped, MUMMY brisk, BETA fastest.
3. Texture: one "rough" voice (Papa), one "smooth-deep" (Narrator), one "clean-bright" (Beta),
   one "warm-full" (Mummy). Two smooth male voices in the same register blur together.
4. Listen blind: play three random lines; each speaker must be named without the picture.
Hindi dubbing works the same way in practice: a small pool of artists voices whole casts, and
distinctness comes from register and delivery, not unique timbres [15]. We found no published
Hindi-specific casting method.

## ElevenLabs specifics (official docs)

**Voice Library** [16][17]: filters Language, Accent (after language), Gender, Age (Young,
Middle Aged, Old), Category (Conversational, Narration, Characters, Social Media, ...), Quality.
API: `GET /v1/shared-voices` with `language`, `accent`, `gender`, `age`, `locale`,
`use_cases`, `descriptives`, `sort`, `page_size` (max 100). Age label values seen in the API
are `young`, `middle_aged`, `old`. Search "deep", "narrator", "storyteller", "bass" with Hindi +
Male + Old/Middle Aged. You can also upload audio to find similar voices.

**Voice Design** [18][19][20]: `POST /v1/text-to-voice/design` returns three previews, each with
a `generated_voice_id`; save the chosen one with `POST /v1/text-to-voice`
(name, description, generated_voice_id). Parameters:
- `voice_description` (required). Recommended structure: `Native <Language>. <Gender>, <Age
  range>. <Quality>. Persona: <2 to 5 words>. Emotion: <2 to 3 adjectives>. <1 to 2 sentences on
  timbre, pacing, delivery>`. Age words: "old", "elderly", "in his 50s". Depth words: "deep",
  "low-pitched", "gravelly", "warm", "rich". Pace words: "speaking slowly", "deliberate and
  measured pacing", "drawn out".
- `model_id`: `eleven_ttv_v3` (70+ languages, audio tags, can take `reference_audio_base64`) or
  `eleven_multilingual_ttv_v2` (default). Use `eleven_ttv_v3` for Hindi.
- `guidance_scale` (default 5): higher follows the prompt more strictly but can hurt audio
  quality on niche prompts. For "very deep", try 5 then 7 to 10 if previews come out too high.
- `loudness` (-1 to 1, default 0.5). `seed` for repeatable output. `should_enhance` (default
  false) auto-expands a short prompt. `text` 100 to 1000 chars preview (or `auto_generate_text`).
  Longer preview text gives more stable voices; write it in the character's Hindi.
- "Studio quality" in the prompt helps, but can reduce accuracy on very specific prompts.
- **Cost:** you pay only the preview text characters, once per generation (three voices for the
  price of one). A 300-character Hindi preview is about 300 credits per round.
- **Dialogue:** Text to Dialogue runs on Eleven v3 and v4 and accepts Voice Library, cloned and
  Voice Design voices [21]. Designed voices work on v3; docs warn they may be less performative on
  v4 [19]. A saved designed voice takes a My Voices slot (library voices used by id do not).
  Keep dialogue requests at or under 2,000 characters [21].

## Current candidates vs targets

Measured 2026-09-29, pyin fmin 60 fmax 400, median of voiced frames (p10 to p90 in brackets;
p90 above 350 on a male voice is octave-jump noise, the median is robust). Short 4 to 8 s
audition lines, so treat +/- 10 Hz as noise; v3 audio tags shift pitch per line.

| Slug | Voice (library) | Auditioned as | Median F0 | Fits |
|---|---|---|---|---|
| chinku (reel one take) | Chinku, Hopeful, Calm and Steady | NARRATOR (cast.json) | 164 (121 to 223) | Not a deep narrator. In Beta's range, only 2.7 st above Papa-Krishna and 2.4 st below Beta-Raunak |
| papa2-mohan | Mohan, Clear and Annoying (Indian uncle) | PAPA | 118 (97 to 372) | Lowest male we have; 3.0 st below Krishna. Too high for the narrator target, "annoying uncle" persona |
| papa2-nazir | Nazir Qureshi, Senior Matured Narrator | PAPA | 135 (109 to 202) | PAPA yes. Narrator only if Papa moves higher; not deep enough for 85 to 100 |
| papa-krishna | Krishna, Energetic and Expressive | PAPA (cast) | 140 (106 to 169) | PAPA yes (top of range) |
| papa2-pkanil | P K Anil, Social media Storyteller | PAPA | 152 (115 to 205) | Borderline Papa; closer to Beta |
| papa2-biju | Biju S, Interactive Unfiltered Casual | PAPA | 166 (110 to 379) | No, Beta range |
| papa-raju | Raju, Clear, Natural and Warm | PAPA | 192 (148 to 246) | No, higher than Beta target |
| papa-danish | Danish Khan, Calm, Clear and Expressive | PAPA | 218 (160 to 269) | No |
| papa2-yatin | Yatin, Husky Elderly Character | PAPA | 220 (176 to 392) | No, high elderly voice (80+ feel, not 50s) |
| beta-amit | Amit Gupta, Warm and Sympathetic | BETA | 120 (99 to 366) | No, lower than Papa |
| beta-bunty | Bunty, Funny Best Friend | BETA | 123 (64 to 157) | No, lower than Papa |
| beta-raunak | Raunak M, Viral & Relatable | BETA (cast) | 188 (128 to 232) | BETA yes (upper edge); 5.1 st above Krishna |
| mummy-kahani | Kahani, Deep, Calm and Serious | MUMMY (cast) | 215 (168 to 257) | MUMMY yes, best fit |
| mummy-saanu | Saanu, Soft, Muffled and Calm | MUMMY | 248 (186 to 317) | Above range, sounds younger |
| mummy-kanika | Kanika, Warm, Expressive and Natural | MUMMY | 250 (186 to 354) | Above range, sounds younger |
| mummy-dulari | Dulari Didi, Gentle Old Aunty | MUMMY | 262 (192 to 374) | Above range despite the "old" label |
| reel2-take | full dialogue take, current cast | mixed | 186 | Mixed speakers, not comparable |
| reel2-take-first-cast | full dialogue take, first cast | mixed | 193 | Mixed speakers, not comparable |

**Gap:** no candidate meets the NARRATOR target. Options: search the Voice Library (Hindi, Male,
Old or Middle Aged, "deep" / "narrator" / "storyteller"), measure the top few, or design one
with the NARRATOR description above on `eleven_ttv_v3`. Keeping Chinku as narrator breaks the
pitch ladder (he sits between Papa and Beta).

## Sources

1. Voice Science, Average speaking frequencies (F0 norms by age, sex, hormonal status): https://www.voicescience.org/lexicon/average-speaking-frequencies/
2. Eichhorn, Kent, Austin, Vorperian (2018), Effects of Aging on Vocal F0 and Vowel Formants in Men and Women, J Voice: https://pmc.ncbi.nlm.nih.gov/articles/PMC5832520/
3. Acoustic analysis of normal voice patterns in North Indian population (2023), J Voice: https://pubmed.ncbi.nlm.nih.gov/37739863/
4. Hollien and Shipp (1972), Speaking fundamental frequency and chronologic age in males, JSHR: https://pubmed.ncbi.nlm.nih.gov/5012800/
5. Comparison of F0 between menopausal women and women at menacme, Maturitas: https://www.sciencedirect.com/science/article/abs/pii/S0378512206000661
6. Skoog Waller et al. (2015), Can you hear my age? Speech rate and age estimation: https://www.ncbi.nlm.nih.gov/pmc/articles/PMC4505082/
7. Rojas et al. (2020), How does our voice change as we age? Meta-analysis, JSLHR: https://pubs.asha.org/doi/abs/10.1044/2019_JSLHR-19-00099
8. Effects of age on the amplitude, frequency and perceived quality of voice: https://pmc.ncbi.nlm.nih.gov/articles/PMC5005868/
9. Klofstad, Anderson, Peters (2012), Sounds like a winner: voice pitch and leadership: https://pmc.ncbi.nlm.nih.gov/articles/PMC3350713/
10. Tsantani et al. (2016), Low vocal pitch preference drives first impressions: https://doi.org/10.1177/0301006616643675
11. Casting Networks, Creating different vocal characters (pitch, pace, texture): https://www.castingnetworks.com/news/vo-and-narration-creating-different-vocal-characters/
12. Voquent, Vocal traits: finding the right voice for your character: https://www.voquent.com/blog/vocal-characteristics-how-should-your-character-sound/
13. Matinee, Voice of God voice over style: https://matinee.co.uk/blog/voice-of-god-voice-over/
14. CinemaSound, Instant trailer voice: https://www.cinemasound.com/instant-trailer-voice-with-accusonus-voice-deepener-auto-eq/
15. List of Indian dubbing artists: https://en.wikipedia.org/wiki/List_of_Indian_dubbing_artists
16. ElevenLabs, Voice Library: https://elevenlabs.io/docs/eleven-creative/voices/voice-library
17. ElevenLabs API, List shared voices: https://elevenlabs.io/docs/api-reference/voices/voice-library/get-shared
18. ElevenLabs API, Design a voice: https://elevenlabs.io/docs/api-reference/text-to-voice/design
19. ElevenLabs, Voice Design guide: https://elevenlabs.io/docs/eleven-creative/voices/voice-design
20. ElevenLabs, How much does Voice Design cost: https://elevenlabs.io/docs/help-center/product/voices/voice-design/how-much-does-voice-design-cost
21. ElevenLabs, Text to Dialogue: https://elevenlabs.io/docs/capabilities/text-to-dialogue
